import { describe, expect, it, vi } from "vitest";
vi.mock("../../src/edition/edition", async (orig) => ({ ...(await orig<typeof import("../../src/edition/edition")>()), GODLEE: true }));
import skills from "../../data/battle/skills.json";
import pupsP1 from "../../data/battle/gl-thornpups.json";
import { act, createBattle, seeded, skillsFor, unit, type BattleDef, type BattleState, type SkillBook } from "../../src/battle/rules";

const book = skills as unknown as SkillBook;
const pups = { ...pupsP1, units: pupsP1.units.map((u) => (u.id === "rhea" ? { ...u, skills: [...u.skills, "gl.frost", "gl.glue"] } : u)) };
function fight(pack: Record<string, number> = {}, levels: Record<string, number> = {}): BattleState {
  const s = createBattle(pups as unknown as BattleDef, book, seeded(7), levels, {}, {}, {}, pack);
  s.spark = { stage: 0, meter: 0, burst: 0, dizzy: false, hero: "rhea" };
  for (const u of s.units) if (u.side === "foe") { u.hp = u.maxHp = 200; }
  s.turn = 0; s.phase = "ally";
  return s;
}
const lee = (s: BattleState) => { s.phase = "ally"; s.turn = 0; return "rhea"; };

describe("God Lee: frost, glue and the council", () => {
  it("Wet then Frost spray freezes a foe (Flash Freeze); Airborne then Glue sticks it (Sticky Slam)", () => {
    const s = fight();
    act(s, book, lee(s), "gl.squirt", "tp1", ["none"], seeded(2));
    const ev = act(s, book, lee(s), "gl.frost", "tp1", ["none"], seeded(3));
    expect(ev.find((e) => e.t === "reaction")).toMatchObject({ name: "Flash Freeze" });
    const s2 = fight();
    unit(s2, "tp1").states = { airborne: 2 };
    const ev2 = act(s2, book, lee(s2), "gl.glue", "tp1", ["none"], seeded(3));
    expect(ev2.find((e) => e.t === "reaction")).toMatchObject({ name: "Sticky Slam" });
  });
  it("Hot then Frost spray cracks a foe (Thermal Crack)", () => {
    const s = fight();
    unit(s, "tp1").states = { hot: 2 };
    const ev = act(s, book, lee(s), "gl.frost", "tp1", ["none"], seeded(3));
    expect(ev.find((e) => e.t === "reaction")).toMatchObject({ name: "Thermal Crack" });
  });
  it("one council call a fight: calling one spends them all", () => {
    const s = fight({ "council.marisol": 1, "council.panic": 1 });
    expect(skillsFor(s, unit(s, "rhea"), book)).toEqual(expect.arrayContaining(["council.marisol", "council.panic"]));
    act(s, book, lee(s), "council.marisol", "rhea", [], seeded(4)); // all-foe calls have no target step since audit 14 #13: Lee picks himself
    expect(s.units.filter((u) => u.side === "foe" && u.hp > 0).every((u) => u.states?.wet)).toBe(true);
    expect(skillsFor(s, unit(s, "rhea"), book).some((k) => k.startsWith("council."))).toBe(false);
  });
  it("Charlee's health grows with Lee's level", () => {
    const a = fight({}, { rhea: 1 }), b = fight({}, { rhea: 11 });
    expect(unit(b, "ash").maxHp - unit(a, "ash").maxHp).toBe(20); // 2 a level since audit 14 #16 (at 3 he out-healthed Lee)
  });
});

describe("Sticky Slam both ways", () => {
  it("Sticky then a launch slams it down", () => {
    const s = fight();
    unit(s, "tp1").states = { sticky: 2 };
    const ev = act(s, book, lee(s), "gl.launch", "tp1", ["good", "good"], seeded(3));
    expect(ev.find((e) => e.t === "reaction" && e.name === "Sticky Slam")).toBeTruthy();
  });
});
