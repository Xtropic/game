import { describe, expect, it } from "vitest";
import skills from "../../data/battle/skills.json";
import skarra from "../../data/battle/gl-skarra.json";
import scouts from "../../data/battle/gl-scouts.json";
import pups from "../../data/battle/gl-thornpups.json";
import { act, acting, autoChoice, createBattle, endRound, foeAct, foeQueue, seeded, type BattleDef, type SkillBook } from "../../src/battle/rules";

const book = skills as unknown as SkillBook;
/** Plays a fight to the end with the auto-battle choices and middling timing; returns the state and whether Lee burst. */
function play(def: BattleDef, light: number, seed: number, grade: "good" | "none" = "none") {
  const rng = seeded(seed), s = createBattle(def, book, rng);
  s.spark = { stage: light, meter: 0, burst: 0, dizzy: false, hero: "rhea" };
  let burst = false;
  for (let i = 0; i < 400 && s.phase !== "won" && s.phase !== "lost"; i++) {
    if (s.phase === "ally") { const u = acting(s)!; const c = autoChoice(s, book, u)!; act(s, book, u.id, c.skill, c.target, [grade, grade, grade], rng); }
    else if (s.phase === "foe") { for (const f of foeQueue(s)) { if (s.phase !== "foe") break; foeAct(s, book, f.id, "none", rng); } endRound(s, book, rng); }
    if (s.spark.burst > 0) burst = true;
  }
  return { s, burst };
}

describe("God Lee's battles", () => {
  it("the early fights can be won by a new player with so-so timing", () => {
    for (const def of [pups, scouts]) for (const seed of [1, 2, 3, 4, 5, 6]) {
      const r = play(def as unknown as BattleDef, 0, seed);
      expect(r.s.phase, `${def.id} seed ${seed}: ${r.s.log.slice(-4).join(" / ")}`).toBe("won");
    }
  });
  it("Skarra can't be beaten without the first burst, and the burst comes", () => {
    for (const seed of [1, 2, 3, 4, 5]) {
      const r = play(skarra as unknown as BattleDef, 1, seed);
      expect(r.burst, `seed ${seed}: ${r.s.log.slice(-6).join(" / ")}`).toBe(true);
      expect(r.s.phase, `seed ${seed}`).toBe("won");
    }
  });
});
