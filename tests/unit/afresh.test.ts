import { expect, it } from "vitest";
import { MemoryKV, SaveStore } from "../../src/core/save";
it("a game from the test versions is dropped once; every game saved since is kept", () => {
  const kv = new MemoryKV(), s = new SaveStore(kv, "t."), g = { playSeconds: 90, place: { map: "gl-puddlebrook", x: 1, y: 1, facing: "down" as const }, flags: { stage: "g3" }, party: {}, gear: {}, coin: 0, kith: {} };
  for (const slot of ["auto", "auto.spare", "1", "old"]) kv.setItem("t." + slot, JSON.stringify({ ...g, version: 4, savedAt: "2026-12-24T22:00:00Z" }));
  s.startAfresh(); expect(s.list()).toEqual([]);
  s.write("auto", g); s.write("auto", g); s.importText("2", JSON.stringify({ ...g, version: 4 }));
  s.startAfresh(); expect(s.list().map((x) => x.slot)).toEqual(["auto", "2"]);
});
