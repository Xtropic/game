import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { MemoryKV, SaveStore, SAVE_PREFIX } from "../../src/core/save";
import { Vault } from "../../src/core/vault";

const place = { map: "gl-shed", x: 10, y: 20, facing: "down" as const };
const game = (coin: number, playSeconds = coin) => ({ playSeconds, place, flags: { stage: "g1" }, party: {}, gear: {}, coin, kith: {} });

/** Just enough IndexedDB for the vault: one store, one key, answered later like the real one. `disk` outlives a "reload". */
let disk: Record<string, unknown> = {}, ls: Storage & { m: Map<string, string>; room: number };
const later = (r: Record<string, unknown>, f = "onsuccess") => { setTimeout(() => (r[f] as (() => void) | undefined)?.()); return r; };
const db = { createObjectStore() {}, transaction: () => {
  const tx: Record<string, unknown> = {}; let put: [unknown, string] | null = null;
  tx.objectStore = () => ({ get: (k: string) => later({ result: disk[k] && structuredClone(disk[k]) }), put: (v: unknown, k: string) => { put = [structuredClone(v), k]; setTimeout(() => { disk[put![1]] = put![0]; (tx.oncomplete as () => void)(); }); } });
  return tx;
} };
const storage = () => { const m = new Map<string, string>(); return { m, room: Infinity, get length() { return m.size; }, key: (i: number) => [...m.keys()][i] ?? null, getItem: (k: string) => m.get(k) ?? null, removeItem: (k: string) => { m.delete(k); }, clear: () => m.clear(),
  setItem(this: { room: number }, k: string, v: string) { if (v.length > this.room) throw new Error("full"); m.set(k, v); } } as unknown as typeof ls; };

let last: Vault | undefined;
const open = async () => { const v = last = await Vault.open(SAVE_PREFIX); return { v, s: new SaveStore(v) }; };

describe("saves kept twice", () => {
  beforeEach(() => { disk = {}; ls = storage(); vi.stubGlobal("localStorage", ls); vi.stubGlobal("window", { name: "" }); vi.stubGlobal("navigator", {}); vi.stubGlobal("indexedDB", { open: () => later({ result: db }) }); });
  afterEach(async () => { await last?.settled(); vi.unstubAllGlobals(); });

  it("comes back after localStorage is cleared", async () => {
    const a = await open(); a.s.write("auto", game(7)); await a.v.settled(); ls.clear();
    expect((await open()).s.read("auto")!.coin).toBe(7);
  });
  it("comes back when the console went off before localStorage reached the disk", async () => {
    const a = await open(); a.s.write("auto", game(1)); await a.v.settled(); const early = new Map(ls.m);
    a.s.write("auto", game(2)); await a.v.settled(); ls.m.clear(); for (const [k, v] of early) ls.m.set(k, v);
    expect((await open()).s.read("auto")!.coin).toBe(2);
  });
  it("keeps localStorage when it is the newer one, so New Game doesn't bring the old game back", async () => {
    const a = await open(); a.s.write("auto", game(5)); await a.v.settled(); const was = structuredClone(disk);
    a.s.shelve(); await a.v.settled(); disk = was;
    const b = await open(); expect(b.s.read("auto")).toBeNull(); expect(b.s.read("old")!.coin).toBe(5);
  });
  it("takes in a save made before the copy existed", async () => {
    ls.setItem(SAVE_PREFIX + "auto", JSON.stringify({ ...game(9), version: 4, savedAt: "" }));
    const a = await open(); expect(a.s.read("auto")!.coin).toBe(9); await a.v.settled(); ls.clear();
    expect((await open()).s.read("auto")!.coin).toBe(9);
  });
  it("still saves when localStorage is full, and doesn't fall back to what's stuck there", async () => {
    const a = await open(); a.s.write("auto", game(1)); ls.room = 3; a.s.write("auto", game(2)); expect(a.s.failed).toBe(false); await a.v.settled(); ls.room = Infinity;
    expect((await open()).s.read("auto")!.coin).toBe(2);
  });
  it("mends a damaged save from the copy", async () => {
    const a = await open(); a.s.write("auto", game(4)); await a.v.settled(); ls.m.set(SAVE_PREFIX + "auto", '{"version":4,"fla');
    expect((await open()).s.read("auto")!.coin).toBe(4);
  });
  it("with nowhere to save, says so but keeps the game through a reload", async () => {
    vi.stubGlobal("localStorage", undefined); vi.stubGlobal("indexedDB", undefined);
    const a = await open(); expect(a.s.kept).toBe(false); a.s.write("auto", game(3)); expect(a.s.failed).toBe(true);
    expect((await open()).s.read("auto")!.coin).toBe(3);
  });
});

describe("the spare copy", () => {
  const at = (kv: MemoryKV) => ({ kv, s: new SaveStore(kv) });
  it("is read when the save is damaged, and a damaged save never replaces it", () => {
    const { kv, s } = at(new MemoryKV()); s.write("auto", game(1)); s.write("auto", game(2)); kv.setItem(SAVE_PREFIX + "auto", "{half");
    expect(s.read("auto")!.coin).toBe(1); s.write("auto", game(3)); kv.setItem(SAVE_PREFIX + "auto", "{half"); expect(s.read("auto")!.coin).toBe(1);
  });
  // was "keeps the longest game, not the last one": that lost nine minutes of play with "your old game is kept" on the screen
  it("New Game twice keeps the longest game and the last one", () => {
    const { s } = at(new MemoryKV()); s.write("auto", game(50, 9000)); s.shelve(); expect(s.read("auto")).toBeNull();
    s.write("auto", game(1, 60)); s.shelve(); expect(s.read("old")!.coin).toBe(50); expect(s.read("last")!.coin).toBe(1);
    s.write("auto", game(7, 18000)); s.shelve(); expect(s.read("old")!.coin).toBe(7); expect(s.read("last")!.coin).toBe(50);
    s.write("auto", game(2, 5)); s.shelve(); expect(s.read("last")!.coin).toBe(50);
  });
  it("puts plain values in for broken parts instead of losing the game", () => {
    const { kv, s } = at(new MemoryKV()); kv.setItem(SAVE_PREFIX + "auto", JSON.stringify({ version: 4, flags: { stage: "g9" }, kith: { a: { species: "mix-nothing" } }, coin: "x" }));
    expect(s.read("auto")).toMatchObject({ coin: 0, party: {}, place: { map: "", facing: "down" }, flags: { stage: "g9" } });
  });
});
