// God Lee's kingdom (Mathew 2026-12-21: "a simplified version of Total War ... not as labour intensive as the player
// still has quests to do"). The realms Lee has helped stand with the lighthouse and pay it a little coin each day. The
// Grey Armada holds forts beside them; now and then it marches from a fort on a realm next to it, with a warning of a
// few days (more with a better watchtower). Lee decides only three things, from the ledger's Kingdom page: which realms
// get walls, which friend garrisons where, and when to march on a fort. Marches and sieges settle themselves when they
// land (walls, the garrison's officer and the fort's strength decide), unless Lee chooses to lead the battle himself.
// Until the story ends, a town that loses is raided (coin and a wall), not captured.
// A day passes each time the story moves on (the same tick as the lighthouse works).
//
// Flags: kd.own.<id> = "lee" | "grey" (once it has changed hands), kd.wall.<id> 0..2, kd.garrison.<id> = recruit id,
// kd.march = "<from>><to>:<days left>", kd.day, kd.won.<fort id>.
import type { Attrs } from "../cast/attributes";
import type { Flags } from "../story/story";

export interface Realm {
  id: string; name: string;
  /** The land it is part of (Mathew 2026-12-21: "nations control lands and regions"; each land is split into regions): a land id, "armada", or "wild" for bandit country. */
  land: string;
  /** Lee's banner from this story stage on (its land's part is done); forts and wild regions never join by themselves. */
  from?: number;
  /** An Armada fort: how strong it is when it marches or is attacked. */
  fort?: number;
  /** Bandit country: how strong the bandits are, and who they are. */
  wild?: number; foe?: string;
  income: number;
  next: string[];
  blurb: string;
}

