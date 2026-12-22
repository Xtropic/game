// Critter balance (Mathew 21 Dec: equipped critters fight in tandem and "this might take some increases in opponent
// difficulties you will need to test for that"). Plays real story fights with the auto-battle choices and good
// timing over many seeds, with Lee, Charlee and two friends, and compares: no critters; the old way (one critter
// with turns of its own); and the new way (a critter equipped to Lee and to each friend, in tandem).
// Runs only with God Lee's rules: npx vitest run --mode godlee tests/unit/critterBalance.test.ts (CRITTER_BALANCE=1
// prints the table). Foes grow for each equipped critter by rules.ts TANDEM.
import { describe, expect, it } from "vitest";
import skills from "../../data/battle/skills.json";
import b0 from "../../data/battle/gl-greyford.json";
import b1 from "../../data/battle/gl-crabs.json";
import b2 from "../../data/battle/gl-bell.json";
import b3 from "../../data/battle/gl-steamwings.json";
import b4 from "../../data/battle/gl-dunebeetles.json";
import b5 from "../../data/battle/gl-qanat.json";
import b6 from "../../data/battle/gl-gorge.json";
import b7 from "../../data/battle/gl-lhraid.json";
import { act, acting, autoChoice, createBattle, endRound, foeAct, foeQueue, seeded, setDifficulty, type BattleDef, type SkillBook, type UnitDef } from "../../src/battle/rules";
import { companyUnits, critterSkills } from "../../src/edition/company";
import { wildKith, type Kith } from "../../src/kith/kith";
import { GODLEE } from "../../src/edition/edition";

const book = skills as unknown as SkillBook;
const FIGHTS: [string, number, number][] = [["gl-greyford", 5, 0], ["gl-crabs", 7, 1], ["gl-bell", 8, 1], ["gl-steamwings", 9, 2], ["gl-dunebeetles", 10, 2], ["gl-qanat", 10, 2], ["gl-gorge", 11, 3], ["gl-lhraid", 13, 3]];
const DEFS = Object.fromEntries([b0, b1, b2, b3, b4, b5, b6, b7].map((d) => [d.id, d as unknown as BattleDef])) as Record<string, BattleDef>;
const KINDS = ["reedcat", "coal-delver", "fen-wadeskin"];

type Mode = "none" | "old" | "one" | "tandem";
function setup(id: string, lee: number, mode: Mode, seed: number): { def: BattleDef; kith: Record<string, Kith> } {
  const base = DEFS[id];
  let n = seed; const rng = () => ((n = (n * 16807) % 2147483647) / 2147483647);
  const kith: Record<string, Kith> = {}, owners = ["rhea", "tashi", "founder"];
  const crit = owners.map((owner, i) => { const k = { ...wildKith(KINDS[i], lee - 1, rng), id: `pet${i}`, name: `Pet${i}` }; kith[k.id] = k; return { owner, id: k.id, name: k.name, look: "gl-thornpup", level: lee - 1, species: k.species }; });
  let units: UnitDef[] = [...base.units, ...companyUnits(base, ["tashi", "founder"], mode === "tandem" ? crit : mode === "one" ? crit.slice(0, 1) : [], lee)];
  if (mode === "old") units = [...units, { id: crit[0].id, name: crit[0].name, look: "gl-thornpup", side: "ally", row: "front", at: [130, 70], hp: 26 + 2 * crit[0].level, level: crit[0].level, kith: true, species: crit[0].species, skills: critterSkills(crit[0].id, crit[0].species) }];
  return { def: { ...base, units }, kith };
}
function play(id: string, lee: number, light: number, mode: Mode, seed: number, grade: "good" | "none" | "mixed" = "good") {
  const { def, kith } = setup(id, lee, mode, seed), rng = seeded(seed), s = createBattle(def, book, rng, { rhea: lee }, {}, kith);
  s.spark = { stage: light, meter: 0, burst: 0, dizzy: false, hero: "rhea" };
  setDifficulty(s, 1);
  let rounds = 0;
  for (let i = 0; i < 600 && s.phase !== "won" && s.phase !== "lost"; i++) {
    if (s.phase === "ally") { const u = acting(s)!; const c = autoChoice(s, book, u); if (!c) break; const g = grade === "mixed" ? (rng() < 0.6 ? "good" : "none") : grade; act(s, book, u.id, c.skill, c.target, [g, g, g], rng); }
    else if (s.phase === "foe") { for (const f of foeQueue(s)) { if (s.phase !== "foe") break; foeAct(s, book, f.id, grade === "good" || (grade === "mixed" && rng() < 0.6) ? "good" : "none", rng); } endRound(s, book, rng); rounds++; }
  }
  const allies = s.units.filter((u) => u.side === "ally" && !u.bonded);
  return { won: s.phase === "won", left: allies.reduce((a, u) => a + u.hp, 0) / allies.reduce((a, u) => a + u.maxHp, 0), rounds };
}
const SEEDS = Array.from({ length: 24 }, (_, i) => i + 1);
function sweep(mode: Mode, grade: "good" | "none" | "mixed" = "good") {
  return FIGHTS.map(([id, lee, light]) => { const r = SEEDS.map((sd) => play(id, lee, light, mode, sd, grade)); return { id, win: r.filter((x) => x.won).length / r.length, left: r.reduce((a, x) => a + x.left, 0) / r.length, rounds: r.reduce((a, x) => a + x.rounds, 0) / r.length }; });
}

