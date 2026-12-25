// Battle rules: pure state and functions, no drawing or timing, so every rule is unit-tested.
// The scene animates a move, collects the timing grade(s) from the player, then calls act() / foeAct()
// and plays back the returned events.
//
// Rules carried over from the prototype:
// - Hits and braces are timed: perfect x1.5 / good x1.2 damage dealt, perfect x0.3 / good x0.6 damage taken.
// - Foes show their next move (intent) a round ahead.
// - The patrol has a nerve (resolve). Damage wears it down; at zero the survivors run (a non-lethal win).
// - Bonded kith don't take a turn of their own: they follow their partner's good hits, cover the partner
//   once a round, and answer a Call when the bond meter is full. Kith never die in party fights; they bolt.
// - The foal song takes three timed notes: it calms a wild kith (it leaves) or steadies an ally kith (next hit x1.5).
// - A blinded (smoked) foe loses its next move, and hits on it land as an ambush (x1.4).
//
// Attributes added for balance, so might and grit aren't all that matters:
// - Initiative (finesse and wits) sets the order each side acts in. A foe much quicker than the whole party
//   strikes first, before the party's turns.
// - Dodge (finesse against the attacker's finesse) can slip a blow entirely.
// - Read (the party's best wits against each foe's wits) decides how much of a foe's next move shows:
//   move and target, the move only, or nothing.
//
// Three ways to deal heavy damage that don't need might or finesse:
// - Focus finishers: every character builds focus (good timing, braces, healing, guarding, smoke, song).
//   Full focus unlocks the finisher of their keepsake weapon, which scales with nerve and wits.
// - Kith arts: a handler with a bonded kith spends part of the bond meter on its family's art. Heart.
// - Crafted arts: fire pots, numbing darts and snare charges from the pack, thrown by anyone. Wits.

import { GODLEE } from "../edition/edition";
import { NEUTRAL, attrsAt, party, person, type Attrs } from "../cast/attributes";
import { gearHp, gearTiming, weaponPower, withGear, type Loadout } from "../gear/weapons";
import { kithAttrs, raisedGrit, type Kith, type Temperament } from "../kith/kith";
import { songReach } from "../kith/befriend";
import { PAL_COVER, compatPower } from "../kith/compat";
import { dealtBy, headStart, healBy, takenBy } from "../kith/lore";
import { keepsake } from "../gear/weapons";
import { SPECIES } from "../kith/kith";

export type Side = "ally" | "foe";
export type Row = "front" | "back";
export type Grade = "perfect" | "good" | "early" | "late" | "none";
export type SkillKind = "melee" | "ranged" | "pounce" | "heal" | "stun" | "guard" | "song" | "call" | "finisher" | "art" | "craft" | "partner" | "council";

export interface SkillDef { name: string; note: string; kind: SkillKind; dmg?: [number, number]; amt?: number; /** heal: a share of the target's full health instead of amt */ frac?: number; ally?: boolean; proj?: string; icon?: string;
  /** Finishers, arts and crafted arts: who they reach (the chosen foe, the front line, or every foe), whether the
   *  chosen foe also loses its move, and how much harder they shake the foes' nerve. */
  area?: "one" | "front" | "all"; stun?: boolean; shake?: number;
  /** God Lee only (Battles 2.0): the science state this move leaves on a foe, how many timed beats its combo
   *  string has (each beat after the first lands only if the one before was good), the damage of the later beats,
   *  and whether it knocks a foe back. */
  apply?: SciState; hits?: number; beat?: [number, number]; knock?: boolean;
  /** God Lee: a foe's blow that goes past the partner's cover, and one that drains every science state off its own side. */
  pierce?: boolean; wipe?: boolean; }
/** Science states (God Lee only). Two that meet set off a reaction (REACTIONS). */
export type SciState = "wet" | "charged" | "hot" | "cold" | "fizzy" | "sticky" | "dazzled" | "airborne" | "wobbly";
export type SkillBook = Record<string, SkillDef>;

/** A fighter. `cast` links a character's attributes (data/cast/attributes.json); without one (kith), it counts
 *  as an average person. `hp` may be left out for cast members: it then comes from grit and level. */
export interface UnitDef { id: string; name: string; look: string; side: Side; row: Row; hp?: number; skills: string[]; kith?: boolean; bonded?: string; at: [number, number]; cast?: string; level?: number;
  /** God Lee: how well an equipped critter gets on with its owner, 10..100 (kith/compat.ts). */
  compat?: number;
  /** A wild kith's kind and temperament: the song reaches each temperament differently, and a calmed one may be won over. */
  species?: string; temperament?: Temperament;
  /** God Lee: a shield that soaks up most of each blow until a reaction (or Charlee's sniff) breaks it. */
  shield?: boolean; }
export interface BattleDef { id: string; name: string; backdrop: string; intro: string[]; units: UnitDef[]; /** Banner when the fight is won, and when the party is driven back. */ won?: string; lost?: string;
  /** The hero and whoever travels with them fight it; only the foes in `units` are used. */ party?: boolean;
  /** A practice round (God Lee's training ring): the party may run, and the story goes on either way. */ practice?: boolean;
  /** God Lee: a story fight the hero can't win until the Light bursts out of him. The foes can't be brought below
   *  a third of their health or broken before that; the first time they would be, the Light is forced. */
  mustBurst?: boolean;
  /** A boss fight: no nerve rout, it ends only when the boss's side is down. */
  boss?: boolean;
  /** God Lee: these foes never lose their nerve and run (League rings). */
  noRout?: boolean;
  /** God Lee: the foes' health and blows times this, instead of the usual boost (League rings). */
  tough?: number;
  /** God Lee's hands-on tutorials: a friend's prompt for each step (see Coach), and things put in the pack for this fight only. */
  coach?: Coach; pack?: Record<string, number>; }

/** What a friend says at each step of a practice round. {confirm} and the other placeholders become the real keys.
 *  menu: choosing a move; target: choosing who; hit: an attack's ring; brace: a block's ring; pack: while the things
 *  given for this fight are still in the pack; run: once they're used up. */
export interface Coach { by: string; menu?: string; target?: string; hit?: string; brace?: string; pack?: string; run?: string; }

export interface Intent { skill: string; target: string; }
export interface Unit extends UnitDef {
  hp: number;
  maxHp: number;
  level: number;
  stats: Attrs | null; // null: no attributes (kith); counts as NEUTRAL
  /** Damage multiplier from the keepsake weapon's tier, and timing window from its fittings. */
  weapon: number;
  gearTiming: number;
  stunned: boolean;
  guardedBy: string | null;
  covered: boolean; // a bonded kith has already covered its partner this round
  calm: number; // 0..100, wild kith only
  calmed: boolean; // calmed by the song: stopped fighting, and stays at the edge of the field
  soothe: number; // perfect notes sung to it
  gone: boolean; // left the field (fled, calmed, bolted)
  /** God Lee: this critter's move was ordered by its owner (hits harder once). */
  ordered?: boolean;
  /** God Lee: Charlee waits at the side and only runs in to save Lee when the fight goes badly for him. */
  benched?: boolean;
  /** God Lee: Charlee has already saved Lee once this fight. */
  rescued?: boolean;
  steady: boolean;
  intent: Intent | null;
  /** The move this foe used last, so it doesn't repeat a trick every round. */
  lastSkill?: string;
  /** God Lee only: science states left on this fighter (rounds left), and rounds it stays cracked (takes x1.5). */
  states?: Partial<Record<SciState, number>>;
  brittle?: number;
  /** God Lee: Spark's Mirror Bounce is up, and the next blow on him bounces back. */
  mirror?: boolean;
}

export type Phase = "ally" | "foe" | "won" | "lost";
export interface BattleState {
  /** God Lee: how much hardier and harder-hitting the foes were made for this party (FOES). */
  boost?: { hp: number; hit: number };
  def: BattleDef;
  units: Unit[];
  phase: Phase;
  turn: number; // index into allyFighters() while phase is "ally"
  round: number;
  bond: number; // 0..100; full means the Call is ready
  resolve: number; // foes' nerve, 0..100
  /** How hard each blow shakes that nerve: below 1 when the foes have mustered against a bigger party (muster). */
  nerve?: number;
  routed: boolean; // won by breaking their nerve, with foes still standing
  log: string[];
  /** What each unit did, for what a kith learns from the fight: strike, cover, struck, call. */
  deeds: Record<string, Record<string, number>>;
  /** Each ally's focus, 0..100: full unlocks their finisher. */
  focus: Record<string, number>;
  /** Crafted arts carried (fire pots, darts, snares) by item id, and how many were thrown this fight. */
  pack: Record<string, number>;
  used: Record<string, number>;
  /** Foes quick enough to strike before the party this round, and whether they are doing so now. */
  early: string[];
  firstStrike: boolean;
  /** How much further the foal song reaches (the Spire Folk's old verses: 1.35). */
  songBoost?: number;
  /** Ended without a win: the party got away, or let much weaker foes go. */
  escaped?: "fled" | "released";
  /** God Lee only: the Old Light in the hero (see SPARK below). Absent in The Lull. */
  spark?: Spark;
  /** God Lee: how hard foes hit (difficulty), whether Charlee's once-a-fight move is spent, and whether he sniffed out their plans. */
  foeDmg?: number; partnerUsed?: boolean; sniffed?: boolean;
  /** God Lee's lighthouse works: how much harder gadgets hit, whether the watchtower reads every plan, council calls a fight and how many are used. */
  hqGadget?: number; hqSight?: boolean; hqCalls?: number; councilUsed?: number;
}

/**
 * God Lee's power (God Lee build only; The Lull never sets s.spark).
 * stage 1 Burst: the meter fills only from danger (the hero or his partner hurt, the hero nearly down, the partner
 *   driven off). Full, it takes over: the hero can do nothing but God blast for 2 turns, then he is dizzy for a turn.
 * stage 2 Spark: full meter offers God rise when the player chooses; 3 turns of God moves; still dizzy afterwards.
 *   Good timing fills it too.
 * stage 3 Blaze: 4 turns, no dizziness; clever play (smoke, gadgets, perfect timing) fills it faster.
 * stage 4 God Lee: always transformed. God strike is an everyday move; a full meter offers God wave.
 */
export interface Spark { stage: number; meter: number; burst: number; dizzy: boolean; hero: string; /** Nan's sealing bracelet: the Light can't build at all (gadgets only). */ sealed?: boolean; }
export const SPARK_TURNS = [0, 2, 3, 4, 0];

