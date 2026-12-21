// Charlee (Mathew 21 Dec): not in battles unless things go very badly for Lee; then he runs in to save him.
// Runs with God Lee's rules: npx vitest run --mode godlee tests/unit/charlee.test.ts
import { describe, expect, it } from "vitest";
import skills from "../../data/battle/skills.json";
import bell from "../../data/battle/gl-bell.json";
import { GODLEE } from "../../src/edition/edition";
import { createBattle, endRound, foeAct, foeQueue, seeded, setDifficulty, type BattleDef, type SkillBook } from "../../src/battle/rules";

const book = skills as unknown as SkillBook;
describe.skipIf(!GODLEE)("Charlee", { timeout: 60000 }, () => {
  it("waits at the side, then saves Lee before a blow can floor him, and guards him after", () => {
    let saved = 0, floored = 0;
    for (let seed = 1; seed <= 20; seed++) {
      const rng = seeded(seed), s = createBattle(bell as unknown as BattleDef, book, rng, { rhea: 8 });
      s.spark = { stage: 1, meter: 0, burst: 0, dizzy: false, hero: "rhea" }; setDifficulty(s, 1);
      const c = s.units.find((u) => u.id === "ash")!, lee = s.units.find((u) => u.id === "rhea")!;
      expect(c.benched && c.gone).toBe(true);
      lee.hp = Math.round(lee.maxHp * 0.32);
      for (let r = 0; r < 2; r++) { s.phase = "foe"; for (const f of foeQueue(s)) foeAct(s, book, f.id, "none", rng); endRound(s, book, rng); }
      if (!c.benched) { saved++; if (lee.hp <= 0) floored++; }
    }
    expect(saved).toBeGreaterThan(10); // the foes went for Lee and Charlee came
    expect(floored).toBe(0); // and once he's there, Lee isn't knocked out
  });
});
