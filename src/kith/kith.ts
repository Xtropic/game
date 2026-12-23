// Kith: species, growth, breeding. Pure data and functions; the pens, fairs and battle screens use these.
// Kith share people's seven attributes (for kith, heart is loyalty and bond, presence is bearing), so the same
// battle, army and check formulas in src/cast/attributes.ts work for both.
import data from "../../data/kith/species.json";
import { GODLEE } from "../edition/edition";
import raising from "../../data/kith/upbringing.json";
import world from "../../data/kith/regions.json";
import lore from "../../data/godlee/lore.json";
import { ATTRS, type Attrs } from "../cast/attributes";

export type Kind = "base" | "regional" | "hybrid" | "unseen" | "legend" | "heir" | "mix";
export interface Family { name: string; field: string; army: string; growth: number[]; moves: string[]; look?: string; }
export interface Recipe { parents: [string, string]; needs: string[]; hint: string; }
/** `region` is where a base or regional species lives wild (regions.json); a regional form lives nowhere else. */
export interface Species {
  id: string; name: string; family?: string; kind: Kind; home?: string; region?: string; look?: string; parents?: [string, string]; recipe?: Recipe; moves: string[];
  /** Legends only: the one creature every player meets, fixed. `lair` is the region it lives in. */
  potential?: number[]; level?: number; temperament?: Temperament; traits?: string[]; lair?: string;
  heir?: { species: string; quest: string; needs: string };
}
export type Temperament = "bold" | "gentle" | "stubborn" | "skittish" | "proud" | "curious" | "steady"; // steady: God Lee's story critters only

export const FAMILIES = data.families as Record<string, Family>;
export const SPECIES: Record<string, Species> = Object.fromEntries((data.species as Species[]).map((s) => [s.id, s]));
export const TRAITS = data.traits as Record<string, string>;
// ---- God Lee's secret critters (data/godlee/lore.json, tools/godlee/lore.py SECRETS) -------------------------
// Only breeding makes them: the right two parents, the right circumstances, and even then only now and then.
export interface Secret { id: string; name: string; family: string; parents: [string, string]; needs: string[]; chance: number; coat: string; lore: string; hint: string; }
export const SECRETS = (GODLEE ? (lore as unknown as { secrets: Secret[] }).secrets : []) as Secret[];
for (const x of SECRETS) SPECIES[x.id] = { id: x.id, name: x.name, family: x.family, kind: "unseen", moves: [...(Object.values(SPECIES).find((y) => y.family === x.family && y.kind === "base")?.moves ?? [])], look: x.lore };
/** God Lee: the story's own named critters (Puff, Starwing...). A baby of one is stronger and gets a rare gift (Mathew 21 Dec). */
const STORY_IDS = new Set(Object.keys((lore as unknown as { named: Record<string, string> }).named));
export const STORY_PASS = 0.8;
/** God Lee's rare gifts: traits that really change a critter (kithAttrs), each named on its card (GIFT_WORDS). */
export const GIFTS = ["deep-chest", "bright-eyed", "big-voice", "heavy-frame"];
export const GIFT_WORDS: Record<string, string> = { "deep-chest": "Deep chest (+2 grit)", "bright-eyed": "Bright eyes (+2 wits)", "big-voice": "Big voice (+2 presence)", "heavy-frame": "Heavy frame (+2 might and grit, -2 finesse)" };
/** How much of their training parents pass on: two parents trained as far as their stars allow add this many stars. */
export const TRAIN_PASS = 0.8;

// God Lee: the bred glimmer x puffwing is the Wishwing, so the finale's Starwing stays one of a kind
if (GODLEE && SPECIES.starwing) SPECIES.starwing = { ...SPECIES.starwing, name: "Wishwing" };
export const TEMPERAMENTS = data.temperaments as Temperament[];
export const STRAINS = data.strains as string[];
export const MAX_KITH_LEVEL = 50;

/** One kith the player owns. */
export interface Kith {
  id: string; name: string; species: string;
  level: number; xp: number;
  /** Potential for each attribute, 1 to 5 stars, in ATTRS order. Bred lines improve it over generations. */
  potential: number[];
  /** Extra points from drills at Thornwick, in ATTRS order, capped by potential. */
  trained: number[];
  traits: string[]; moves: string[]; temperament: Temperament; strain: string;
  /** 0..100 with its partner. */
  bond: number;
  /** Carries the bone sickness without showing it. */
  carrier?: boolean;
  /** Wearing a wild lull: calmer, dulled. */
  lull?: boolean;
  generation: number;
  /** How it has been raised lately (feed, work, pen, battles, handler), in ATTRS order. See upbringing.ts. */
  habits?: number[];
  /** Points its upbringing has added or taken away, in ATTRS order; whole points count. Capped by potential. */
  shaped?: number[];
  /** Coat genes, two of each (one from each parent); the more dominant one shows. Missing: plain, its strain. */
  coat?: Coat;
  /** Its parents' species, which a throwback foal can return to. */
  lineage?: string[];
  /** Generations bred same-species back to back: a pure line. */
  line?: number;
  /** A legend that has sired its one heir. */
  sired?: boolean;
  /** The legend whose blood it carries: a legend's heir, or a foal of an heir. */
  blood?: string;
  /** 0..100: drills and hard work tire it, rest brings it back (training.ts). Missing: fresh. */
  energy?: number;
  /** 0..100: how it feels in itself; low spirits shrink what drills teach (training.ts). Missing: content. */
  spirits?: number;
}