/** God Lee's difficulty: Story softens foes, Hard toughens them and shields every one that isn't a boss. */
export type Difficulty = 0 | 1 | 2;
export const DIFFICULTY_NAMES = ["Story", "Normal", "Hard"];
export function setDifficulty(s: BattleState, d: Difficulty): void {
  if (d === 1 || (GODLEE && (s.def.practice || s.def.coach))) return; // lessons stay as written
  const b = s.boost ?? { hp: 1, hit: 1 }; // Story is gentler than the fight as written, whatever the boost
  const more = FOES.hard[s.def.id ?? ""] ?? 1; // how much of Hard's extra this fight takes
  const hp = d === 0 ? Math.min(1, 0.65 / b.hp) /* never tougher than on Normal, where Lee alone already meets softer foes */ : 1 + 0.3 * more;
  s.foeDmg = d === 0 ? Math.min(0.7, 0.7 / b.hit) : 1 + 0.25 * more;
  if (GODLEE) s.nerve = (s.nerve ?? 1) / hp; // nerve keeps step with health
  for (const f of sideOf(s, "foe")) {
    f.maxHp = Math.max(1, Math.round(f.maxHp * hp)); f.hp = f.maxHp;
    if (d === 0) f.shield = false; else if (!s.def.mustBurst && s.spark) f.shield = true; // a shield does nothing before Lee has his Light
  }
}
const god = (k: string) => k.startsWith("god.");
export const transformed = (s: BattleState, id: string): boolean => !!s.spark && s.spark.hero === id && (s.spark.burst > 0 || s.spark.stage >= 4);
/**
 * Each stage is its own form, a clear step up from the last. pow multiplies the hero's hits, guard takes that share off
 * blows he takes, heal is what God Lee's light gives every friend back each round, sight means every foe's plan is read.
 */
export const FORMS = [
  { name: "", pow: 1, guard: 0, heal: 0, sight: false },
  { name: "BURST", pow: 1, guard: 0, heal: 0, sight: false }, // raw light, uncontrolled
  { name: "SPARK", pow: 1.1, guard: 0.1, heal: 0, sight: false }, // light gathered and bounced, like a mirror (reflection)
  { name: "BLAZE", pow: 1.25, guard: 0.2, heal: 0, sight: false }, // light focused to a point, like a lens (refraction)
  { name: "GOD LEE", pow: 1.5, guard: 0.35, heal: 0.06, sight: true }, // every colour of white light at once (the spectrum): a small sun
];
/** The form the hero is in right now (0 = himself). */
export const formOf = (s: BattleState, id: string): number => (s.spark && transformed(s, id) ? Math.min(4, s.spark.stage) : 0);
function addSpark(s: BattleState, n: number, ev: BattleEvent[]): void {
  const sp = s.spark; if (!sp || sp.sealed || sp.stage < 1 || n <= 0 || sp.burst > 0) return;
  const was = sp.meter; sp.meter = Math.min(100, sp.meter + n);
  if (was < 100 && sp.meter >= 100) { ev.push({ t: "sparkReady" }); s.log.push(sp.stage === 1 ? "Something is building inside Lee. His hands are shaking." : "The Light is ready."); }
}

export type BattleEvent =
  | { t: "hit"; by: string; target: string; amt: number; tags: string[]; redirected?: "cover" | "guard"; was?: string }
  | { t: "down"; id: string }
  | { t: "bolt"; id: string } // a bonded kith at 0 HP runs off
  | { t: "rescue"; id: string; foe: string } // God Lee: Charlee runs in to save Lee
  | { t: "follow"; by: string; target: string } // marks the start of a kith follow-up; a hit event follows
  | { t: "heal"; by: string; target: string; amt: number }
  | { t: "stun"; by: string; target: string }
  | { t: "guard"; by: string; target: string }
  | { t: "calm"; by: string; target: string; calm: number; left: boolean }
  | { t: "steady"; by: string; target: string; amt: number }
  | { t: "call"; by: string; kith: string }
  | { t: "stumble"; id: string }
  | { t: "dodge"; by: string; target: string }
  | { t: "bondReady" }
  | { t: "sparkReady" }
  | { t: "transform"; id: string }
  | { t: "dizzy"; id: string }
  | { t: "rout"; ids: string[] }
  | { t: "state"; target: string; state: SciState }
  | { t: "reaction"; target: string; name: string; note: string }
  | { t: "combo"; by: string; n: number }
  | { t: "counter"; by: string; target: string }
  | { t: "end"; result: "won" | "lost" };

export type Rng = () => number;
export const roll = (rng: Rng, [a, b]: [number, number]): number => a + Math.floor(rng() * (b - a + 1));

/** A press before the ring closes is a fumble: a weaker blow, and a block raised too soon lets the hit in harder (so mashing the button loses). */
export const gradeMult = (g: Grade): number => (g === "perfect" ? 1.5 : g === "good" ? 1.2 : g === "early" ? 0.6 : 1);
export const braceMult = (g: Grade): number => (g === "perfect" ? 0.3 : g === "good" ? 0.6 : g === "early" ? 1.5 : 1);
const isGood = (g: Grade) => g === "perfect" || g === "good";

/** Timing window in seconds from the moment of impact. */
export function gradePress(offset: number, widen = 1): Grade {
  const a = Math.abs(offset) / widen;
  return a < 0.075 ? "perfect" : a < 0.17 ? "good" : offset < 0 ? "early" : "late";
}

/** `levels` overrides cast members' levels (the party's current levels from the save). */
/** `kith` gives owned kith (by unit id) their real attributes and level, as they have been raised. */
/** `health` is how much of each ally's health (by unit id, 0..1) is left from earlier fights; missing means whole. */
export function createBattle(def: BattleDef, book: SkillBook, rng: Rng, levels: Record<string, number> = {}, gear: Record<string, Loadout> = {}, kith: Record<string, Kith> = {}, health: Record<string, number> = {}, pack: Record<string, number> = {}): BattleState {
  const units: Unit[] = def.units.map((u) => {
    const owned = u.kith ? kith[u.id] : undefined;
    const level = (owned ? Math.max(owned.level, GODLEE ? u.level || 0 : 0) : 0) || Math.max((u.cast && levels[u.cast]) || 0, u.level || 0) || (u.cast ? person(u.cast)?.level : undefined) || 1; // a written level is a floor: a guest fighter never comes in weaker than the story set
    const kit = u.cast ? gear[u.cast] : undefined;
    const stats = owned ? kithAttrs(level > owned.level ? { ...owned, level } : owned) : u.cast ? (kit ? withGear(attrsAt(u.cast, level), kit) : attrsAt(u.cast, level)) : GODLEE && u.side === "ally" && !u.kith && u.level ? attrsAt("rhea", level) : null; // God Lee recruits keep pace with Lee
    const grown = stats ? party.maxHp(stats, level) : 20;
    let max = (GODLEE && u.side === "ally" && u.cast && u.hp !== undefined ? Math.max(u.hp, grown) : u.hp ?? grown) + (kit ? gearHp(kit) : 0); // God Lee: levelling up shows in every fight, story ones too
    if (GODLEE && owned && u.side === "ally" && u.hp !== undefined) max += 2 * raisedGrit(level > owned.level ? { ...owned, level } : owned); // trained grit: 2 more health a point
    if (GODLEE && u.side === "ally" && !u.cast && !u.species && u.bonded && u.hp !== undefined && levels[u.bonded]) { // Charlee grows with Lee: 2 more health per level (audit 14: he must not out-health Lee)
      max = u.hp + 2 * Math.max(0, levels[u.bonded] - 1);
    }
    const left = u.side === "ally" && health[u.id] !== undefined ? Math.min(1, Math.max(0, health[u.id])) : 1;
    const hp = Math.max(1, Math.round(max * left));
    return { ...u, species: u.species ?? owned?.species, temperament: u.temperament ?? (u.id === "ash" ? undefined : owned?.temperament) /* Charlee has no critter personality */, hp, maxHp: max, level, stats, weapon: kit ? weaponPower(kit) : 1, gearTiming: kit ? gearTiming(kit) : 1, stunned: false, guardedBy: null, covered: false, calm: 0, calmed: false, soothe: 0, gone: false, steady: false, intent: null };
  });
  if (GODLEE && units.some((u) => u.id === "rhea" && u.side === "ally")) for (const u of units) if (u.id === "ash" && u.side === "ally") { u.benched = true; u.gone = true; } // Mathew 21 Dec: Charlee isn't in battles unless Lee is in real trouble (where Lee is Charlee, in part 8, he fights)
  // Mathew 21 Dec: "Make fights harder", by who is fighting: Lee alone (the fights were written for Lee and Charlee) gets softer foes, a full party much tougher ones (tutorial and practice fights stay as written)
  const friends = units.filter((u) => u.side === "ally" && !u.bonded && u.id !== "rhea" && !u.gone).length;
  const own = /^gl-(wild|quest)-/.test(def.id ?? "") ? FOES.wild + 0.2 * friends : def.tough ?? 0; let boost = !GODLEE || def.practice || def.coach ? { hp: 1, hit: 1 } : own ? { hp: own, hit: own } : !friends && units.some((u) => u.side === "ally" && u.bonded === "rhea" && u.id !== "ash") ? FOES.pair : friends === 1 && units.some((u) => u.side === "ally" && u.bonded && u.species && u.id !== "ash") ? FOES.trio : FOES.party[Math.min(friends, FOES.party.length - 1)], steep = own ? 1 : FOES.steep[def.id ?? ""] ?? 1; if (steep !== 1) boost = { hp: boost.hp * Math.sqrt(steep), hit: boost.hit * steep };
  if (boost.hp !== 1 || boost.hit !== 1) for (const u of units) if (u.side === "foe") { u.maxHp = Math.round(u.maxHp * boost.hp); u.hp = u.maxHp; u.weapon *= boost.hit; }
  const weight = muster(units) / boost.hp, total = units.reduce((n, u) => n + (u.side === "foe" ? u.maxHp : 0), 0);
  const nerve = GODLEE ? Math.min(weight, FOES.nerve / total) : weight; // God Lee: foes run when about a quarter of their health is left, however hardy they are (critter audit 13)
  foeKits(units, book);
  const s: BattleState = { boost, def, units, phase: "ally", turn: 0, round: 1, bond: 0, resolve: 100, nerve, routed: false, log: [...def.intro], deeds: {}, focus: {}, pack: Object.fromEntries(Object.entries({ ...pack, ...Object.fromEntries(Object.entries(def.pack ?? {}).map(([k, n]) => [k, (pack[k] ?? 0) + n])) }).filter(([k, n]) => n > 0 && (book[k]?.kind === "craft" || book[k]?.kind === "council" || (GODLEE && book[k]?.kind === "heal")))), used: {}, early: [], firstStrike: false };
  planIntents(s, book, rng);
  startRound(s);
  return s;
}

/** Fights are written for Rhea and one companion taking turns (Ash fights off Rhea's turns). Every extra fighter in
 *  the party makes the other side bigger (Mathew 2026-11-26: "tougher foes, scaled to party size"): one more of the
 *  rank and file for every two extra fighters, if the foes have any rank and file to spare, and every foe a little
 *  harder and harder-hitting, so the whole side weighs as much against the bigger party as it did against two. */
// God Lee: friends who come along must be worth bringing, so foes grow hardier for a bigger party but hit only a little harder
/** God Lee: how much hardier and harder-hitting every story foe is than written (tuned in tests/unit/critterBalance.test.ts:
 *  careful play wins nearly always, careless play can lose). */
