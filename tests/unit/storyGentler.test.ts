// "Gentler fights (Story)" is offered after two losses: whoever is with Lee, no foe may come out tougher than on Normal.
import { describe, expect, it } from "vitest";
import { readFileSync, readdirSync } from "node:fs";
import skills from "../../data/battle/skills.json";
import { GODLEE } from "../../src/edition/edition";
import { createBattle, seeded, setDifficulty, type BattleDef, type Difficulty, type SkillBook } from "../../src/battle/rules";
describe.runIf(GODLEE)("Story is never harder than Normal", () => {
  it("in any fight, for Lee on his own", () => {
    for (const file of readdirSync("data/battle").filter((n) => /^gl-(?!wild)/.test(n))) {
      const def = JSON.parse(readFileSync(`data/battle/${file}`, "utf8")) as BattleDef; if (!def.units?.some((u) => u.side === "foe")) continue;
      const at = (d: Difficulty) => { const s = createBattle(def, skills as unknown as SkillBook, seeded(1)); setDifficulty(s, d); return { hp: s.units.filter((u) => u.side === "foe").reduce((n, u) => n + u.maxHp, 0), hit: s.foeDmg ?? 1 }; };
      const story = at(0), normal = at(1);
      expect(story.hp, file).toBeLessThanOrEqual(normal.hp); expect(story.hit, file).toBeLessThanOrEqual(normal.hit);
    }
  });
});
