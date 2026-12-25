// God Lee's company (data/godlee/company.json, written by tools/godlee/company.py): everyone who can join the
// lighthouse. Council members join when they take a chair, story friends when their part of the story is done, and
// people met in the districts when Lee asks them (flag recruited.<id>). Recruits travel with Lee and fight beside him
// (up to TRAVEL_MOST, plus one critter), lead companies in army battles, and work jobs at the lighthouse.
import data from "../../data/godlee/company.json";
import SKILL_KIND from "../../data/battle/skills.json";
import type { UnitDef } from "../battle/rules";
import { CRITTERS } from "./critters";
import { hasPaintedFig } from "../battle/painted";
import { SECRETS, SPECIES, familiesOf, type Kith } from "../kith/kith";
import { compat } from "../kith/compat";
import type { Flags } from "../story/story";
import { kennelBonus } from "./hq";
import { PEOPLE, attrsAt, type Attr, type Attrs } from "../cast/attributes";

export interface Recruit { id: string; name: string; short: string; role: string; look: string; row: "front" | "back"; skills: string[]; job: string; when?: Record<string, unknown>; ask?: string; arch?: string; up?: Attr[]; down?: Attr[]; }
export const COMPANY = data as unknown as Recruit[];
export const RECRUIT: Record<string, Recruit> = Object.fromEntries(COMPANY.map((r) => [r.id, r]));
// each recruit has their own attributes (archetype and leans from company.py), so they fight, lead and work differently
for (const r of COMPANY) if (r.arch && !PEOPLE[r.id]) PEOPLE[r.id] = { arch: r.arch, up: r.up ?? [], down: r.down ?? [], level: 1 };
/** How many recruits travel with Lee (Charlee always goes; one critter more on top). */
export const TRAVEL_MOST = 2;
/** How many friends travel with Lee now: a third once the training yard reaches level 2. */
export const travelMost = (f: Flags): number => TRAVEL_MOST + ((Number(f["base.lv.yard"]) || 0) >= 2 ? 1 : 0);

/** Recruits the story has made join: council chairs and finished story parts (people Lee asks set the flag themselves). */
export function autoJoins(f: Flags, holds: (when: Record<string, unknown>) => boolean): string[] {
  return COMPANY.filter((r) => !r.ask && r.when && !f[`recruited.${r.id}`] && holds(r.when)).map((r) => r.id);
}

/** Where Lee's side stands, in stage units. Lee is nearest the foes with nobody in front of him, whatever form he is in; friends spread out
 *  to the left behind him, and a critter stands low by its owner's feet (25 December: friends used to be drawn over Lee). */
const LEAD: [number, number] = [94, 117], FRIENDS: [number, number][] = [[60, 107], [30, 112], [48, 92], [10, 98]], PARTNER_AT: [number, number] = [52, 117];
/** The fight with everyone on Lee's side in their places. A fight between critters alone keeps its own. */
export function seated(units: UnitDef[]): UnitDef[] {
  const people = units.filter((u) => u.side === "ally" && !u.kith), lead = people.find((u) => u.id === "rhea") ?? people[0]; if (!lead) return units;
  const rest = people.filter((u) => u !== lead).sort((x, y) => Number(x.row === "back") - Number(y.row === "back"));
  const at = new Map<string, [number, number]>([[lead.id, LEAD], ...rest.map((u, i): [string, [number, number]] => [u.id, FRIENDS[i % FRIENDS.length]])]);
  return units.map((u) => {
    if (u.side !== "ally") return u.at && u.at[0] > 185 && u.at[1] > 114 ? { ...u, at: [u.at[0], 114] } : u; // clear of the health list, whatever the size of the team
    const own = at.get(u.id) ?? (u.id === "ash" ? PARTNER_AT : undefined); if (own) return { ...u, at: own };
    const o = at.get(u.bonded ?? "") ?? LEAD; return { ...u, at: o === LEAD ? [124, 127] : [o[0] - 4, Math.min(127, o[1] + 19)] };
  });
}
/** The critter someone has equipped (flag buddy.<owner>; "rhea" is Lee), if it is still Lee's. */
export const equippedOf = (f: Flags, owner: string): string | undefined => { const v = f[`buddy.${owner}`]; return typeof v === "string" && v ? v : undefined; };
/** Who a critter is equipped to, if anyone. */
export const ownerOf = (f: Flags, critter: string): string | undefined => Object.keys(f).find((k) => k.startsWith("buddy.") && k !== "buddy.first" && f[k] === critter)?.slice(6);
/** A critter equipped to someone in the fight (Mathew 21 Dec: critters are attached to their owner, not party members). */
export interface Equipped { owner: string; id: string; name: string; look: string; level: number; species: string; compat?: number; }
/** Battle units for travelling recruits, and each fighter's equipped critter. Recruits fight with their own attributes
 *  at their own level, never below `level` (Lee's, plus the training yard). A critter takes no place in the party: it
 *  stands beside its owner, bonded to them, and fights in tandem (rules.ts: it follows up its owner's good hits with
 *  its own move and takes a blow for them once a round; foes can't pick it out, and it never makes the foes bigger). */