export const FOES = {
  /** By how many friends fight beside Lee: none, one, two, three. */
  party: [{ hp: 0.73, hit: 0.7 }, { hp: 1.2, hit: 1.32 }, { hp: 1.5, hit: 1.8 }, { hp: 1.72, hit: 1.98 }],
  /** Lee with his critter and nobody else. */
  pair: { hp: 0.92, hit: 0.97 },
  /** Lee and one friend, with a critter or two (they made this party too strong: critter audit 13). */
  trio: { hp: 1.29, hit: 1.5 },
  /** Story fights written much harder than their neighbours: their blows times this, their health times its square root. */
  steep: { "gl-bell": 0.6, "gl-vent": 0.55, "gl-qanat": 0.6, "gl-raiders": 0.65, "gl-gorge": 0.55, "gl-lhraid": 0.5, "gl-cages": 0.85 } as Record<string, number>,
  /** Wild and quest critters (often Lee alone early on), and 0.2 more for each friend with him; League rings set their own (BattleDef.tough). */
  wild: 1.3,
  /** Fights that jump too far on Hard: the share of Hard's extra health and blows they take. */
  hard: { "gl-greyford": 0.4, "gl-road8c": 0.4, "gl-raiders": 0.5, "gl-lhraid": 0.7 } as Record<string, number>,
  /** How fast nerve goes against the foes' total health: higher, and they run with more health left. */
  nerve: 80,
};
/** How much hardier (health) and harder-hitting the foes get for each equipped critter on Lee's side. */
/** Good timing is what critters reward (Mathew 22 Dec: "make it more than just slightly easier if they have good timing but keep harder with bad timing"):
 *  `lead` + `guard` per critter: the share a well-timed block keeps out. Most of it comes with the FIRST critter, and `lone` (shared between them all) makes well-timed
 *  join-ins hit harder, because one critter is all Lee has early on (Mathew 22 Dec: one critter should "Help more"). `join`: how much of a critter's join-in is left after its owner's mistimed attack
 *  (at full strength, one critter made untimed fights easier: critter audit 15b). `ease`: each further critter toughens the foes a little less than the last, so full teams that mistime aren't hopeless. */
/** `over`: each level a critter stands above Lee counts as this much of another critter, so League champions don't walk through his last battles. */
export const TANDEM = { hp: 0.36, hit: 0.34, nerve: 0.31, over: 0.035, guard: 0.01, lead: 0.18, join: 0.6, lone: 0.2, ease: 0.8 };
/** How much harder a critter's move hits when its owner spends a turn ordering it. */
export const PET_ORDER = 4.5; // more than a free join-in (PET_FOLLOW x LEE_PET), since Lee gives up his own attack
/** How hard an equipped critter's join-in hits, against its move made on its own. */
export const PET_FOLLOW = 2.5;
/** How much harder Lee's own equipped critter joins in. */
export const LEE_PET = 1.2;
export const MUSTER = GODLEE ? { base: 2, hp: 0.6, hit: 0.35, maxExtra: 0 } : { base: 2, hp: 0.6, hit: 1.0, maxExtra: 2 };
const SPARE_SPOTS: [number, number][] = [[206, 130], [246, 92], [182, 128], [252, 116], [158, 110], [230, 82]];
/** How many critters came into the fight at their owners' sides. */
export const petCount = (units: Unit[]): number => (GODLEE ? units.filter((u) => u.side === "ally" && u.bonded && u.species && u.id !== "ash").length : 0);
/** The share a well-timed block keeps out with this many critters beside Lee's side. */
export const petGuard = (pets: number): number => (pets ? TANDEM.lead + TANDEM.guard * pets : 0);
export function muster(units: Unit[]): number {
  const foes = units.filter((u) => u.side === "foe"), takers = units.filter((u) => u.side === "ally" && !u.bonded && !(GODLEE && u.kith)).length; // God Lee: a critter at Lee's side never makes the foes stronger
  // God Lee: equipped critters fight in tandem and take no party place, but they make the side stronger, so the foes
  // grow hardier and hit harder for each one (tuned in tests/unit/critterBalance.test.ts)
  const pets = petCount(units); // every equipped critter (Mathew 21 Dec: harder the more are equipped)
  const lee = units.find((u) => u.id === "rhea")?.level ?? Infinity;
  const pull = pets && pets ** TANDEM.ease + TANDEM.over * units.reduce((n, u) => n + (u.side === "ally" && u.bonded && u.species && u.id !== "ash" ? Math.max(0, u.level - lee) : 0), 0);
  if (pets && foes.length) for (const f of foes) { f.maxHp = Math.round(f.maxHp * (1 + TANDEM.hp * pull)); f.hp = f.maxHp; f.weapon *= 1 + TANDEM.hit * pull; }
  const steady = 1 + TANDEM.nerve * pull; // and they hold their nerve longer: the critters' many small hits would otherwise rout them in a round
  if (!foes.length || takers <= MUSTER.base) return 1 / steady;
  const named = (n: string) => foes.filter((f) => f.name === n).length;
  // the rank and file: anyone there's more than one of, or in a wild pack the least of them (never a pack's leader)
  const least = Math.min(...foes.map((f) => f.level));
  const rank = foes.filter((f) => named(f.name) > 1 || (foes.every((x) => x.kith) && f.level === least && !/^the /i.test(f.name))).sort((a, b) => a.level - b.level || a.maxHp - b.maxHp);
  const extra = rank.length ? Math.min(MUSTER.maxExtra, Math.floor((takers - MUSTER.base) / 2)) : 0;
  const taken = foes.map((f) => f.at);
  for (let i = 0; i < extra; i++) {
    const at = SPARE_SPOTS.map((p) => ({ p, d: Math.min(...taken.map((t) => Math.hypot(t[0] - p[0], t[1] - p[1]))) })).sort((a, b) => b.d - a.d)[0].p;
    const src = rank[i % rank.length];
    const c: Unit = { ...src, id: `${src.id}-m${i + 1}`, at, row: at[0] >= 236 ? "back" : src.row, skills: [...src.skills] };
    taken.push(at); units.push(c); foes.push(c);
  }
  // what's left after the extra men is made up in hardiness and, more, in how hard they hit: long fights drag
  const r = takers / MUSTER.base, few = (foes.length - extra) / foes.length;
  const hard = Math.max(1, few * Math.pow(r, MUSTER.hp)), hit = Math.max(1, Math.pow(r, MUSTER.hit) * (extra ? 0.85 : 1));
  for (const f of foes) { f.maxHp = Math.round(f.maxHp * hard); f.hp = f.maxHp; f.weapon *= hit; }
  // a bigger, harder side takes more to break: its nerve wears down in step with its numbers and hardiness
  return few / hard / steady;
}

/** Seasoned foes know more than one trick. A foe written with a single basic move picks up others by level: soldiers
 *  learn to guard and throw smoke, the best of them to rally the rest; cats learn to maul, bucks to leap. Early
 *  fights stay simple. Foes written with their own list of moves keep it. */
const KITS: Record<string, [number, string][]> = {
  wstrike: [[6, "guard"], [12, "smoke"]],
  bow: [[14, "smoke"]],
  pounce: [[6, "maul"]],
  horns: [[9, "pounce"]],
  sling: [[10, "smoke"]],
};
function foeKits(units: Unit[], book: SkillBook): void {
  const foes = units.filter((u) => u.side === "foe");
  const lead = foes.filter((u) => !u.kith && u.skills[0] === "wstrike" && u.level >= 10).sort((a, b) => b.level - a.level)[0];
  for (const u of foes) {
    if (u.skills.length !== 1) continue;
    const add = (KITS[u.skills[0]] ?? []).filter(([lv, k]) => u.level >= lv && book[k] && !(u.kith && book[k].kind !== "melee" && book[k].kind !== "pounce")).map(([, k]) => k);
    if (u === lead && book.rally && foes.length > 1) add.push("rally");
    if (add.length) u.skills = [...u.skills, ...add];
  }
}

export const statsOf = (u: Unit): Attrs => u.stats ?? NEUTRAL;
/** How much wider this unit's timing windows are, from finesse. */
export const timingOf = (u: Unit): number => party.timing(statsOf(u)) * u.gearTiming;

export const unit = (s: BattleState, id: string): Unit => { const u = s.units.find((x) => x.id === id); if (!u) throw new Error(`no unit ${id}`); return u; };
export const alive = (u: Unit): boolean => u.hp > 0 && !u.gone;
export const sideOf = (s: BattleState, side: Side): Unit[] => s.units.filter((u) => u.side === side);
export const initiativeOf = (u: Unit): number => party.initiative(statsOf(u)) + (GODLEE ? headStart(u.temperament) : 0); // God Lee: a skittish critter is quick off the mark
const quickestFirst = (us: Unit[]): Unit[] => us.map((u, i) => ({ u, i })).sort((a, b) => initiativeOf(b.u) - initiativeOf(a.u) || a.i - b.i).map((x) => x.u);
/** Units that take their own turns, quickest first: bonded kith act off their partner's turns instead. */
export const fighters = (s: BattleState, side: Side): Unit[] => quickestFirst(sideOf(s, side).filter((u) => alive(u) && !u.bonded));
/** How much of a foe's next move the party can see (party.read). */
export const intentRead = (s: BattleState, f: Unit): 0 | 1 | 2 => s.sniffed || s.hqSight || s.spark && FORMS[formOf(s, s.spark.hero)].sight ? 2 : party.read(Math.max(0, ...fighters(s, "ally").map((u) => statsOf(u).wits)), statsOf(f));
/** How far ahead a foe must be on initiative to strike before the whole party. */
export const FIRST_STRIKE_MARGIN = 3;

/** Sets who strikes first this round: foes clearly quicker than every ally go before the party. */
function startRound(s: BattleState): void {
  const best = Math.max(0, ...fighters(s, "ally").map(initiativeOf));
  s.early = fighters(s, "foe").filter((f) => !f.stunned && f.intent && initiativeOf(f) >= best + FIRST_STRIKE_MARGIN).map((f) => f.id);
  s.firstStrike = s.early.length > 0;
  if (s.firstStrike) { s.phase = "foe"; s.log.push(`${s.early.map((id) => unit(s, id).name).join(" and ")} ${s.early.length > 1 ? "are" : "is"} quicker.`); }
}
export const kithOf = (s: BattleState, u: Unit): Unit | undefined => s.units.find((k) => k.bonded === u.id && alive(k));
/** God Lee: Charlee runs in front of the blow that would knock Lee out, takes it, drops on the attacker from the air, and dashes back
 *  to the side. He does it once a fight: the next blow like that lands (Mathew 21 Dec). */
