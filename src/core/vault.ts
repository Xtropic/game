// Where saves are really kept, twice over:
//  - localStorage, as ever: quick, and read straight away. But the browser writes it to disk late (Chromium batches for 5
//    seconds, then at most 60 times an hour), so a console switched off at the wall can lose the last minutes.
//  - an IndexedDB copy of every save, written "strict" (on the disk before it counts as done).
// Each change carries a stamp. At the start the newer of the two wins, so either one can be lost, or be behind, unnoticed.
// With no storage at all (a page that may not keep any) saves live in the page's own name, which outlasts a reload but not a closed tab.
import type { KV } from "./save";

const STAMP = "stamp";
type Kept = { stamp: number; data: Record<string, string> };

const within = <T>(p: Promise<T>, ms: number): Promise<T> => Promise.race([p, new Promise<T>((_, no) => setTimeout(() => no(new Error("too slow")), ms))]);
const asked = <T>(r: IDBRequest<T>): Promise<T> => new Promise((ok, no) => { r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); });

export class Vault implements KV {
  private data = new Map<string, string>();
  private stamp = 0;
  private db: IDBDatabase | null = null;
  private dbOk = false;
  private writing: Promise<void> | null = null;
  private dirty = false;
  /** localStorage missed a change (it was full): its stamp stays old, so the copy wins next time, until everything fits again. */
  private behind = false;

  private constructor(private prefix: string, private ls: KV | null) {}

  /** Opens the store. `mirror` off: localStorage alone (the automated tests, which clear it to start afresh). */
  static async open(prefix: string, mirror = true): Promise<Vault> {
    let ls: Storage | null = null;
    try { const t = "__lull_test"; localStorage.setItem(t, t); localStorage.removeItem(t); ls = localStorage; }
    catch { try { ls = localStorage; void ls.length; } catch { ls = null; } } // full, not blocked: what's there can still be read
    const v = new Vault(prefix, ls);
    if (ls) for (let i = 0; i < ls.length; i++) { const k = ls.key(i); if (k?.startsWith(prefix)) v.data.set(k, ls.getItem(k) ?? ""); }
    v.guard = mirror; v.stamp = Number(v.data.get(prefix + STAMP)) || 0; v.data.delete(prefix + STAMP);
    if (mirror) try {
      const req = indexedDB.open(prefix + "copy", 1);
      req.onupgradeneeded = () => req.result.createObjectStore("saves");
      v.db = await within(asked(req), 3000); v.dbOk = true;
      v.db.onversionchange = () => v.db?.close(); v.db.onclose = () => { v.dbOk = false; };
      const kept = await within(asked(v.db.transaction("saves").objectStore("saves").get("all")), 3000) as Kept | undefined;
      if (kept && kept.stamp > v.stamp) { // localStorage was cleared, or lost its last writes: put them back
        for (const k of v.data.keys()) if (!(k in kept.data)) try { ls?.removeItem(k); } catch { /* fine */ }
        v.data = new Map(Object.entries(kept.data)); v.stamp = kept.stamp;
        for (const [k, t] of v.data) v.toLocal(k, t);
        v.toLocal(prefix + STAMP, String(v.stamp));
      } else {
        const reads = (t = ""): boolean => { try { return Object.keys(JSON.parse(t) as object).length > 0; } catch { return false; } };
        // damaged here (or gone, though nothing has changed since the copy), whole there
        for (const [k, t] of Object.entries(kept?.data ?? {})) if ((v.data.has(k) || kept!.stamp === v.stamp) && !reads(v.data.get(k)) && reads(t)) { v.data.set(k, t); v.toLocal(k, t); }
        if (v.data.size && !v.stamp) { v.stamp = Date.now(); v.toLocal(prefix + STAMP, String(v.stamp)); } // saves from before there were stamps
        if (v.data.size && kept?.stamp !== v.stamp) void v.copy();
      }
      void navigator.storage?.persist?.().catch(() => false); // ask the browser never to clear this to make room
    } catch { /* no IndexedDB: localStorage alone */ }
    if (!v.kept) try { const n = JSON.parse(window.name) as Kept; if (n?.data) v.data = new Map(Object.entries(n.data)); } catch { /* nothing there */ }
    return v;
  }

  /** False when nothing here outlasts the tab: the title screen warns the player. */
  get kept(): boolean { return !!this.ls || this.dbOk; }
  getItem(k: string): string | null { return this.data.get(k) ?? null; }
  /** The game is open twice, and the other tab has saved since this one read the saves: this one must not write over it. */
  get overtaken(): boolean { try { return this.guard && Number(this.ls?.getItem(this.prefix + STAMP) ?? 0) > this.stamp; } catch { return false; } }
  /** Called when a save was refused because of that. */
  onOvertaken?: () => void;
  private guard = false;
  setItem(k: string, t: string): void { if (this.overtaken) return this.onOvertaken?.(); this.data.set(k, t); this.changed(this.toLocal(k, t)); }
  removeItem(k: string): void { if (this.overtaken) return this.onOvertaken?.(); this.data.delete(k); try { this.ls?.removeItem(k); } catch { /* fine */ } this.changed(true); }

  private toLocal(k: string, t: string): boolean { try { this.ls?.setItem(k, t); return !!this.ls; } catch { return false; } }
  private changed(local: boolean): void {
    this.stamp = Math.max(this.stamp + 1, Date.now());
    if (!local || this.behind) this.behind = ![...this.data].every(([k, t]) => this.toLocal(k, t));
    if (!this.behind) this.toLocal(this.prefix + STAMP, String(this.stamp));
    if (this.dbOk) void this.copy();
    else if (!this.ls) { try { window.name = JSON.stringify({ stamp: this.stamp, data: Object.fromEntries(this.data) }); } catch { /* fine */ } }
    if (this.behind && !this.dbOk) throw new Error("not kept");
  }

  /** Writes the copy. Changes made meanwhile go in one more write after it. */
  private copy(): Promise<void> {
    this.dirty = true;
    return (this.writing ??= (async () => {
      try {
        while (this.dirty) {
          this.dirty = false;
          const tx = this.db!.transaction("saves", "readwrite", { durability: "strict" });
          tx.objectStore("saves").put({ stamp: this.stamp, data: Object.fromEntries(this.data) } satisfies Kept, "all");
          await new Promise<void>((ok, no) => { tx.oncomplete = () => ok(); tx.onabort = tx.onerror = () => no(tx.error); });
        }
      } catch { this.dbOk = false; } finally { this.writing = null; }
    })());
  }
  /** Resolves once everything so far is on the disk (or can't be). */
  async settled(): Promise<void> { await within(this.writing ?? Promise.resolve(), 2000).catch(() => undefined); }
}