/** The lands that can stand with Lee under his banner, by id: their name. */
export const LANDS: Record<string, string> = { puddlebrook: "Puddlebrook", cloudspire: "Cloudspire", clanghammer: "Clanghammer", tidewhistle: "Tidewhistle", emberglen: "Emberglen", sunmarch: "Sunmarch", frostmoor: "Frostmoor" };
type R = Omit<Realm, "next">;
const LIST: R[] = [
  { id: "lighthouse", name: "The lighthouse", land: "lighthouse", from: 30, income: 0, blurb: "Home: Nan's ledger, the works, and everyone who has joined." },
  { id: "gull-point", name: "Gull Point", land: "wild", wild: 5, foe: "wreckers", income: 4, blurb: "A windy point where wreckers swing false lanterns to fool ships." },
  { id: "puddlebrook", name: "Puddlebrook", land: "puddlebrook", from: 1, income: 8, blurb: "Lee's home town, all flour carts and bunting." },
  { id: "greyford", name: "Greyford", land: "puddlebrook", from: 33, income: 6, blurb: "The little village Lee brought the colour back to." },
  { id: "bramble-downs", name: "Bramble Downs", land: "wild", wild: 6, foe: "the Bramble Gang (smugglers)", income: 5, blurb: "Gorse, hollow lanes and a gang of smugglers who think they own the place." },
  { id: "cloudspire", name: "Cloudspire", land: "cloudspire", from: 29, income: 10, blurb: "Terraces and tea above the clouds." },
  { id: "kite-meadow", name: "The Kite Meadow", land: "cloudspire", from: 29, income: 6, blurb: "Windy grass where Cloudspire flies its kites." },
  { id: "yak-pass", name: "Yak Pass", land: "wild", wild: 7, foe: "snow bandits", income: 5, blurb: "A high pass where snow bandits rob the tea carts. Cloudspire's yaks graze here in summer." },
  { id: "clanghammer", name: "Clanghammer", land: "clanghammer", from: 35, income: 12, blurb: "The cliff mill town and its great engine." },
  { id: "lower-works", name: "The Lower Works", land: "clanghammer", from: 35, income: 8, blurb: "Foundries and coal sheds under the cliff." },
  { id: "slag-hills", name: "The Slag Hills", land: "wild", wild: 8, foe: "scrap raiders", income: 6, blurb: "Heaps of old slag where scrap raiders strip anything metal." },
  { id: "tidewhistle", name: "Tidewhistle", land: "tidewhistle", from: 49, income: 12, blurb: "Stilt houses and the tide bell." },
  { id: "mangroves", name: "The Mangroves", land: "tidewhistle", from: 49, income: 7, blurb: "Tangled roots and quiet channels full of crabs." },
  { id: "wreck-reef", name: "Wreck Reef", land: "wild", wild: 9, foe: "pirates", income: 7, blurb: "A reef of old wrecks where pirates hide between raids." },
  { id: "emberglen", name: "Emberglen", land: "emberglen", from: 59, income: 14, blurb: "Hot springs and two chiefs who now share one." },
  { id: "fire-terraces", name: "The Fire Terraces", land: "emberglen", from: 59, income: 8, blurb: "Warm black steps where Emberglen grows its peppers." },
  { id: "ash-fields", name: "The Ash Fields", land: "wild", wild: 10, foe: "ash goblins (rude men in masks)", income: 7, blurb: "Grey ash and steam vents, and a band of masked troublemakers." },
  { id: "sunmarch", name: "Sunmarch", land: "sunmarch", from: 63, income: 14, blurb: "Desert, qanats and the night caravan." },
  { id: "qanat-wells", name: "The Qanat Wells", land: "sunmarch", from: 63, income: 8, blurb: "Cool tunnels that bring water under the sand." },
  { id: "red-dunes", name: "The Red Dunes", land: "wild", wild: 11, foe: "sand raiders", income: 8, blurb: "Rolling red sand where raiders wait for the caravan." },
  { id: "frostmoor", name: "Frostmoor", land: "frostmoor", from: 66, income: 16, blurb: "Gers, eagles and Grandmother Oyun's stories." },
  { id: "ice-gorge", name: "The Ice Gorge", land: "frostmoor", from: 66, income: 8, blurb: "A deep blue gorge of ice and echoes." },
  { id: "wolf-steppe", name: "The Wolf Steppe", land: "wild", wild: 12, foe: "wolf riders", income: 8, blurb: "Open steppe where wolf riders chase the herds." },
  { id: "grey-watch", name: "The Grey Watch", land: "armada", fort: 7, income: 8, blurb: "An Armada lookout dug into the pass above Clanghammer." },
  { id: "grey-harbour", name: "Grey Harbour", land: "armada", fort: 9, income: 10, blurb: "Where the Armada's ships tie up, a short sail from the lighthouse." },
  { id: "cinder-fort", name: "Cinder Fort", land: "armada", fort: 12, income: 10, blurb: "Black stone walls on a cooling lava field." },
  { id: "dune-fort", name: "Dune Fort", land: "armada", fort: 14, income: 12, blurb: "A fort half buried in sand, with very hot soldiers inside." },
  { id: "ice-fort", name: "Ice Fort", land: "armada", fort: 16, income: 12, blurb: "The Armada's last fort, out on the frozen steppe." },
];
/** Which regions touch (both ways). */
const EDGES = "lighthouse-puddlebrook lighthouse-greyford lighthouse-grey-harbour lighthouse-gull-point gull-point-cloudspire puddlebrook-greyford puddlebrook-cloudspire puddlebrook-bramble-downs greyford-bramble-downs bramble-downs-tidewhistle cloudspire-kite-meadow cloudspire-clanghammer cloudspire-grey-watch kite-meadow-yak-pass yak-pass-frostmoor clanghammer-grey-watch clanghammer-tidewhistle clanghammer-lower-works clanghammer-slag-hills slag-hills-frostmoor lower-works-emberglen tidewhistle-grey-harbour tidewhistle-emberglen tidewhistle-mangroves mangroves-wreck-reef wreck-reef-sunmarch emberglen-cinder-fort emberglen-sunmarch emberglen-fire-terraces fire-terraces-ash-fields ash-fields-cinder-fort sunmarch-dune-fort sunmarch-frostmoor sunmarch-qanat-wells qanat-wells-red-dunes red-dunes-dune-fort frostmoor-ice-fort frostmoor-ice-gorge ice-gorge-wolf-steppe wolf-steppe-ice-fort"
  .split(" ").map((e) => { const ids = LIST.map((r) => r.id).filter((id) => e.startsWith(id + "-") && LIST.some((q) => q.id === e.slice(id.length + 1))); return [ids[0], e.slice(ids[0].length + 1)]; });