function rescue(s: BattleState, c: Unit, by: Unit, ev: BattleEvent[], rng: Rng): void {
  const lee = s.units.find((x) => x.id === (s.spark?.hero ?? "rhea"));
  c.benched = false; c.gone = false; c.rescued = true; c.hp = c.maxHp;
  if (lee) { const spots: [number, number][] = [[26, 6], [24, -12], [22, 18], [-20, 14], [-18, -8]].map(([dx, dy]) => [lee.at[0] + dx, lee.at[1] + dy]); c.at = spots.find((p) => s.units.every((o) => o === c || o === lee || !alive(o) || o.side !== "ally" || Math.hypot(o.at[0] - p[0], o.at[1] - p[1]) > 16)) ?? spots[0]; }
  ev.push({ t: "rescue", id: c.id, foe: by.id }); s.log.push(`${c.name} leaps in front of Lee and takes the blow!`);
  if (alive(by)) ev.push({ t: "reaction", target: by.id, name: "Ear Glide Drop", note: `${c.name} spreads his ears, glides up and body-slams ${by.name}.` });
  if (alive(by)) hit(s, c, by, Math.round(roll(rng, [8, 12]) * (1 + 0.06 * Math.max(0, (lee?.level ?? 1) - 1))), ["Charlee hits back!"], ev, rng);
  c.benched = true; c.gone = true; ev.push({ t: "bolt", id: c.id }); s.log.push(`${c.name} dashes back to the side, panting. He can't do that again this fight!`);
}
/** God Lee: after its owner attacks (any attack: a swing, a gadget, the Light), each equipped critter joins in on the
 *  same foe (or the nearest one left) with its own first move that can reach it, at PET_FOLLOW. */
function petJoin(s: BattleState, book: SkillBook, u: Unit, k: string, t: Unit, grades: Grade[], ev: BattleEvent[], rng: Rng): void {
  const cheer = TANDEM.join + (1 + TANDEM.lone / petCount(s.units) - TANDEM.join) * (grades.filter(isGood).length / Math.max(1, grades.length)); // well-timed presses bring the critters in at full strength
  const sk = book[k]; if (!sk || t.side === u.side || sk.ally || !(sk.dmg || ["finisher", "art", "craft"].includes(sk.kind) || k.startsWith("god."))) return;
  for (const kin of kithsOf(s, u)) {
    if (!kin.species || kin.id === "ash" || s.phase === "won") continue;
    const foe = alive(t) ? t : sideOf(s, "foe").find((x) => alive(x) && !x.bonded); if (!foe) return;
    const mv = kin.skills.find((x) => book[x] && book[x].dmg && !book[x].ally && targetsFor(s, book, kin, x).includes(foe)) ?? "follow";
    const f = damage(book, kin, mv, foe, "none", rng); f.amt = Math.round(f.amt * PET_FOLLOW * cheer * (u.id === "rhea" ? LEE_PET : 1)); // Lee's own critter, his closest friend after Charlee, hits harder
    ev.push({ t: "follow", by: kin.id, target: foe.id });
    hit(s, kin, foe, f.amt, [book[mv]?.name ?? "Follow-up", ...f.tags], ev, rng);
    const ap = book[mv]?.apply as SciState | undefined; if (ap && alive(foe)) addState(foe, ap, ev);
    s.log.push(`${kin.name} joins in: ${book[mv]?.name ?? "a follow-up"}.`);
    addBond(s, 6, ev); // teamwork fills TEAM a little, whatever the timing
  }
}
/** A critter's move as its owner orders it ("pet.<move>"): the same move, made by the critter. */
export function petMove(book: SkillBook, m: string): void { if (!book[`pet.${m}`]) book[`pet.${m}`] = { ...book[m], note: `Your critter's move: ${book[m].note}` }; }
/** Everyone bonded to a fighter: Lee's Charlee and his equipped critter, or a friend's critter. */
export const kithsOf = (s: BattleState, u: Unit): Unit[] => s.units.filter((k) => k.bonded === u.id && alive(k));
const frontUp = (s: BattleState, side: Side) => sideOf(s, side).some((u) => alive(u) && u.row === "front");

/** The ally whose turn it is, if any. */
export function acting(s: BattleState): Unit | null { return s.phase === "ally" ? fighters(s, "ally")[s.turn] ?? null : null; }

/** Focus needed for a finisher, and bond spent on a kith art. */
export const FOCUS_FULL = 100, ART_COST = 40;

/** A character's finisher: their keepsake weapon's (fin.<type>), or the plain one. */
export function finisherOf(book: SkillBook, u: Unit): string {
  const type = u.cast ? keepsake(u.cast)?.type : undefined;
  return type && book[`fin.${type}`] ? `fin.${type}` : "finisher";
}
/** The art a bonded kith can be asked for: its family's (art.<family>), or the plain one. */
export function artOf(book: SkillBook, kin: Unit): string {
  const fam = kin.species ? SPECIES[kin.species]?.family : kin.look === "ash" ? "loftbuck" : undefined;
  return fam && book[`art.${fam}`] ? `art.${fam}` : "art.kith";
}

export function skillsFor(s: BattleState, u: Unit, book?: SkillBook): string[] {
  const ks = u.skills.slice();
  if (u.side !== "ally") return ks;
  const sp = s.spark;
  if (sp && sp.hero === u.id && sp.stage >= 1) {
    if (sp.stage === 1 && (sp.burst > 0 || sp.meter >= 100)) return ["god.blast"]; // the Light takes over: he can only aim it
    if (sp.burst > 0) return sp.stage >= 3 ? ["god.strike", "god.lens", "god.wave", "god.guard"] : ["god.strike", "god.mirror", "god.wave"];
    if (sp.stage >= 4) { ks.unshift("god.strike"); if (sp.meter >= 100) ks.unshift("god.spectrum", "god.wave"); }
    else if (sp.meter >= 100) ks.unshift("god.rise");
  }
  const kin = kithOf(s, u);
  const artKin = (GODLEE ? kithsOf(s, u).find((x) => x.species && x.id !== "ash") : undefined) ?? kin; // God Lee: the team move is the critter's, even once Charlee is in
  if (book && artKin && s.bond >= ART_COST) ks.unshift(artOf(book, artKin));
  if (s.bond >= 100 && kin && !(GODLEE && kin.species)) ks.unshift("call"); // God Lee: only Charlee answers a Call
  if (book && (s.focus[u.id] ?? 0) >= FOCUS_FULL) ks.unshift(finisherOf(book, u));
  if (GODLEE && book) for (const pet of kithsOf(s, u)) if (pet.species && pet.id !== "ash") for (const m of pet.skills) if (book[m] && !ks.includes(`pet.${m}`)) { petMove(book, m); ks.push(`pet.${m}`); } // the owner orders its critter's own moves
  if (book) for (const [k, n] of Object.entries(s.pack)) if (n > 0 && (!k.startsWith("council.") || (sp && sp.hero === u.id))) ks.push(k); // council calls are Lee's alone
  if (sp && kin && kin.id === "ash" && alive(kin) && !s.partnerUsed) ks.push(...PARTNER_MOVES); // only once Charlee is in the fight
  return ks;
}

/** Builds an ally's focus. */
function addFocus(s: BattleState, u: Unit, n: number): void { if (u.side === "ally" && !u.bonded && n > 0) s.focus[u.id] = Math.min(FOCUS_FULL, (s.focus[u.id] ?? 0) + n); }
const focusFor = (g: Grade, perfect: number, good: number): number => (g === "perfect" ? perfect : g === "good" ? good : 0);

export function targetsFor(s: BattleState, book: SkillBook, u: Unit, k: string): Unit[] {
  if (k.startsWith("pet.")) return targetsFor(s, book, u, k.slice(4)).slice().sort((a, b) => (a.side === u.side ? 0 : (a.guardedBy || a.shield ? 1 : 0)) - (b.side === u.side ? 0 : (b.guardedBy || b.shield ? 1 : 0))); // an ordered critter goes for a foe with no shield first
  const sk = book[k];
  if (sk.kind === "finisher" || sk.kind === "art" || sk.kind === "craft") return sideOf(s, u.side === "ally" ? "foe" : "ally").filter((x) => alive(x) && !x.bonded);
  if (sk.kind === "song") return s.units.filter((x) => alive(x) && x.kith);
  if (sk.kind === "council") return sk.ally ? [u] : sideOf(s, u.side === "ally" ? "foe" : "ally").filter((x) => alive(x) && !x.bonded);
  if (sk.kind === "call") { const pool = sideOf(s, "foe").filter(alive); return frontUp(s, "foe") ? pool.filter((x) => x.row === "front") : pool; }
  if (sk.ally) return sideOf(s, u.side).filter((x) => alive(x) && (sk.kind !== "guard" || x.id !== u.id) && !(sk.kind === "guard" && x.bonded));
  const es: Side = u.side === "ally" ? "foe" : "ally";
  const pool = sideOf(s, es).filter((x) => alive(x) && !x.bonded);
  if (sk.kind === "melee") return frontUp(s, es) && !sk.pierce ? pool.filter((x) => x.row === "front") : pool; // a long reach (Pitchfork prod) gets past the front row
  if (sk.kind === "pounce") return pool.slice().sort((a, b) => (a.row === "back" ? 0 : 1) - (b.row === "back" ? 0 : 1));
  return pool;
}

/** How many timed presses a move asks for (0 means it just happens). */
export function pressesFor(book: SkillBook, k: string): number {
  const kind = book[k].kind;
  if (book[k].hits) return book[k].hits!;
  return kind === "song" ? 3 : kind === "melee" || kind === "ranged" || kind === "pounce" || kind === "call" || kind === "finisher" || kind === "art" || kind === "craft" ? 1 : 0;
}

export function planIntents(s: BattleState, book: SkillBook, rng: Rng): void {
  for (const f of sideOf(s, "foe")) {
    f.intent = null;
    if (alive(f)) f.intent = foeChoice(s, book, f, rng);
  }
  // a boss with a big blow winds it up every third round, at the hero, and says so first
  const boss = s.def.boss ? sideOf(s, "foe")[0] : undefined, hero = (s.spark && s.units.find((u) => u.id === s.spark!.hero)) || sideOf(s, "ally")[0];
  if (boss && alive(boss) && hero && alive(hero) && boss.skills.includes("gl.greywave") && book["gl.greywave"] && s.round % 3 === 0) {
    boss.intent = { skill: "gl.greywave", target: hero.id };
    s.log.push(`${boss.name} gathers the grey into a wall. Brace!`);
  }
}

/** What a foe means to do this round, from everything it knows: it patches up a badly hurt friend, stands over
 *  one, smokes whoever is about to unleash a finisher, or hits, the heavier blows more often. It seldom does the
 *  same trick twice running. With one move it simply uses it. */