export function companyUnits(def: { units: UnitDef[] }, people: string[], critters: Equipped[], level: number): UnitDef[] {
  const out: UnitDef[] = [], place = (u: Omit<UnitDef, "at">) => { out.push({ ...u, at: LEAD }); }; // seated() puts everyone in their places
  for (const id of people) {
    const r = RECRUIT[id]; if (!r || def.units.some((u) => u.id === id || u.cast === id)) continue;
    place({ id, cast: id, name: r.short, look: r.look, side: "ally", row: r.row, hp: (r.row === "front" ? 30 : 22) + 2 * level /* a floor: their own grit and might decide the rest */, level, skills: r.skills });
  }
  for (const c of critters) {
    const owner = [...def.units, ...out].find((u) => u.side === "ally" && (u.id === c.owner || u.cast === c.owner)); if (!owner || def.units.some((u) => u.id === c.id)) continue;
    place({ id: c.id, name: c.name, look: c.look, side: "ally", row: owner.row, hp: 26 + 2 * c.level, level: c.level, kith: true, species: c.species, bonded: owner.id, ...(c.compat !== undefined ? { compat: c.compat } : {}), skills: critterSkills(c.id, c.species) });
  }
  return out;
}

/** What each kind of critter does in a fight, and each named critter's own move (first in its list). */
const KIND_SKILLS: Record<string, string[]> = { "glass-delver": ["c.sting", "c.shell"], reedcat: ["pounce", "c.bramble"], "fen-wadeskin": ["c.tailwhip", "c.splash"], mistwing: ["c.dive", "c.gust"] };
/** Each secret critter's own move, then its family's first. */
const SECRET_SKILLS: Record<string, string[]> = { "sx-glimmerpaw": ["sx.frostspark", "pounce"], "sx-thunderpuff": ["sx.thunderclap", "c.dive"], "sx-goldclick": ["sx.goldflash", "c.dig"], "sx-prismhopper": ["sx.shimmer", "c.tailwhip"],
  "sx-magmacrab": ["sx.magma", "c.shell"], "sx-frostwhisker": ["sx.frostbite", "pounce"], "sx-oakbeard": ["sx.oldroots", "c.swing"], "sx-starplate": ["sx.starfall", "c.plates"], "sx-clovercub": ["sx.lucky", "c.bramble"] };
const OWN_SKILLS: Record<string, string[]> = { "gl-puffwing": ["c.puff", "c.dive"], "gl-crab": ["c.pinch", "c.shell"], "gl-steamwing": ["c.sizzle", "c.dive"], "gl-fogbeetle": ["c.fog", "c.sting"], "gl-foxlouse": ["c.foxfire", "c.shell"], "gl-goldmoth": ["c.glim", "c.gust"], "gl-starwing": ["c.starfall", "c.starsong"] };
const FAMILY_SKILLS: Record<string, string[]> = { reedcat: ["pounce", "c.bramble"], wadeskin: ["c.tailwhip", "c.splash"], mistwing: ["c.dive", "c.gust"], delver: ["c.dig", "c.sting"], brineback: ["c.pinch", "c.shell"],
  hearthling: ["c.sizzle", "c.bramble"], strider: ["c.kick", "c.tailwhip"], loftbuck: ["c.horns", "c.shell"], bellower: ["c.boom", "c.fog"], gloamer: ["c.glim", "c.sting"], treeloper: ["c.swing", "c.gust"], ironback: ["c.plates", "c.shell"] };
/** A bred kind of two or more families fights with the first move of each family (up to three), so every cross plays differently. */
export const critterSkills = (id: string, species = ""): string[] => {
  const own = OWN_SKILLS[id] ?? KIND_SKILLS[species] ?? SECRET_SKILLS[species]; if (own) return own;
  const wild = CRITTERS[species]?.family; if (wild) return FAMILY_SKILLS[wild] ?? ["pounce", "nip"];
  let fams: string[] = []; try { fams = familiesOf(species).filter((f) => FAMILY_SKILLS[f]); } catch { /* unknown kind */ }
  if (fams.length === 1) return FAMILY_SKILLS[fams[0]];
  if (!fams.length) return ["pounce", "nip"];
  // the first move of each family, then the second ones; never two moves of the same sort (two leaps at the back row)
  const out: string[] = [], kinds = new Set<string>();
  for (const k of [...fams.map((f) => FAMILY_SKILLS[f][0]), ...fams.map((f) => FAMILY_SKILLS[f][1])]) {
    const kind = (SKILL_KIND as Record<string, { kind?: string }>)[k]?.kind ?? k;
    if (out.length < 3 && !out.includes(k) && !kinds.has(kind)) { out.push(k); kinds.add(kind); }
  }
  return out;
};

