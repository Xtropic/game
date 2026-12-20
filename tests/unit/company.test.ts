import { describe, expect, it } from "vitest";
import bell from "../../data/battle/gl-bell.json";
import skills from "../../data/battle/skills.json";
import { COMPANY, autoJoins, companyUnits } from "../../src/edition/company";
import type { BattleDef } from "../../src/battle/rules";

describe("God Lee company", () => {
  it("has at least 20 recruits, each with moves that exist", () => {
    expect(COMPANY.length).toBeGreaterThanOrEqual(20);
    for (const r of COMPANY) for (const k of r.skills) expect((skills as Record<string, unknown>)[k], `${r.id}: ${k}`).toBeTruthy();
  });
  it("council members join when they take a chair", () => {
    const holds = (w: Record<string, unknown>) => !!w.flag && !!({ "chair.brakk": true } as Record<string, boolean>)[String(w.flag)];
    expect(autoJoins({ "chair.brakk": true }, holds)).toEqual(["brakk"]);
  });
  it("two friends and a critter take free spots beside Lee and Charlee", () => {
    const def = bell as unknown as BattleDef;
    const extra = companyUnits(def, ["archer", "founder"], { id: "gl-crab", name: "Pinch", look: "glcrab", level: 5 }, 10);
    expect(extra.map((u) => u.id)).toEqual(["archer", "founder", "gl-crab"]);
    const allies = [...def.units.filter((u) => u.side === "ally"), ...extra];
    for (const a of allies) for (const b of allies) if (a !== b) expect(Math.hypot(a.at[0] - b.at[0], a.at[1] - b.at[1])).toBeGreaterThan(10);
  });
});
