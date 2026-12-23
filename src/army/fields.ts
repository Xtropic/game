// The kingdom's army battles, each on its region's own ground (tools/godlee/battlefields.py writes the fields) and
// against whoever really holds it: the Armada, that region's bandits, or a land Lee has broken with.
import data from "../../data/godlee/battlefields.json";
import { verb } from "../edition/kingdom";
import type { ArmyDef, CompanyDef, Kind, PlanStep, Stratagem } from "./army";

interface Side { terrain: string[]; cross: [number, number][]; at: [number, number][]; }
export interface Field { type: string; look: string; tip: string; /** What the ground means when Lee is the one attacking. */ go: string; trick: Stratagem; bandits: { name: string; kind: Kind }[]; attack: Side; defend: Side; }
export const FIELDS = data as unknown as Record<string, Field>;
export type Holder = "armada" | "bandits" | "land";

/** The battle for a region: `base` gives our companies and the words that never change. */
export function regionBattle(region: { id: string; name: string }, attack: boolean, holder: Holder, level: number, base: ArmyDef, land = ""): ArmyDef {
  const f = FIELDS[region.id]; if (!f) return { ...base, name: `${attack ? "March on" : "Defend"} ${region.name}` };
  const side = attack ? f.attack : f.defend, solid = (x: number, y: number): boolean => "~#".includes(side.terrain[Math.floor(y)]?.[Math.floor(x)] ?? "#");
  const near = (x: number, y: number): [number, number] => { // the closest open ground to a spot
    for (let r = 0; r < 8; r++) for (const [dx, dy] of [[r, 0], [-r, 0], [0, -r], [0, r], [r, -1], [-r, -1], [r, 1], [-r, 1]]) if (!solid(x + dx, y + dy)) return [x + dx, y + dy];
    return [x, y];
  };
  const cast = (k: Kind): string => (k === "bow" ? "archer" : "warden");
  const them: { name: string; kind: Kind }[] = holder === "bandits" && attack && f.bandits.length ? f.bandits
    : holder === "land" && attack ? [{ name: `${land} spears`, kind: "pike" }, { name: `${land} slingers`, kind: "bow" }, { name: `${land} home guard`, kind: "foot" }, { name: `${land} neighbours`, kind: "foot" }]
    : attack ? [{ name: "Grey crossbows", kind: "bow" }, { name: "Grey pikes", kind: "pike" }, { name: "Grey crossbows", kind: "bow" }, { name: "Fort troopers", kind: "foot" }, { name: "Fort troopers", kind: "foot" }]
    : [{ name: "Armada troopers", kind: "foot" }, { name: "Armada troopers", kind: "foot" }, { name: "Grey pikes", kind: "pike" }, { name: "Grey crossbows", kind: "bow" }];
  const theirs: CompanyDef[] = them.map((c, i) => ({ id: `t${i}`, name: c.name, kind: c.kind, at: side.at[i], officer: cast(c.kind), level }));
  const [a, b] = [side.cross[0], side.cross[1] ?? side.cross[0]], last = theirs.length - 1;
  const plan: PlanStep[] = attack ? [
    { when: "contact", note: "They hold their ground. When you close, the ones at the back come round to help.", orders: theirs.slice(3).map((c, i) => ({ company: c.id, to: near(i ? 21 : 12, 14.5) })) },
    ...theirs.filter((c) => c.kind === "horse").slice(0, 1).map((c): PlanStep => ({ at: 16, note: `${c.name} swing round the side.`, orders: [{ company: c.id, via: b, to: near(b[0], 6.5) }] })),
  ] : [
    { at: 3, note: "They come by the crossings and make for the top; the crossbows follow.", orders: [{ company: "t0", via: a, to: near(14, 5) }, { company: "t1", via: b, to: near(18, 5) }, { company: "t2", via: a, to: near(15.5, 7) }, { company: `t${last}`, via: b, to: near(12, 9) }] },
    { when: "half", note: "When the attack stalls, the pikes push on.", orders: [{ company: "t2", to: near(15.5, 4.5) }] },
  ];
  const place = region.name.replace(/^The /, "the "); // in the middle of a sentence
  const who = holder === "bandits" ? them[0].name : holder === "land" ? `${land}'s home guard` : "The Armada";
  return {
    ...base, foe: holder, hard: attack ? (holder === "armada" ? 0.93 : 1.03) * (["lava", "terraces", "works", "snowpass", "icefield"].includes(f.type) ? 0.88 : 1) /* few crossings: whoever marches there is caught on them */ : f.type === "dunes" || f.type === "lava" ? 0.79 : 0.85, grace: 9 /* time for a slow player to give everybody an order */, grow: attack ? (holder === "armada" ? 0 : 0.08) : 0.07, ...(holder === "bandits" ? { foeName: "Bandits" } : holder === "land" ? { foeName: land } : {}), name: `${attack ? "March on" : "Defend"} ${place}`, look: f.look, tip: attack ? f.go : f.tip, terrain: side.terrain, theirs, plan, stratagems: [f.trick, ...base.stratagems],
    commander: { ...base.commander, name: holder === "bandits" ? "Their chief" : base.commander.name, level },
    intro: attack ? [`${who} ${/s$/.test(who) && holder === "bandits" ? "hold" : "holds"} ${place}. ${holder === "land" ? "They were Lee's friends once. Win when they've all fallen back." : base.intro[1]}`] : [`The Grey Armada has marched on ${place}. ${base.intro[1]}`],
    ...(attack ? { won: `${region.name} ${verb(region.name, "is", "are")} won`, lost: "Driven back to camp", wonNote: verb(region.name, "It's Lee's now.", "They're Lee's now."), lostNote: "Everyone gets back to camp. Try again." } : {}),
  };
}
