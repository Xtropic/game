import { ensureSpecies } from "../kith/kith";
import { EDITION } from "../edition/edition";
import type { Kith } from "../kith/kith";
// Saves: versioned JSON in slots. Storage is injected so tests can run without a browser.
export interface KV { getItem(k: string): string | null; setItem(k: string, v: string): void; removeItem(k: string): void; readonly kept?: boolean; settled?(): Promise<void>; }

export const SAVE_VERSION = 4;
/** Games that New Game or a load took the place of, so a wrong press never loses one: "old" is the longest, "last" the latest of the rest. */
export const SLOTS = ["auto", "1", "2", "3", "old", "last"] as const;
export type Slot = (typeof SLOTS)[number];

export interface SaveData {
  version: number;
  savedAt: string;
  /** Which fresh start it was saved after: true from Christmas Eve, 2 from Christmas Day. See startAfresh(). */
  given?: true | 2;
  playSeconds: number;
  place: { map: string; x: number; y: number; facing: "up" | "down" | "left" | "right" };
  flags: Record<string, boolean | number | string>;
  /** Each character's level and experience toward the next level. */
  party: Record<string, { level: number; xp: number }>;
  /** Each character's keepsake weapon tier, branch and fittings. */
  gear: Record<string, { tier: number; branch?: string; work?: string; charm?: string }>;
  coin: number;
  /** Owned kith, with how they have been raised (habits) and what it has done to them (shaped). */
  kith: Record<string, Kith>;
}

export interface SaveSummary { slot: Slot; savedAt: string; playSeconds: number; map: string; }

/** Upgrades older save files step by step. Add a case for every SAVE_VERSION bump. */
export function migrate(raw: { version?: number } & Record<string, unknown>): SaveData {
  const d = { ...raw } as Record<string, unknown>;
  const v = typeof d.version === "number" ? d.version : 0;
  if (v < 1) { d.flags = d.flags ?? {}; d.playSeconds = d.playSeconds ?? 0; d.version = 1; }
  if ((d.version as number) < 2) { d.party = {}; d.version = 2; }
  if ((d.version as number) < 3) { d.gear = {}; d.coin = 0; d.version = 3; }
  if ((d.version as number) < 4) { d.kith = {}; d.version = 4; } // the game adds Ash when a save has none
  // a save from a newer version (the game was put back to an older one) is read as it is: extra parts do no harm, losing it would
  if (!d.flags || typeof d.flags !== "object") throw new Error("not a save");
  // anything else missing or broken gets a plain value, so one bad part never costs the whole game
  const p = (d.place ?? {}) as Partial<SaveData["place"]>;
  d.place = { map: String(p.map ?? ""), x: Number(p.x) || 0, y: Number(p.y) || 0, facing: ["up", "down", "left", "right"].includes(String(p.facing)) ? p.facing : "down" };
  for (const k of ["party", "gear", "kith"]) if (!d[k] || typeof d[k] !== "object") d[k] = {};
  for (const k of ["coin", "playSeconds"]) if (typeof d[k] !== "number" || !isFinite(d[k] as number)) d[k] = 0;
  if (typeof d.savedAt !== "string") d.savedAt = "";
  for (const k of Object.values(d.kith as Record<string, { species?: string }>)) try { if (k?.species) ensureSpecies(k.species); } catch { /* a kind this build doesn't know */ } // bred mixes are made again
  return d as unknown as SaveData;
}

export class SaveStore {
  constructor(private kv: KV, private prefix = SAVE_PREFIX) {}

  /** False when this browser keeps nothing once the tab closes: the title screen says so. */
  get kept(): boolean { return this.kv.kept !== false; }
  /** Resolves once everything saved is on the disk. */
  async settled(): Promise<void> { await this.kv.settled?.(); }
  /** True when the last write didn't reach storage. */
  failed = false;
  write(slot: Slot, data: Omit<SaveData, "version" | "savedAt">, now = new Date()): SaveData {
    const full: SaveData = { ...data, given: 2, version: SAVE_VERSION, savedAt: now.toISOString() };
    const key = this.prefix + slot, spare = key + ".spare", put = () => this.kv.setItem(key, JSON.stringify(full));
    // the save being replaced becomes the spare copy, but only if it can still be read: a damaged one never pushes out a good one
    const old = this.kv.getItem(key);
    if (old && this.parse(old)) try { this.kv.setItem(spare, old); } catch { /* no room for a spare */ }
    try { put(); this.failed = false; }
    catch { try { this.kv.removeItem(spare); put(); this.failed = false; } catch { this.failed = true; } } // storage full or blocked: say so, don't crash
    return full;
  }

