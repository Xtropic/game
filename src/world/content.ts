// The game's authored content: every map, and the story that plays across them.
import type { MapFile } from "./map";
import { mergeStories, type Story } from "../story/story";
import { GODLEE_HOOKS, HOOKS, weaveCutscenes } from "../cutscene/hooks";
import prologue from "../../data/story/prologue.json";
import act1 from "../../data/story/act1.json";
import act2 from "../../data/story/act2.json";
import act3 from "../../data/story/act3.json";
import act4 from "../../data/story/act4.json";
import road from "../../data/story/road.json";
import towns from "../../data/story/towns.json";
import wild from "../../data/story/wild.json";
import muster from "../../data/story/muster.json";
import recruits from "../../data/story/recruits.json";
import side from "../../data/story/side.json";
import godlee from "../../data/godlee/story.json";
import { GODLEE } from "../edition/edition";

const files = import.meta.glob<MapFile>("../../data/maps/*.json", { eager: true, import: "default" });
export const MAPS: Record<string, MapFile> = Object.fromEntries(Object.values(files).map((m) => [m.id, m]));
/** The whole story so far, prologue first. */
export const STORY = GODLEE ? mergeStories([godlee as unknown as Story]) : mergeStories([prologue as unknown as Story, act1 as unknown as Story, act2 as unknown as Story, towns as unknown as Story, act3 as unknown as Story, road as unknown as Story, act4 as unknown as Story, wild as unknown as Story, muster as unknown as Story, recruits as unknown as Story, side as unknown as Story]);
// the cut scenes slip into the scripts at their moments (src/cutscene/hooks.ts); the story files stay as written
weaveCutscenes(STORY, GODLEE ? GODLEE_HOOKS : HOOKS);

import regionData from "../../data/kith/regions.json";
export interface RegionInfo { name: string; kind: "nation" | "hidden" | "wild"; biome: string; }
/** The 25 regions of Ostrel: their names, what kind of land they are, and what it looks like. */
export const REGIONS = (regionData as unknown as { regions: Record<string, RegionInfo> }).regions;
