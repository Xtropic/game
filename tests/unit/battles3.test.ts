import { describe, expect, it } from "vitest";
import { GODLEE } from "../../src/edition/edition";
import skills from "../../data/battle/skills.json";
import pups from "../../data/battle/gl-thornpups.json";
import scoutsP1 from "../../data/battle/gl-scouts.json";
// Part 1's scouts have no shields now (one new idea per fight): give the first one a shield to test the rule
const scouts = { ...scoutsP1, units: scoutsP1.units.map((u) => (u.id === "sc1" ? { ...u, shield: true } : u.id === "rhea" ? { ...u, skills: [...new Set([...u.skills, "gl.shove"])] } : u)) };
import skarra from "../../data/battle/gl-skarra.json";
import { act, createBattle, foeAct, previewReaction, seeded, setDifficulty, skillsFor, unit, PARTNER_MOVES, SHIELD_SOAK, type BattleDef, type BattleState, type SkillBook } from "../../src/battle/rules";

const book = skills as unknown as SkillBook;
function fight(def: unknown, stage = 1): BattleState {
  const s = createBattle(def as BattleDef, book, seeded(7));
  s.spark = { stage, meter: 0, burst: 0, dizzy: false, hero: "rhea" };
  s.turn = 0; s.phase = "ally";
  return s;
}
const lee = (s: BattleState) => { s.phase = "ally"; s.turn = 0; return "rhea"; };

describe("Audit fixes to God Lee's battles", () => {
  it("a shield soaks most of a blow until a reaction breaks it", () => {
    const s = fight(scouts), sc = unit(s, "sc1");
    expect(sc.shield).toBe(true);
    const ev = act(s, book, lee(s), "gl.shove", "sc1", ["good"], seeded(1));
    const h = ev.find((e) => e.t === "hit" && e.target === "sc1");
    if (h && h.t === "hit") expect(h.tags).toContain("Shielded");
    sc.states = { wet: 2 };
    const ev2 = act(s, book, lee(s), "gl.zap", "sc1", ["none"], seeded(3));
    expect(ev2.find((e) => e.t === "reaction")).toMatchObject({ name: "Shock Chain" });
    expect(sc.shield).toBe(false);
    expect(SHIELD_SOAK).toBeLessThan(0.5);
  });
  it("the reaction preview names what a move would set off", () => {
    const s = fight(pups);
    unit(s, "tp1").states = { wet: 2 };
    expect(previewReaction(s, book, "gl.zap", unit(s, "tp1"))?.name).toBe("Shock Chain");
    expect(previewReaction(s, book, "gl.combo", unit(s, "tp1"))).toBeNull();
  });
  it.skipIf(!GODLEE)("Charlee's own moves are not on Lee's menu: he only steps in to save him (Mathew, 21 Dec 2026)", () => {
    const s = fight(pups);
    for (const k of PARTNER_MOVES) expect(skillsFor(s, unit(s, "rhea"), book)).not.toContain(k);
  });
  it.skipIf(GODLEE)("a partner's own moves are offered once a fight", () => {
    const s = fight(pups);
    for (const k of PARTNER_MOVES) expect(skillsFor(s, unit(s, "rhea"), book)).toContain(k);
    unit(s, "tp3").shield = true;
    act(s, book, lee(s), "ch.sniff", "tp3", [], seeded(1));
    expect(unit(s, "tp3").shield).toBe(false);
    expect(s.sniffed).toBe(true);
    for (const k of PARTNER_MOVES) expect(skillsFor(s, unit(s, "rhea"), book)).not.toContain(k);
  });
  it("Skarra's grey drain goes past Charlee's cover and wipes the tricks Lee set up", () => {
    const s = fight(skarra); const sk = unit(s, "skarra");
    sk.states = { wet: 2 }; s.phase = "foe"; s.turn = 0;
    sk.intent = { skill: "gl.drain", target: "rhea" };
    const hp = unit(s, "rhea").hp;
    const ev = foeAct(s, book, "skarra", "none", seeded(2));
    expect(ev.some((e) => e.t === "hit" && e.target === "rhea")).toBe(true);
    expect(unit(s, "rhea").hp).toBeLessThan(hp);
    expect(sk.states).toBeUndefined();
  });
  it("each form has a move only it has", () => {
    const spark = fight(pups, 2); spark.spark!.burst = 3;
    expect(skillsFor(spark, unit(spark, "rhea"), book)).toContain("god.mirror");
    const blaze = fight(pups, 3); blaze.spark!.burst = 4;
    expect(skillsFor(blaze, unit(blaze, "rhea"), book)).toContain("god.lens");
    expect(skillsFor(blaze, unit(blaze, "rhea"), book)).not.toContain("god.mirror");
    const god = fight(pups, 4); god.spark!.meter = 100;
    expect(skillsFor(god, unit(god, "rhea"), book)).toContain("god.spectrum");
  });
  it("Mirror Bounce sends the next blow back", () => {
    const s = fight(pups); unit(s, "rhea").mirror = true; unit(s, "ash").covered = true;
    s.phase = "foe"; unit(s, "tp1").intent = { skill: "nip", target: "rhea" };
    const ev = foeAct(s, book, "tp1", "none", seeded(1));
    expect(ev.find((e) => e.t === "reaction")).toMatchObject({ name: "Mirror Bounce" });
    expect(ev.some((e) => (e.t === "hit" || e.t === "dodge") && e.target === "tp1")).toBe(true);
  });
  it("difficulty: Story softens foes, Hard toughens and shields them", () => {
    const st = fight(pups), hd = fight(pups);
    setDifficulty(st, 0); setDifficulty(hd, 2);
    expect(unit(st, "tp1").maxHp).toBeLessThan(unit(hd, "tp1").maxHp);
    expect(unit(st, "tp3").shield).toBe(false);
    expect(unit(hd, "tp1").shield).toBe(true);
    expect(st.foeDmg).toBeLessThan(hd.foeDmg!);
  });
});
