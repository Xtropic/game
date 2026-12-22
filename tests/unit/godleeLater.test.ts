import { companyUnits } from "../../src/edition/company";
import { wildKith } from "../../src/kith/kith";
import { describe, expect, it } from "vitest";
import skills from "../../data/battle/skills.json";
import b0 from "../../data/battle/gl-clash1.json";
import b1 from "../../data/battle/gl-brakk.json";
import b2 from "../../data/battle/gl-armada.json";
import b3 from "../../data/battle/gl-greyford.json";
import b4 from "../../data/battle/gl-bell.json";
import b5 from "../../data/battle/gl-flood.json";
import b6 from "../../data/battle/gl-crabs.json";
import b7 from "../../data/battle/gl-brakk2.json";
import b8 from "../../data/battle/gl-vent.json";
import b9 from "../../data/battle/gl-steamwings.json";
import c0 from "../../data/battle/gl-qanat.json";
import c1 from "../../data/battle/gl-raiders.json";
import c2 from "../../data/battle/gl-gorge.json";
import c3 from "../../data/battle/gl-dunebeetles.json";
import c4 from "../../data/battle/gl-lhraid.json";
import c5 from "../../data/battle/gl-road8.json";
import c6 from "../../data/battle/gl-road8c.json";
import c7 from "../../data/battle/gl-wall.json";
import c8 from "../../data/battle/gl-wallc.json";
import d0 from "../../data/battle/gl-cages.json";
import d1 from "../../data/battle/gl-cages-k.json";
import d2 from "../../data/battle/gl-skarra9.json";
import d3 from "../../data/battle/gl-umbrax.json";
import d4 from "../../data/battle/gl-umbrax-k.json";
import { act, acting, autoChoice, createBattle, endRound, foeAct, foeQueue, seeded, setDifficulty, type BattleDef, type SkillBook } from "../../src/battle/rules";

const book = skills as unknown as SkillBook;
const DEFS: Record<string, unknown> = { "gl-clash1": b0, "gl-brakk": b1, "gl-armada": b2, "gl-greyford": b3, "gl-bell": b4, "gl-flood": b5, "gl-crabs": b6, "gl-brakk2": b7, "gl-vent": b8, "gl-steamwings": b9, "gl-qanat": c0, "gl-raiders": c1, "gl-gorge": c2, "gl-dunebeetles": c3, "gl-lhraid": c4, "gl-road8": c5, "gl-road8c": c6, "gl-wall": c7, "gl-wallc": c8, "gl-cages": d0, "gl-cages-k": d1, "gl-skarra9": d2, "gl-umbrax": d3, "gl-umbrax-k": d4 };
const def = (id: string) => DEFS[id] as BattleDef;
function play(d: BattleDef, level: number, seed: number, light = 2) {
  // Changed 21 Dec 2026: Charlee only steps in to save Lee now (Mathew), and Wren's gift, Lee's first critter, is equipped to him from the start
  const rng = seeded(seed), lee = d.units.some((u) => u.id === "rhea" && u.side === "ally"), pet = { ...wildKith("reedcat", Math.max(2, level - 2), rng), id: "gl-starter", temperament: "curious" as const };
  const full = lee ? { ...d, units: [...d.units, ...companyUnits(d, [], [{ owner: "rhea", id: pet.id, name: "Bramble", look: "gl-thornpup", level: pet.level, species: pet.species, compat: 85 }], level)] } : d;
  const s = createBattle(full, book, rng, { rhea: level, ash: level }, {}, lee ? { [pet.id]: pet } : {});
  s.spark = { stage: light, meter: 0, burst: 0, dizzy: false, hero: "rhea" };
  setDifficulty(s, 1);
  for (let i = 0; i < 600 && s.phase !== "won" && s.phase !== "lost"; i++) {
    if (s.phase === "ally") { const u = acting(s)!; const c = autoChoice(s, book, u)!; act(s, book, u.id, c.skill, c.target, ["good", "good", "good"], rng); }
    else if (s.phase === "foe") { for (const f of foeQueue(s)) { if (s.phase !== "foe") break; foeAct(s, book, f.id, "good", rng); } endRound(s, book, rng); }
  }
  return s;
}
// the level Lee is likely to be at each fight, from the experience of the fights before it
const AT: [string, number, number?][] = [["gl-clash1", 3], ["gl-brakk", 4], ["gl-armada", 4], ["gl-greyford", 5], ["gl-bell", 6], ["gl-flood", 6], ["gl-crabs", 6], ["gl-steamwings", 7], ["gl-brakk2", 7], ["gl-vent", 7], ["gl-qanat", 8], ["gl-dunebeetles", 8], ["gl-raiders", 9], ["gl-gorge", 9], ["gl-lhraid", 11, 3], ["gl-road8", 12, 3], ["gl-road8c", 12, 3], ["gl-wall", 13, 3], ["gl-wallc", 13, 3], ["gl-cages", 14, 3], ["gl-cages-k", 14, 3], ["gl-skarra9", 15, 3], ["gl-umbrax", 17, 4], ["gl-umbrax-k", 17, 4]];
describe("God Lee's later fights", () => {
  for (const [id, lvl, light] of AT) it(`${id} can be won with good timing at about level ${lvl}`, () => {
    const won = [1, 2, 3, 4, 5, 6].filter((seed) => play(def(id), lvl, seed, light ?? 2).phase === "won").length;
    console.log(id, "level", lvl, "won", won, "of 6");
    expect(won).toBeGreaterThanOrEqual(5);
  });
});
