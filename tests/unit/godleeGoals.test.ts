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
  it("moves on to the gangway once Captain Ami has been spoken to on the ship", () => { // it said to talk to her for ever (final story audit)
    const st = story as unknown as { objectives: Record<string, string>; goals: Record<string, Record<string, number[]>>; steps: { map: string; at?: number[] }[] };
    expect(st.objectives["g40?glVoyage"]).toMatch(/off the ship/);
    expect(st.steps.some((q) => q.map === "gl-ship" && String(q.at) === String(st.goals.g40["gl-ship?glVoyage"]))).toBe(true);
  });
  it("points at Speedy Azar himself, not the tile behind him", () => { // a child who went round him found only the caravanserai door (story audit 6)
    const st = story as unknown as { goals: Record<string, Record<string, number[]>>; actors: { id: string; map: string; x: number; y: number }[] };
    expect(st.actors.some((a) => a.id === "azar" && a.map === "gl-sunmarch" && String([a.x, a.y]) === String(st.goals.g62["gl-sunmarch"]))).toBe(true);
  });
  it("pressing A again at the old horn starts the debate", () => { // the needle said "you are here" and A did nothing (story audit 6)
    const st = story as unknown as { scripts: Record<string, unknown>; actors: { map: string; x: number; y: number; when?: unknown; talk?: unknown }[] };
    expect(JSON.stringify(st.scripts.callDebate)).toContain('"run":"debate"'); // the post
    expect(st.actors.some((a) => a.map === "gl-emberglen" && a.x === 17 && a.y === 4 && JSON.stringify(a.when).includes('"g53"') && JSON.stringify(a.talk).includes('"run":"debate"'))).toBe(true); // the horn
  });
  it("the thornpups can't be walked round: the way to the quarry only opens after them", () => {
    const z = (story as unknown as { zones: { map: string; area: number[]; do: { run?: string }[] }[] }).zones.find((q) => q.do[0]?.run === "pathFight")!, [x0, y0, x1, y1] = z.area;
    const open = (x: number, y: number): boolean => !/[TPRc~]/.test(rows("gl-cliffpath")[y]?.[x] ?? "T") && !(x >= x0 && x <= x1 && y >= y0 && y <= y1);
    const seen = new Set(["1,5"]), todo = [[1, 5]];
    for (const [x, y] of todo) for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = `${x + dx},${y + dy}`; if (!seen.has(k) && open(x + dx, y + dy)) { seen.add(k); todo.push([x + dx, y + dy]); } }
    expect([4, 5, 6].filter((y) => seen.has(`33,${y}`))).toEqual([]);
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