export function foeChoice(s: BattleState, book: SkillBook, f: Unit, rng: Rng): Intent | null {
  const usable = f.skills.filter((k) => book[k] && book[k].kind !== "song" && k !== "gl.greywave" && targetsFor(s, book, f, k).length); // the grey wave comes only when warned (planIntents)
  if (!usable.length) return null;
  const pick = (k: string): Unit => { const pool = targetsFor(s, book, f, k); return book[k].kind === "pounce" ? pool[0] : pool[Math.floor(rng() * pool.length)]; };
  if (usable.length === 1 && !book[usable[0]].ally && book[usable[0]].kind !== "stun") { const k = usable[0]; return { skill: k, target: pick(k).id }; }
  const hurt = sideOf(s, "foe").filter((x) => alive(x) && x.hp / x.maxHp < 0.5).sort((a, b) => a.hp / a.maxHp - b.hp / b.maxHp)[0];
  const again = (k: string): number => (f.lastSkill === k ? 0.4 : 1);
  const opts: { k: string; t: Unit; w: number }[] = [];
  for (const k of usable) {
    const sk = book[k], pool = targetsFor(s, book, f, k);
    if (sk.kind === "heal") { if (hurt && pool.includes(hurt)) opts.push({ k, t: hurt, w: 2.5 * again(k) }); continue; }
    if (sk.kind === "guard") { if (hurt && pool.includes(hurt)) opts.push({ k, t: hurt, w: 1.2 * again(k) }); continue; }
    if (sk.kind === "stun") {
      const t = pool.slice().sort((a, b) => (s.focus[b.id] ?? 0) - (s.focus[a.id] ?? 0))[0];
      opts.push({ k, t, w: ((s.focus[t.id] ?? 0) >= FOCUS_FULL * 0.7 ? 1.6 : 0.5) * again(k) }); continue;
    }
    const avg = sk.dmg ? (sk.dmg[0] + sk.dmg[1]) / 2 : 6;
    opts.push({ k, t: pick(k), w: (avg / 7) * (usable.length > 1 ? again(k) : 1) });
  }
  if (!opts.length) return null;
  let r = rng() * opts.reduce((n, o) => n + o.w, 0);
  for (const o of opts) { r -= o.w; if (r <= 0) return { skill: o.k, target: o.t.id }; }
  const o = opts[opts.length - 1]; return { skill: o.k, target: o.t.id };
}

function addBond(s: BattleState, n: number, ev: BattleEvent[]): void {
  if (n <= 0) return;
  const was = s.bond; s.bond = Math.min(100, s.bond + n);
  if (was < 100 && s.bond >= 100) ev.push({ t: "bondReady" });
}

function damage(book: SkillBook, u: Unit, k: string, t: Unit, g: Grade, rng: Rng, range?: [number, number], s0?: BattleState): { amt: number; tags: string[] } {
  let m = gradeMult(g); const tags: string[] = [];
  m *= party.power(statsOf(u), statsOf(t), book[k].kind === "ranged" ? "ranged" : "melee") * u.weapon;
  if (t.stunned) { m *= u.stats ? party.ambush(u.stats) : 1.4; tags.push("Ambush"); }
  if (u.steady) { m *= 1.5; u.steady = false; tags.push("Steadied"); }
  if (u.compat !== undefined) m *= compatPower(u.compat); // an equipped critter fights harder beside someone it likes
  if (u.ordered) { m *= PET_ORDER; u.ordered = false; } // God Lee: an owner orders its critter's own move
  if (t.brittle) { m *= 1.5; tags.push("Cracked"); }
  if (s0 && s0.hqGadget && u.id === s0.spark?.hero && book[k].kind === "ranged") m *= s0.hqGadget; // the workshop's better gadgets
  if (GODLEE) m *= dealtBy(u.temperament, u.hp > u.maxHp / 2) * takenBy(t.temperament); // critter personalities (kith/lore.ts)
  return { amt: Math.round(roll(rng, range ?? book[k].dmg ?? [1, 1]) * m), tags };
}

/** Who a finisher, art or crafted art reaches: the chosen foe, the chosen foe's row, or every foe. */
function areaOf(s: BattleState, sk: SkillDef, t: Unit): Unit[] {
  const pool = sideOf(s, t.side).filter((x) => alive(x) && !x.bonded);
  const rest = sk.area === "all" ? pool : sk.area === "front" ? pool.filter((x) => x.row === t.row) : [];
  return [t, ...rest.filter((x) => x !== t)];
}

/** The attribute each heavy move draws on: finishers nerve and wits, kith arts heart, crafted arts wits. */
export function artStat(sk: SkillDef, a: Attrs): number {
  return sk.kind === "finisher" ? (a.nerve + a.wits) / 2 + Math.max(a.might, a.finesse) / 4 : sk.kind === "art" ? a.heart : a.wits;
}
/** Damage for a finisher, art or crafted art: the move's attribute against the target's nerve (arts) or grit. */
function bigDamage(sk: SkillDef, u: Unit, t: Unit, g: Grade, rng: Rng, weapon: number): { amt: number; tags: string[] } {
  const a = statsOf(u), tg = statsOf(t), tags: string[] = [];
  let m = gradeMult(g) * Math.max(0.6, Math.min(2.6, (artStat(sk, a) + 12) / ((sk.kind === "art" ? tg.nerve : tg.grit) + 12)));
  if (sk.kind === "finisher") m *= weapon;
  if (t.stunned) { m *= party.ambush(a); tags.push("Ambush"); }
  if (t.brittle) { m *= 1.5; tags.push("Cracked"); }
  return { amt: Math.round(roll(rng, sk.dmg ?? [10, 14]) * m), tags };
}

function deed(s: BattleState, id: string, kind: string): void { const d = (s.deeds[id] ??= {}); d[kind] = (d[kind] ?? 0) + 1; }

/** Deals damage, applying a kith's cover or a guard. Returns the unit actually hit. */
function hit(s: BattleState, by: Unit, target: Unit, amt: number, tags: string[], ev: BattleEvent[], rng: Rng, pierce = false): Unit {
  let t = target, redirected: "cover" | "guard" | undefined;
  if (s.spark && t.mirror && by.side !== t.side && alive(by)) { // Spark's Mirror Bounce: the blow goes straight back
    t.mirror = false; ev.push({ t: "reaction", target: by.id, name: "Mirror Bounce", note: "Lee's light works like a mirror. The blow bounces back." });
    s.log.push(`Mirror Bounce! ${by.name}'s blow bounces off Lee's light.`);
    return hit(s, t, by, amt, ["Mirror Bounce"], ev, rng);
  }
  const hero = s.spark?.hero ?? "rhea";
  const kins = t.side === "ally" && !t.bonded ? kithsOf(s, t) : [];
  const k = kins.some((x) => x.covered) ? undefined : kins[0]; // one blow a round is taken for each fighter by its critter
  if (k && !k.covered && (!pierce || (k.compat ?? 0) >= PAL_COVER) && by.side === "foe") { k.covered = true; t = k; redirected = "cover"; s.log.push(`${k.name} shoulders in front of ${target.name} and takes the blow.`); }
  else if (t.guardedBy) { const gd = unit(s, t.guardedBy); if (alive(gd)) { t = gd; redirected = "guard"; s.log.push(`${gd.name} takes the blow for ${target.name}.`); } }
  if (!t.stunned && rng() < party.dodge(statsOf(t), statsOf(by))) { ev.push({ t: "dodge", by: by.id, target: t.id }); s.log.push(`${t.name} slips ${by.name}'s blow.`); return t; }
  const sp = s.spark;
  if (sp) { const fb = formOf(s, by.id), ft = formOf(s, t.id); if (fb) amt = Math.round(amt * FORMS[fb].pow); if (ft) amt = Math.max(1, Math.round(amt * (1 - FORMS[ft].guard))); }
  if (sp && t.shield && by.side !== t.side) { amt = Math.max(1, Math.round(amt * SHIELD_SOAK)); tags = [...tags, "Shielded"]; }
  if (GODLEE && t.id === hero && by.side === "foe" && t.hp - amt <= 0) { const c = s.units.find((x) => x.id === "ash" && x.benched && !x.rescued); if (c) { rescue(s, c, by, ev, rng); return c; } } // after dodge, critter, guard and shield have had their chance. Mathew 21 Dec: Charlee saves Lee from one knock-out blow, once a fight
  t.hp = Math.max(0, t.hp - amt);
  if (t.hp === 0 && s.def.boss && t.side === "foe" && t === sideOf(s, "foe")[0]) { // only the hero lands the last blow on a boss
    const hero = (sp && s.units.find((u) => u.id === sp.hero)) || sideOf(s, "ally")[0];
    if (hero && alive(hero) && by.id !== hero.id) { t.hp = 1; s.log.push(`${t.name} staggers, but won't fall. This one is for ${hero.name}.`); }
  }
  if (sp && !sp.sealed && s.def.mustBurst && t.side === "foe" && sp.burst === 0 && sp.stage < 4 && t.hp < t.maxHp / 3) {
    t.hp = Math.ceil(t.maxHp / 3);
    if (sp.meter < 100) { s.log.push(`${t.name} shrugs it off, and grabs for Charlee.`); addSpark(s, 100, ev); }
  }
  if (sp && t.side === "ally" && by.side === "foe" && (t.id === sp.hero || t.bonded === sp.hero)) {
    const dire = t.id === sp.hero ? t.hp < t.maxHp * 0.35 : t.hp === 0;
    addSpark(s, dire ? 100 : Math.round((amt / t.maxHp) * (sp.stage === 1 ? 150 : 110) * (t.bonded ? 1.3 : 1)), ev);
  }
  deed(s, by.id, "strike"); deed(s, t.id, redirected === "cover" ? "cover" : "struck");
  ev.push({ t: "hit", by: by.id, target: t.id, amt, tags, redirected, was: redirected ? target.id : undefined });
  if (t.side === "foe") s.resolve = Math.max(sp && !sp.sealed && s.def.mustBurst && sp.burst === 0 && sp.stage < 4 ? 30 : 0, s.resolve - (amt * 1.05 * party.shake(statsOf(by)) + (t.hp === 0 ? 15 : 0)) * (s.nerve ?? 1));
  s.log.push(`${by.name} hits ${t.name} for ${amt}.${t.hp === 0 ? ` ${t.name} goes down.` : ""}`);
  if (t.hp === 0 && t.bonded) { t.gone = true; ev.push({ t: "bolt", id: t.id }); s.log.push(GODLEE ? `${t.name} limps out of the fight. ${t.species ? "It" : "He"}'ll be fine after a rest.` : `${t.name} bolts back up the trail. He'll find you after.`); }
  else if (t.hp === 0) { t.intent = null; ev.push({ t: "down", id: t.id }); }
  return t;
}