export const REALMS: Realm[] = LIST.map((r) => ({ ...r, next: EDGES.flatMap(([a, b]) => (a === r.id ? [b] : b === r.id ? [a] : [])) }));
/** Where each region sits on Lee's map of Haloria (public-godlee/map/haloria.webp), as a share of its width and height. */
export const MAP_AT: Record<string, [number, number]> = {
  lighthouse: [0.196, 0.259], "gull-point": [0.13, 0.33], puddlebrook: [0.196, 0.715], greyford: [0.26, 0.63], "bramble-downs": [0.33, 0.62],
  cloudspire: [0.298, 0.353], "kite-meadow": [0.25, 0.43], "yak-pass": [0.36, 0.26], clanghammer: [0.483, 0.383], "lower-works": [0.53, 0.48], "slag-hills": [0.44, 0.3],
  tidewhistle: [0.492, 0.9], mangroves: [0.4, 0.82], "wreck-reef": [0.57, 0.93], emberglen: [0.762, 0.694], "fire-terraces": [0.7, 0.6], "ash-fields": [0.84, 0.76],
  sunmarch: [0.658, 0.82], "qanat-wells": [0.6, 0.75], "red-dunes": [0.75, 0.88], frostmoor: [0.533, 0.2], "ice-gorge": [0.47, 0.14], "wolf-steppe": [0.66, 0.13],
  "grey-watch": [0.39, 0.39], "grey-harbour": [0.233, 0.855], "cinder-fort": [0.8, 0.643], "dune-fort": [0.667, 0.87], "ice-fort": [0.61, 0.196],
};
export const REALM: Record<string, Realm> = Object.fromEntries(REALMS.map((r) => [r.id, r]));
/** A region's name in the middle of a sentence. */
/** The right word for a place's name: "Greyford is", but "the Red Dunes are". */
export const verb = (name: string, one: string, many: string): string => (/(Downs|Works|Hills|Mangroves|Terraces|Fields|Wells|Dunes)$/.test(name) ? many : one);
export const the = (id: string): string => REALM[id].name.replace(/^The /, "the ");
/** Who won't march on their own home, by land: a friend from there, and the company they lead. */
export const HOME_OF: Record<string, string[]> = { clanghammer: ["snooze", "founder", "nell", "tock"], emberglen: ["grimma", "bolli", "sigga"], sunmarch: ["azar", "shirin", "kaveh", "roya", "bahram", "nasrin"], cloudspire: ["tashi", "kiteboy", "herder", "lungten", "sonam", "tenzin", "yangchen", "lhamo"] };
/** Walls: their cost in coin, by level. */
export const WALL_COST = [0, 60, 150];
/** What a march on a fort costs (food and boots for the company). */
export const MARCH_COST = 30;

const stageNum = (f: Flags): number => Number(String(f.stage ?? "").slice(1)) || 0;
const num = (f: Flags, k: string): number => (typeof f[k] === "number" ? (f[k] as number) : 0);

/** The kingdom runs while Lee is at home in the story: from Nan's chair to Part 6, and after the Spire. */
export function kingdomOpen(f: Flags): boolean { const st = stageNum(f); return !!f["chair.nan"] && ((st >= 30 && st <= 70) || st >= 100); }

export type Owner = "lee" | "grey" | "wild" | "rival" | "far";
/** A land's regions are on Lee's banner from its stage on, unless Lee broke with it (kd.broken.<land>). */
const joined = (f: Flags, r: Realm): boolean => stageNum(f) >= (r.from ?? 999);
/**
 * Who holds a region now: "lee" (Lee's banner: his own and his allies'), "grey" (the Armada), "wild" (bandits), "rival"
 * (a land Lee broke with), or "far" (not reached yet: not on the map, not fought over).
 */