// ---- Coats: colour and pattern genes ---------------------------------------------------------------------
// Each kith carries two colour genes and two pattern genes. Earlier entries in regions.json's lists are more
// dominant, so two grey parents can hide cream between them and throw a cream foal. Regions add colours of
// their own: wild kith caught there carry them.

export interface Coat { colour: [string, string]; pattern: [string, string]; }
export const COLOURS = world.colours as string[];
export const PATTERNS = world.patterns as string[];
const dominant = (list: string[], [a, b]: [string, string]): string => (list.indexOf(a) <= list.indexOf(b) ? a : b);
export const coatOf = (k: Kith): Coat => k.coat ?? { colour: [k.strain, k.strain], pattern: ["plain", "plain"] };
/** What shows: the dominant colour and pattern. */
export const shownCoat = (c: Coat): { colour: string; pattern: string } => ({ colour: dominant(COLOURS, c.colour), pattern: dominant(PATTERNS, c.pattern) });

/** The families a species belongs to (two for a hybrid). */
// ---- Mixes (God Lee): new kinds bred from critters that were bred themselves ----------------------------------
/** Breeding makes mixes (switched on by God Lee). */
export let MIXES = GODLEE;
export const allowMixes = (on: boolean): void => { MIXES = on; };
const SYL: Record<string, [string, string]> = { reedcat: ["Thorn", "pup"], wadeskin: ["Pond", "hopper"], mistwing: ["Puff", "wing"], loftbuck: ["Crag", "goat"], delver: ["Click", "beetle"],
  brineback: ["Shell", "crab"], hearthling: ["Ember", "paws"], strider: ["Dune", "strider"], bellower: ["Boom", "ox"], gloamer: ["Glim", "moth"], treeloper: ["Root", "loper"], ironback: ["Iron", "back"] };
const MIX_WORD: Record<string, string> = { reedcat: "Spiky", wadeskin: "Webbed", mistwing: "Winged", loftbuck: "Horned", delver: "Digging", brineback: "Shelled",
  hearthling: "Toasty", strider: "Leggy", bellower: "Booming", gloamer: "Glowing", treeloper: "Swinging", ironback: "Plated" };
const cap1 = (w: string): string => w[0].toUpperCase() + w.slice(1);
/** The mix of these families (made once, then kept): a new kind with its own name, moves from each family, and growth from all. */
export function mixFor(families: string[]): Species {
  const fams = [...new Set(families)].filter((f) => FAMILIES[f]).sort(), id = `mix-${fams.join("-")}`;
  if (SPECIES[id]) return SPECIES[id];
  // the first family gives the front of the name and the last the end ("Ironloper"); each family between adds a word
  // in front ("Spiky Leggy Ironloper"), so every set of families has its own short, readable name
  const syl = fams.map((f) => SYL[f] ?? [f.slice(0, 4), f.slice(-3)]);
  const words = fams.slice(1, -1).map((f) => MIX_WORD[f] ?? cap1(f)); // five or more families: "Mega" and the first two words
  const name = [...(words.length > 2 ? ["Mega", ...words.slice(0, 2)] : words), (syl[0][0] + syl[syl.length - 1][1]).replace(/(.)\1\1/g, "$1$1")].join(" "); // "Shellloper" -> "Shelloper"
  const moves = [...new Set(fams.flatMap((f) => Object.values(SPECIES).find((x) => x.family === f && x.kind === "base")?.moves.slice(0, 2) ?? []))];
  return (SPECIES[id] = { id, name, kind: "mix", parents: fams as [string, string], moves, look: `A ${name.toLowerCase()}: part ${fams.join(", part ")}.` });
}
/** A saved critter of a mix kind: make sure its kind exists again after loading. */
export function ensureSpecies(id: string): void { if (!SPECIES[id] && id.startsWith("mix-")) mixFor(id.slice(4).split("-")); }

export function familiesOf(id: string): string[] {
  ensureSpecies(id);
  const s = SPECIES[id]; if (!s) throw new Error(`no kith species ${id}`);
  if (s.family) return [s.family];
  return (s.parents ?? []).map((f) => f);
}