/** An ally's move. grades holds one entry per press (see pressesFor). Advances the turn. */
export function act(s: BattleState, book: SkillBook, actorId: string, k: string, targetId: string, grades: Grade[], rng: Rng): BattleEvent[] {
  const u = unit(s, actorId), t = unit(s, targetId), ev: BattleEvent[] = [];
  if (s.phase !== "ally" || acting(s) !== u) throw new Error(`not ${actorId}'s turn`);
  if (!skillsFor(s, u, book).includes(k)) throw new Error(`${actorId} can't use ${k}`);
  if (!targetsFor(s, book, u, k).includes(t)) throw new Error(`${targetId} is not a target for ${k}`);
  const sp = s.spark;
  if (sp && sp.hero === u.id && god(k) && sp.stage < 4 && sp.burst === 0) { // the change: light pours out of him
    sp.burst = SPARK_TURNS[sp.stage]; sp.meter = 0; ev.push({ t: "transform", id: u.id });
    s.log.push(sp.stage === 1 ? "Light pours out of Lee like a sunrise. He can't stop it." : sp.stage === 2 ? "Lee focuses the Light. Spark!" : "Lee splits the Light into every colour. Blaze!");
  }
  if (sp && sp.hero === u.id && god(k) && k === "god.wave" && sp.stage >= 4) sp.meter = 0;
  if (k.startsWith("pet.")) { const pet = kithsOf(s, u).find((x) => x.species && x.id !== "ash" && x.skills.includes(k.slice(4))); if (pet) { pet.ordered = true; perform(s, book, pet, k.slice(4), t, grades, rng, ev); pet.ordered = false; } } // the critter makes its own move with its owner's whole turn behind it (PET_ORDER)
  else { perform(s, book, u, k, t, grades, rng, ev); if (GODLEE) petJoin(s, book, u, k, t, grades, ev, rng); }
  if (sp && k === "god.mirror" && alive(u)) { u.mirror = true; s.log.push("Lee's light turns to a mirror. The next blow on him will bounce."); }
  if (sp && k === "god.spectrum") spectrum(s, u, ev, rng);
  if (sp && sp.hero === u.id && god(k) && sp.burst > 0) { sp.burst--; if (sp.burst === 0) { sp.dizzy = sp.stage <= 2; s.log.push(sp.dizzy ? "The light goes out of Lee all at once. He sways." : "The light settles back inside Lee."); } }
  if (sp && sp.hero === u.id && !god(k)) { const g = grades[0] ?? "none"; addSpark(s, sp.stage >= 2 ? (g === "perfect" ? 14 : g === "good" ? 7 : 0) + (sp.stage >= 3 && book[k]?.kind !== "melee" ? 12 : 0) : 0, ev); }
  if (!checkEnd(s, ev)) {
    s.turn++;
    if (s.turn >= fighters(s, "ally").length) { s.phase = "foe"; s.turn = 0; }
    skipBlinded(s);
  }
  return ev;
}

/** An ally blinded by a foe's smoke loses their turn (and the smoke clears). */
function skipBlinded(s: BattleState): void {
  for (let u = acting(s); u?.stunned || (u && s.spark?.dizzy && s.spark.hero === u.id); u = acting(s)) {
    if (u.stunned) { u.stunned = false; s.log.push(`${u.name} is blinded by smoke and loses the turn.`); }
    else { s.spark!.dizzy = false; s.log.push(`${u.name} is dizzy and seeing stars. He loses the turn.`); }
    s.turn++;
    if (s.turn >= fighters(s, "ally").length) { s.phase = "foe"; s.turn = 0; }
  }
}

function perform(s: BattleState, book: SkillBook, u: Unit, k: string, t: Unit, grades: Grade[], rng: Rng, ev: BattleEvent[]): void {
  const sk = book[k], g = grades[0] ?? "none", ally = u.side === "ally";
  switch (sk.kind) {
    case "melee": case "ranged": case "pounce": {
      if (ally) {
        const d = damage(book, u, k, t, g, rng, undefined, s);
        let landed = hit(s, u, t, d.amt, d.tags, ev, rng), last = g;
        if (sk.hits && sk.hits > 1) { // a combo string: every beat after the first lands only if the one before was good
          let n = 1;
          for (let i = 1; i < sk.hits && isGood(grades[i - 1] ?? "none") && alive(landed); i++) {
            const gi = grades[i] ?? "none", b = damage(book, u, k, landed, gi, rng, sk.beat, s);
            landed = hit(s, u, landed, Math.max(1, b.amt), [], ev, rng); n++; last = gi;
          }
          if (n > 1) ev.push({ t: "combo", by: u.id, n });
        }
        science(s, book, u, landed, k, ev, rng);
        addBond(s, last === "perfect" ? 25 : last === "good" ? 10 : 0, ev);
        addFocus(s, u, focusFor(last, 30, 15));
        const kins = isGood(last) && alive(landed) && (sk.kind === "melee" || (s.spark && sk.kind === "ranged")) ? kithsOf(s, u).filter((x) => !(GODLEE && x.species && x.id !== "ash")) : []; // Charlee follows a good hit his own way (critters: petJoin)
        for (const kin of kins) {
          if (!alive(landed)) break;
          ev.push({ t: "follow", by: kin.id, target: landed.id });
          const f = damage(book, kin, "follow", landed, "none", rng);
          if (s.spark && landed.states?.airborne) { // team-up: Charlee glides up on his ears and brings them down
            delete landed.states.airborne;
            ev.push({ t: "reaction", target: landed.id, name: "Ear Glide Drop", note: "Charlee glides up on his ears and body-slams them down." });
            hit(s, kin, landed, f.amt * 3, ["Team-up!", ...f.tags], ev, rng);
          } else if (s.spark && sk.kind === "ranged") {
            hit(s, kin, landed, f.amt + 2, ["Fetch and Fling", ...f.tags], ev, rng);
          } else hit(s, kin, landed, f.amt, ["Follow-up", ...f.tags], ev, rng);
        }
      } else {
        const brace = braceMult(g) * (isGood(g) ? 1 - petGuard(petCount(s.units)) : 1) * (g === "perfect" || g === "good" ? party.brace(statsOf(t)) : 1);
        const struck = hit(s, u, t, Math.max(1, Math.round(roll(rng, sk.dmg ?? [1, 1]) * brace * u.weapon * (s.foeDmg ?? 1) * party.power(statsOf(u), statsOf(t), sk.kind === "ranged" ? "ranged" : "melee"))), [], ev, rng, !!(s.spark && sk.pierce));
        if (s.spark && sk.wipe) { let any = false; for (const x of sideOf(s, u.side)) { if (x.states && Object.keys(x.states).length) any = true; delete x.states; x.brittle = 0; } if (any) { ev.push({ t: "reaction", target: u.id, name: "Grey Drain", note: "The grey soaks up the colour of everything Lee set up." }); s.log.push("The grey drains every trick Lee set up."); } }
        if (s.spark && g === "perfect" && alive(struck) && !struck.bonded && alive(u) && sk.kind !== "ranged") { // God Lee: a perfect block turns straight into a counter
          ev.push({ t: "counter", by: struck.id, target: u.id });
          hit(s, struck, u, roll(rng, [3, 6]), ["Counter!"], ev, rng);
        }
        addBond(s, g === "perfect" ? 20 : g === "good" ? 8 : 0, ev);
        addFocus(s, t, focusFor(g, 25, 12));
      }
      break;
    }
    case "heal": { if (s.pack[k] !== undefined) { s.pack[k] = Math.max(0, s.pack[k] - 1); s.used[k] = (s.used[k] ?? 0) + 1; } // an item from the pack is used up
      const n = Math.min(Math.round((sk.frac ? t.maxHp * sk.frac : (sk.amt ?? 0) * party.care(statsOf(u))) * (GODLEE ? healBy(u.temperament) : 1)), t.maxHp - t.hp); /* a gentle critter heals more */ t.hp += n; ev.push({ t: "heal", by: u.id, target: t.id, amt: n }); s.log.push(`${u.name} rallies ${t.name} (+${n}).`); addFocus(s, u, 25); break; }
    case "stun": { t.stunned = true; ev.push({ t: "stun", by: u.id, target: t.id }); s.log.push(`${u.name} throws a smoke pot. ${t.name} is blinded and loses its move.`); addFocus(s, u, 25); break; }
    case "guard": { for (const x of sideOf(s, u.side)) if (x.guardedBy === u.id) x.guardedBy = null; t.guardedBy = u.id; ev.push({ t: "guard", by: u.id, target: t.id }); s.log.push(`${u.name} stands in front of ${t.name}.`); addFocus(s, u, 20); break; }
    case "song": {
      const hits = grades.filter(isGood).length, perfects = grades.filter((x) => x === "perfect").length;
      addFocus(s, u, 8 * hits);
      if (t.side === u.side) {
        t.steady = true; const n = Math.min(Math.round((4 + hits * 3) * party.care(statsOf(u)) * (s.songBoost ?? 1)), t.maxHp - t.hp); t.hp += n; addBond(s, 10 + perfects * 10, ev);
        ev.push({ t: "steady", by: u.id, target: t.id, amt: n }); s.log.push(`${u.name} ${GODLEE ? "whistles" : "sings"}. ${t.name} steadies.`);
      } else {
        const reach = songReach(t.temperament, t.hp / t.maxHp);
        if (reach === 0) { ev.push({ t: "calm", by: u.id, target: t.id, calm: t.calm, left: false }); s.log.push(`The ${t.name.toLowerCase()} tosses its head. It won't listen while it thinks it's winning.`); break; }
        t.calm = Math.min(100, t.calm + Math.round((18 + hits * 14 + perfects * 6) * party.care(statsOf(u)) * reach * (s.songBoost ?? 1))); t.soothe += perfects; addBond(s, perfects * 8, ev);
        const left = t.calm >= 100;
        if (left) { t.intent = null; t.gone = true; t.calmed = true; s.resolve = Math.max(0, s.resolve - 15 * (s.nerve ?? 1)); }
        ev.push({ t: "calm", by: u.id, target: t.id, calm: t.calm, left });
        s.log.push(left ? (t.species ? `The ${t.name.toLowerCase()} stops, listening. It backs off to the edge of the field, and stays there.` : `The ${t.name.toLowerCase()} stops, listening. It slinks away into the dark.`) : `${u.name} ${GODLEE ? "whistles" : "sings"}. The ${t.name.toLowerCase()}'s ears go back, then forward.`);
      }
      break;
    }
    case "call": {
      const kin = kithOf(s, u); if (!kin) break;
      s.bond = 0; deed(s, kin.id, "call"); ev.push({ t: "call", by: u.id, kith: kin.id }); s.log.push(`${u.name} calls. ${kin.name} comes.`);
      const line = targetsFor(s, book, u, "call");
      line.forEach((t2, i) => { if (!alive(t2)) return; const d = damage(book, kin, "call", t2, g, rng); hit(s, kin, t2, d.amt, i === 0 ? ["Call", ...d.tags] : d.tags, ev, rng); });
      if (s.spark) { // God Lee: Charlee shakes himself dry over everyone (Puddle Shake)
        ev.push({ t: "reaction", target: line[0]?.id ?? kin.id, name: "Puddle Shake", note: "Charlee shakes himself dry all over them. Everyone is wet." });
        for (const t2 of line) if (alive(t2)) addState(t2, "wet", ev);
      }
      break;
    }
    case "council": { councilCall(s, u, k, t, rng, ev); break; }
    case "partner": { // God Lee: Charlee's own move, once a fight
      const kin = kithOf(s, u); if (!kin || !alive(kin)) break;
      s.partnerUsed = true; deed(s, kin.id, "call");
      if (k === "ch.sniff") {
        t.shield = false; s.sniffed = true;
        ev.push({ t: "reaction", target: t.id, name: "Sniff!", note: `${kin.name} sniffs out the weak spot. Its shield is no use now, and every foe's plan shows.` });
        s.log.push(`${kin.name} sniffs out ${t.name}'s weak spot.`);
      } else if (k === "ch.glide") {
        ev.push({ t: "reaction", target: t.id, name: "Ear Glide Drop", note: `${kin.name} spreads his ears, glides up and body-slams it.` });
        const f = damage(book, kin, "follow", t, g, rng); hit(s, kin, t, f.amt * 3 + 4, ["Ear Glide Drop", ...f.tags], ev, rng);
      } else {
        ev.push({ t: "reaction", target: t.id, name: "Fetch!", note: `${kin.name} snatches its weapon and runs off with it. It loses its move.` });
        hit(s, kin, t, roll(rng, [2, 3]), ["Fetch"], ev, rng); if (alive(t)) { t.stunned = true; t.intent = null; ev.push({ t: "stun", by: kin.id, target: t.id }); }
      }
      break;
    }
    case "finisher": case "art": case "craft": {
      const kin = sk.kind === "art" ? ((GODLEE ? kithsOf(s, u).find((x) => x.species && x.id !== "ash") : undefined) ?? kithOf(s, u)) : undefined; // God Lee: the team move is the critter's
      if (sk.kind === "art" && !kin) break;
      if (sk.kind === "finisher") { s.focus[u.id] = 0; s.log.push(`${u.name}: ${sk.name}!`); }
      if (sk.kind === "art") { s.bond = Math.max(0, s.bond - ART_COST); deed(s, kin!.id, "call"); s.log.push(GODLEE ? `${u.name} calls ${kin!.name}. ${sk.name}!` : `${u.name} asks ${kin!.name} for everything. ${sk.name}!`); }
      if (sk.kind === "craft") { s.pack[k] = (s.pack[k] ?? 1) - 1; s.used[k] = (s.used[k] ?? 0) + 1; s.log.push(`${u.name} throws a ${sk.name.toLowerCase()}.`); }
      const by = kin ?? u, tag = sk.kind === "finisher" ? sk.name : sk.kind === "art" ? (GODLEE ? "Team move" : "Kith art") : sk.name;
      const shakeWas = s.resolve;
      for (const [i, t2] of areaOf(s, sk, t).entries()) {
        if (!alive(t2)) continue;
        const d = bigDamage(sk, u, t2, g, rng, by.weapon);
        const landed = hit(s, by, t2, d.amt, i === 0 ? [tag, ...d.tags] : d.tags, ev, rng);
        if (sk.stun && landed === t2 && alive(t2) && t2.id === t.id) { t2.stunned = true; ev.push({ t: "stun", by: by.id, target: t2.id }); }
        if (i === 0) science(s, book, by, landed, k, ev, rng);
      }
      if (sk.shake) s.resolve = Math.max(0, s.resolve - (shakeWas - s.resolve) * (sk.shake - 1));
      break;
    }
  }
}

