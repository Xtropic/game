import { describe, expect, it } from "vitest";
import bell from "../../data/battle/gl-bell.json";
import pictures from "../../public-godlee/battle/index.json";
import skills from "../../data/battle/skills.json";
import { COMPANY, autoJoins, companyUnits, critterSkills, recruitAttrs, seated } from "../../src/edition/company";
import type { BattleDef } from "../../src/battle/rules";

describe("God Lee company", () => {
  it("has at least 20 recruits, each with moves that exist", () => {
    expect(COMPANY.length).toBeGreaterThanOrEqual(20);
    for (const r of COMPANY) for (const k of r.skills) expect((skills as Record<string, unknown>)[k], `${r.id}: ${k}`).toBeTruthy();
  });
  it("everyone who can join has a painted battle picture (25 December: ten fought as stick figures)", () => {
    expect(COMPANY.filter((r) => !(r.look in pictures)).map((r) => `${r.id}: ${r.look}`)).toEqual([]);
  });
  it("council members join when they take a chair", () => {
    const holds = (w: Record<string, unknown>) => !!w.flag && !!({ "chair.brakk": true } as Record<string, boolean>)[String(w.flag)];
    expect(autoJoins({ "chair.brakk": true }, holds)).toEqual(["brakk"]);
  });
  it("two friends take free spots, and equipped critters stand beside their owners, bonded to them (no party place)", () => {
    const def = bell as unknown as BattleDef;
    const extra = companyUnits(def, ["tashi", "founder"], [{ owner: "rhea", id: "gl-crab", name: "Pinch", look: "glcrab", level: 5, species: "glass-delver" }, { owner: "founder", id: "moss", name: "Moss", look: "gl-newt", level: 5, species: "fen-wadeskin" }], 10);
    expect(extra.map((u) => u.id)).toEqual(["tashi", "founder", "gl-crab", "moss"]);
    expect(extra.find((u) => u.id === "gl-crab")?.bonded).toBe("rhea"); expect(extra.find((u) => u.id === "moss")?.bonded).toBe("founder");
    const allies = seated([...def.units, ...extra]).filter((u) => u.side === "ally"), lee = allies.find((u) => u.id === "rhea")!;
    for (const a of allies) if (a !== lee) expect(a.at[1] < lee.at[1] || Math.abs(a.at[0] - lee.at[0]) >= 24, `${a.id} is drawn over Lee`).toBe(true); // lower down the stage is drawn in front
    for (const a of allies) for (const b of allies) if (a !== b) expect(Math.hypot(a.at[0] - b.at[0], a.at[1] - b.at[1]), `${a.id} ${b.id}`).toBeGreaterThan(9);
  });
  it("every recruit has their own attributes, and they differ", () => {
    for (const r of COMPANY) expect(recruitAttrs(r.id, 10).might, r.id).toBeGreaterThan(0);
    expect(recruitAttrs("founder", 10).might).toBeGreaterThan(recruitAttrs("oyun", 10).might);
    expect(recruitAttrs("oyun", 10).heart).toBeGreaterThan(recruitAttrs("founder", 10).heart);
    expect(companyUnits(bell as unknown as BattleDef, ["tashi"], [], 10)[0].cast).toBe("tashi");
  });
  it("every critter has two different moves that exist", () => {
    for (const [id, sp] of [["gl-starter", "glass-delver"], ["gl-starter", "reedcat"], ["gl-starter", "fen-wadeskin"], ["gl-starter", "mistwing"], ["gl-puffwing", "mistwing"], ["gl-crab", "x"], ["gl-steamwing", "x"], ["gl-fogbeetle", "x"], ["gl-foxlouse", "x"], ["gl-goldmoth", "x"], ["gl-starwing", "x"]]) {
      const ks = critterSkills(id, sp); expect(new Set(ks).size, id).toBe(2);
      for (const k of ks) expect((skills as Record<string, unknown>)[k], `${id}: ${k}`).toBeTruthy();
    }
  });
});
