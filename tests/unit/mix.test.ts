import { describe, expect, it } from "vitest";
import { SPECIES, allowMixes, breedLitter, ensureSpecies, mixFor, wildKith, growthOf } from "../../src/kith/kith";

describe("God Lee mixes: bred critters bred again make new kinds", () => {
  it("a mix of three families has its own name, moves and growth, and comes back after loading", () => {
    const m = mixFor(["reedcat", "mistwing", "ironback"]);
    expect(m.name).toMatch(/^([A-Z][a-z]+ )+[A-Z][a-z]+$/); expect(m.name.length).toBeLessThan(40); expect(m.moves.length).toBeGreaterThan(2);
    expect(growthOf(m.id).every((g) => g > 0)).toBe(true);
    delete SPECIES[m.id]; ensureSpecies(m.id); expect(SPECIES[m.id]?.name).toBe(m.name);
  });
  it("two hybrids with different families breed a mix", () => {
    allowMixes(true);
    const hy = Object.values(SPECIES).filter((s) => s.kind === "hybrid" && s.parents);
    const a = hy[0], b = hy.find((s) => !s.parents!.some((f) => a.parents!.includes(f)))!;
    let seed = 1; const rng = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
    const kinds = new Set<string>();
    for (let i = 0; i < 30; i++) for (const f of breedLitter({ ...wildKith(a.id, 25, rng), id: "a" }, { ...wildKith(b.id, 25, rng), id: "b" }, { rng })) kinds.add(f.species);
    expect([...kinds].some((k) => k.startsWith("mix-")), [...kinds].join(",") + " from " + a.id + " x " + b.id).toBe(true);
    allowMixes(false);
  });
});