/** Foes that will still act this foe phase, in order. */
/** The foes still to act this phase, quickest first: only the quick ones during a first strike. */
export const foeQueue = (s: BattleState): Unit[] => fighters(s, "foe").filter((f) => (s.firstStrike ? s.early.includes(f.id) : !s.early.includes(f.id)));

/** What a foe is about to do: refreshes a stale intent (dead or gone target). null = no move. */
export function foeMove(s: BattleState, book: SkillBook, foeId: string, rng: Rng): Intent | "stunned" | null {
  const f = unit(s, foeId);
  if (!alive(f)) return null;
  if (f.stunned) return "stunned";
  if (!f.intent || !alive(unit(s, f.intent.target))) { planIntents(s, book, rng); }
  return f.intent;
}

/** One foe acts. grade is the player's brace for the attack. */
export function foeAct(s: BattleState, book: SkillBook, foeId: string, grade: Grade, rng: Rng): BattleEvent[] {
  const f = unit(s, foeId), ev: BattleEvent[] = [];
  if (s.phase !== "foe") throw new Error("not the foes' turn");
  const mv = foeMove(s, book, foeId, rng);
  if (mv === "stunned") { f.stunned = false; ev.push({ t: "stumble", id: f.id }); s.log.push(GODLEE ? `${f.name} loses its move.` : `${f.name} stumbles in the smoke.`); return ev; }
  if (!mv) return ev;
  perform(s, book, f, mv.skill, unit(s, mv.target), [grade], rng, ev);
  f.lastSkill = mv.skill; f.intent = null;
  checkEnd(s, ev);
  return ev;
}

/**
 * After the foes have acted. After a first strike, the party takes its turns. After the rest, the round
 * ends: guards and covers reset, next round's intents are shown, and the quick foes strike first again.
 */
export function endRound(s: BattleState, book: SkillBook, rng: Rng): void {
  if (s.phase === "won" || s.phase === "lost") return;
  if (s.firstStrike) { s.firstStrike = false; s.phase = "ally"; s.turn = 0; skipBlinded(s); return; }
  for (const u of s.units) {
    u.guardedBy = null; u.covered = false;
    if (u.brittle) u.brittle--;
    if (u.states) for (const k of Object.keys(u.states) as SciState[]) if (--u.states[k]! <= 0) delete u.states[k];
  }
  s.round++; s.turn = 0; s.phase = "ally"; s.log.push(`Round ${s.round}.`);
  planIntents(s, book, rng);
  const fh = s.spark ? formOf(s, s.spark.hero) : 0, wave = sideOf(s, "foe").some((f) => f.intent?.skill === "gl.greywave");
  if (fh && FORMS[fh].heal && !wave) { for (const u of sideOf(s, "ally")) if (alive(u)) u.hp = Math.min(u.maxHp, u.hp + Math.ceil(u.maxHp * FORMS[fh].heal)); s.log.push("God Lee's light warms everyone on his side."); }
  startRound(s);
  if (s.phase === "ally") skipBlinded(s);
}

export function checkEnd(s: BattleState, ev: BattleEvent[]): boolean {
  if (s.phase === "won" || s.phase === "lost") return true;
  const standing = sideOf(s, "foe").filter(alive);
  if (!standing.length || (s.resolve <= 0 && !s.def.boss && !s.def.noRout)) {
    s.phase = "won"; s.routed = standing.length > 0;
    if (s.routed) { for (const f of standing) { f.gone = true; f.intent = null; } ev.push({ t: "rout", ids: standing.map((f) => f.id) }); }
    s.log.push(s.routed ? (GODLEE ? (s.units.filter((x) => x.side === "foe").length > 1 ? "They lose their nerve and run." : "They lose their nerve and back away.") : "The patrol's nerve breaks. They run.") : (GODLEE ? "The fight is won." : "The trail goes quiet."));
    ev.push({ t: "end", result: "won" }); return true;
  }
  if (!fighters(s, "ally").length) { s.phase = "lost"; s.log.push(GODLEE ? "You're beaten back." : "You're driven back up the trail."); ev.push({ t: "end", result: "lost" }); return true; }
  return false;
}

