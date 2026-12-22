// How well a critter and the person carrying it get on (Mathew 21 Dec: "Critters should also have a compatibility rate
// with characters that can equip them"). A percentage from three things a player can see and understand:
//   the kind    everyone has a family of critter they love (Lee's is the kind he chose with Wren)
//   the nature  some personalities suit some people, and one gets on their nerves
//   time        every fight side by side brings them closer (flag pals.<owner>.<critter>)
// It changes how hard the critter fights beside them, and great friends (PAL_COVER) jump in front of any blow.
import { LORE } from "./lore";
import { familiesOf, type Kith } from "./kith";
type Flags = Record<string, boolean | number | string>;

/** The families of critter each kind Lee can choose with Wren covers. */
const LEE_KIND: Record<string, string[]> = { bugs: ["delver", "brineback"], whiskers: ["reedcat", "hearthling", "bellower"], scalies: ["wadeskin", "ironback"], sky: ["mistwing", "gloamer"] };
/** The family of critter each friend loves, from who they are and where they live. */
export const LOVES: Record<string, string> = {
  brakk: "ironback", marisol: "mistwing", clatter: "gloamer", snooze: "delver", tansy: "wadeskin", mayor: "reedcat", rootwarden: "treeloper", hetty: "delver", doldrum: "brineback", grimma: "hearthling",
  bolli: "hearthling", azar: "strider", oyun: "bellower", kade: "mistwing", skye: "mistwing", tashi: "loftbuck", kiteboy: "mistwing", founder: "ironback", reefkeeper: "brineback", eagler: "mistwing",
  herder: "bellower", beachkid: "brineback", roya: "gloamer", saran: "bellower", hesketh: "delver", pike: "loftbuck", nell: "wadeskin", lungten: "gloamer", sonam: "loftbuck", dunn: "reedcat",
  moss: "loftbuck", haldis: "brineback", crumb: "reedcat", clem: "delver", tock: "hearthling", wren: "treeloper", flick: "mistwing", lhamo: "loftbuck", gale: "mistwing", bjarki: "strider",
  sigga: "hearthling", shirin: "strider", kaveh: "delver", temur: "reedcat", fenwick: "ironback", tam: "ironback", bertram: "bellower", mo: "delver", peg: "strider", fizz: "gloamer",
  oona: "brineback", katla: "strider", nasrin: "gloamer", bahram: "ironback", solongo: "bellower", tenzin: "wadeskin", yangchen: "bellower", bramble: "treeloper",
  // the cities, towns and adventure places
  tsering: "mistwing", dema: "bellower", hob: "ironback", wick: "gloamer", darya: "wadeskin", pouri: "strider", tuppence: "reedcat", limpet: "brineback",
  una: "hearthling", batu: "strider", plunge: "gloamer", zimba: "treeloper", magnus: "delver", hrefna: "hearthling", nergui: "bellower", twig: "loftbuck", parvaneh: "mistwing",
};
/** Which personalities suit each sort of person (the first two), and the one that doesn't. */
const SUITS: Record<string, [string, string, string]> = {
  lee: ["curious", "bold", "stubborn"], commander: ["proud", "steady", "skittish"], skirmisher: ["skittish", "bold", "steady"], artisan: ["curious", "steady", "skittish"], healer: ["gentle", "steady", "proud"],
  talker: ["curious", "proud", "stubborn"], guardian: ["stubborn", "steady", "skittish"], scholar: ["curious", "gentle", "bold"], vanguard: ["bold", "stubborn", "gentle"], archer: ["skittish", "proud", "stubborn"],
  keeper: ["gentle", "curious", "proud"], rider: ["bold", "skittish", "stubborn"], singer: ["gentle", "proud", "bold"],
};
export const COMPAT = { base: 40, love: 30, suits: 15, clash: -15, perFight: 2, mostFights: 10 };
/** From here up they are great friends: the critter takes even a piercing blow for its owner. */
export const PAL_COVER = 80;

export const fightsTogether = (f: Flags, owner: string, critter: string): number => Number(f[`pals.${owner}.${critter}`]) || 0;
export function foughtTogether(f: Flags, owner: string, critter: string): void { f[`pals.${owner}.${critter}`] = Math.min(COMPAT.mostFights, fightsTogether(f, owner, critter) + 1); }
/** The families someone loves. */
export const lovesOf = (f: Flags, owner: string): string[] => (owner === "rhea" ? LEE_KIND[String(f.glKind ?? "")] ?? [] : LOVES[owner] ? [LOVES[owner]] : []);

/** How well they get on, 10 to 100, and why, in words. `arch` is the sort of person the owner is. */
export function compat(f: Flags, owner: string, arch: string | undefined, name: string, k: Kith): { pct: number; why: string[] } {
  let fams: string[] = []; try { fams = familiesOf(k.species); } catch { /* unknown kind */ }
  const loved = lovesOf(f, owner).find((x) => fams.includes(x)), [a, b, no] = SUITS[owner === "rhea" ? "lee" : arch ?? "guardian"] ?? SUITS.guardian, t = k.temperament, n = fightsTogether(f, owner, k.id);
  const nature = (LORE.personalities[t]?.name ?? t).toLowerCase(), why: string[] = [];
  let pct = COMPAT.base;
  if (loved) { pct += COMPAT.love; why.push(`${name} loves ${LORE.families[loved].name.toLowerCase()}`); }
  if (t === a || t === b) { pct += COMPAT.suits; why.push(`${cap(nature)} critters suit ${name}`); } else if (t === no) { pct += COMPAT.clash; why.push(`${cap(nature)} critters get on ${name}'s nerves`); }
  if (n) { pct += Math.min(COMPAT.mostFights, n) * COMPAT.perFight; why.push(`${n === 1 ? "1 fight" : n >= COMPAT.mostFights ? "many fights" : `${n} fights`} side by side`); }
  return { pct: Math.max(10, Math.min(100, pct)), why };
}
const cap = (s: string): string => s.charAt(0).toUpperCase() + s.slice(1);
/** How hard the critter fights beside its owner: 1 at 50%, a quarter harder at 100%. */
export const compatPower = (pct: number): number => 0.75 + pct / 200;
export const compatWord = (pct: number): string => (pct >= PAL_COVER ? "great friends" : pct >= 60 ? "good friends" : pct >= 40 ? "getting along" : "not sure about each other");
export const compatHearts = (pct: number): string => { const n = Math.max(1, Math.round(pct / 20)); return "\u2665".repeat(n) + "\u2661".repeat(5 - n); };
