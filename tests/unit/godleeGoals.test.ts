import { describe, it, expect } from "vitest";
import story from "../../data/godlee/story.json";

const maps = import.meta.glob("../../data/maps/gl-*.json", { eager: true }) as Record<string, { rows: string[] }>;
const rows = (id: string): string[] => maps[`../../data/maps/${id}.json`].rows;

describe("God Lee goal needle", () => {
  it("points only at real stages and at tiles inside the map", () => {
    for (const [stage, maps] of Object.entries((story as unknown as { goals: Record<string, Record<string, [number, number]>> }).goals as Record<string, Record<string, [number, number]>>)) {
      expect((story.objectives as Record<string, string>)[stage], stage).toBeTruthy();
      for (const [key, [x, y]] of Object.entries(maps)) {
        const r = rows(key.split("?")[0]);
        expect(y >= 0 && y < r.length && x >= 0 && x < r[0].length, `${stage} ${key}`).toBe(true);
      }
    }
  });
});

import { SaveStore, MemoryKV } from "../../src/core/save";
describe("save backups", () => {
  it("round-trips a slot through text and refuses junk", () => {
    const st = new SaveStore(new MemoryKV(), "t.");
    st.write("auto", { playSeconds: 5, place: { map: "gl-shed", x: 1, y: 2, facing: "up" }, flags: { stage: "g1" }, party: {}, gear: {}, coin: 0, kith: {} });
    expect(st.importText("3", st.exportText("auto")!)).toBe(true);
    expect(st.read("3")?.flags.stage).toBe("g1");
    expect(st.importText("2", "not a save")).toBe(false);
    expect(st.importText("2", "{}")).toBe(false);
    expect(st.read("2")).toBeNull();
  });
});