/** Small seeded generator so fights replay exactly in tests. */
export function seeded(seed: number): Rng {
  let a = seed >>> 0;
  return () => { a = (a + 0x6d2b79f5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}

/** Wounds carry over between fights. After a win each ally gets back part of what they lost (a breather, a
 *  bandage), not all of it; anyone who went down gets up hurt. Only rest in a town or camp heals fully.
 *  Returns what's left of each ally's health (0..1), by unit id; whole allies are left out. */
export const RECOVER = 0.35, GET_UP = 0.25;
export function afterBattle(s: BattleState): Record<string, number> {
  const out: Record<string, number> = {};
  for (const u of s.units) {
    if (u.side !== "ally") continue;
    const now = u.hp <= 0 ? GET_UP : u.hp / u.maxHp, left = Math.min(1, now + (1 - now) * RECOVER);
    if (left < 0.995) out[u.id] = Math.round(left * 100) / 100;
  }
  return out;
}

// ---------------- leaving a fight the story doesn't need ----------------
const avg = (xs: number[]) => (xs.length ? xs.reduce((a, b) => a + b, 0) / xs.length : 0);
const finesseOf = (u: Unit) => u.stats?.finesse ?? NEUTRAL.finesse;

/** The chance that the party gets clear: about even, better the quicker the party is than the foes. */
export function fleeChance(s: BattleState): number {
  if (s.def.practice) return 1; // a practice round: stop whenever you like
  const d = avg(fighters(s, "ally").map(finesseOf)) - avg(fighters(s, "foe").map(finesseOf));
  return Math.max(0.25, Math.min(0.95, 0.55 + d * 0.03));
}

/** Tries to run. Success ends the fight; failure costs the party the rest of its turn. */
export function tryFlee(s: BattleState, rng: Rng): boolean {
  if (s.phase !== "ally") return false;
  if (rng() < fleeChance(s)) { s.escaped = "fled"; s.log.push("You get clear of them."); return true; }
  s.log.push("They cut you off. There's no way out this turn.");
  s.phase = "foe"; s.turn = 0;
  return false;
}

/** Foes so much weaker than the party that it can simply let them go: five levels below its weakest, or a quarter of its strength. */
export function canRelease(s: BattleState): boolean {
  const foes = fighters(s, "foe"), allies = fighters(s, "ally");
  if (!foes.length || !allies.length) return false;
  const byLevel = Math.min(...allies.map((u) => u.level)) >= Math.max(...foes.map((u) => u.level)) + 5;
  const byStrength = allies.reduce((n, u) => n + u.hp, 0) >= 4 * foes.reduce((n, u) => n + u.hp, 0);
  return byLevel || byStrength;
}

/** Lets the foes go: they back away and leave the field. */
export function release(s: BattleState): string[] {
  const ids = fighters(s, "foe").map((u) => u.id);
  for (const id of ids) unit(s, id).gone = true;
  s.escaped = "released"; s.log.push("They see the odds, and back away. You let them go.");
  return ids;
}

/** What auto battle does for an ally: a ready finisher or art first, a heal for anyone badly hurt, else the first plain attack on the weakest foe. */
export function autoChoice(s: BattleState, book: SkillBook, u: Unit): { skill: string; target: string } | null {
  const ks = skillsFor(s, u, book).filter((k) => book[k]?.kind !== "craft" && !k.startsWith("pet.")); // auto battle leaves the critter to join in on its own
  const pick = (k: string, prefer: (t: Unit) => number) => {
    const ts = targetsFor(s, book, u, k); if (!ts.length) return null;
    return { skill: k, target: ts.slice().sort((a, b) => prefer(a) - prefer(b))[0].id };
  };
  const foeFirst = (t: Unit) => (t.side === u.side ? 1e6 : 0) + t.hp;
  if (s.spark) { // God Lee: play it smart. Set off a reaction if one is waiting, and work on the shields
    const foes = sideOf(s, "foe").filter((f) => alive(f) && !f.bonded);
    for (const k of ks) for (const t of targetsFor(s, book, u, k)) if (t.side !== u.side && previewReaction(s, book, k, t)) return { skill: k, target: t.id };
    const shielded = foes.find((f) => f.shield);
    if (shielded) {
      if (ks.includes("ch.sniff")) return { skill: "ch.sniff", target: shielded.id };
      const adds = new Set(ks.flatMap((k) => [book[k].apply, book[k].knock ? "knock" : undefined]));
      for (const k of ks) { const st = book[k].apply; if (st && !shielded.states?.[st] && REACTIONS.some((r) => r.on === st && adds.has(r.add)) && targetsFor(s, book, u, k).includes(shielded)) return { skill: k, target: shielded.id }; }
    }
  }
  const hurt = fighters(s, "ally").some((a) => a.hp < a.maxHp * 0.35);
  const heal = ks.find((k) => book[k].kind === "heal" && s.pack[k] === undefined); // auto battle never spends the pack's salves
  if (hurt && heal) { const c = pick(heal, (t) => (t.side === u.side ? t.hp / t.maxHp : 9)); if (c) return c; }
  for (const kind of ["finisher", "art", "melee", "ranged", "pounce"]) {
    const k = ks.find((x) => book[x].kind === kind); if (!k) continue;
    const c = pick(k, foeFirst); if (c && unit(s, c.target).side !== u.side) return c;
  }
  for (const k of ks) { const c = pick(k, foeFirst); if (c) return c; }
  return null;
}

// ---------------- Battles 2.0 (God Lee only): science states and reactions ----------------
/** How long a state stays on a fighter, in rounds (it wears off at the end of each round). */
export const STATE_ROUNDS = 2;
export interface Reaction { name: string; on: SciState; add: SciState | "light" | "knock"; note: string; science: string; }
/** Every reaction is real science; the Combo Book explains each one. */
export const REACTIONS: Reaction[] = [
  { name: "Shock Chain", on: "wet", add: "charged", note: "The zap jumps through every wet foe.", science: "Water with salts in it carries electricity, so a shock spreads through everything that's wet." },
  { name: "Flash Freeze", on: "wet", add: "cold", note: "Frozen solid. It loses its move.", science: "Water freezes at 0 \u00b0C. Splash it, chill it, and it locks up." },
  { name: "Thermal Crack", on: "hot", add: "cold", note: "Its armour cracks. It takes half as much again.", science: "Heating then suddenly cooling something hard makes it crack: thermal shock." },
  { name: "Thermal Crack", on: "cold", add: "hot", note: "Its armour cracks. It takes half as much again.", science: "Heating then suddenly cooling something hard makes it crack: thermal shock." },
  { name: "Pop!", on: "fizzy", add: "hot", note: "The gas bursts over the whole row.", science: "Heat makes gas expand. Trapped gas builds pressure until it bursts." },
  { name: "Pop!", on: "hot", add: "fizzy", note: "The gas bursts over the whole row.", science: "Heat makes gas expand. Trapped gas builds pressure until it bursts." },
  { name: "Sticky Slam", on: "airborne", add: "sticky", note: "It lands stuck fast and loses its move.", science: "Glue works by adhesion: it grips both surfaces and won't let go." },
  { name: "Sticky Slam", on: "sticky", add: "airborne", note: "It lands stuck fast and loses its move.", science: "Glue works by adhesion: it grips both surfaces and won't let go." },
  { name: "Domino", on: "wobbly", add: "knock", note: "Knocked flying into the one behind it.", science: "Momentum passes on: a moving body pushes the next one along, like dominoes." },
  { name: "Rainbow Glare", on: "dazzled", add: "light", note: "The Light splits into colours and blinds the whole row.", science: "A prism splits white light into all the colours of the rainbow." },
  { name: "Overcharge", on: "charged", add: "light", note: "The Light rides the charge for a huge hit.", science: "Light and electricity are both forms of energy, and energy can change from one form to another." },
];

function addState(t: Unit, st: SciState, ev: BattleEvent[]): void {
  if (GODLEE && st === "wobbly" && t.temperament === "steady") return; // a steady critter never wobbles
  (t.states ??= {})[st] = STATE_ROUNDS;
  ev.push({ t: "state", target: t.id, state: st });
}

/** After a move lands: sets off a reaction if it meets a state already on the foe, else leaves its own state. */
function science(s: BattleState, book: SkillBook, by: Unit, t: Unit, k: string, ev: BattleEvent[], rng: Rng): void {
  if ((!s.spark && !GODLEE) || !alive(t) || t.side === by.side) return; // God Lee: the gadgets' science works from the first fight, before he has his Light
  const sk = book[k], adds: (SciState | "light" | "knock")[] = [];
  if (sk.apply) adds.push(sk.apply);
  if (sk.knock) adds.push("knock");
  if (god(k)) adds.push("light");
  for (const add of adds) {
    const r = REACTIONS.find((x) => x.add === add && t.states?.[x.on]);
    if (r) { react(s, by, t, r, ev, rng); return; }
  }
  if (sk.apply) addState(t, sk.apply, ev);
}

function react(s: BattleState, by: Unit, t: Unit, r: Reaction, ev: BattleEvent[], rng: Rng): void {
  delete t.states![r.on];
  const broke = !!t.shield; t.shield = false;
  ev.push({ t: "reaction", target: t.id, name: r.name, note: broke ? `Shield broken! ${r.note}` : r.note });
  s.log.push(`${r.name}! ${broke ? `${t.name}'s shield shatters. ` : ""}${r.note}`);
  const foes = sideOf(s, t.side).filter((x) => alive(x) && !x.bonded);
  switch (r.name) {
    case "Shock Chain": for (const x of [t, ...foes.filter((x) => x !== t && x.states?.wet)]) { if (x.states) delete x.states.wet; if (alive(x)) hit(s, by, x, roll(rng, [6, 9]), ["Shock Chain"], ev, rng); } break;
    case "Flash Freeze": case "Sticky Slam": t.stunned = true; ev.push({ t: "stun", by: by.id, target: t.id }); break;
    case "Thermal Crack": t.brittle = 3; break;
    case "Pop!": for (const x of [t, ...foes.filter((x) => x !== t && x.row === t.row)]) if (alive(x)) hit(s, by, x, roll(rng, [7, 11]), ["Pop!"], ev, rng); break;
    case "Domino": { const next = foes.find((x) => x !== t); hit(s, by, t, roll(rng, [3, 5]), ["Domino"], ev, rng); if (next && alive(next)) hit(s, by, next, roll(rng, [6, 9]), ["Domino"], ev, rng); break; }
    case "Rainbow Glare": for (const x of foes.filter((x) => x.row === t.row)) { x.stunned = true; ev.push({ t: "stun", by: by.id, target: x.id }); } break;
    case "Overcharge": hit(s, by, t, roll(rng, [10, 14]), ["Overcharge"], ev, rng); break;
  }
}

/** How much of a blow a shield lets through. */
export const SHIELD_SOAK = 0.35;
/** God Lee: the lighthouse council. Each seated member (flag chair.<id>) can be called on, but only one call a fight.
 *  They come in through the battle's pack as council.<id> (1 each); calling one spends them all. */
export const COUNCIL = ["nan", "panic", "brakk", "marisol", "clatter", "mayor", "snooze", "root"];
/** Whether a council member can sensibly answer in this fight: not someone already in it, no biscuit with Charlee away, nobody while Lee is caged. */
export function councilFits(c: string, def: BattleDef): boolean {
  if (def.practice || /cages/.test(def.id)) return false;
  if (def.units.some((u) => u.id === c || u.cast === c)) return false;
  if (c === "snooze" && !def.units.some((u) => u.id === "ash" && u.side === "ally")) return false;
  return def.units.some((u) => u.id === "rhea" && u.side === "ally");
}
function councilCall(s: BattleState, u: Unit, k: string, t: Unit, rng: Rng, ev: BattleEvent[]): void {
  s.councilUsed = (s.councilUsed ?? 0) + 1; s.pack[k] = 0;
  if (s.councilUsed >= (s.hqCalls ?? 1)) for (const c of Object.keys(s.pack)) if (c.startsWith("council.")) s.pack[c] = 0; // the council hall lets more than one answer
  const foes = fighters(s, "foe"), allies = sideOf(s, "ally").filter(alive);
  switch (k) {
    case "council.nan": {
      const sp = s.spark;
      if (sp && sp.hero === u.id && sp.burst === 0 && !sp.sealed) { sp.meter = Math.min(100, sp.meter + 50); s.log.push("Nan Tilly's voice: \"Breathe, Lee. Let the Light come.\" Lee's Light fills by half."); }
      else { s.focus[u.id] = FOCUS_FULL; s.log.push("Nan Tilly's voice: \"Steady, Lee.\" His finisher is ready."); }
      break;
    }
    case "council.panic": for (const a of allies) { const n = Math.ceil(a.maxHp * 0.3); a.hp = Math.min(a.maxHp, a.hp + n); ev.push({ t: "heal", by: u.id, target: a.id, amt: n }); } s.log.push("Dr Panic rushes in with her tonic. Everyone gets health back."); break;
    case "council.brakk": s.log.push(`Brakk charges in at ${t.name}!`); hit(s, { ...u, name: "Brakk" }, t, roll(rng, [18, 26]), ["Brakk's charge"], ev, rng); break; // the hit is Brakk's, not Lee's
    case "council.marisol": s.log.push("BOOM! Captain Ami's ship cannon fires!"); for (const f of foes) { hit(s, { ...u, name: "Ami's cannon" }, f, roll(rng, [7, 10]), ["Ami's cannon"], ev, rng); if (alive(f)) addState(f, "wet", ev); } s.log.push("Sea spray soaks every foe. They're all Wet."); break;
    case "council.clatter": t.stunned = true; ev.push({ t: "stun", by: u.id, target: t.id }); s.log.push(`Clatter jingles a warning: ${t.name}'s plan is spoiled and it loses its move.`); break;
    case "council.mayor": for (const f of foes) addState(f, "wobbly", ev); s.log.push("The Mayor makes a VERY long speech. Every foe is yawning and Wobbly."); break;
    case "council.snooze": s.partnerUsed = false; s.bond = Math.min(100, s.bond + 40); s.log.push("Snooze throws Charlee a biscuit from the stores. His move is ready again, and his call fills up."); break;
    case "council.root": for (const f of foes) addState(f, "sticky", ev); s.log.push("The Root Warden's roots creep up every foe's boots. They're all Sticky."); break;
  }
}

/** Charlee's once-a-fight moves (God Lee): sniff out a weak spot, glide in, or fetch a foe's weapon. */
export const PARTNER_MOVES = ["ch.sniff", "ch.glide", "ch.fetch"];

/** What a move would set off on this foe, if anything: the reaction preview over a target (God Lee). */
export function previewReaction(s: BattleState, book: SkillBook, k: string, t: Unit): Reaction | null {
  if ((!s.spark && !GODLEE) || !t.states) return null;
  const sk = book[k]; if (!sk) return null;
  const adds: (SciState | "light" | "knock")[] = [];
  if (sk.apply) adds.push(sk.apply);
  if (sk.knock) adds.push("knock");
  if (god(k)) adds.push("light");
  for (const add of adds) { const r = REACTIONS.find((x) => x.add === add && t.states?.[x.on]); if (r) return r; }
  return null;
}

/** God Lee's Spectrum: every colour at once sets off every reaction waiting on every foe, and breaks every shield. */
function spectrum(s: BattleState, by: Unit, ev: BattleEvent[], rng: Rng): void {
  for (const f of sideOf(s, "foe")) {
    if (!alive(f)) continue;
    for (const st of Object.keys(f.states ?? {}) as SciState[]) {
      const r = REACTIONS.find((x) => x.on === st); if (r && alive(f) && f.states?.[st]) react(s, by, f, r, ev, rng);
    }
    f.shield = false;
  }
}