export function owner(f: Flags, id: string): Owner {
  const v = f[`kd.own.${id}`]; if (v === "lee" || v === "grey" || v === "wild") return v;
  const r = REALM[id]; if (!r) return "far";
  if (r.fort) return "grey";
  if (r.wild) return r.next.some((n) => !REALM[n].wild && !REALM[n].fort && joined(f, REALM[n])) ? "wild" : "far"; // bandit country shows once a land beside it is reached
  if (!joined(f, r)) return "far";
  return f[`kd.broken.${r.land}`] ? "rival" : "lee";
}
const beside = (f: Flags, id: string): boolean => REALM[id].next.some((n) => owner(f, n) === "lee");
/** A region Lee can march on: the Armada, bandits or a land he broke with holds it, and one of his regions is next to it. */
export const canAttack = (f: Flags, id: string): boolean => { const o = owner(f, id); return (o === "grey" || o === "wild" || (o === "rival" && stageNum(f) >= 110)) && beside(f, id); }; // a land Lee broke with (and never mended) can be invaded only after the main game
/** An ally's own region Lee could march on: only while the story has opened a rift with that land (kd.rift.<land>). */
export const canBetray = (f: Flags, id: string): boolean => { const r = REALM[id]; return owner(f, id) === "lee" && !f[`kd.own.${id}`] && !!LANDS[r.land] && !!f[`kd.rift.${r.land}`] && !f[`kd.broken.${r.land}`]; };
/** Who it is Lee would be fighting there. */
export const heldBy = (f: Flags, id: string): string => { const o = owner(f, id), r = REALM[id]; return o === "grey" ? "the Armada" : o === "wild" ? r.foe ?? "bandits" : o === "rival" || canBetray(f, id) ? LANDS[r.land] ?? r.name : "Lee"; };
export const wallOf = (f: Flags, id: string): number => num(f, `kd.wall.${id}`);
export const garrisonOf = (f: Flags, id: string): string | undefined => (typeof f[`kd.garrison.${id}`] === "string" && f[`kd.garrison.${id}`] ? (f[`kd.garrison.${id}`] as string) : undefined);

/** The Armada marches no more from the camp on the night before the Spire. What it took before can still be won back.
 *  Nor from Kade's fall to Nan's "the sky's been empty for days" (g67 to g69): sad scenes, and she has to be right.
 *  Nor while Nan learns about her son (g57): "Cloudspire was raided!" covered the scene.
 *  Nor on visiting day (g70): the Kingdom page is open then, but nothing may spoil the family's day. */
export const warOver = (f: Flags): boolean => stageNum(f) >= 100 || (stageNum(f) >= 67 && stageNum(f) <= 70) || stageNum(f) === 57;

export interface March { from: string; to: string; left: number; }
export function marchOf(f: Flags): March | undefined {
  if (warOver(f)) return undefined; // a march already on the road in an old save, too
  const v = f["kd.march"]; if (typeof v !== "string" || !v) return undefined;
  const m = /^(.+)>(.+):(\d+)$/.exec(v); return m ? { from: m[1], to: m[2], left: Number(m[3]) } : undefined;
}

/** How hard an officer holds or takes a place: grit, nerve and wits matter most. */
export const officerPower = (a: Attrs | undefined): number => (a ? (a.grit * 0.4 + a.nerve * 0.35 + a.wits * 0.25) / 2.5 : 0);
/** The defence of one of Lee's realms: home guard, walls and the garrison's officer. */
export function defence(f: Flags, id: string, officer?: Attrs): number { return 4 + 4 * wallOf(f, id) + officerPower(officer) + (id === "lighthouse" ? 3 : 0) + (f["have.tr-basalt"] ? 2 : 0); }
/** How strong the Armada is at a fort or a lost realm. It grows slowly as the days go by. */
export function strength(f: Flags, id: string): number { const r = REALM[id]; return r.fort ? r.fort + Math.floor(num(f, "kd.day") / 6) : r.wild && owner(f, id) === "wild" ? r.wild : 8 + Math.floor(num(f, "kd.day") / 6) + (r.from ? Math.floor(r.from / 12) : 0); }

/** How much holding a region Lee took needs (walls and a guard): bandit country settles fast; a region another land held for years may revolt. It eases as the days go by. */
export function need(f: Flags, id: string): number {
  const was = f[`kd.was.${id}`]; if (typeof was !== "string" || !was /* given back when Lee made amends */ || (was === "grey" && !REALM[id]?.fort && !REALM[id]?.wild)) return 0; // a friend's own town won back from the Armada is glad to be free: it never rises up
  const base = was === "wild" ? 3 : was === "grey" ? 5 : 9, held = num(f, "kd.day") - num(f, `kd.taken.${id}`);
  return Math.max(0, base - Math.floor(held / 8));
}
/** What Lee has holding a region: walls and the guard's officer. */
export const hold = (f: Flags, id: string, officer?: Attrs): number => 4 * wallOf(f, id) + officerPower(officer);
/** The chance a side with `a` beats one with `b` (each adds a roll of up to 6). */
export function odds(a: number, b: number): number {
  let win = 0; for (let x = 0; x < 6; x++) for (let y = 0; y < 6; y++) if (a + x >= b + y) win++;
  return win / 36;
}

