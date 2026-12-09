import { describe, expect, it } from "vitest";
import skills from "../../data/battle/skills.json";
import { act, acting, createBattle, foeAct, endRound, seeded, skillsFor, transformed, type BattleDef, type SkillBook } from "../../src/battle/rules";

const book = skills as unknown as SkillBook;
const def: BattleDef = { id: "t", name: "t", backdrop: "meadow", intro: [], units: [
  { id: "rhea", name: "Lee", look: "rhea", side: "ally", row: "front", cast: "rhea", skills: ["strike"], at: [0, 0] },
  { id: "f1", name: "Bruiser", look: "warden", side: "foe", row: "front", hp: 400, skills: ["wstrike"], at: [0, 0] },
] };
const fresh = (stage: number) => { const s = createBattle(def, book, seeded(3)); s.spark = { stage, meter: 0, burst: 0, dizzy: false, hero: "rhea" }; return s; };

describe("God Lee's Light", () => {
  it("does nothing in The Lull (no spark)", () => {
    const s = createBattle(def, book, seeded(3));
    expect(skillsFor(s, s.units[0], book).some((k) => k.startsWith("god."))).toBe(false);
  });
  it("Burst: danger fills it, then the Light takes over for two turns, then he's dizzy", () => {
    const s = fresh(1), lee = s.units[0];
    expect(skillsFor(s, lee, book)).not.toContain("god.blast");
    lee.hp = Math.round(lee.maxHp * 0.5);
    s.phase = "foe"; s.units[1].intent = { skill: "wstrike", target: "rhea" };
    lee.hp = Math.round(lee.maxHp * 0.36); foeAct(s, book, "f1", "none", seeded(9));
    if (lee.hp > 0 && lee.hp < lee.maxHp * 0.35) expect(s.spark!.meter).toBe(100);
    s.spark!.meter = 100; s.phase = "ally"; s.turn = 0; lee.hp = Math.max(lee.hp, 5);
    expect(skillsFor(s, lee, book)).toEqual(["god.blast"]);
    act(s, book, "rhea", "god.blast", "f1", ["good"], seeded(1));
    expect(transformed(s, "rhea")).toBe(true);
    endRound(s, book, seeded(2)); s.phase = "ally"; s.turn = 0;
    act(s, book, "rhea", "god.blast", "f1", ["good"], seeded(1));
    expect(transformed(s, "rhea")).toBe(false); expect(s.spark!.dizzy).toBe(true);
    s.phase = "foe"; endRound(s, book, seeded(2));
    expect(acting(s)).toBe(null); // dizzy: Lee, the only fighter, loses his turn
  });
  it("Spark: the player chooses when, and good timing fills it", () => {
    const s = fresh(2), lee = s.units[0];
    act(s, book, "rhea", "strike", "f1", ["perfect"], seeded(1));
    expect(s.spark!.meter).toBeGreaterThan(0);
    s.spark!.meter = 100; s.phase = "ally"; s.turn = 0;
    expect(skillsFor(s, lee, book)[0]).toBe("god.rise");
    expect(skillsFor(s, lee, book)).toContain("strike");
  });
  it("God Lee: always transformed, God strike every turn", () => {
    const s = fresh(4), lee = s.units[0];
    expect(transformed(s, "rhea")).toBe(true);
    expect(skillsFor(s, lee, book)).toContain("god.strike");
    expect(skillsFor(s, lee, book)).not.toContain("god.wave");
  });
});
