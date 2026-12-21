import { describe, expect, it } from "vitest";
import { SPECIES, allowMixes, breedLitter, breedOutlook, raisedGrit, wildKith } from "../../src/kith/kith";

let seed = 7; const rng = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);

describe("critters: what the pens and the card tell the player", () => {
  it("the likely baby the pens show is what breeding mostly gives", () => {
    allowMixes(true);
    const hy = Object.values(SPECIES).filter((s) => s.kind === "hybrid" && s.parents);
    const pairs: [string, string][] = [["reedcat", "fen-wadeskin"], ["reedcat", "market-reedcat"], [hy[0].id, hy.find((s) => !s.parents!.some((f) => hy[0].parents!.includes(f)))!.id]];
    for (const [x, y] of pairs) {
      const a = { ...wildKith(x, 20, rng), id: "a" }, b = { ...wildKith(y, 20, rng), id: "b" }, o = breedOutlook(a, b);
      let hit = 0, n = 0;
      for (let i = 0; i < 200; i++) for (const f of breedLitter(a, b, { rng })) { n++; if (f.species === o.likely) hit++; }
      expect(hit / n, `${x} x ${y} -> ${o.likely}`).toBeGreaterThan(o.chance - 0.2);
    }
    allowMixes(false);
  });
  it("grit from training is counted for the extra health a critter gets", () => {
    const k = { ...wildKith("reedcat", 10, rng), id: "k" };
    expect(raisedGrit(k)).toBe(0);
    k.trained[1] = 3; // grit is the second attribute
    expect(raisedGrit(k)).toBe(3);
  });
});