/** Growth per level for a species: its family's (the average of both for a hybrid). */
export function growthOf(id: string): number[] {
  const fams = familiesOf(id).map((f) => FAMILIES[f].growth);
  const kindBoost = { legend: 1.25, heir: 1.15, unseen: 1.12, regional: 1.06, hybrid: 1.05, mix: 1.08, base: 1 }[SPECIES[id].kind];
  return ATTRS.map((_, i) => (fams.reduce((n, g) => n + g[i], 0) / fams.length) * kindBoost);
}

export type Stage = "foal" | "yearling" | "adult" | "elder";
export const stageOf = (level: number): Stage => (level < 10 ? "foal" : level < 20 ? "yearling" : level < 40 ? "adult" : "elder");

/** Attributes at the kith's level: growth scaled by potential (3 stars = species normal), plus training. */
export function kithAttrs(k: Kith): Attrs {
  const g = growthOf(k.species), stage = stageOf(k.level), out = {} as Attrs;
  ATTRS.forEach((a, i) => {
    let v = 4 + Math.floor(g[i] * (0.7 + 0.1 * k.potential[i]) * (k.level - 1) + 1e-9) + (k.trained[i] ?? 0) + Math.trunc((k.shaped?.[i] ?? 0) + 1e-9);
    if (stage === "elder") v += a === "wits" || a === "heart" ? Math.floor((k.level - 39) / 3) : a === "might" || a === "finesse" ? -Math.floor((k.level - 39) / 4) : 0;
    if (k.traits.includes("heavy-frame")) v += a === "might" || a === "grit" ? 2 : a === "finesse" ? -2 : 0;
    if (k.traits.includes("deep-chest") && a === "grit") v += 2;
    if (k.traits.includes("bright-eyed") && a === "wits") v += 2;
    if (k.traits.includes("big-voice") && a === "presence") v += 2;
    if (k.lull) v += a === "nerve" ? 2 : a === "heart" ? 0 : -2; // a wild lull: calm and dull
    out[a] = Math.max(1, v);
  });
  return out;
}

/** What the kith would be at its level if nobody had steered or drilled it: the baseline its looks change from. */
export const kithBaseline = (k: Kith): Attrs => kithAttrs({ ...k, shaped: undefined, trained: ATTRS.map(() => 0), lull: false });

/** Grit a critter has gained from drills and upbringing beyond its kind's normal: God Lee gives 2 health for each point. */
export const raisedGrit = (k: Kith): number => Math.max(0, kithAttrs(k).grit - kithBaseline(k).grit);

/** Training cap for an attribute: more stars, more room to train. */
export const trainCap = (stars: number): number => 2 + stars * 2;

/** How far upbringing can push an attribute: up to this many points, and down to SHAPE_FLOOR. */
export const shapeCap = (stars: number): number => 2 + stars * 2;
export const SHAPE_FLOOR = -4;
const R = raising as unknown as { shapePerLevel: number; decay: number; temperamentBias: Record<string, number[]> };

/**
 * One level of growth following the kith's habits: a share of growth goes where its upbringing pulls, a
 * little is taken from what it pulls against, then the habits fade so recent life matters most.
 * An unsteered kith (no habits) grows exactly as its species and potential say.
 */
export function shapeLevel(k: Kith): void {
  const h = (k.habits ?? ATTRS.map(() => 0)).map((x, i) => x + (R.temperamentBias[k.temperament]?.[i] ?? 0));
  const pos = h.map((x) => Math.max(0, x)), neg = h.map((x) => Math.max(0, -x));
  const sp = pos.reduce((a, b) => a + b, 0), sn = neg.reduce((a, b) => a + b, 0);
  const shaped = k.shaped ?? ATTRS.map(() => 0);
  if (sp + sn > 0.5) ATTRS.forEach((_, i) => {
    const d = R.shapePerLevel * (pos[i] / (sp || 1)) - 0.5 * R.shapePerLevel * (neg[i] / (sp + sn));
    shaped[i] = Math.max(SHAPE_FLOOR, Math.min(shapeCap(k.potential[i]), shaped[i] + d));
  });
  k.shaped = shaped;
  if (k.habits) k.habits = k.habits.map((x) => x * R.decay);
}

export const kithXpToNext = (level: number): number => 30 + 15 * level;
export function addKithXp(k: Kith, amount: number): number[] {
  const levels: number[] = []; k.xp += Math.max(0, Math.round(amount));
  while (k.level < MAX_KITH_LEVEL && k.xp >= kithXpToNext(k.level)) { k.xp -= kithXpToNext(k.level); k.level++; shapeLevel(k); levels.push(k.level); }
  if (k.level >= MAX_KITH_LEVEL) k.xp = 0;
  return levels;
}

