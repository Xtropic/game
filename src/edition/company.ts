// God Lee's company (data/godlee/company.json, written by tools/godlee/company.py): everyone who can join the
// lighthouse. Council members join when they take a chair, story friends when their part of the story is done, and
// people met in the districts when Lee asks them (flag recruited.<id>). Recruits travel with Lee and fight beside him
// (up to TRAVEL_MOST, plus one critter), lead companies in army battles, and work jobs at the lighthouse.
import data from "../../data/godlee/company.json";
import type { UnitDef } from "../battle/rules";
import type { Flags } from "../story/story";
import { attrsAt, type Attrs } from "../cast/attributes";

export interface Recruit { id: string; name: string; short: string; role: string; look: string; row: "front" | "back"; skills: string[]; job: string; when?: Record<string, unknown>; ask?: string; }
export const COMPANY = data as unknown as Recruit[];
export const RECRUIT: Record<string, Recruit> = Object.fromEntries(COMPANY.map((r) => [r.id, r]));
/** How many recruits travel with Lee (Charlee always goes; one critter more on top). */
export const TRAVEL_MOST = 2;

/** Recruits the story has made join: council chairs and finished story parts (people Lee asks set the flag themselves). */
export function autoJoins(f: Flags, holds: (when: Record<string, unknown>) => boolean): string[] {
  return COMPANY.filter((r) => !r.ask && r.when && !f[`recruited.${r.id}`] && holds(r.when)).map((r) => r.id);
}

const FRONT: [number, number][] = [[112, 104], [100, 122], [124, 86]], BACK: [number, number][] = [[42, 104], [28, 128], [40, 80]];
/** Battle units for travelling recruits and a critter, placed in free spots beside Lee and Charlee. They come in at
 *  Lee's level, so they keep up with him all game. */
export function companyUnits(def: { units: UnitDef[] }, people: string[], critter: { id: string; name: string; look: string; level: number } | null, level: number): UnitDef[] {
  const taken = def.units.filter((u) => u.side === "ally").map((u) => u.at), out: UnitDef[] = [];
  const free = (spots: [number, number][]) => spots.find((p) => taken.every((t) => Math.hypot(t[0] - p[0], t[1] - p[1]) > 16));
  const place = (u: Omit<UnitDef, "at">, row: "front" | "back") => { const at = free(row === "front" ? FRONT : BACK) ?? free(row === "front" ? BACK : FRONT); if (!at) return; taken.push(at); out.push({ ...u, row, at }); };
  for (const id of people) {
    const r = RECRUIT[id]; if (!r || def.units.some((u) => u.id === id || u.cast === id)) continue;
    place({ id, name: r.short, look: r.look, side: "ally", row: r.row, hp: (r.row === "front" ? 44 : 34) + 3 * level, level, skills: r.skills }, r.row);
  }
  if (critter && !def.units.some((u) => u.id === critter.id)) place({ id: critter.id, name: critter.name, look: critter.look, side: "ally", row: "front", hp: 26 + 2 * critter.level, level: critter.level, kith: true, skills: ["pounce", "nip"] }, "front");
  return out;
}

/** A critter's battle figure: its own painting, or its kind's. */
export function critterLook(id: string, species: string): string {
  if (id === "gl-crab") return "glcrab";
  if (species === "glass-delver" || species === "mistwing") return species;
  return `reedcat:${species === "fen-wadeskin" ? "#6f8f5a" : "#9a7a5a"}`;
}

/** A recruit's attributes for leading a company: Lee's at his level, leaning to how they fight. */
export function recruitAttrs(id: string, level: number): Attrs {
  const a = { ...attrsAt("rhea", level) }, r = RECRUIT[id];
  if (r?.row === "front") { a.might += 4; a.grit += 4; a.wits = Math.max(1, a.wits - 3); }
  else { a.finesse += 3; a.nerve += 2; a.presence += 2; }
  return a;
}