/** A critter's battle figure: its own painting, or its kind's. */
export function critterLook(id: string, species: string): string {
  if (id === "gl-starwing") return "starwing"; // Lee's last present, out of the star-stone: nothing else looks like it
  if (species === "starwing") return "uk-moth:#a8c0ff"; // the Wishwing Lee can breed: not a second one of that
  if (id === "gl-crab") return "glcrab";
  if (id === "gl-goldmoth") return "uk-moth"; // Glim the gold moth: her kind's picture is the blue puffwing Lee fights in Part 2
  if (species === "glass-delver" || species === "mistwing") return species;
  if (CRITTERS[species]) return CRITTERS[species].look;
  if (hasPaintedFig(species)) return species; // a bred kind with its own painting (art/critters/genspecies.py)
  const sec = SECRETS.find((x) => x.id === species); if (sec) return `${FAMILY_FIG[sec.family] ?? "gl-thornpup"}:${sec.coat}`; // a secret critter: its family's shape in its own shining coat
  const sp = SPECIES[species] as { family?: string; parents?: string[] } | undefined, p0 = sp?.parents?.[0];
  const fam = sp?.family ?? (p0 && FAMILY_FIG[p0] ? p0 : p0 ? (SPECIES[p0] as { family?: string } | undefined)?.family : undefined);
  const fig = FAMILY_FIG[fam ?? ""] ?? "gl-thornpup";
  const p1 = sp?.parents?.[1]; if (sp && !species.startsWith("mix-") && p1 && FAMILY_COAT[p1] && p1 !== fam) return `${fig}:${FAMILY_COAT[p1]}`; // an unpainted cross: one family's shape in the other family's colours
  if (!species.startsWith("mix-")) return fig;
  let h = 0; for (const c of species) h = (h * 31 + c.charCodeAt(0)) >>> 0; // a mix wears its own coat colour, the same every time
  return `${fig}:${MIX_COATS[h % MIX_COATS.length]}`;
}
/** Each family's colour, worn by a cross that has no painting of its own yet. */
const FAMILY_COAT: Record<string, string> = { reedcat: "#c88a4a", wadeskin: "#6aa05a", mistwing: "#8ab0d8", loftbuck: "#d8c8a8", delver: "#5a6a4a", brineback: "#e07a5a", hearthling: "#e0603a",
  strider: "#d8b070", bellower: "#8a6a4a", gloamer: "#a07ad8", treeloper: "#5a8a4a", ironback: "#7a7a88" };
const MIX_COATS = ["#c86a3a", "#5a8ac8", "#8ac85a", "#c85aa8", "#d8c04a", "#6ac8c0", "#a86ad8", "#e08a8a"];
/** The painting a whole family falls back to. */
const FAMILY_FIG: Record<string, string> = { reedcat: "gl-thornpup", wadeskin: "gl-newt", mistwing: "mistwing", delver: "glass-delver", brineback: "glcrab", hearthling: "gl-hearthling",
  strider: "gl-strider", bellower: "gl-bellower", gloamer: "gl-gloamer", treeloper: "gl-treeloper", loftbuck: "gl-loftbuck", ironback: "gl-bellower" };

/** How well a critter gets on with someone who can carry it (kith/compat.ts). */
export const compatWith = (f: Flags, owner: string, k: Kith): { pct: number; why: string[] } => compat(f, owner, RECRUIT[owner]?.arch, owner === "rhea" ? "Lee" : RECRUIT[owner]?.short ?? owner, k);
/** The level a critter fights at beside Lee: its own, but never more than 2 below Lee's, plus the kennel's bonus and
 *  the meteorite's, up to Lee's own level (a critter that has outgrown him keeps its own). Its attributes and health are worked out at this level. */
export const critterFightLevel = (f: Flags, level: number, leeLevel: number): number => Math.max(level, Math.min(leeLevel, Math.max(level, leeLevel - 2) + kennelBonus(f) + (f["have.tr-meteorite"] ? 2 : 0))); // never above Lee (critter audit 01)

/** A recruit's own attributes at a level. */
export const recruitAttrs = (id: string, level: number): Attrs => attrsAt(PEOPLE[id] ? id : "rhea", level);
