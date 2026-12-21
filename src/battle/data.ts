// Battle data from JSON, typed once here: the skill book, and every written fight in data/battle.
import type { BattleDef, SkillBook } from "./rules";
import skills from "../../data/battle/skills.json";

import { GODLEE } from "../edition/edition";

export const SKILLS = skills as unknown as SkillBook;
// God Lee's Charlee is a golden dog, not a mountain goat: his own name and words for the big Call move
if (GODLEE && SKILLS["art.loftbuck"]) SKILLS["art.loftbuck"] = { ...SKILLS["art.loftbuck"], name: "Golden Zoomies", note: "Charlee's big move: he zooms down the whole front line" };
// God Lee: critter arts in words for children (The Lull keeps its own)
const GL_ARTS: Record<string, { name: string; note: string }> = {"art.mistwing": {"name": "Stoop", "note": "Critter move: dives from high above on any foe"}, "art.ironback": {"name": "Trample", "note": "Critter move: tramples the whole front line"}, "art.reedcat": {"name": "Rake", "note": "Critter move: a flurry of claws on a back-row foe"}, "art.delver": {"name": "Undermine", "note": "Critter move: digs under a foe, and it loses its move"}, "art.wadeskin": {"name": "Mud Spit", "note": "Critter move: a splat of mud in the eyes, and the foe loses its move"}, "art.strider": {"name": "Overrun", "note": "Critter move: runs right through every foe"}, "art.hearthling": {"name": "Steam Blast", "note": "Critter move: a blast of hot steam on the front line"}, "art.treeloper": {"name": "Drop", "note": "Critter move: drops on a foe from above"}, "art.brineback": {"name": "Big Squeeze", "note": "Critter move: a mighty pinch on one foe"}, "art.gloamer": {"name": "Glare", "note": "Critter move: a flash that dazzles every foe"}, "art.bellower": {"name": "Bellow", "note": "Critter move: a boom that rattles the front line"}, "art.kith": {"name": "Critter Strike", "note": "Critter move: your critter strikes with everything it has"}};
if (GODLEE) for (const [k, v] of Object.entries(GL_ARTS)) if (SKILLS[k]) SKILLS[k] = { ...SKILLS[k], ...v };
const files = import.meta.glob<BattleDef>(["../../data/battle/*.json", "!../../data/battle/skills.json", "!../../data/battle/duels.json"], { eager: true, import: "default" });
export const BATTLES: Record<string, BattleDef> = Object.fromEntries(Object.values(files).map((b) => [b.id, b]));
