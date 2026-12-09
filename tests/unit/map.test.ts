import { describe, expect, it } from "vitest";
import { TILE, WorldMap, validateMap, type MapFile } from "../../src/world/map";
import { MAPS } from "../../src/world/content";

const tiny: MapFile = { id: "t", name: "t", legend: { ".": "grass", "#": "wall" }, rows: ["#####", "#...#", "#...#", "#####"], entities: [{ id: "s", kind: "spawn", x: 1, y: 1 }] };

describe("map", () => {
  it("every shipped map is valid", () => {
    expect(Object.keys(MAPS).filter((k) => !k.startsWith("land-") && !k.startsWith("town-") && !k.startsWith("gl-") && !k.includes("--")).sort()).toEqual(["ashby-brig", "ashby-tavern", "backroom", "bend", "broodhouse", "camp", "caves", "cloudpath", "college-archive", "corvane-vault", "culvert", "ember-garden", "ember-palace", "ferrow", "hatchery", "highpass", "hollin-fair", "hollin-quay", "hollin-tannery", "holm-gaol", "home", "kellsbridge", "kingsmere-palace", "larkfold", "lockhatch", "millbridge", "mire", "roof", "rooms", "royal-parks", "sallow", "surgery", "thornwick", "trail", "umes", "undercroft", "underdrain", "yard"]);
    for (const m of Object.values(MAPS)) expect(validateMap(m), m.id).toEqual([]);
  });
  it("opens a solid kind when the story says so (the lower gate)", () => {
    const m = new WorldMap(MAPS.larkfold);
    expect(m.solidAt(16, 19)).toBe(true);
    m.open.add("gate");
    expect(m.solidAt(16, 19)).toBe(false);
  });
  it("reports ragged rows and unknown legend characters", () => {
    const errs = validateMap({ ...tiny, rows: ["####", "#.x#", "###"] });
    expect(errs.some((e) => e.includes("row 1 uses 'x'"))).toBe(true);
    expect(errs.some((e) => e.includes("row 2 is 3 wide"))).toBe(true);
  });
  it("treats off-map as solid", () => { const m = new WorldMap(tiny); expect(m.solidAt(-1, 0)).toBe(true); expect(m.solidAt(1, 1)).toBe(false); });
  it("stops a box flush against a wall and slides along it", () => {
    const m = new WorldMap(tiny);
    const r = m.move(TILE + 2, TILE + 2, 10, 6, 100, 0);
    expect(r.x).toBe(4 * TILE - 10);
    const s = m.move(TILE + 2, TILE + 2, 10, 6, -100, 5);
    expect(s.x).toBe(TILE); expect(s.y).toBeCloseTo(TILE + 7, 6);
  });
});