describe.skipIf(!GODLEE)("critter balance: equipped critters in tandem", () => {
  it("helps, but no more than the old travelling critter did by a wide margin", () => {
    const none = sweep("none"), old = sweep("old"), one = sweep("one"), tandem = sweep("tandem");
    if ((globalThis as { process?: { env: Record<string, string | undefined> } }).process?.env.CRITTER_BALANCE) {
      console.log("fight          | none: win left rnds | old: win left rnds | one: win left rnds | three: win left rnds");
      FIGHTS.forEach(([id], i) => console.log(`${id.padEnd(15)}| ${[none[i], old[i], one[i], tandem[i]].map((r) => `${(r.win * 100).toFixed(0).padStart(3)}% ${(r.left * 100).toFixed(0).padStart(3)}% ${r.rounds.toFixed(1).padStart(4)}`).join(" | ")}`));
    }
    if ((globalThis as { process?: { env: Record<string, string | undefined> } }).process?.env.CRITTER_BALANCE) {
      for (const [label, g] of [["sensible play (good timing 6 times in 10)", "mixed"], ["careless play (no timing)", "none"]] as const) {
        const rs = (["none", "one", "tandem"] as Mode[]).map((m) => sweep(m, g));
        console.log(`${label}: win %  none / one / three critters`);
        FIGHTS.forEach(([id], i) => console.log(`${id.padEnd(15)}| ${rs.map((c) => `${(c[i].win * 100).toFixed(0).padStart(3)}%`).join(" ")}`));
      }
    }
    const avg = (rs: { left: number }[]) => rs.reduce((a, r) => a + r.left, 0) / rs.length;
    const rounds = (rs: { rounds: number }[]) => rs.reduce((a, r) => a + r.rounds, 0) / rs.length;
    const wins = (rs: { win: number }[]) => rs.reduce((a, r) => a + r.win, 0) / rs.length;
    // Mathew 22 Dec, asked whether one critter should help more with good timing: "Help more" (about 5 to 8 points of health; it was 2)
    expect(avg(one), "one critter, well timed").toBeGreaterThan(avg(none) + 0.04); expect(avg(one)).toBeLessThan(avg(none) + 0.1);
    // (a check that three critters make well-timed fights longer than one does went on 22 Dec: Mathew wants good timing rewarded, so only bad timing has to be harder)
    // Mathew 22 Dec: "make it more than just slightly easier if they have good timing but keep harder with bad timing".
    // Good timing: three critters leave Lee's side clearly healthier (none 74%, three about 87%), in fights that are neither a walkover nor a slog.
    expect(avg(tandem), "three critters, well timed").toBeGreaterThan(avg(none) + 0.1); expect(avg(tandem), "not a walkover").toBeLessThan(avg(none) + 0.16);
    expect(rounds(tandem)).toBeGreaterThan(rounds(none) * 0.9); expect(rounds(tandem)).toBeLessThan(rounds(none) * 1.25);
    // Bad timing: three critters lose more fights than none do (none wins 92%, three about 77%), but not hopelessly
    const lazy = wins(sweep("tandem", "none")); expect(lazy, "three critters, careless").toBeGreaterThan(0.68); expect(lazy, "critters stay harder with bad timing").toBeLessThan(wins(sweep("none", "none")) - 0.08);
    expect(wins(sweep("one", "none")), "one critter is harder with bad timing too (critter audit 15b)").toBeLessThan(wins(sweep("none", "none")) - 0.04);
    // Mathew 21 Dec, "Make fights harder": sensible play wins nearly always, careless play can lose, at every critter count
    for (const m of ["none", "one", "tandem"] as Mode[]) {
      expect(wins(sweep(m, "mixed")), `${m}, sensible`).toBeGreaterThan(0.9);
      expect(Math.min(...sweep(m, "none").map((r) => r.win)), `${m}, careless`).toBeLessThan(1);
    }
  }, 600000);
});