/** News he must not miss stays on the Kingdom page as well. */
const news = (f: Flags, line: string): string => { f["kd.lastNews"] = line; return line; };
export interface DayOut { coin: number; lines: string[]; /** A siege has landed and Lee may lead it (the realm under attack). */ siege?: string; }
/**
 * A day in the kingdom: Lee's realms pay their coin, a march on the road comes nearer (and lands when it arrives), or
 * the Armada may set out on a new one. `officer` gives a garrison officer's attributes; `rng` rolls.
 */
export function kingdomDay(f: Flags, coin: number, officer: (id: string) => Attrs | undefined, tower: number, rng: () => number, idle = false): DayOut {
  const lines: string[] = [];
  f["kd.day"] = num(f, "kd.day") + 1;
  const mine = REALMS.filter((r) => owner(f, r.id) === "lee");
  const income = idle ? 0 : Math.round(mine.reduce((n, r) => n + r.income, 0) * (f["have.tr-lamp"] ? 1.25 : 1));
  if (income) { coin += income; if (stageNum(f) < 100 || stageNum(f) >= 110) lines.push(`Lee's regions send ${income} coin.`); } // paid without a word during the last big scenes
  // regions Lee took must be held: too few walls and no strong guard, and their people grumble, then rise up
  const cross: string[] = []; let louder = false; // one line for all of them, so none is left out of the day's news
  for (const r of mine) {
    const nd = need(f, r.id); if (!nd || (warOver(f) && stageNum(f) < 110)) continue; // nobody rises up in the middle of the party
    if (hold(f, r.id, officer(r.id)) >= nd) { delete f[`kd.unrest.${r.id}`]; continue; }
    const u = num(f, `kd.unrest.${r.id}`) + 1;
    if (u < 3) { f[`kd.unrest.${r.id}`] = u; cross.push(r.name); louder ||= u === 2; continue; }
    const was = f[`kd.was.${r.id}`];
    if (was === "rival") delete f[`kd.own.${r.id}`]; else f[`kd.own.${r.id}`] = was === "grey" ? "grey" : "wild";
    for (const k of ["wall", "garrison", "was", "taken", "unrest"]) delete f[`kd.${k}.${r.id}`];
    lines.push(news(f, `${r.name} ${verb(r.name, "has", "have")} risen up and thrown out Lee's guard! ${verb(r.name, "It belongs", "They belong")} to ${heldBy(f, r.id)} again.`));
  }
  if (cross.length) {
    const one = cross.length === 1, v = (a: string, b: string): string => (one ? verb(cross[0], a, b) : b);
    lines.push(`${one ? cross[0] : `${cross.slice(0, -1).join(", ")} and ${cross[cross.length - 1]}`} ${v("grumbles", "grumble")}${louder ? " louder" : ""}: ${v("it needs", "they need")} stronger walls or a better friend on guard, or ${v("it", "they")} will rise up. (Ledger: Kingdom)`);
  }
  if (warOver(f)) { f["kd.march"] = ""; return { coin, lines }; }
  const m = marchOf(f);
  if (m) {
    if (owner(f, m.to) !== "lee" || owner(f, m.from) !== "grey") { f["kd.march"] = ""; return { coin, lines }; }
    if (m.left > 1) { f["kd.march"] = `${m.from}>${m.to}:${m.left - 1}`; lines.push(`The Armada from ${the(m.from)} is ${m.left - 1} day${m.left - 1 === 1 ? "" : "s"} from ${the(m.to)}.`); return { coin, lines }; }
    const purse = { coin }; lines.push(news(f, siegeResult(f, m, officer, rng, purse)));
    return { coin: purse.coin, lines };
  }
  // the Armada sets out from a fort next to one of Lee's realms, against the weakest realm it can reach
  // (never Puddlebrook, where Lee's from, and never while it already holds two of his friends' regions: a player who leaves the ledger alone doesn't lose the lot)
  const lost = REALMS.filter((r) => !r.fort && !r.wild && owner(f, r.id) === "grey").length;
  const ready = !!f["tut.drill"] || stageNum(f) >= 37; // no marches till Snooze has shown him how an army battle works
  const targets = lost >= 2 || !ready ? [] : REALMS.filter((r) => owner(f, r.id) === "grey").flatMap((g) => g.next.filter((n) => owner(f, n) === "lee" && n !== "puddlebrook").map((to) => ({ from: g.id, to })));
  if (targets.length && rng() < 0.3) {
    // the weakest place it can reach, or any one of them where several are as weak
    const weak = (t: { to: string }): number => defence(f, t.to, officer(t.to)), least = Math.min(...targets.map(weak)), open = targets.filter((t) => weak(t) < least + 1);
    const t = open[Math.min(open.length - 1, Math.floor(rng() * open.length))], warn = 2 + Math.min(4, tower); // watchtower levels, plus one for the compass
    f["kd.march"] = `${t.from}>${t.to}:${warn}`;
    lines.push(`Scouts: the Armada is marching from ${the(t.from)} on ${the(t.to)}. It arrives in ${warn} days. (Ledger: Kingdom)`);
  }
  return { coin, lines };
}

