import { describe, expect, it } from "vitest";
import { GODLEE } from "../../src/edition/edition";
import skills from "../../data/battle/skills.json";
import pups from "../../data/battle/gl-thornpups.json";
import scoutsP1 from "../../data/battle/gl-scouts.json";
// Part 1 keeps the bag small; from Part 2 Lee has every gadget: the same scouts, with the full kit
const scouts = { ...scoutsP1, units: scoutsP1.units.map((u) => (u.id === "rhea" ? { ...u, skills: [...new Set([...u.skills, "gl.popbang", "gl.lantern", "smoke", "gl.shove"])] } : u)) };
import { foeAct, act, createBattle, endRound, seeded, unit, type BattleDef, type BattleState, type SkillBook } from "../../src/battle/rules";

const book = skills as unknown as SkillBook;
function fight(def: unknown, godLee = true): BattleState {
  const s = createBattle(def as BattleDef, book, seeded(7));
  if (godLee) s.spark = { stage: 0, meter: 0, burst: 0, dizzy: false, hero: "rhea" };
  for (const u of s.units) if (u.side === "foe") { u.hp = u.maxHp = 200; }
  s.turn = 0; s.phase = "ally";
  return s;
}
const lee = (s: BattleState) => { s.phase = "ally"; s.turn = 0; return "rhea"; };

describe("Battles 2.0 (God Lee)", () => {
  it("a combo string lands a hit per good beat and stops at the first miss", () => {
    const s = fight(pups);
    const ev = act(s, book, lee(s), "gl.combo", "tp1", ["good", "good", "good"], seeded(1));
    expect(ev.filter((e) => (e.t === "hit" || e.t === "dodge") && e.by === "rhea").length).toBe(3);
    expect(ev.find((e) => e.t === "combo")).toMatchObject({ n: 3 });
    const s2 = fight(pups);
    const ev2 = act(s2, book, lee(s2), "gl.combo", "tp1", ["good", "late", "good"], seeded(1));
    expect(ev2.filter((e) => (e.t === "hit" || e.t === "dodge") && e.by === "rhea").length).toBe(2);
  });
  it("Wet then Charged sets off a Shock Chain through every wet foe", () => {
    const s = fight(pups);
    act(s, book, lee(s), "gl.squirt", "tp1", ["none"], seeded(2));
    expect(unit(s, "tp1").states?.wet).toBeTruthy();
    unit(s, "tp2").states = { wet: 2 };
    const ev = act(s, book, lee(s), "gl.zap", "tp1", ["none"], seeded(3));
    expect(ev.find((e) => e.t === "reaction")).toMatchObject({ name: "Shock Chain" });
    expect(ev.some((e) => e.t === "hit" && e.target === "tp2" && e.tags.includes("Shock Chain"))).toBe(true);
    expect(unit(s, "tp1").states?.wet).toBeUndefined();
  });
  it("Fizzy then Hot pops the whole row; Wobbly then a shove dominoes", () => {
    const s = fight(scouts);
    act(s, book, lee(s), "gl.popbang", "sc1", ["none"], seeded(2));
    const ev = act(s, book, lee(s), "gl.lantern", "sc1", ["none"], seeded(3));
    expect(ev.find((e) => e.t === "reaction")).toMatchObject({ name: "Pop!" });
    const s2 = fight(scouts);
    unit(s2, "sc1").states = { wobbly: 2 };
    const ev2 = act(s2, book, lee(s2), "gl.shove", "sc1", ["none"], seeded(3));
    expect(ev2.find((e) => e.t === "reaction")).toMatchObject({ name: "Domino" });
  });
  // Changed 21 Dec 2026: Charlee no longer fights beside Lee (Mathew), so the Ear Glide Drop is how he hits back when he saves him.
  it.skipIf(!GODLEE)("Charlee hits back with the Ear Glide Drop when he saves Lee, and only once a fight", () => {
    const s = fight(pups);
    const drops: number[] = [];
    for (let i = 1; i <= 40 && s.phase !== "lost"; i++) { unit(s, "rhea").hp = drops.length > 1 ? 0 : 1; s.phase = "foe"; const ev = foeAct(s, book, "tp1", "none", seeded(i)); if (ev.some((e) => e.t === "rescue")) { drops.push(i); expect(ev.find((e) => e.t === "reaction")).toMatchObject({ name: "Ear Glide Drop", target: "tp1" }); } if (unit(s, "rhea").hp <= 0) break; }
    expect(drops.length).toBe(1);
  });
  it("states wear off after two rounds", () => {
    const s = fight(pups);
    act(s, book, lee(s), "gl.squirt", "tp1", ["none"], seeded(2));
    endRound(s, book, seeded(1)); expect(unit(s, "tp1").states?.wet).toBe(1);
    endRound(s, book, seeded(1)); expect(unit(s, "tp1").states?.wet).toBeUndefined();
  });
  it.skipIf(GODLEE)("The Lull is untouched: no states or reactions without the Light", () => {
    const s = fight(pups, false);
    const ev = act(s, book, lee(s), "gl.squirt", "tp1", ["none"], seeded(2));
    expect(ev.some((e) => e.t === "state")).toBe(false);
    expect(unit(s, "tp1").states).toBeUndefined();
  });
});
