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
    const k = { ...wildKith("reedcat", 10, rng), id: "k", lull: false }; // a befriended critter never keeps the wild-calm flag (it takes 2 grit off)
    expect(raisedGrit(k)).toBe(0);
    k.trained[1] = 3; // grit is the second attribute
    expect(raisedGrit(k)).toBe(3);
  });
});

import { LORE, critterStory, dealtBy, kindLore, takenBy } from "../../src/kith/lore";
import { CRITTERS } from "../../src/edition/critters";
import { TEMPERAMENTS, mixFor } from "../../src/kith/kith";

describe("the Critter Book", () => {
  it("every kind Lee can find or breed has lore, with no Lull words", () => {
    const all = [...Object.keys(CRITTERS), ...Object.values(SPECIES).filter((s) => s.kind === "hybrid").map((s) => s.id), mixFor(["reedcat", "mistwing", "ironback"]).id];
    for (const sp of all) { const t = kindLore(sp); expect(t.length, sp).toBeGreaterThan(20); expect(t, sp).not.toMatch(/\b(kith|foal|Thornwick|Drevka|Osk|Vael|yearling|drover)\b/i); }
  });
  it("every personality a critter can have is in the book, and does what it says", () => {
    for (const t of [...TEMPERAMENTS, "steady"]) expect(LORE.personalities[t], t).toBeTruthy();
    expect(dealtBy("bold", false)).toBeCloseTo(1.1); expect(dealtBy("proud", true)).toBeCloseTo(1.15); expect(dealtBy("proud", false)).toBe(1); expect(takenBy("stubborn")).toBeCloseTo(0.9);
  });
  it("a bred critter's story names its parents' kinds", () => {
    const k = { ...wildKith("ottercat", 1, rng), id: "foal-x", generation: 1, lineage: ["reedcat", "fen-wadeskin"] };
    expect(critterStory(k, (sp) => sp === "reedcat" ? "thornpup" : "pond hopper")).toMatch(/^Born at the lighthouse kennel to a thornpup and a pond hopper\./);
  });
});