/** Moves a species learns by level: one every 6 levels from 1. */
export const movesAt = (species: string, level: number): string[] => SPECIES[species].moves.filter((_, i) => level >= 1 + i * 6);

// ---- Breeding ---------------------------------------------------------------------------------------------

export interface BreedContext {
  rng: () => number;
  place?: string; // "thornwick", "hatchery", "osk", "greenling-caves"...
  season?: "spring" | "summer" | "autumn" | "winter";
  moonlit?: boolean;
  /** The breeder sang to the pair (Rhea's foal song). */
  song?: boolean;
  items?: string[];
  /** Thornwick's breeding wing level, 0..3: more stars and traits pass on. */
  wing?: number;
  /** God Lee: how far Lee's light has grown (some secret critters need it). */
  light?: number;
}

export interface Foal {
  species: string; potential: number[]; traits: string[]; moves: string[]; temperament: Temperament; strain: string; carrier: boolean; sport: boolean; unseen: boolean; generation: number;
  coat: Coat; lineage: string[];
  /** Born a regional form because it was bred in that region. */
  form: boolean;
  /** Took after a grandparent's species instead of either parent's. */
  throwback: boolean;
  /** Both parents the same species for generations: the line breeds true and potential rises. */
  trueBred: boolean;
  line: number;
  /** The legend whose blood it carries. */
  blood?: string;
}

interface Region { name: string; kind: string; biome: string; roaming: string[]; colours: string[]; breed: { attr?: string; trait?: string; clean?: boolean; lullScarred?: boolean; note: string }; }
export const REGIONS = world.regions as Record<string, Region>;
export const RULES = world.rules;
/** Species living wild in a region: its natives (found nowhere else if regional) and the kinds that roam there. */
export const nativesOf = (region: string): string[] => Object.values(SPECIES).filter((s) => s.region === region).map((s) => s.id);
export const wildIn = (region: string): string[] => [...new Set([...nativesOf(region), ...(REGIONS[region]?.roaming ?? [])])];
/** The regional forms of a family that a region can give. */
export const formsIn = (family: string, region: string): string[] => Object.values(SPECIES).filter((s) => s.kind === "regional" && s.family === family && s.region === region).map((s) => s.id);

const pick = <T>(rng: () => number, xs: T[]): T => xs[Math.floor(rng() * xs.length) % xs.length];
const both = (a: string, b: string, x: string, y: string): boolean => (a === x && b === y) || (a === y && b === x);
/** Matches a recipe parent: a species id or, for a hybrid recipe, a family id. */
const isOf = (species: string, want: string): boolean => species === want || (SPECIES[species]?.family === want && !SPECIES[want]);

/** Which families can cross, and the hybrid each pair makes. */
export function hybridFor(famA: string, famB: string): string | undefined {
  return Object.values(SPECIES).find((s) => s.kind === "hybrid" && s.parents && both(famA, famB, s.parents[0], s.parents[1]))?.id;
}

/** Whether a pair can breed, and why not. */
export function canBreed(a: Kith, b: Kith): { ok: boolean; why?: string } {
  if (a.id === b.id) return { ok: false, why: "A kith can't breed with itself." };
  if (GODLEE ? a.level < 8 || b.level < 8 : stageOf(a.level) === "foal" || stageOf(a.level) === "yearling" || stageOf(b.level) === "foal" || stageOf(b.level) === "yearling") return { ok: false, why: GODLEE ? "Both need to be level 8 or more." : "Both need to be grown." }; // God Lee: critters grow up faster
  if (SPECIES[a.species].kind === "legend" || SPECIES[b.species].kind === "legend") return { ok: false, why: GODLEE ? "Legends are one of a kind, so they don't have babies." : "A legend only ever sires one heir, and only after its quest." };
  // any two families will cross: every pair of families has its hybrid, and a hybrid crossed with a third family
  // gives a hybrid of that family and one of its own
  return { ok: true };
}

/** The new kind a cross between families gives, when the two share no family: a hybrid of one family from each
 *  side (a hybrid parent passes on one of its two). Undefined when they share a family. */
export function crossFor(a: string, b: string, rng: () => number = Math.random): string | undefined {
  const fa = familiesOf(a), fb = familiesOf(b);
  if (fa.some((f) => fb.includes(f))) return undefined;
  const opts = fa.flatMap((x) => fb.map((y) => hybridFor(x, y))).filter((x): x is string => !!x);
  return opts.length ? opts[Math.floor(rng() * opts.length)] : undefined;
}

