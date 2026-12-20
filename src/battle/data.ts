// Battle data from JSON, typed once here: the skill book, and every written fight in data/battle.
import type { BattleDef, SkillBook } from "./rules";
import skills from "../../data/battle/skills.json";

import { GODLEE } from "../edition/edition";

export const SKILLS = skills as unknown as SkillBook;
// God Lee's Charlee is a golden dog, not a mountain goat: his own name and words for the big Call move
if (GODLEE && SKILLS["art.loftbuck"]) SKILLS["art.loftbuck"] = { ...SKILLS["art.loftbuck"], name: "Golden Zoomies", note: "Charlee's big move: he zooms down the whole front line" };
const files = import.meta.glob<BattleDef>(["../../data/battle/*.json", "!../../data/battle/skills.json", "!../../data/battle/duels.json"], { eager: true, import: "default" });
export const BATTLES: Record<string, BattleDef> = Object.fromEntries(Object.values(files).map((b) => [b.id, b]));
