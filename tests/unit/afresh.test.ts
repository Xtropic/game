import { expect, it } from "vitest";
import { MemoryKV, SaveStore } from "../../src/core/save";
it("a game from the test versions is dropped once; every game saved since is kept", () => {
  const kv = new MemoryKV(), s = new SaveStore(kv, "t."), g = { playSeconds: 90, place: { map: "gl-puddlebrook", x: 1, y: 1, facing: "down" as const }, flags: { stage: "g3" }, party: {}, gear: {}, coin: 0, kith: {} };
  for (const slot of ["auto", "auto.spare", "1", "old"]) kv.setItem("t." + slot, JSON.stringify({ ...g, version: 4, savedAt: "2026-12-24T22:00:00Z" }));
  s.startAfresh(); expect(s.list()).toEqual([]);
  s.write("auto", g); s.write("auto", g); s.importText("2", JSON.stringify({ ...g, version: 4 }));
  s.startAfresh(); expect(s.list().map((x) => x.slot)).toEqual(["auto", "2"]);
});
it("on an Xbox the games from before Christmas afternoon go too, once, and are put by; a phone keeps them", () => {
  const g = { playSeconds: 900, place: { map: "gl-puddlebrook", x: 1, y: 1, facing: "down" as const }, flags: { stage: "g12" }, party: {}, gear: {}, coin: 5, kith: {} }, SLOTS = ["auto", "1", "last"] as const;
  const full = () => { const kv = new MemoryKV(); for (const slot of SLOTS) for (const x of ["", ".spare"]) kv.setItem(`t.${slot}${x}`, JSON.stringify({ ...g, version: 4, given: true, savedAt: "2026-12-25T10:00:00Z" })); return { kv, s: new SaveStore(kv, "t.") }; };
  const phone = full(); phone.s.startAfresh(); expect(phone.s.list().length).toBe(3);
  const { kv, s } = full(); s.startAfresh(true); expect(s.list()).toEqual([]);
  for (const slot of SLOTS) expect(JSON.parse(kv.getItem(`t.before.${slot}`)!).coin).toBe(5);
  s.write("auto", g); s.shelve(); s.write("auto", g); s.startAfresh(true); expect(s.list().map((x) => x.slot)).toEqual(["auto", "old"]);
});