function meetsNeed(need: string, a: Kith, b: Kith, ctx: BreedContext): boolean {
  const [k, v] = need.split(":");
  switch (k) {
    case "moonlit": return !!ctx.moonlit;
    case "song": return !!ctx.song || ctx.place === "vael"; // the Spire Folk sing to every pairing
    case "elders": return stageOf(a.level) === "elder" && stageOf(b.level) === "elder";
    case "trait": return a.traits.includes(v) || b.traits.includes(v);
    case "item": return !!ctx.items?.includes(v);
    case "place": return ctx.place === v;
    case "season": return ctx.season === v;
    case "bond": return a.bond >= 100 && b.bond >= 100;
    case "sport": return false; // checked separately: a rare birth
    default: return false;
  }
}

/** Unseen kith whose recipe this pair and setting meet. */
export function unseenFor(a: Kith, b: Kith, ctx: BreedContext): Species[] {
  return Object.values(SPECIES).filter((s) => s.kind === "unseen" && s.recipe
    && ((isOf(a.species, s.recipe.parents[0]) && isOf(b.species, s.recipe.parents[1])) || (isOf(b.species, s.recipe.parents[0]) && isOf(a.species, s.recipe.parents[1])))
    && s.recipe.needs.every((n) => n === "sport" || meetsNeed(n, a, b, ctx)));
}

/** What a pair will most likely make, for the pens to show before breeding: the likeliest kind first, then the
 *  other kinds it might be. Secret recipes and rare throwbacks are left out on purpose. */
export function breedOutlook(a: Kith, b: Kith): { likely: string; chance: number; or: string[] } {
  const fa = familiesOf(a.species), fb = familiesOf(b.species), all = [...new Set([...fa, ...fb])];
  const hybridParent = fa.length > 1 || fb.length > 1, parents = [...new Set([a.species, b.species])].filter((x) => SPECIES[x].kind !== "heir");
  const crosses = fa.some((f) => fb.includes(f)) ? [] : [...new Set(fa.flatMap((x) => fb.map((y) => hybridFor(x, y))).filter((x): x is string => !!x))];
  if (MIXES && hybridParent && all.length >= 3) return { likely: mixFor(all).id, chance: 0.75, or: [...crosses, ...parents] };
  if (crosses.length) return { likely: crosses[0], chance: hybridParent ? 0.7 / crosses.length : 1, or: [...crosses.slice(1), ...(hybridParent ? parents : [])] };
  const sa = a.potential.reduce((n, x) => n + x, 0), sb = b.potential.reduce((n, x) => n + x, 0), first = sa >= sb ? a.species : b.species;
  const list = parents.length ? parents : [first];
  return { likely: list.includes(first) ? first : list[0], chance: list.length > 1 ? Math.max(sa, sb) / (sa + sb) : 1, or: list.filter((x) => x !== first) };
}

export const SPORT_CHANCE = 1 / 50;

/** The secret critters this pair and setting could have (each still only at its own small chance). */
export function secretsFor(a: Kith, b: Kith, ctx: BreedContext): Secret[] {
  const fa = familiesOf(a.species), fb = familiesOf(b.species), fits = (fs: string[], want: string) => want === "any" || fs.includes(want);
  const both = (t: (k: Kith) => boolean) => t(a) && t(b);
  return SECRETS.filter((x) => ((fits(fa, x.parents[0]) && fits(fb, x.parents[1])) || (fits(fb, x.parents[0]) && fits(fa, x.parents[1]))) && x.needs.every((n) => {
    const [k, v] = n.split(":");
    switch (k) {
      case "bond": return both((q) => q.bond >= Number(v));
      case "temper": return both((q) => q.temperament === v);
      case "trained": { const i = ATTRS.indexOf(v as (typeof ATTRS)[number]); return both((q) => (q.trained[i] ?? 0) >= trainCap(q.potential[i])); }
      case "level": return both((q) => q.level >= Number(v));
      case "light": return (ctx.light ?? 0) >= Number(v);
      case "item": return !!ctx.items?.includes(v);
      default: return false;
    }
  }));
}

