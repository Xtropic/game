// The Glitterway's fights (tools/godlee/adv_glitterway.py): what each fight's opening line tells Lee to try really works on the first turn.
import { describe, expect, it } from "vitest";
import skills from "../../data/battle/skills.json";
import { act, createBattle, seeded, type BattleDef, type SkillBook } from "../../src/battle/rules";

const defs = import.meta.glob<BattleDef>("../../data/battle/gl-adv-glitterway-*-late.json", { eager: true, import: "default" });
const book = skills as unknown as SkillBook;
describe("The Glitterway's hints are true", () => {
  it.each([["grumble", "gl.frost", "Flash Freeze"], ["beetles", "gl.zap", "Shock Chain"], ["moths", "gl.lantern", "Thermal Crack"]])("%s: %s sets off %s", (id, skill, reaction) => {
    const def = structuredClone(Object.values(defs).find((d) => d.id === `gl-adv-glitterway-${id}-late`)!), s = createBattle(def, book, seeded(2), { rhea: 14 }); s.spark = { stage: 2, meter: 0, burst: 0, dizzy: false, hero: "rhea" };
    expect(def.units.find((u) => u.id === "rhea")!.skills).toContain(skill);
    const ev = act(s, book, "rhea", skill, "f1", ["good", "good", "good"], seeded(2)); expect(JSON.stringify(ev)).toContain(reaction);
  });
});
