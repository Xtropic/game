import { describe, expect, it } from "vitest";
import skills from "../../data/battle/skills.json";
import bell from "../../data/battle/gl-bell.json";
import { COMPANY, companyUnits, compatWith } from "../../src/edition/company";
import { FAMILIES, wildKith, type Kith } from "../../src/kith/kith";
import { LOVES, PAL_COVER, compatPower, fightsTogether, foughtTogether } from "../../src/kith/compat";

const kit = (species: string, temperament: Kith["temperament"]): Kith => ({ ...wildKith(species, 10, () => 0.4), id: "k", temperament });
describe("critter compatibility with whoever carries it", () => {
  it("every recruit loves a real family", () => { for (const r of COMPANY) expect(FAMILIES[LOVES[r.id]], r.id).toBeTruthy(); });
  it("Lee gets on best with the kind he chose with Wren", () => {
    const f = { glKind: "whiskers" };
    expect(compatWith(f, "rhea", kit("reedcat", "curious")).pct).toBe(85);
    expect(compatWith(f, "rhea", kit("mistwing", "curious")).pct).toBe(55);
    expect(compatWith(f, "rhea", kit("mistwing", "stubborn")).pct).toBe(25);
  });
  it("a hybrid counts for both its families", () => { expect(compatWith({}, "temur", kit("branchcat", "stubborn")).why[0]).toMatch(/Temur loves thornpups/); });
  it("fighting side by side brings them closer, up to a limit, and only with that owner", () => {
    const f: Record<string, number> = {}, k = kit("mistwing", "steady"), before = compatWith(f, "tashi", k).pct;
    for (let i = 0; i < 30; i++) foughtTogether(f, "tashi", "k");
    expect(compatWith(f, "tashi", k).pct).toBe(before + 20); expect(fightsTogether(f, "founder", "k")).toBe(0);
  });
  it("makes the critter fight softer or harder, and goes into the battle", () => {
    expect(compatPower(50)).toBe(1); expect(compatPower(100)).toBe(1.25); expect(compatPower(25)).toBeLessThan(1); expect(PAL_COVER).toBe(80);
    const u = companyUnits(bell as never, [], [{ owner: "rhea", id: "k", name: "K", look: "gl-newt", level: 5, species: "reedcat", compat: 85 }], 5).find((x) => x.id === "k");
    expect(u?.compat).toBe(85); expect(Object.keys(skills).length).toBeGreaterThan(0);
  });
});