/** Breeds two kith. Returns the foal, or null if they can't breed. */
export function breed(a: Kith, b: Kith, ctx: BreedContext): Foal | null {
  if (!canBreed(a, b).ok) return null;
  const { rng } = ctx, wing = ctx.wing ?? 0, region = ctx.place ? REGIONS[ctx.place] : undefined;
  const sport = rng() < SPORT_CHANCE;
  let form = false, throwback = false;

  // species: an unseen recipe first (sport-only recipes need a sport), then a hybrid, then a parent's species
  const unseen = unseenFor(a, b, ctx).filter((s) => !s.recipe!.needs.includes("sport") || sport);
  const secret = GODLEE ? secretsFor(a, b, ctx).find((x) => rng() < x.chance) : undefined;
  let species: string;
  if (secret) species = secret.id;
  else if (unseen.length) species = pick(rng, unseen).id;
  else {
    const fa = familiesOf(a.species), fb = familiesOf(b.species);
    // two single families: their hybrid. A hybrid crossed with a new family: now and then the hybrid breeds true,
    // otherwise a hybrid of the new family and one of its own
    const hybridParent = fa.length > 1 || fb.length > 1;
    const all = [...new Set([...fa, ...fb])];
    // God Lee: bred critters crossed again make a brand-new kind of three or more families (a "mix"), so breeding never runs dry
    const mix = MIXES && hybridParent && all.length >= 3 && rng() < 0.75 ? mixFor(all).id : undefined;
    const cross = mix ?? (hybridParent && rng() < 0.3 ? undefined : crossFor(a.species, b.species, rng));
    if (cross) species = cross;
    else {
      const sa = a.potential.reduce((n, x) => n + x, 0), sb = b.potential.reduce((n, x) => n + x, 0);
      species = rng() < sa / (sa + sb) ? a.species : b.species; // the stronger parent's line is likelier
    }
    // an heir is one of a kind: its foals take the other parent's species, or the family's own
    if (SPECIES[species].kind === "heir") {
      const other = [a, b].find((k) => SPECIES[k.species].kind !== "heir");
      species = other ? other.species : SPECIES[SPECIES[species].family!] ? SPECIES[species].family! : a.species;
      if (SPECIES[species].kind === "heir") species = Object.values(SPECIES).find((x) => x.kind === "base" && x.family === SPECIES[species].family)!.id;
    }
    // bred in a region with a form of this family: the foal may take the local form
    const fam = SPECIES[species].family, forms = fam && ctx.place ? formsIn(fam, ctx.place) : [];
    if (forms.length && SPECIES[species].kind !== "regional") {
      const inForm = [a, b].filter((k) => forms.includes(k.species)).length;
      if (rng() < (inForm === 2 ? 1 : inForm === 1 ? RULES.formFromForm : RULES.formChance)) { species = forms.find((f) => f === a.species || f === b.species) ?? pick(rng, forms); form = true; }
    }
    // now and then a foal takes after a grandparent instead
    const back = [...(a.lineage ?? []), ...(b.lineage ?? [])].filter((x) => SPECIES[x] && !["legend", "heir"].includes(SPECIES[x].kind) && x !== a.species && x !== b.species);
    if (!form && back.length && rng() < RULES.throwbackChance) { species = pick(rng, back); throwback = true; }
  }

  // potential: the parents' average, nudged; a good breeding wing and a sport help, a true-bred line rises,
  // and a region's breeders favour one attribute
  const lineGen = RULES.trueBreedGeneration - (ctx.place === "salt-house" ? 1 : 0);
  const pure = a.species === b.species && a.species === species, line = pure ? Math.min(a.line ?? 0, b.line ?? 0) + 1 : 0;
  const trueBred = pure && line > lineGen;
  const lullNerve = !!region?.breed.lullScarred && [a, b].some((k) => k.lull || k.traits.includes("lull-scarred"));
  const heirParent = [a, b].find((k) => SPECIES[k.species].kind === "heir" && k.blood), blood = heirParent ? SPECIES[heirParent.blood!]?.potential : undefined;
  const storyParent = GODLEE && (STORY_IDS.has(a.id) || STORY_IDS.has(b.id));
  const potential = ATTRS.map((attr, i) => {
    let p = (a.potential[i] + b.potential[i]) / 2 + (rng() - 0.5) * 0.9 + wing * 0.12 + (trueBred ? RULES.trueBreedBonus : 0) + (blood?.[i] === 5 ? 0.5 : 0);
    if (GODLEE && (STORY_IDS.has(a.id) || STORY_IDS.has(b.id))) p += STORY_PASS; // a story friend's baby
    if (GODLEE) p += TRAIN_PASS * (((a.trained[i] ?? 0) / trainCap(a.potential[i])) + ((b.trained[i] ?? 0) / trainCap(b.potential[i]))) / 2; // well-trained parents pass on more (Mathew 21 Dec)
    if (rng() < 0.08 + wing * 0.03) p += 1;
    if (sport && rng() < 0.5) p += 1;
    if (region?.breed.attr === attr && rng() < RULES.bonusChance) p += 1;
    if (lullNerve && attr === "nerve" && rng() < 0.5) p += 1;
    if (GODLEE) p = Math.min(p, Math.max(a.potential[i], b.potential[i]) + (storyParent || rng() < 0.35 ? 1 : 0)); // a baby outgrows its best parent by one star now and then (always, for a story friend's), so strong lines take generations
    return Math.max(1, Math.min(5, Math.round(p)));
  });

  // traits: up to three from the parents; the bone sickness shows only if both carry it
  const sick = (k: Kith) => k.traits.includes("bone-sickness") || !!k.carrier;
  const pool = [...new Set([...a.traits, ...b.traits])].filter((t) => t !== "bone-sickness" && !(lullNerve && t === "lull-scarred"));
  const traits: string[] = [];
  for (const t of pool) if (traits.length < 3 && rng() < 0.45 + wing * 0.1) traits.push(t);
  let carrier = false;
  if (sick(a) && sick(b)) { if (rng() < 0.5) traits.unshift("bone-sickness"); else carrier = true; }
  else if (sick(a) || sick(b)) carrier = rng() < 0.5;
  if (region?.breed.clean) { carrier = false; const i = traits.indexOf("bone-sickness"); if (i >= 0) traits.splice(i, 1); }
  if (sport || (GODLEE && (STORY_IDS.has(a.id) || STORY_IDS.has(b.id)))) { const rare = (GODLEE ? GIFTS : Object.keys(TRAITS)).filter((t) => t !== "bone-sickness" && !traits.includes(t)); if (rare.length) traits.push(pick(rng, rare)); } // a rare gift: by chance, or from a story friend
  const local = region?.breed.trait;
  if (local && !traits.includes(local) && rng() < 0.45) traits.unshift(local);

  // moves: the species' first, plus one inherited from each parent that the species doesn't learn itself
  const own = movesAt(species, 1), inherit = (k: Kith) => k.moves.filter((m) => !SPECIES[species].moves.includes(m));
  const moves = [...own];
  for (const k of [a, b]) { const m = inherit(k); if (m.length) moves.push(pick(rng, m)); }

  const temperament = rng() < 0.7 ? (rng() < 0.5 ? a.temperament : b.temperament) : pick(rng, TEMPERAMENTS);
  // coat: one colour gene and one pattern gene from each parent; a sport changes one of them
  const ca = coatOf(a), cb = coatOf(b), gene = (x: [string, string]) => x[rng() < 0.5 ? 0 : 1];
  const coat: Coat = { colour: [gene(ca.colour), gene(cb.colour)], pattern: [gene(ca.pattern), gene(cb.pattern)] };
  if (sport) { if (rng() < 0.5) coat.colour[rng() < 0.5 ? 0 : 1] = pick(rng, COLOURS); else coat.pattern[rng() < 0.5 ? 0 : 1] = pick(rng, PATTERNS.slice(3)); }
  const strain = shownCoat(coat).colour;
  return { species, potential, traits: traits.slice(0, 4), moves: [...new Set(moves)], temperament, strain, carrier, sport, unseen: SPECIES[species].kind === "unseen", generation: Math.max(a.generation, b.generation) + 1, coat, lineage: [a.species, b.species], form, throwback, trueBred, line, ...(heirParent ? { blood: heirParent.blood } : {}) };
}

