// The thornpup fight teaches "Squirt, then Zap" before Lee has his Light: the trick has to work there, as the game sets the fight up.
import { describe, expect, it } from "vitest";
import skills from "../../data/battle/skills.json";
import pups from "../../data/battle/gl-thornpups.json";
import { GODLEE } from "../../src/edition/edition";
import { act, createBattle, seeded, unit, type BattleDef, type SkillBook } from "../../src/battle/rules";
describe.runIf(GODLEE)("the first trick the game teaches", () => {
  it("Squirt then Zap sets off a Shock chain with no Light at all", () => {
    const book = skills as unknown as SkillBook, s = createBattle(pups as unknown as BattleDef, book, seeded(7));
    for (const u of s.units) if (u.side === "foe") u.hp = u.maxHp = 200;
    s.turn = 0; s.phase = "ally"; act(s, book, "rhea", "gl.squirt", "tp1", ["none"], seeded(2)); expect(unit(s, "tp1").states?.wet).toBeTruthy();
    s.turn = 0; s.phase = "ally"; const ev = act(s, book, "rhea", "gl.zap", "tp1", ["none"], seeded(2)); expect(ev.some((e) => e.t === "reaction")).toBe(true);
  });
});
