import { describe, expect, it } from "vitest";
import { IslandSim, IW, IH, powersFor } from "../../src/ui/islandScene";

const rng = (seed = 1) => () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };

describe("Island Maker", () => {
  it("starts as a tiny island with one tree", () => {
    const s = new IslandSim(rng());
    const land = Array.from(s.h).filter((h) => h > 0).length;
    expect(land).toBeGreaterThan(5); expect(land).toBeLessThan(40);
    expect(Array.from(s.veg).filter((v) => v >= 3.2).length).toBe(1);
  });
  it("the starting tree doesn't count as a forest you grew", () => {
    const s = new IslandSim(rng()); for (let t = 0; t < 5; t++) s.tick();
    expect(s.done.has("forest")).toBe(false);
  });
  it("one lone group never splits into a new species by itself", () => {
    const s = new IslandSim(rng(4)); s.use("life", 16, 10); s.groups[0].fur = 0; s.groups[0].col = 0;
    s.groups.length = 1; for (let k = 0; k < 30; k++) { s.generation(); s.groups.length = 1; }
    expect(s.species.length).toBe(1);
  });
  it("powers grow with Lee's form", () => {
    expect(powersFor(2).map((p) => p.id)).toEqual(["raise", "dig", "rain", "seeds"]);
    expect(powersFor(3).map((p) => p.id)).toContain("volcano");
    expect(powersFor(3).map((p) => p.id)).not.toContain("life");
    expect(powersFor(4).map((p) => p.id)).toContain("life");
  });
  it("a mountain catches rain on its windward side, makes rivers to the sea, and leaves a rain shadow", () => {
    const s = new IslandSim(rng(3));
    for (let x = 6; x < 26; x++) for (let y = 6; y < 14; y++) for (let k = 0; k < 4; k++) s.use("raise", x, y);  // a broad island
    for (let k = 0; k < 14; k++) for (let y = 6; y < 14; y++) s.use("raise", 14, y);                             // a ridge across the wind
    for (let t = 0; t < 30; t++) s.tick();
    const wetW = s.wet[s.idx(12, 10)], wetE = s.wet[s.idx(18, 10)];
    expect(wetW).toBeGreaterThan(wetE * 2);
    expect(s.done.has("river")).toBe(true);
    expect(s.done.has("snow")).toBe(true);
    for (let t = 0; t < 40; t++) s.tick();
    expect(s.done.has("shadow")).toBe(true);
  });
  it("lichen, then grass, then forest grow on wet, soil-less rock", () => {
    const s = new IslandSim(rng(5));
    for (let x = 4; x < 12; x++) for (let y = 4; y < 10; y++) for (let k = 0; k < 4; k++) s.use("raise", x, y);
    s.use("seeds", 7, 7);
    for (let t = 0; t < 400; t++) { s.use("rain", 7, 7); s.tick(); }
    expect(s.done.has("forest")).toBe(true);
  });
  it("a volcano in the sea builds new land", () => {
    const s = new IslandSim(rng(7));
    s.use("volcano", 4, 4);
    for (let t = 0; t < 60; t++) s.tick();
    expect(s.done.has("newland")).toBe(true);
    expect(s.vents.length).toBe(0);
  });
  it("creatures on snow evolve thick white fur and become a new species", () => {
    const s = new IslandSim(rng(9));
    for (let x = 10; x < 22; x++) for (let y = 6; y < 14; y++) for (let k = 0; k < 20; k++) s.use("raise", x, y);
    expect(s.snow(s.idx(16, 10))).toBe(true);
    s.use("life", 16, 10);
    for (let t = 0; t < 200; t++) s.tick();
    const g = s.groups[0];
    expect(g.fur).toBeGreaterThan(0.8); expect(g.col).toBeGreaterThan(0.8);
    expect(s.species.length).toBeGreaterThan(1);
    expect(s.done.has("species")).toBe(true);
    expect(s.groups.every((o) => o.pop >= 2)).toBe(true); // nobody dies out
  });
  it("a reloaded island doesn't hand out the forest for the starting tree, and rain alone makes no river", () => {
    const s = new IslandSim(rng(2)); s.tick();
    const t = new IslandSim(rng(3)); t.load(s.save()); t.tick();
    expect(t.done.has("forest")).toBe(false);
    const u = new IslandSim(rng(6)); for (let k = 0; k < 10; k++) { u.use("rain", 16, 10); u.tick(); }
    expect(u.done.has("river")).toBe(false);
  });
  it("saves and loads", () => {
    const s = new IslandSim(rng(11)); s.use("raise", 3, 3); s.use("raise", 3, 3); s.wind = 2; s.tick();
    const t = new IslandSim(rng(12)); t.load(s.save());
    expect(Math.abs(t.h[t.idx(3, 3)] - s.h[s.idx(3, 3)])).toBeLessThan(0.002);
    expect(t.wind).toBe(2); expect(t.year).toBe(s.year);
    expect(IW * IH).toBe(640);
  });
});
