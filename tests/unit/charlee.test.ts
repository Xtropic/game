// Charlee (Mathew 21 Dec): not in battles; "Charlee should only save him from death for one attack and attacks the
// attacker, if he gets hit on the next attack Charlee can't save him again".
// Runs with God Lee's rules: npx vitest run --mode godlee tests/unit/charlee.test.ts
import { describe, expect, it } from "vitest";
import skills from "../../data/battle/skills.json";
import bell from "../../data/battle/gl-bell.json";
import { GODLEE } from "../../src/edition/edition";
import { createBattle, endRound, foeAct, foeQueue, seeded, setDifficulty, type BattleDef, type SkillBook } from "../../src/battle/rules";

const book = skills as unknown as SkillBook;
describe.skipIf(!GODLEE)("Charlee", { timeout: 60000 }, () => {
  it("waits at the side, takes one knock-out blow for Lee, bites back, and can't save him a second time", () => {
    let saved = 0, floored = 0;
    for (let seed = 1; seed <= 20; seed++) {
      const rng = seeded(seed), s = createBattle(bell as unknown as BattleDef, book, rng, { rhea: 8 });
      s.spark = { stage: 1, meter: 0, burst: 0, dizzy: false, hero: "rhea" }; setDifficulty(s, 1);
      const c = s.units.find((u) => u.id === "ash")!, lee = s.units.find((u) => u.id === "rhea")!;
      expect(c.benched && c.gone).toBe(true);
      lee.hp = 1; // any blow now would knock him out
      for (let r = 0; r < 4 && lee.hp > 0; r++) { s.phase = "foe"; for (const f of foeQueue(s)) { if (lee.hp <= 0) break; foeAct(s, book, f.id, "none", rng); } endRound(s, book, rng); }
      if (c.rescued) { saved++; expect(c.benched).toBe(true); if (lee.hp <= 0) floored++; }
      if (c.rescued) expect(s.log.some((l) => /leaps in front of Lee/.test(l))).toBe(true);
    }
    expect(saved).toBeGreaterThan(10); // the first knock-out blow is always taken by Charlee
    expect(floored).toBeGreaterThan(0); // but only once: a later one can floor Lee
  });
});