  private parse(s: string | null): SaveData | null { try { return s ? migrate(JSON.parse(s)) : null; } catch { return null; } }
  /** A slot, or its spare copy if the slot itself is damaged. */
  read(slot: Slot): SaveData | null { return this.parse(this.kv.getItem(this.prefix + slot)) ?? this.parse(this.kv.getItem(`${this.prefix}${slot}.spare`)); }

  /** What New Game (or a load) does with the game being played and the ones left before: where each goes, and any with no place left. */
  private plan(): { put: [Slot, SaveData][]; lost?: SaveData } {
    const d = this.read("auto"), left = (["old", "last"] as Slot[]).map((s) => this.read(s)).filter((x): x is SaveData => !!x);
    if (!d || (left.length && d.playSeconds < 60)) return { put: [] }; // under a minute isn't worth keeping
    // the same game further back is replaced; every other game keeps a place: the longest, the latest of the rest, then empty slots
    const all = [d, ...left.filter((x) => !(x.flags.gid && x.flags.gid === d.flags.gid && x.playSeconds <= d.playSeconds))].sort((a, b) => b.playSeconds - a.playSeconds);
    const free = (["1", "2", "3"] as Slot[]).filter((s) => !this.read(s)), put: [Slot, SaveData][] = [];
    const lost = all.length > 2 && !free[0] ? all.pop() : undefined; // no slot empty: the shortest goes
    const [old, ...rest] = all, last = [...rest].sort((a, b) => b.savedAt.localeCompare(a.savedAt))[0], more = rest.filter((x) => x !== last);
    if (more[0] && free[0]) put.push([free[0], more[0]]);
    if (last) put.push(["last", last]);
    put.push(["old", old]);
    return { put, lost };
  }
  /** A game that New Game or a load would lose, because every place is taken: say so first. */
  get wouldLose(): SaveData | undefined { return this.plan().lost; }
  /** The same when `slot` is about to be loaded: that game is the one being played next, so it isn't lost. */
  loadLoses(slot: Slot): SaveData | undefined { const l = this.plan().lost, d = this.read(slot); return l && d && l.savedAt === d.savedAt && l.playSeconds === d.playSeconds ? undefined : l; }
  /** New Game, or another save about to be loaded: the game being played steps aside. */
  shelve(): void {
    let kept = true;
    for (const [slot, x] of this.plan().put) { this.write(slot, x, new Date(x.savedAt || Date.now())); kept &&= !this.failed; }
    if (kept) this.remove("auto");
  }

  /** Lee begins with a brand new game (Mathew, 24 December: "Remove the continue file"): every game from the test versions goes, and one
   *  saved since never does. On an Xbox, so does every game from before Christmas afternoon, once (Mathew, 25 December: "Remove continue from
   *  the xbox version"). Each is put by under "before.", out of the game's sight, in case somebody wants it back. */
  startAfresh(xbox = false): void {
    for (const s of SLOTS) {
      const d = this.read(s); if (!d || d.given === 2 || (d.given && !xbox)) continue;
      try { this.kv.setItem(`${this.prefix}before.${s}`, JSON.stringify(d)); } catch { /* no room */ }
      this.remove(s);
    }
  }

  list(): SaveSummary[] {
    const out: SaveSummary[] = [];
    for (const slot of SLOTS) { const d = this.read(slot); if (d) out.push({ slot, savedAt: d.savedAt, playSeconds: d.playSeconds, map: d.place.map }); }
    return out;
  }

  /** A slot as text, for a backup file. */
  exportText(slot: Slot): string | null { const d = this.read(slot); return d && JSON.stringify(d); }

  /** Whether a text is a save with somewhere to stand. */
  readable(text: string): boolean { try { return !!migrate(JSON.parse(text)).place.map; } catch { return false; } }

  /** Puts a backup file into a slot. Returns false (and changes nothing) if the text is not a save. */
  importText(slot: Slot, text: string): boolean {
    try {
      const d = migrate(JSON.parse(text)); if (!d.place.map) return false; d.given = 2;
      this.kv.setItem(this.prefix + slot, JSON.stringify(d));
      return true;
    } catch { return false; }
  }

  remove(slot: Slot): void { this.kv.removeItem(this.prefix + slot); this.kv.removeItem(`${this.prefix}${slot}.spare`); }
}

/** In-memory storage, for tests and for browsers that block localStorage. */
export class MemoryKV implements KV {
  private m = new Map<string, string>();
  getItem(k: string) { return this.m.has(k) ? this.m.get(k)! : null; }
  setItem(k: string, v: string) { this.m.set(k, v); }
  removeItem(k: string) { this.m.delete(k); }
}

export const SAVE_PREFIX = EDITION === "godlee" ? "godlee.save." : "lull.save.";