/**
 * The story's own towns (and the lighthouse, always) can't be captured while the story runs: people live, meet and feast
 * in them, and nobody there would know (story audit, round 3). Losing still costs: see raided(). Bandit country, forts and,
 * after the ending, towns can be taken.
 */
export const holdsFast = (f: Flags, id: string): boolean => id === "lighthouse" || (stageNum(f) < 110 && !REALM[id].wild && !REALM[id].fort);
/** A lost defence at a place that holds fast: up to a quarter of Lee's coin (never more than 60) and one level of wall. */
function raided(f: Flags, id: string, purse: { coin: number }): string {
  const took = Math.min(60, Math.floor(purse.coin / 4)), wall = wallOf(f, id);
  purse.coin -= took; if (wall) f[`kd.wall.${id}`] = wall - 1;
  const lost = [took ? `carried off ${took} coin` : "", wall ? "pulled down a wall" : ""].filter(Boolean).join(" and ") || "found no coin to take";
  return `${REALM[id].name} ${verb(REALM[id].name, "was", "were")} raided! The Armada broke in and ${lost} before everyone drove them off. ${wall ? "Build the wall again" : "Build a wall"}, or put a stronger friend on guard.`;
}
/** Towns the Armada captured in a save from before that rule go back to Lee, once. */
export function townsBack(f: Flags): void {
  if (f["kd.townsBack"]) return; f["kd.townsBack"] = true;
  for (const r of REALMS) if (!r.wild && !r.fort) {
    if (f[`kd.own.${r.id}`] === "grey") { if (f[`kd.broken.${r.land}`]) f[`kd.own.${r.id}`] = "lee"; else delete f[`kd.own.${r.id}`]; }
    if (f[`kd.was.${r.id}`] === "grey") for (const k of ["was", "taken", "unrest"]) delete f[`kd.${k}.${r.id}`]; // won back already: it has no reason to rise up
  }
}

/** A march arrives and the realm's defenders meet it, without Lee. Returns what happened; a raid takes its coin from `purse`. */
export function siegeResult(f: Flags, m: March, officer: (id: string) => Attrs | undefined, rng: () => number, purse: { coin: number }): string {
  f["kd.march"] = "";
  const d = defence(f, m.to, officer(m.to)) + rng() * 6, a = strength(f, m.from) + rng() * 6; // the sunken atlas helps only attacks
  if (d >= a) return `${REALM[m.to].name} held! The Armada from ${the(m.from)} gave up and went home.`;
  if (holdsFast(f, m.to)) return raided(f, m.to, purse);
  f[`kd.own.${m.to}`] = "grey"; f[`kd.wall.${m.to}`] = 0; delete f[`kd.garrison.${m.to}`]; delete f[`kd.was.${m.to}`];
  return `${REALM[m.to].name} ${verb(REALM[m.to].name, "has fallen to the Armada. March on it to win it back.", "have fallen to the Armada. March on them to win them back.")}`;
}