// ---- Legends and their heirs ------------------------------------------------------------------------------
// There is one of each legend, and every player meets the same one: fixed potential, level, temperament and
// traits. A legend never breeds like other kith. Once in a game, after its own quest, at full bond, in its
// lair, it can sire a single heir with a grown kith of its family. The heir is stronger than any bred kith
// of that family but is not a legend, and it can't make more heirs: its foals take the other parent's
// species, carrying a little of the legend's blood.

/** The legend as the player meets it. */
export function legendKith(id: string): Kith {
  const s = SPECIES[id]; if (!s || s.kind !== "legend") throw new Error(`${id} is not a legend`);
  return { id, name: s.name, species: id, level: s.level!, xp: 0, potential: [...s.potential!], trained: ATTRS.map(() => 0), traits: [...s.traits!], moves: movesAt(id, s.level!).slice(-4), temperament: s.temperament!, strain: "grey", bond: 0, generation: 0, line: 0 };
}

export interface HeirContext extends BreedContext { /** The legend's own quest is done. */ questDone: boolean; }

/** Whether a legend can sire its heir now, and why not. */
export function canSireHeir(legend: Kith, mate: Kith, ctx: HeirContext): { ok: boolean; why?: string } {
  const s = SPECIES[legend.species];
  if (s?.kind !== "legend" || !s.heir) return { ok: false, why: "Only a legend has an heir." };
  if (legend.sired) return { ok: false, why: `${legend.name} has already sired its heir.` };
  if (!ctx.questDone) return { ok: false, why: `Not until "${s.heir.quest}": ${s.heir.needs}` };
  if (legend.bond < 100) return { ok: false, why: `${legend.name} doesn't trust you enough yet.` };
  if (ctx.place !== s.lair) return { ok: false, why: `Only in ${REGIONS[s.lair!]?.name ?? s.lair}.` };
  if (!familiesOf(mate.species).includes(s.family!) || ["legend", "heir"].includes(SPECIES[mate.species].kind)) return { ok: false, why: `The mate must be a ${FAMILIES[s.family!].name.toLowerCase().replace(/s$/, "")} of ordinary blood.` };
  if (stageOf(mate.level) === "foal" || stageOf(mate.level) === "yearling") return { ok: false, why: "The mate needs to be grown." };
  return { ok: true };
}

