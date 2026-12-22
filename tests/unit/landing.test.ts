import { describe, expect, it } from "vitest";
import { landing } from "../../src/core/landing";
import { TILE, WorldMap, type MapFile } from "../../src/world/map";

const BOX = { w: 10, h: 6, ox: 1, oy: 11 };
// a street with a door at its left end, and a yard on the right that nothing leads to
const rows = ["#########", "#D....#.#", "#.....#.#", "#########"];
const map = () => new WorldMap({ id: "t", name: "t", rows, legend: { "#": "wall", ".": "path", D: "path" }, entities: [{ id: "spawn", kind: "spawn", x: 2, y: 2 }] } as unknown as MapFile);
const ways = [[1, 1, 1, 1]], px = (tx: number, ty: number) => ({ x: tx * TILE + 2, y: ty * TILE - 2 });
const go = (tx: number, ty: number, w: number[][] | null = ways) => { const p = px(tx, ty); return landing(map(), p.x, p.y, BOX, w); };

describe("where a saved player lands", () => {
  it("leaves a good spot alone, to the pixel", () => { expect(landing(map(), 3 * TILE + 5.5, 2 * TILE - 3, BOX, ways)).toEqual({ x: 3 * TILE + 5.5, y: 2 * TILE - 3 }); });
  it("steps out of a wall to the nearest open ground", () => { expect(go(5, 3)).toEqual(px(5, 2)); });
  it("leaves a yard that has no way out", () => { expect(go(7, 1)).toEqual(px(5, 1)); });
  it("uses the map's start when the spot is off the map", () => { expect(go(60, 60)).toEqual(px(2, 2)); });
  it("doesn't move anyone off an island on the world map", () => { expect(go(7, 1, null)).toEqual(px(7, 1)); });
});
