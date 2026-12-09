import { describe, expect, it } from "vitest";
import skills from "../../data/battle/skills.json";
import { FORMS, createBattle, endRound, foeAct, formOf, intentRead, seeded, type BattleDef, type SkillBook } from "../../src/battle/rules";

const book = skills as unknown as SkillBook;
const def: BattleDef = { id: "t", name: "t", backdrop: "meadow", intro: [], units: [
  { id: "rhea", name: "Lee", look: "rhea", side: "ally", row: "front", cast: "rhea", skills: ["strike"], at: [0, 0] },
  { id: "f1", name: "Bruiser", look: "warden", side: "foe", row: "front", hp: 400, skills: ["wstrike"], at: [0, 0] },
] };
const at = (stage: number, burst: number) => { const s = createBattle(def, book, seeded(5)); s.spark = { stage, meter: 0, burst, dizzy: false, hero: "rhea" }; return s; };

describe("God Lee's forms", () => {
  it("each form is a step up from the last", () => {
    for (let i = 2; i < FORMS.length; i++) { expect(FORMS[i].pow).toBeGreaterThan(FORMS[i - 1].pow); expect(FORMS[i].guard).toBeGreaterThan(FORMS[i - 1].guard); }
    expect(FORMS[4].heal).toBeGreaterThan(0); expect(FORMS[4].sight).toBe(true);
  });
  it("knows which form Lee is in", () => {
    expect(formOf(at(2, 0), "rhea")).toBe(0);
    expect(formOf(at(1, 2), "rhea")).toBe(1);
    expect(formOf(at(3, 2), "rhea")).toBe(3);
    expect(formOf(at(4, 0), "rhea")).toBe(4);
  });
  it("God Lee takes less from blows, sees every plan, and heals his side each round", () => {
    const hurt = (st: number, b: number) => { let tot = 0; for (let seed = 1; seed <= 20; seed++) { const s = at(st, b); const lee = s.units[0]; s.phase = "foe"; s.turn = 0; const before = lee.hp; foeAct(s, book, "f1", "none", seeded(seed)); tot += before - lee.hp; } return tot; };
    expect(hurt(4, 0)).toBeLessThan(hurt(2, 0));
    const s = at(4, 0); expect(intentRead(s, s.units[1])).toBe(2);
    const lee = s.units[0]; lee.hp = Math.floor(lee.maxHp / 2); const was = lee.hp; s.phase = "foe"; endRound(s, book, seeded(1)); expect(lee.hp).toBeGreaterThan(was);
  });
});