/** The legend's one heir. Marks the legend as having sired. */
export function breedHeir(legend: Kith, mate: Kith, ctx: HeirContext): Foal | null {
  if (!canSireHeir(legend, mate, ctx).ok) return null;
  const { rng } = ctx, s = SPECIES[legend.species], heir = s.heir!.species;
  // potential: never below the mate's; the legend's five-star attributes come through at four or five
  const potential = ATTRS.map((_, i) => {
    const L = legend.potential[i], M = mate.potential[i];
    let p = Math.max(M, Math.round((L + M) / 2 + 0.5));
    if (L === 5) p = Math.max(p, rng() < 0.5 ? 5 : 4);
    return Math.min(5, p);
  });
  const fromMate = mate.traits.filter((t) => t !== "bone-sickness" && !legend.traits.includes(t));
  const traits = [...legend.traits, ...(fromMate.length ? [pick(rng, fromMate)] : [])];
  const ca = coatOf(legend), cb = coatOf(mate), gene = (x: [string, string]) => x[rng() < 0.5 ? 0 : 1];
  const coat: Coat = { colour: [gene(ca.colour), gene(cb.colour)], pattern: [gene(ca.pattern), gene(cb.pattern)] };
  legend.sired = true;
  return { species: heir, potential, traits, moves: movesAt(heir, 1), temperament: legend.temperament, strain: shownCoat(coat).colour, carrier: !!mate.carrier && rng() < 0.5, sport: false, unseen: false, generation: mate.generation + 1, coat, lineage: [legend.species, mate.species], form: false, throwback: false, trueBred: false, line: 0, blood: legend.species };
}

/** A litter: usually one foal, sometimes twins, more often when both parents are deeply bonded. */
export function breedLitter(a: Kith, b: Kith, ctx: BreedContext): Foal[] {
  const first = breed(a, b, ctx); if (!first) return [];
  const twinChance = RULES.twinChance + (a.bond >= 80 && b.bond >= 80 ? RULES.twinBondBonus : 0);
  if (ctx.rng() >= twinChance) return [first];
  const second = breed(a, b, ctx)!;
  return [first, { ...second, species: first.species, form: first.form, throwback: first.throwback, unseen: first.unseen, moves: first.moves }];
}

/** A new kith from a foal. */
export const foalToKith = (f: Foal, id: string, name: string): Kith => ({ id, name, species: f.species, level: 1, xp: 0, potential: f.potential, trained: ATTRS.map(() => 0), traits: f.traits, moves: f.moves, temperament: f.temperament, strain: f.strain, bond: 0, carrier: f.carrier, generation: f.generation, coat: f.coat, lineage: f.lineage, line: f.line, ...(f.blood ? { blood: f.blood } : {}) });

/** A wild kith as caught: average potential, maybe wearing a lull. Caught in a region, it carries local colours. */
export function wildKith(species: string, level: number, rng: () => number, id = species, region?: string): Kith {
  const local = region ? REGIONS[region]?.colours ?? [] : [];
  const colour = (): string => (local.length && rng() < 0.6 ? pick(rng, local) : pick(rng, STRAINS));
  const pattern = (): string => (rng() < 0.6 ? "plain" : pick(rng, PATTERNS.slice(1, 6)));
  const coat: Coat = { colour: [colour(), colour()], pattern: [pattern(), pattern()] };
  const potential = ATTRS.map(() => Math.max(1, Math.min(5, Math.round(3 + (rng() - 0.5) * 2))));
  return { id, name: SPECIES[species].name, species, level, xp: 0, potential, trained: ATTRS.map(() => 0), traits: rng() < 0.4 ? [pick(rng, Object.keys(TRAITS).filter((t) => t !== "bone-sickness"))] : [], moves: movesAt(species, level).slice(-4), temperament: pick(rng, TEMPERAMENTS), strain: shownCoat(coat).colour, bond: 0, lull: rng() < 0.35, generation: 0, coat };
}

/** An id no kith has now or has ever had. Ids were once made from a count, and the count goes down when parents leave
 *  after breeding, so a new baby was written over a raised one (release audit, 23 December). A kith that has left still
 *  has flags of its own ("named.<id>", "krank.<id>"), and a newcomer must not inherit them. */
export function freshKithId(from: "wild" | "trip" | "foal", species: string, kith: Record<string, unknown>, flags: Record<string, unknown>): string {
  const past = new Set(Object.keys(flags).map((k) => k.slice(k.indexOf(".") + 1)));
  let n = 1; while (kith[`${from}-${species}-${n}`] || past.has(`${from}-${species}-${n}`)) n++;
  return `${from}-${species}-${n}`;
}