/** Lee leads the battle himself: the result of the army battle decides it. */
export function siegeFought(f: Flags, m: March, won: boolean, purse: { coin: number }): string {
  f["kd.march"] = "";
  if (won) return `${REALM[m.to].name} held, with Lee leading the defence! The Armada from ${the(m.from)} runs for home.`;
  if (holdsFast(f, m.to)) return raided(f, m.to, purse);
  f[`kd.own.${m.to}`] = "grey"; f[`kd.wall.${m.to}`] = 0; delete f[`kd.garrison.${m.to}`]; delete f[`kd.was.${m.to}`];
  return `${REALM[m.to].name} ${verb(REALM[m.to].name, "has fallen to the Armada. March on it to win it back.", "have fallen to the Armada. March on them to win them back.")}`;
}

/** Lee marches on a region: an Armada fort, bandit country, a land he broke with, or (in a rift) an ally. `won` from an army battle Lee led, or a roll when a friend leads. */
export function attackResult(f: Flags, id: string, won: boolean, sent = false): { coin: number; line: string } {
  const r = REALM[id], o = owner(f, id), betray = canBetray(f, id);
  if (betray) { f[`kd.broken.${r.land}`] = true; delete f[`kd.rift.${r.land}`]; } // marching on a friend breaks the alliance, win or lose
  const broke = betray ? ` ${LANDS[r.land]} will not stand with Lee now.` : "";
  if (!won) return { coin: 0, line: `The attack on ${the(id)} failed. Everyone gets home safely.${broke}${betray ? "" : " Try again: lead it yourself, or send a stronger friend."}` };
  f[`kd.own.${id}`] = "lee"; f[`kd.was.${id}`] = betray ? "rival" : o; f[`kd.taken.${id}`] = num(f, "kd.day"); delete f[`kd.unrest.${id}`];
  const first = !f[`kd.won.${id}`]; f[`kd.won.${id}`] = true;
  const coin = Math.round((first ? 40 + 10 * (r.fort ?? r.wild ?? 4) : 20) * (sent ? 0.5 : 1)); // a friend sent alone brings back half of what Lee would have found
  const keep = !need(f, id) ? "" : ` Now hold it: walls and a friend on guard, or it may rise up against Lee.`;
  if (o === "wild") return { coin, line: `${r.name} ${verb(r.name, "is", "are")} cleared of ${r.foe ?? "bandits"}! ${coin} coin from their hideout.${keep}` };
  if (o === "grey") return { coin, line: `${r.name} ${verb(r.name, "is", "are")} free! ${first ? `The Armada left its war chest behind: ${coin} coin.` : `${coin} coin from the stores they left.`} ${verb(r.name, "It sends", "They send")} coin each day now.${keep}` };
  return { coin, line: `${r.name} ${verb(r.name, "is", "are")} Lee's now, but ${verb(r.name, "its", "their")} people have run things their own way for a very long time. It will take strong walls and a good guard to keep ${verb(r.name, "it", "them")}.${broke}` };
}
/** The chance a friend leading the march takes a place (without Lee). */
export const attackOdds = (f: Flags, id: string, officer?: Attrs): number => odds(2 + officerPower(officer) + (f["have.tr-atlas"] ? 1 : 0), strength(f, id));

/** The final battle's company for each land that can stand with Lee (data/army/battles.json gl-spire). */
const SPIRE_CO: Record<string, string> = { clang: "clanghammer", ember: "emberglen", tide: "tidewhistle", frost: "frostmoor", sun: "sunmarch", cloud: "cloudspire" };
/**
 * The last battle gets harder for every alliance Lee broke and never mended (Mathew 2026-12-21: "achieving a successful
 * ending becomes more difficult the more nations you lose"): that land's company stays home, and the Gloam's army
 * fights a level harder for each one.
 */
export function spireArmy<D extends { hard?: number; ours: { id: string }[]; theirs: { level?: number }[] }>(def: D, f: Flags): D {
  const lost = Object.values(SPIRE_CO).filter((l) => f[`kd.broken.${l}`]).length;
  if (!lost) return def;
  const ours = def.ours.filter((c) => !(SPIRE_CO[c.id] && f[`kd.broken.${SPIRE_CO[c.id]}`])), few = Math.min(1, ours.length / 8) ** 0.76; // a small side is hard enough to win with: never hopeless
  return { ...def, hard: (def.hard ?? 1) * (1 + 0.16 * lost) * few /* the foe is already cut to match a smaller side (evenUp), so this has to more than make up for it */, ours, theirs: def.theirs.map((c) => ({ ...c, level: (c.level ?? 6) + lost })) };
}
