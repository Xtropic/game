// The menu's Quests page: what to do next. The main story is always first, then what people have asked for, land by
// land (the land Lee is in first), and what is finished last. Quests come from data/godlee/favours.json, written by
// tools/godlee/quests.py and the city and adventure kits: quest.<id>.<n> starts step n, and quest.<id>.end (a city's
// quest) or recruited.<id> (somebody who then joined) ends it.
import FAVOURS from "../../data/godlee/favours.json";
import { MAPS } from "../world/content";

type Flags = Record<string, unknown>;
interface Favour { name: string; where: string; steps?: string[]; flag?: string; stages?: string[]; story?: boolean; city?: boolean; }
export interface Quest { name: string; where: string; text: string; }
export interface QuestLand { land: string; quests: Quest[]; }
export interface QuestBook { lands: QuestLand[]; done: Quest[]; }

/** Which land a map is in, by its id: the old places by name, the cities, towns and adventure places by their prefix. */
const LANDS: [string, RegExp][] = [
  ["Cloudspire", /^(cs|hd|cloudspire|terraces|kitemeadow|arena|teashop|skytrail|weaver|monk|teafactory|herder)$/],
  ["Clanghammer", /^(ch|hs|clanghammer|lowerworks|foundry|workshop)$/],
  ["Sunmarch", /^(sm|mm|sunmarch|garden|qanat|windtower|bluedoor|brass|seedhouse)$/],
  ["Tidewhistle", /^(tw|gc|tidewhistle|mangroves|bellhall|stilt\d|netmaker|reefhut)$/],
  ["Emberglen", /^(eg|uk|emberglen|blacksand|springcave|turf\d|hotbread)$/],
  ["Frostmoor", /^(fm|gw|frostmoor|frozenlake|icegorge|ropehut|birdhut)$/],
  ["Greyford", /^(mw|greyvillage|orchard|grey\d|ciderbarn)$/],
  ["The lighthouse", /^(lighthouse|lamproom)$/],
  ["Puddlebrook", /^(hg|gg|higglebridge|puddlebrook|harbour|brookside|cliffpath|quarry|shed|bakery|mayor|gully|pottle|salt|netloft|fishmarket|mill|home|grans)$/],
];
/** The land a map belongs to, or the map's own name when it is in none (the hidden realms). */
export function landOf(map: string): string {
  const part = map.replace(/^gl-(in-)?/, "").split("-")[0];
  return LANDS.find(([, re]) => re.test(part))?.[0] ?? MAPS[map]?.name ?? "Elsewhere";
}
export const landOfPlace = (name: string): string => { const m = Object.values(MAPS).find((x) => x.id.startsWith("gl-") && x.name === name); return m ? landOf(m.id) : name; };

export function questBook(f: Flags, here: string, favours = FAVOURS as Record<string, Favour>): QuestBook {
  const by = new Map<string, Quest[]>(), done: Quest[] = [];
  for (const [id, v] of Object.entries(favours)) {
    const asked = v.steps ? !!f[`quest.${id}.1`] : false;
    if (f[`recruited.${id}`] || f[`quest.${id}.end`]) { if (asked) done.push({ name: v.name, where: v.where, text: v.city ? "Done!" : "Done! They joined the lighthouse." }); continue; }
    let text = "";
    if (v.steps) {
      if (!asked || (v.stages && !v.stages.includes(String(f.stage)))) continue; // (or the people it is about are away for now)
      let k = 0; while (k + 1 < v.steps.length && f[`quest.${id}.${k + 2}`]) k++;
      text = f[`quest.${id}.${v.steps.length + 1}`] ? `Done! Go back to ${v.name}.` : v.steps[k];
    } else if (v.flag && f["chair.nan"] && f[v.flag] && !f[`met.${id}`] && (!v.stages || v.stages.includes(String(f.stage)))) text = `${v.name} would like a word with Lee.`; // only while they're standing where it says
    else continue;
    const land = landOfPlace(v.where); by.set(land, [...(by.get(land) ?? []), { name: v.name, where: v.where, text }]);
  }
  const now = landOf(here);
  const lands = [...by].map(([land, quests]) => ({ land, quests })).sort((a, b) => Number(b.land === now) - Number(a.land === now) || a.land.localeCompare(b.land));
  return { lands, done };
}
