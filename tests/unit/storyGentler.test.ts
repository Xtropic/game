// "Gentler fights (Story)" is offered after two losses: whoever is with Lee, no foe may come out tougher than on Normal.
import { describe, expect, it } from "vitest";
import skills from "../../data/battle/skills.json";
import { GODLEE } from "../../src/edition/edition";
import { createBattle, seeded, setDifficulty, type BattleDef, type Difficulty, type SkillBook } from "../../src/battle/rules";
const FIGHTS = import.meta.glob("../../data/battle/gl-*.json", { eager: true, import: "default" }) as Record<string, BattleDef>;
describe.runIf(GODLEE)("Story is never harder than Normal", () => {
  it("in any fight, for Lee on his own", () => {
    expect(Object.keys(FIGHTS).length).toBeGreaterThan(50);
    for (const [file, def] of Object.entries(FIGHTS)) {
      if (!def.units?.some((u) => u.side === "foe")) continue;
      const at = (d: Difficulty) => { const s = createBattle(def, skills as unknown as SkillBook, seeded(1)); setDifficulty(s, d); return { hp: s.units.filter((u) => u.side === "foe").reduce((n, u) => n + u.maxHp, 0), hit: s.foeDmg ?? 1 }; };
      const story = at(0), normal = at(1);
      expect(story.hp, file).toBeLessThanOrEqual(normal.hp); expect(story.hit, file).toBeLessThanOrEqual(normal.hit);
    }
  });
});
