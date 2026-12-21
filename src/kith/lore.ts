// God Lee's Critter Book (data/godlee/lore.json, written by tools/godlee/lore.py): each family's and kind's lore,
// the personality types and what they do, and the backstories of the critters the story gives Lee.
// The numbers below are what each personality changes; the words in lore.py PERSONALITIES must say the same.
import data from "../../data/godlee/lore.json";
import { SPECIES, familiesOf, type Kith } from "./kith";

export interface FamilyLore { name: string; lore: string; real: string; }
export interface Personality { name: string; text: string; fight: string; train: string; }
export const LORE = data as unknown as { families: Record<string, FamilyLore>; kinds: Record<string, string>; personalities: Record<string, Personality>; named: Record<string, string>; starters: Record<string, string>; where: Record<string, string[]> };

/** What a personality changes. Damage dealt and taken, healing given, a head start, experience from fights. */
export const TEMPER = {
  bold: { dealt: 1.1 },
  proud: { dealtHealthy: 1.15 },
  stubborn: { taken: 0.9 },
  gentle: { heal: 1.2 },
  skittish: { initiative: 3 },
  curious: { xp: 1.2 },
  steady: { noWobble: true },
} as const;
export const dealtBy = (t: string | undefined, healthy: boolean): number => (t === "bold" ? TEMPER.bold.dealt : t === "proud" && healthy ? TEMPER.proud.dealtHealthy : 1);
export const takenBy = (t: string | undefined): number => (t === "stubborn" ? TEMPER.stubborn.taken : 1);
export const healBy = (t: string | undefined): number => (t === "gentle" ? TEMPER.gentle.heal : 1);
export const headStart = (t: string | undefined): number => (t === "skittish" ? TEMPER.skittish.initiative : 0);
export const xpBy = (t: string | undefined): number => (t === "curious" ? TEMPER.curious.xp : 1);

/** A kind's lore line: its own, or (for a mix) made from its families'. */
export function kindLore(species: string): string {
  if (LORE.kinds[species]) return LORE.kinds[species];
  let fams: string[] = []; try { fams = familiesOf(species); } catch { return ""; }
  const names = fams.map((f) => LORE.families[f]?.name.replace(/s$/, "").toLowerCase() ?? f);
  if (SPECIES[species]?.kind === "mix") return `A brand-new kind that only breeding can make: part ${names.slice(0, -1).join(", part ")} and part ${names[names.length - 1]}. Nobody in Haloria had seen one until Lee's kennel.`;
  return SPECIES[species]?.look ?? "";
}
/** The lore of a kind's first family. */
export const familyLore = (species: string): FamilyLore | undefined => { try { return LORE.families[familiesOf(species)[0]]; } catch { return undefined; } };

/** A critter's own story for its card: the story's words for a named critter, how a bred one came to be, or its kind's lore. */
export function critterStory(k: Kith, kindName: (species: string) => string): string {
  if (k.id === "gl-starter") return `${LORE.named[k.id]} ${k.name} is ${LORE.starters[k.species] ?? "a critter of that kind"}.`; // which of the four Lee chose
  if (LORE.named[k.id]) return LORE.named[k.id];
  const an = (w: string) => `${/^[aeiou]/i.test(w) ? "an" : "a"} ${w}`;
  if (k.lineage?.length === 2 && k.generation > 0) return `Born at the lighthouse kennel to ${an(kindName(k.lineage[0]))} and ${an(kindName(k.lineage[1]))}. ${kindLore(k.species)}`;
  if (k.id.startsWith("wild-")) return `Befriended in the wild with a treat. ${kindLore(k.species)}`;
  if (k.id.startsWith("trip-")) return `Followed one of Lee's critters home from a trip, and wanted to stay. ${kindLore(k.species)}`;
  return kindLore(k.species);
}

/** Names for babies born in the kennel: short, friendly, and none the same as a critter Lee already has. */
export const PET_NAMES = ["Biscuit", "Pickle", "Noodle", "Bean", "Pebble", "Sprout", "Muffin", "Button", "Toffee", "Nugget", "Waffle", "Clover", "Dumpling", "Fudge", "Jellybean", "Kipper", "Marble", "Nibbles",
  "Parsnip", "Pudding", "Rascal", "Scamp", "Sprocket", "Tumble", "Wiggles", "Ziggy", "Crumpet", "Doodle", "Gizmo", "Hopscotch", "Turnip", "Mochi", "Nutmeg", "Pancake", "Scone", "Sherbet",
  "Socks", "Squeak", "Taffy", "Thimble", "Tinker", "Treacle", "Wobble", "Zippy", "Bolt", "Comet", "Cosmo", "Dynamo", "Echo", "Gadget", "Rocket", "Sparky", "Widget", "Pixel", "Turbo", "Fizz"];

