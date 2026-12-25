// The Thornwick ledger (L, the gold button, or the quartermaster's crates at Thornwick): Rhea's home base.
//   Party     who travels with Rhea and who stays at Thornwick; Enter takes someone along or leaves them here
//   Works     the buildings: what each does now, what the next level costs and gives; Enter starts building it
//   People    everyone staying at Thornwick and their job; Enter cycles the job (their best is marked)
//   Forge     each keepsake weapon and what reforging it costs; Enter reforges (Masterwork asks which way)
//   Pens      kith staying at Thornwick: Enter steps through feed, pen and work for each
//   Train     kith care and drills: spend time with a kith, attend a drill in person (a mini game, ui/trainingScene),
//             or set it as the kith's daily drill for the keeper to run
//   Make      what the workshop and the infirmary make each day
//   Roads     kith expeditions: send a kith staying here off after one goal (a rare thing, or a technique)
// Keys as in the menu: Left/Right change page, Up/Down move, Enter picks, Esc steps back or closes. All tappable.
import { Assets, Container, Graphics, Sprite, Text, Texture } from "pixi.js";
import type { Game } from "../core/game";
import { keyFor, padState, type Input } from "../core/input";
import { device, kb, say } from "../core/device";
import { DragScroll, type Rect } from "./scroll";
import { ATTRS, attrsAt, jobSkill, type Attrs, type Job } from "../cast/attributes";
import { KEEPSAKES, TIERS, canReforge, keepsake, reforge, weaponName, type Loadout } from "../gear/weapons";
import { ITEMS } from "../gear/items";
import { teach } from "../guide/guideScene";
import { SECRETS, SPECIES, breedLitter, breedOutlook, canBreed, foalToKith, freshKithId, secretsFor, kithAttrs, trainCap, type Kith } from "../kith/kith";
import { SOURCES, readKith } from "../kith/upbringing";
import { sfx } from "../audio/music";
import { EXPEDITIONS, away, awayIds, cannotSend, odds, send } from "../kith/expedition";
import { reachable } from "../command/diplomacy";
import { DRILLS, cannotTrain, drillOf, drilledToday, energyOf, energyWord, hadTimeToday, keeperWarning, setDrill, spendTime, spiritsOf, spiritsWord, type Drill, type Outcome } from "../kith/training";
import {
  PENS, PENS_AT, ALL_JOBS, BUILDINGS, BUILDING_IDS, JOB_NAMES, RECIPES, bestJob, buildingFor, canRaise, forgeLevel, jobOf, levelOf, penChoices, penPlan,
  penSlots, recipesAt, setPenPlan, startRaise, supplies,
} from "../base/base";

export interface BaseHost {
  game: Game;
  names: Record<string, string>;
  /** People staying at Thornwick (recruited, not travelling). */
  staying(): string[];
  /** Kith staying at Thornwick. */
  kithHere(): string[];
  /** Everyone with a keepsake weapon who has joined. */
  armed(): string[];
  /** A foal born in the pens joins the company. */
  addFoal(k: Kith): void;
  /** God Lee: a parent leaves for good once its baby is born. */
  retireKith(id: string): void;
  rng(): number;
  /** Lets a day pass at Thornwick; returns what happened. */
  passDay(): string;
  /** Everyone recruited, in the order they joined. */
  company(): string[];
  /** Who the player has picked to travel. */
  inParty(): string[];
  /** Takes someone along or leaves them at Thornwick; says what happened. */
  setTravelling(id: string): string;
  /** God Lee: opened at an inn, for changing the team only. */
  teamOnly?: boolean;
  /** God Lee: why the team can't be changed here, if it can't. */
  teamSet?(): string | undefined;
  /** How many may travel with Rhea at her rank (Ash not counted). */
  partyRoom(): number;
  /** Rhea attends a kith's drill in person: the drill's mini game plays, then `done` gets what came of it. */
  attend(k: Kith, d: Drill, done: (o: Outcome) => void): void;
  /** God Lee: a friend's attributes as a garrison officer. */
  officer?(id: string): Attrs;
  /** God Lee: Lee leads a kingdom battle himself (closes the ledger); `done` gets the result. */
  lead?(realm: string, attack: boolean, done: (won: boolean) => void, back?: () => void): void;
}

import { GODLEE } from "../edition/edition";
import { RECRUIT, compatWith, critterLook, critterSkills } from "../edition/company";
import { PAL_COVER, compatHearts, compatPower, compatWord, lovesOf } from "../kith/compat";
import SKILL_BOOK from "../../data/battle/skills.json";
import { SECTIONS, fogTexture, mapSeen, sectionOpen } from "./mapFog";
import { landOfPlace } from "./quests";
import { MAP_AT, MARCH_COST, LANDS, REALM, REALMS, WALL_COST, attackOdds, attackResult, canAttack, canBetray, defence, garrisonOf, heldBy, hold, kingdomOpen, marchOf, need, owner, siegeFought, strength, the, verb, wallOf, type Realm } from "../edition/kingdom";
import { CRITTERS, critterName } from "../edition/critters";
import { LORE, PET_NAMES, familyLore, kindLore } from "../kith/lore";
import { FOOD } from "../kith/befriend";
import { paintedImage } from "../battle/painted";
import { readable, safe, sofa } from "./safe";
/** A kind of critter as the player knows it: its Haloria name in God Lee. */
const spName = (sp: string): string | undefined => (GODLEE ? critterName(sp) : undefined) ?? SPECIES[sp]?.name;
/** Lee's map of Haloria for the Kingdom page, loaded the first time it is shown. */
/** The story's own one-of-a-kind critters (Pinch the glass crab, Glim the gold moth...): not filed under an everyday kind in the Book. */
const storyOne = (id: string): boolean => ["gl-fogbeetle", "gl-foxlouse", "gl-goldmoth", "gl-starwing"].includes(id); // their kind doesn't match any everyday kind
/** Critter Book pictures, made once each from the battle paintings. */
const BOOK_TEX = new Map<HTMLImageElement, Texture>();
let KINGDOM_MAP: Texture | null = null, KINGDOM_LOADING = false;
const ALL_TABS = ["Party", "Works", "People", "Forge", "Pens", "Train", "Make", "Roads", "Kingdom", "Buddies", "Book"] as const;
// God Lee's lighthouse ledger: buildings and jobs and who travels with him (changed only at the lighthouse or an inn)
const TABS: readonly (typeof ALL_TABS)[number][] = GODLEE ? ["Works", "People", "Kingdom", "Pens", "Book", "Buddies", "Train", "Roads", "Party"] : ALL_TABS.filter((t) => t !== "Kingdom" && t !== "Buddies" && t !== "Book");
/** What each page is called on screen, and what it is for, in plain words. */
const TAB_NAMES: Record<(typeof ALL_TABS)[number], string> = { Party: GODLEE ? "Team" : "Party", Works: "Buildings", People: "Jobs", Forge: "Forge", Pens: GODLEE ? "Critter pens" : "Kith pens", Train: "Training", Make: "Workshop", Roads: GODLEE ? "Trips" : "Expeditions", Kingdom: "Kingdom", Buddies: "Equip", Book: "Book" };
const TAB_HELP: Record<(typeof ALL_TABS)[number], string> = {
  Party: GODLEE ? "Choose who travels with Lee. That is his team until he is back at the lighthouse or at an inn." : "Choose who travels with Rhea. Everyone you leave behind waits at Thornwick, where you can give them a job.",
  Works: "Build and improve Thornwick's buildings. Each one opens new jobs and new things to make.",
  People: "Give work to the people staying at Thornwick. The work gets done each day that passes.",
  Forge: "Spend coin to reforge keepsake weapons so they hit harder.",
  Pens: GODLEE ? "Choose how the critters at the kennel are fed, kept and worked, and breed two of them for a baby." : "Decide how the kith staying at Thornwick are fed, penned and worked, and breed them.",
  Train: GODLEE ? "Look after the critters at the kennel and train them. Play a drill yourself, or set a daily drill for the keeper." : "Look after the kith staying here and train them. Attend a drill yourself to play it, or set a daily drill for the keeper.",
  Make: "Choose what the workshop and the infirmary make each day from supplies.",
  Roads: GODLEE ? "Send a critter from the kennel off on a trip to find something rare or get better at something." : "Send a kith staying at Thornwick off alone to find something rare or learn a new move.",
  Book: "The Critter Book: every kind of critter in Haloria: where it lives, what it likes, and its story. Find them all!",
  Buddies: "Equip a critter to Lee or a friend. It takes no party place: it fights right beside its owner, who can order its moves.",
  Kingdom: "Every land on Lee's banner, and the regions around them. Clear out bandits, take the Armada's forts, and hold what you take with walls and a friend on guard.",
};
const serif = (size: number, fill: string, bold = false) => ({ fontFamily: "Georgia, serif", fontSize: size, fill, fontWeight: bold ? ("bold" as const) : ("normal" as const) });
const GOLD = 0xe0c070, INK = 0x14100c, SEL = 0x3a2c18;
const cap = (s: string): string => s[0].toUpperCase() + s.slice(1);
const PEN_PARTS = ["feed", "pen", "work"] as const;

export class BasePanel {
  readonly view = new Container();
  open = false;
  private host!: BaseHost;
  private tab = 0;
  /** The pages shown: all of them, or at an inn just the team and its critters. */
  private get pages(): typeof TABS { return this.host.teamOnly ? ["Party", "Buddies"] : TABS; }
  private i = 0;
  private part = 0; // pens: which of feed/pen/work; forge: branch choice
  private sub: "list" | "part" | "branch" | "road" | "train" | "realm" = "list";
  private mate = 0; // pens: index among the other kith here
  /** What Lee has done on this page so far, for the hands-on tutorial (coach). */
  private coachEvt = new Set<string>();
  private coachTab = -1;
  /** The pair waiting for a second press to breed (God Lee: the parents leave). */
  private confirmBreed = "";
  private msg = "";
  /** The highlighted row drawn last (content y and height), scrolled into view after drawing. */
  private focusSpan: [number, number] | null = null;
  private w = 800;
  private h = 600;
  /** The page body scrolls with a drag when it's taller than the screen. */
  private scroller = new DragScroll();
  private lastPage = -1;
  /** On a narrow upright screen the list sits in a band above the page instead of beside it. */
  private band: Rect | null = null;
  /** How tall the band's list wants to be, by page (it shrinks to fit a short list). */
  private bandNeed: Record<string, number> = {}; private listNeed = 0; private bandMax = 0; private refitting = false;

  constructor() { this.view.visible = false; }

  show(host: BaseHost, w: number, h: number, tab?: string): void {
    this.host = host; this.w = w; this.h = h; this.open = true; this.view.visible = true; this.i = 0; this.sub = "list"; this.msg = ""; this.confirmBreed = ""; this.tab = Math.min(this.tab, this.pages.length - 1);
    const at = this.pages.findIndex((t) => t === tab); if (at >= 0) this.tab = at; // a hands-on tutorial opens the ledger at its page
    sfx.bump(); this.draw();
  }
  close(): void { this.open = false; this.view.visible = false; this.view.removeChildren().forEach((c) => c.destroy({ children: true })); this.scroller.off(); }
  resize(w: number, h: number): void { this.w = w; this.h = h; if (this.open) this.draw(); }

  private get f() { return this.host.game.flags; }
  private attrs(id: string): Attrs { const g = this.host.game; return attrsAt(id, g.progress(id).level, g.modsOf(id)); }
  private name(id: string): string { return this.host.game.kith[id]?.name ?? this.host.names[id] ?? cap(id); }

  update(inp: Input): boolean {
    if (!this.open) return false;
    if (inp.wasPressed("menu")) { this.close(); return false; }
    if (inp.wasPressed("notes") || inp.wasPressed("ledger")) { // LB / RB on a pad (J / L on keys): previous / next page
      this.tab = (this.tab + (inp.wasPressed("ledger") ? 1 : -1) + this.pages.length) % this.pages.length; this.i = 0; this.sub = "list"; this.msg = ""; this.confirmBreed = ""; sfx.bump(); this.draw(); return true;
    }
    const up = inp.wasPressed("up"), down = inp.wasPressed("down"), left = inp.wasPressed("left"), right = inp.wasPressed("right");
    const ok = inp.wasPressed("confirm"), back = inp.wasPressed("cancel");
    if (!(up || down || left || right || ok || back)) return true;
    this.msg = ""; if (!ok) this.confirmBreed = ""; // the breeding warning goes as soon as he does anything but press again
    if (up || down) this.coachEvt.add("moved");
    const n = this.rows();
    if (this.sub === "part") {
      const parts = this.canBreedHere() ? 5 : 3;
      if (up) this.part = (this.part + parts - 1) % parts; else if (down) this.part = (this.part + 1) % parts;
      else if (this.part === 4 && ok) this.breedNow();
      else if (this.part === 3 && (left || right || ok)) { const n = Math.max(1, this.others().length); this.mate = (this.mate + (left ? n - 1 : 1)) % n; this.coachEvt.add("mate"); }
      else if (this.part < 3 && (left || right || ok)) this.cyclePen(right || ok ? 1 : -1);
      else if (back) this.sub = "list";
    } else if (this.sub === "train") {
      const n = DRILLS.length + 1;
      if (up) this.part = (this.part + n - 1) % n; else if (down) this.part = (this.part + 1) % n;
      else if (ok) this.trainRow(false); else if ((left || right) && this.part > 0) this.trainRow(true);
      else if (back) this.sub = "list";
    } else if (this.sub === "road") {
      const n = Math.max(1, this.host.kithHere().length);
      if (up || left) this.part = (this.part + n - 1) % n; else if (down || right) this.part = (this.part + 1) % n;
      else if (ok) this.sendOff(); else if (back) this.sub = "list";
    } else if (this.sub === "realm") {
      const acts = this.realmActs(); const m = Math.max(1, acts.length);
      if (up) this.part = (this.part + m - 1) % m; else if (down) this.part = (this.part + 1) % m;
      else if (ok || ((left || right) && acts[this.part]?.label.startsWith("On guard"))) acts[this.part]?.do(left ? -1 : 1); else if (back) this.sub = "list"; // only choosing a guard goes sideways: nothing else is bought, sent or broken by a nudge
      if (!ok) this.breaking = "";
    } else if (this.sub === "branch") {
      const k = KEEPSAKES[this.host.armed()[this.i]]; const m = k?.branches.length ?? 0;
      if (up) this.part = (this.part + m - 1) % Math.max(1, m); else if (down) this.part = (this.part + 1) % Math.max(1, m);
      else if (ok) this.doForge(k?.branches[this.part]?.id); else if (back) this.sub = "list";
    } else {
      if (up) this.i = Math.max(0, this.i - 1);
      else if (down) this.i = Math.min(Math.max(0, n - 1), this.i + 1);
      else if (left || right) { this.tab = (this.tab + (right ? 1 : -1) + this.pages.length) % this.pages.length; this.i = 0; sfx.bump(); }
      else if (ok) this.choose();
      else if (back) { this.close(); return false; }
    }
    if (this.open) this.draw();
    return this.open;
  }

  private rows(): number {
    switch (this.pages[this.tab]) {
      case "Party": return this.members().length;
      case "Works": return BUILDING_IDS.length + 1;
      case "People": return this.host.staying().length;
      case "Forge": return this.host.armed().length;
      case "Pens": return this.host.kithHere().length;
      case "Train": return this.host.kithHere().length;
      case "Roads": return EXPEDITIONS.length;
      case "Kingdom": return this.realms().length;
      case "Buddies": return this.buddyFriends().length;
      case "Book": return this.bookKinds().length;
      default: return this.makeRows().length;
    }
  }

  private makeRows(): { where: string; recipe?: string }[] {
    const out: { where: string; recipe?: string }[] = [];
    for (const where of ["workshop", "infirmary"]) { out.push({ where }); for (const r of recipesAt(this.f, where)) out.push({ where, recipe: r }); }
    return out;
  }

  private choose(): void {
    const g = this.host.game, f = this.f;
    switch (this.pages[this.tab]) {
      case "Party": {
        const id = this.members()[this.i]; if (!id) return;
        this.msg = this.host.setTravelling(id);
        return;
      }
      case "Works": {
        if (this.i === BUILDING_IDS.length) { this.msg = this.host.passDay(); sfx.bump(); return; }
        const b = BUILDING_IDS[this.i], c = canRaise(f, g.coin, b);
        if (!c.ok) { this.msg = c.why ?? ""; sfx.bump(); return; }
        g.coin = startRaise(f, g.coin, b); sfx.pickup();
        this.msg = GODLEE ? `Building the ${c.level!.name.toLowerCase()}. Friends set to Building (Jobs page) work on it each day.` : `Building the ${c.level!.name.toLowerCase()}: ${c.level!.work} days of building work. Set people to Building on the People page.`;
        return;
      }
      case "People": {
        const id = this.host.staying()[this.i]; if (!id) return;
        const now = jobOf(f, id), list: (Job | undefined)[] = [undefined, ...ALL_JOBS], next = list[(list.indexOf(now) + 1) % list.length];
        if (next) f[`base.job.${id}`] = next; else delete f[`base.job.${id}`];
        this.msg = next ? `${this.name(id)}: ${JOB_NAMES[next].toLowerCase()}.` : `${this.name(id)} rests.`; sfx.bump();
        return;
      }
      case "Forge": {
        const id = this.host.armed()[this.i]; if (!id) return;
        const l = g.gear[id] ?? { tier: 0 };
        if (l.tier + 1 === TIERS.length - 2 && !l.branch) { this.sub = "branch"; this.part = 0; return; }
        this.doForge(undefined);
        return;
      }
      case "Pens": if (this.host.kithHere()[this.i]) { this.sub = "part"; this.part = 0; } return;
      case "Train": if (this.host.kithHere()[this.i]) { this.sub = "train"; this.part = 0; } return;
      case "Buddies": this.cycleBuddy(); return;
      case "Book": return;
      case "Kingdom": if (this.realms()[this.i]) { if (this.realmActs().length) { this.sub = "realm"; this.part = 0; this.breaking = ""; } else { this.msg = "Nothing to do here yet."; sfx.bump(); } } return;
      case "Roads": {
        if (!this.host.kithHere().length) { this.msg = "No kith are staying at Thornwick to send."; sfx.bump(); return; }
        this.sub = "road"; this.part = 0; return;
      }
      default: {
        const r = this.makeRows()[this.i]; if (!r) return;
        f[`base.make.${r.where}`] = r.recipe ?? ""; f[`base.made.${r.where}`] = 0;
        this.msg = r.recipe ? `The ${BUILDINGS[r.where].name.toLowerCase()} will make ${ITEMS[r.recipe].name.toLowerCase()}.` : `The ${BUILDINGS[r.where].name.toLowerCase()} makes nothing for now.`;
        sfx.bump();
      }
    }
  }

  /** Everyone recruited, Ash first, in the order they joined. */
  private members(): string[] { const c = this.host.company(); return [...new Set([...(c.includes("ash") ? ["ash"] : []), ...c])].filter((id) => (GODLEE ? !!RECRUIT[id] : id !== "rhea")); }
  private travels(id: string): boolean { return this.host.inParty().includes(id); }

  private smith(): Attrs | undefined {
    const smiths = this.host.staying().filter((id) => jobOf(this.f, id) === "forge").map((id) => this.attrs(id));
    return smiths.sort((a, b) => jobSkill(b, "forge") - jobSkill(a, "forge"))[0];
  }

  private doForge(branch: string | undefined): void {
    const g = this.host.game, id = this.host.armed()[this.i]; if (!id) return;
    const l: Loadout = g.gear[id] ?? { tier: 0 };
    const opts = { forgeLevel: forgeLevel(this.f), coin: g.coin, smith: this.smith(), named: !!this.f[`named.${id}`], branch };
    const c = canReforge(l, opts);
    if (!c.ok) { this.msg = c.why ?? ""; this.sub = "list"; sfx.bump(); return; }
    const out = reforge(l, opts); g.gear = { ...g.gear, [id]: out.loadout }; g.coin -= out.cost; this.sub = "list";
    this.msg = `Reforged for ${out.cost} coin: ${weaponName(id, out.loadout)}.`; sfx.pickup();
  }

  // ---- God Lee's hands-on critter tutorials (Mathew 21 Dec: "you should have to have a fun play session of that part
  // of the tutorial so that they find out how it works"). The first time on each critter page, a "Try it" box gives one
  // short step at a time and moves on only when Lee has done it; it comes back until he finishes (flag coach.<page>).
  private coachSteps(): { text: string; done: () => boolean }[] | null {
    const ev = (e: string) => () => this.coachEvt.has(e), here = this.host.kithHere().length, g = this.host.game;
    switch (this.pages[this.tab]) {
      case "Pens": return here ? [
        { text: say("Up and Down pick a critter. Press Down.", "Tap a critter to pick it."), done: ev("moved") },
        { text: say(`Press ${keyFor("confirm")} to look after the one you picked.`, "Tap it again to look after it."), done: () => { if (this.sub === "part") this.coachEvt.add("part"); return this.coachEvt.has("part"); } },
        { text: say("Left and Right change what it eats. Try it! Food shapes how it grows.", "Tap its food to change it."), done: ev("cycled") },
        ...(this.canBreedHere() && this.others().length ? [{ text: say("Go Down to Breed with, and pick a partner with Left and Right.", "Tap Breed with to pick a partner."), done: ev("mate") }] : []),
        { text: say(`Press ${keyFor("cancel")} when you're done.`, "Tap the list to go back."), done: () => this.sub === "list" && this.coachEvt.has("cycled") },
      ] : null;
      case "Train": return here ? [
        { text: say(`Press ${keyFor("confirm")} on a critter to train it.`, "Tap a critter to train it."), done: () => { if (this.sub === "train") this.coachEvt.add("train"); return this.coachEvt.has("train"); } },
        { text: say(`Go Down to a drill and press ${keyFor("confirm")} to play it yourself!`, "Tap a drill to play it."), done: ev("drill") },
      ] : null;
      case "Buddies": return Object.keys(g.kith).some((k) => k !== "ash") ? [
        { text: say(`Press ${keyFor("confirm")} on Lee to give him a critter. It fights right beside him.`, "Tap Lee to give him a critter."), done: () => !!this.f["buddy.rhea"] },
      ] : null;
      case "Roads": return here ? [
        { text: say(`Press ${keyFor("confirm")} on a trip that is open.`, "Tap a trip that is open."), done: () => { if (this.sub === "road") this.coachEvt.add("road"); return this.coachEvt.has("road"); } },
        { text: say(`Pick who goes and press ${keyFor("confirm")} to send them off.`, "Tap a critter to send it."), done: ev("send") },
      ] : null;
      case "Book": return this.bookKinds().every((sp) => this.bookSeen(sp)) ? null : [
        { text: say("Go Down to a ??? to see a hint about where to find it.", "Tap a ??? for a hint."), done: () => !this.bookSeen(this.bookKinds()[this.i] ?? "") && this.coachEvt.has("moved") },
      ];
      default: return null;
    }
  }
  private drawCoach(x0: number, fy: number, W: number, fs: number): number {
    if (!GODLEE) return 0;
    const page = this.pages[this.tab];
    if (this.coachTab !== this.tab) { this.coachTab = this.tab; this.coachEvt.clear(); }
    if (this.f[`coach.${page}`]) return 0;
    const steps = this.coachSteps(); if (!steps) return 0;
    const at = steps.findIndex((st) => !st.done());
    if (at < 0) { this.f[`coach.${page}`] = true; this.msg = `You've got it! That's how the ${TAB_NAMES[page].toLowerCase()} page works.`; sfx.quest(); return 0; }
    const t = this.text(`Try it (${at + 1} of ${steps.length}): ${steps[at].text}`, 0, 0, fs, "#fff4b0", true, W - 60);
    const h = t.height + 14, y = fy, box = new Graphics().roundRect(x0 + 18, y, W - 36, h, 8).fill({ color: 0x3a2a08, alpha: 0.96 }).roundRect(x0 + 18, y, W - 36, h, 8).stroke({ color: 0xffd860, width: 2 });
    this.view.removeChild(t); this.view.addChild(box, t); t.x = x0 + 30; t.y = y + 7;
    return h + 6;
  }

  // ---- God Lee's Critter Book: every kind, found or not, with its lore (kith/lore.ts) ----------------------------
  /** What the book knows of: every kind met, and a ??? for each one Lee could find by now: wild ones in the lands he can reach, bred ones
   *  once he has met both families, the secret ones once he has bred something (nothing the story hasn't reached: Mathew, 24 December 2026). */
  private bookKinds(): string[] {
    const own = new Set(Object.values(this.host.game.kith).filter((k) => k.id !== "ash" && !storyOne(k.id)).map((k) => k.species));
    const met = new Set([...own, ...Object.keys(this.f).filter((k) => k.startsWith("seen.")).map((k) => k.slice(5))]);
    const order = Object.keys(LORE.families), fam = (sp: string) => order.indexOf(CRITTERS[sp]?.family ?? SPECIES[sp]?.parents?.[0] ?? "");
    const wild = Object.keys(CRITTERS).sort((a, b) => fam(a) - fam(b));
    const bred = Object.values(SPECIES).filter((x) => x.kind === "hybrid").map((x) => x.id).sort((a, b) => fam(a) - fam(b) || a.localeCompare(b));
    const mixes = [...met].filter((x) => x.startsWith("mix-")).sort();
    const seen = (sp: string): boolean => !!this.bookSeen(sp), families = new Set(wild.filter(seen).map((sp) => CRITTERS[sp].family));
    return [...wild.filter((sp) => seen(sp) || LORE.where[sp]?.some((p) => this.reach(p))), ...bred.filter((sp) => seen(sp) || SPECIES[sp].parents?.every((p) => families.has(p))),
      ...SECRETS.map((x) => x.id).filter((sp) => seen(sp) || bred.some(seen) || mixes.length > 0), ...mixes]; // secret critters: ??? with a riddle until one is born
  }
  /** Whether Lee can get to this place yet, by the land it is in. */
  private reach(place: string): boolean { const l = landOfPlace(place).toLowerCase().replace("greyford", "puddlebrook"); return SECTIONS.some((s) => s.id === l) ? sectionOpen(this.f, l) : !!this.f[`realm.${l}`]; }
  private bookSeen(sp: string): "own" | "met" | "" {
    if (Object.values(this.host.game.kith).some((k) => k.id !== "ash" && !storyOne(k.id) && k.species === sp)) return "own";
    return this.f[`seen.${sp}`] ? "met" : "";
  }
  private drawBook(b: { x: number; y: number; w: number; h: number }, listW: number, fs: number): void {
    const kinds = this.bookKinds(), seen = kinds.map((sp) => this.bookSeen(sp)), g = this.host.game;
    const famName = (sp: string) => { if (SECRETS.some((x) => x.id === sp)) return "Secret critter"; const f = CRITTERS[sp]?.family ?? (SPECIES[sp]?.parents?.length ? "" : SPECIES[sp]?.family) ?? ""; return LORE.families[f]?.name ?? (SPECIES[sp]?.kind === "mix" ? "Mix" : "Bred kind"); };
    this.list(kinds.map((sp, i) => ({ label: seen[i] ? `${seen[i] === "own" ? "\u2714 " : ""}${spName(sp) ?? sp}` : "???", sub: seen[i] === "own" ? `${famName(sp)} · in your kennel` : seen[i] ? `${famName(sp)} · found before` : famName(sp) })), b, listW, fs, "");
    const sp = kinds[this.i]; if (!sp) return;
    const x = b.x + listW + 18, w = b.w - listW - 18, st = seen[this.i], found = seen.filter(Boolean).length, owned = seen.filter((v) => v === "own").length;
    let y = b.y;
    y += this.text(`Kinds found: ${found}  ·  raised: ${owned}`, x, y, fs - 2, "#e0c070", false, w).height + 6;
    const where = LORE.where[sp], par = SPECIES[sp]?.parents, an = (s2: string) => `${/^[aeiou]/i.test(s2) ? "an" : "a"} ${s2}`;
    const famOne = (f: string) => LORE.families[f]?.name.replace(/s$/, "").toLowerCase() ?? f;
    if (!st) { // not found yet: a hint of where to look, or what to breed
      y += this.text("???", x, y, fs + 6, "#8a7e68", true).height + 6;
      const sec = SECRETS.find((x) => x.id === sp);
      const hint = sec ? `A secret critter. Only breeding can make one, and only rarely. ${sec.hint}` : where ? `Lives in ${new Intl.ListFormat("en-GB").format(where.filter((p) => this.reach(p)))}. Look for a rustling spot there (a small star)${FOOD[CRITTERS[sp]?.family ?? ""] ? `, and take ${FOOD[CRITTERS[sp].family]} as a treat` : ""}.` : SPECIES[sp]?.kind === "hybrid" && par ? `Not found in the wild. Breed ${an(famOne(par[0]))} with ${an(famOne(par[1]))} to find out what it is.` : "Not found yet.";
      this.text(hint, x, y, fs - 1, "#bfae8e", false, w); return;
    }
    // its painting, its name, its lore
    const look = critterLook("", sp), img = paintedImage(look.split(":")[0]), pic = Math.min(150, Math.round(b.h * 0.3));
    if (img) { const t = BOOK_TEX.get(img) ?? Texture.from(img); BOOK_TEX.set(img, t); const spr = new Sprite(t), sc = Math.min(pic / t.width, pic / t.height); spr.scale.set(sc); spr.x = x + (pic - t.width * sc) / 2; spr.y = y + (pic - t.height * sc) / 2; if (look.includes(":")) spr.tint = look.split(":")[1]; this.view.addChild(spr); }
    const tx = img ? x + pic + 14 : x, tw = img ? w - pic - 14 : w;
    let ty = y;
    ty += this.text(spName(sp) ?? sp, tx, ty, fs + 6, "#fff4dc", true, tw).height + 4;
    ty += this.text(`${famName(sp)}${par && SPECIES[sp]?.kind !== "mix" ? ` (${famOne(par[0])} × ${famOne(par[1])})` : ""}`, tx, ty, fs - 1, "#e0c070", false, tw).height + 4;
    ty += this.text(kindLore(sp), tx, ty, fs - 1, "#d8ccb4", false, tw).height + 4;
    y = Math.max(y + (img ? pic : 0), ty) + 8;
    const fl = familyLore(sp);
    const line = (t: string, c = "#bfae8e") => { y += this.text(t, x, y, fs - 2, c, false, w).height + 5; };
    if (where) line(`Lives in: ${where.join(", ")}.`);
    const food = FOOD[CRITTERS[sp]?.family ?? SPECIES[sp]?.family ?? ""]; if (food) line(`Favourite treat: ${food}.`);
    const mv = critterSkills("", sp).map((id) => (SKILL_BOOK as Record<string, { name: string }>)[id]?.name).filter(Boolean); if (mv.length) line(`Moves: ${mv.join(", ")}.`);
    if (fl) { line(`The ${fl.name.toLowerCase()}: ${fl.lore}`); line(`Real animals: ${fl.real}`, "#a8c0d8"); }
    const mine = Object.values(g.kith).filter((k) => k.id !== "ash" && !storyOne(k.id) && k.species === sp);
    if (mine.length) line(`Yours: ${mine.map((k) => `${k.name} (${LORE.personalities[k.temperament]?.name.toLowerCase() ?? k.temperament})`).join(", ")}.`, "#cfe8b0");
  }

  // ---- God Lee's critter buddies: each friend can carry one critter, which adds its move to theirs ----------
  private buddyFriends(): string[] { return ["rhea", ...this.host.inParty().filter((id) => RECRUIT[id] && !this.host.game.kith[id])]; } // Lee and the friends travelling with him (a friend resting at home has no fights to bring a critter to)
  private buddyOf(id: string): string | undefined { const v = this.f[`buddy.${id}`]; return typeof v === "string" && v && this.host.game.kith[v] ? v : undefined; }
  private cycleBuddy(): void {
    const id = this.buddyFriends()[this.i]; if (!id) return;
    const set = this.host.teamSet?.(); if (set) { this.msg = set; sfx.bump(); return; }
    const g = this.host.game, taken = new Set(this.buddyFriends().filter((p) => p !== id).map((p) => this.buddyOf(p)).filter(Boolean));
    const list = [undefined, ...Object.keys(g.kith).filter((k) => k !== "ash" && !taken.has(k) && !away(this.f, k))], now = this.buddyOf(id); // never one somebody else has, or one away on a trip
    const next = list[(list.indexOf(now) + 1) % list.length];
    for (const x of Object.keys(this.f)) if (next && x.startsWith("buddy.") && this.f[x] === next) delete this.f[x]; // a friend resting at home may still have been down as its owner
    if (next) this.f[`buddy.${id}`] = next; else delete this.f[`buddy.${id}`];
    this.msg = next ? `${g.kith[next].name} is with ${this.name(id)} now, and fights right beside ${id === "rhea" ? "him" : "them"} as a team.` : list.length < 2 && !now ? "Every critter is with somebody already, or away on a trip." : `${this.name(id)} has no critter now.`; sfx.bump();
  }
  private drawBuddies(b: { x: number; y: number; w: number; h: number }, listW: number, fs: number): void {
    const ids = this.buddyFriends(), g = this.host.game;
    this.list(ids.map((id) => ({ label: this.name(id), sub: this.buddyOf(id) ? `${g.kith[this.buddyOf(id)!].name} \u00b7 ${compatWith(this.f, id, g.kith[this.buddyOf(id)!]).pct}%` : "No critter" })), b, listW, fs, "Nobody yet.");
    const id = ids[this.i], x = b.x + listW + 18, w = b.w - listW - 18; if (!id) return;
    let y = b.y;
    y += this.text(this.name(id), x, y, fs + 5, "#fff4dc", true, w).height + 4;
    const k = this.buddyOf(id) ? g.kith[this.buddyOf(id)!] : undefined;
    if (k) { const sk = critterSkills(k.id, k.species)[0], s = (SKILL_BOOK as Record<string, { name: string; note: string }>)[sk];
      y += this.text(`Critter: ${k.name} (${spName(k.species) ?? "critter"}, level ${k.level}).`, x, y, fs, "#e0c070", true, w).height + 4;
      const c = compatWith(this.f, id, k), harder = Math.round((compatPower(c.pct) - 1) * 100);
      y += this.text(`Compatibility ${c.pct}%  ${compatHearts(c.pct)}  ${compatWord(c.pct)}`, x, y, fs, c.pct >= 60 ? "#ff9ab0" : "#d8c0b0", true, w).height + 3;
      y += this.text(`${c.why.length ? `${cap(c.why.join(". "))}. ` : ""}${harder > 0 ? `${k.name} hits ${harder}% harder beside ${this.name(id)}` : harder < 0 ? `${k.name} hits ${-harder}% softer beside ${this.name(id)}` : `${k.name} hits as hard as usual`}${c.pct >= PAL_COVER ? ", and jumps in front of any blow, even a piercing one" : ""}. Fighting side by side brings them closer.`, x, y, fs - 2, "#d8ccb4", false, w).height + 6;
      const mv = critterSkills(k.id, k.species).map((m) => (SKILL_BOOK as Record<string, { name: string; note: string }>)[m]).filter(Boolean);
      if (away(this.f, k.id)) y += this.text(`${k.name} is away on a trip, and joins in again when it is back.`, x, y, fs - 1, "#e8b8a0", false, w).height + 6;
      else y += this.text(`Every time ${this.name(id)} attacks, ${k.name} joins in with ${s?.name ?? "its move"}, and once a round it jumps in front of a blow meant for ${this.name(id)}.`, x, y, fs - 1, "#d8ccb4", false, w).height + 6;
      if (mv.length) y += this.text(`${this.name(id)} can also order its own moves in a fight: ${mv.map((m) => `${m.name}: ${m.note.replace(/\.$/, "").replace(/^./, (c) => c.toLowerCase())}`).join("; ")}.`, x, y, fs - 1, "#d8ccb4", false, w).height + 6; }
    else y += this.text("No critter yet. Critters wait at the kennel until you give one to someone.", x, y, fs - 1, "#d8ccb4", false, w).height + 6;
    const best = Object.values(g.kith).filter((q) => q.id !== "ash" && q.id !== k?.id).map((q) => ({ q, p: compatWith(this.f, id, q).pct })).sort((p, q) => q.p - p.p).slice(0, 3);
    const loves = lovesOf(this.f, id).map((x) => LORE.families[x]?.name.toLowerCase()).filter(Boolean);
    if (loves.length) y += this.text(`${this.name(id)} gets on best with ${loves.join(", ").replace(/, ([^,]*)$/, " and $1")}.`, x, y, fs - 1, "#ffb8c8", false, w).height + 4;
    if (best.length) y += this.text(`${k ? "Others" : "Best"} for ${this.name(id)}: ${best.map(({ q, p }) => `${q.name} ${p}%`).join(", ")}.`, x, y, fs - 1, "#ffb8c8", false, w).height + 6;
    if (!this.f[`coach.${this.pages[this.tab]}`]) return; // the lesson box below says what to do, and needs the room
    if (this.i === ids.length - 1) y += this.text("Only Lee and the friends travelling with him are listed: take a friend along (Team page) to give them a critter.", x, y, fs - 2, "#a8c0d8", false, w).height + 6;
    this.text(say("Enter to choose the next critter. Equipped critters travel with their owner, so they can't train or breed until you take them back.", "Tap again to choose the next critter."), x, y + 4, fs - 2, "#9a8e78", false, w);
  }

  // ---- God Lee's kingdom (src/edition/kingdom.ts) ----------------------------------------------------------
  private realms(): Realm[] { return REALMS.filter((r) => r.fort ? r.next.some((n) => owner(this.f, n) === "lee" || REALM[n].fort === undefined && owner(this.f, n) === "grey") : owner(this.f, r.id) !== "far").filter((r) => mapSeen(this.f, ...MAP_AT[r.id])); } // only what the map shows; forts show once they border Lee's banner
  /** Friends who could guard a realm: at the lighthouse, not travelling, not guarding somewhere else. */
  private guards(realm: string): string[] {
    const elsewhere = new Set(REALMS.filter((r) => r.id !== realm).map((r) => garrisonOf(this.f, r.id)).filter(Boolean));
    const now = garrisonOf(this.f, realm); // the one on guard now is in the round too, and the order never changes, so pressing on reaches everybody
    return [...new Set([...this.host.staying(), ...(now ? [now] : [])])].filter((id) => !elsewhere.has(id)).sort();
  }
  private realmActs(): { label: string; note: string; do: (dir: number) => void }[] {
    const r = this.realms()[this.i]; if (!r || !kingdomOpen(this.f)) return [];
    const f = this.f, g = this.host.game, own = owner(f, r.id), m = marchOf(f), out: { label: string; note: string; do: (dir: number) => void }[] = [];
    if (own === "lee") {
      const w = wallOf(f, r.id), cost = WALL_COST[w + 1];
      out.push({ label: cost ? `Build walls (level ${w + 1}): ${cost} coin` : "Walls: as strong as they get", note: "Walls make it much harder for the Armada to break in, and help you hold it.", do: () => {
        if (!cost) { this.msg = "The walls are as strong as they get."; return; }
        if (g.coin < cost) { this.msg = `Walls cost ${cost} coin; Lee has ${g.coin}.`; sfx.bump(); return; }
        g.coin -= cost; f[`kd.wall.${r.id}`] = w + 1; sfx.pickup(); this.msg = `${r.name} ${verb(r.name, "has", "have")} level ${w + 1} walls.`; } });
      const list = [undefined, ...this.guards(r.id)], now = garrisonOf(f, r.id);
      out.push({ label: `On guard: ${now ? this.name(now) : "nobody"}`, note: "A friend on guard leads the defence. They stop working at the lighthouse while they guard.", do: (dir) => {
        const k = list.indexOf(now), next = list[(k + (dir < 0 ? list.length - 1 : 1)) % list.length];
        if (next) f[`kd.garrison.${r.id}`] = next; else delete f[`kd.garrison.${r.id}`];
        this.msg = next ? `${this.name(next)} guards ${r.name.replace(/^The /, "the ")}.` : `Nobody guards ${r.name.replace(/^The /, "the ")} now.`; sfx.bump(); } });
      if (m && m.to === r.id && this.host.lead) out.push({ label: "Lead the defence yourself", note: "Fight the battle now, with every company you have.", do: () => {
        const lead = this.host.lead!; this.close(); lead(r.id, false, (won) => { this.host.game.flags["kd.lastNews"] = siegeFought(this.host.game.flags, m, won, this.host.game); }, () => {}); } });
    }
    if (own === "lee" && LANDS[r.land] && f[`kd.rift.${r.land}`] && !f[`kd.broken.${r.land}`]) out.push({ label: `Make peace with ${LANDS[r.land]}`, note: "Talk it through and stay friends. The rift closes, and Lee can't march on them.", do: () => {
      delete f[`kd.rift.${r.land}`]; sfx.pickup(); this.msg = `Lee and ${LANDS[r.land]} shake hands. Friends again.`; } });
    if (canBetray(f, r.id) || canAttack(f, r.id)) {
      const betray = canBetray(f, r.id), warn = betray ? ` This breaks Lee's alliance with ${LANDS[r.land]}, win or lose, and changes how the story ends.` : "";
      const best = this.guards(r.id).map((id) => ({ id, p: attackOdds(f, r.id, this.host.officer?.(id)) })).sort((a, b) => b.p - a.p)[0];
      if (this.host.lead) out.push({ label: `${betray ? `Break with ${LANDS[r.land]}: march on it` : "March on it"}, Lee leading: ${MARCH_COST} coin`, note: `An army battle against ${heldBy(f, r.id)}: you command every company.${warn}`, do: () => {
        if (betray && !this.reallyBreak(r)) return;
        if (g.coin < MARCH_COST) { this.msg = `A march costs ${MARCH_COST} coin; Lee has ${g.coin}.`; sfx.bump(); return; }
        g.coin -= MARCH_COST; const lead = this.host.lead!; this.close();
        lead(r.id, true, (won) => { const res = attackResult(this.host.game.flags, r.id, won); this.host.game.coin += res.coin; this.host.game.flags["kd.lastNews"] = res.line; }, () => { this.host.game.coin += MARCH_COST; }); } });
      if (best && best.p >= 0.05) out.push({ label: `Send ${this.name(best.id)} to take it: ${MARCH_COST} coin (${Math.round(best.p * 100)}% chance)`, note: `Settled at once, without Lee, for half the coin he'd find.${warn}`, do: () => {
        if (betray && !this.reallyBreak(r)) return;
        if (g.coin < MARCH_COST) { this.msg = `A march costs ${MARCH_COST} coin; Lee has ${g.coin}.`; sfx.bump(); return; }
        g.coin -= MARCH_COST; const res = attackResult(f, r.id, this.host.rng() < best.p, true); g.coin += res.coin; this.msg = res.line; sfx.bump(); } });
    }
    return out;
  }
  private breaking = "";
  /** Marching on a friend is asked twice, so one stray press never breaks an alliance. */
  private reallyBreak(r: Realm): boolean {
    const id = `${r.id}${this.part}`; if (this.breaking === id) { this.breaking = ""; return true; }
    this.breaking = id; this.msg = `Really march on ${LANDS[r.land]}? They're Lee's friends. Press again if you mean it.`; sfx.bump(); return false;
  }
  private drawKingdom(b: { x: number; y: number; w: number; h: number }, listW: number, fs: number): void {
    const f = this.f, rs = this.realms(), m = marchOf(f);
    const word = (id: string) => { const o = owner(f, id), who = o === "grey" ? "Armada" : o === "wild" ? "Bandits" : o === "rival" ? LANDS[REALM[id].land] : "";
      if (o !== "lee") return `${who}${canAttack(f, id) ? " · can march on it" : ""}`;
      const ally = LANDS[REALM[id].land] && !f[`kd.own.${id}`] ? `${LANDS[REALM[id].land]} (ally)` : "Ours";
      return `${ally}${f[`kd.rift.${REALM[id].land}`] && !f[`kd.own.${id}`] ? " · rift!" : ""}${f[`kd.unrest.${id}`] ? " · unrest!" : ""}${wallOf(f, id) ? ` · walls ${wallOf(f, id)}` : ""}${garrisonOf(f, id) ? ` · ${RECRUIT[garrisonOf(f, id)!]?.short ?? this.name(garrisonOf(f, id)!)}` : ""}`; };
    this.list(rs.map((r) => ({ label: `${m && m.to === r.id ? "\u26a0 " : ""}${r.name}`, sub: word(r.id) })), b, listW, fs, "No regions stand with the lighthouse yet.");
    const r = rs[this.i]; let x = b.x + listW + 18, w = b.w - listW - 18; if (!r) return;
    let y = b.y;
    // Lee's map of Haloria: gold for the lighthouse's realms, red for the Armada's, a ring round the one picked, an arrow for a march
    const choosing = this.sub === "realm"; // choosing what to do: the map steps aside so every action and its warning fit on screen
    const wide = !choosing && w > 640, mw = choosing ? 0 : Math.round(wide ? Math.min(w * 0.54, (b.h - (fs + 8) * 5) / 0.708) : Math.min(w, 560, (b.h * 0.42) / 0.708)), mh = choosing ? -8 : Math.round(mw * 0.708); // leave room below for the realm and what to do there
    if (choosing) { /* no map while choosing */ } else if (KINGDOM_MAP) {
      const sp = new Sprite(KINGDOM_MAP); sp.x = x; sp.y = y; sp.width = mw; sp.height = mh; this.view.addChild(sp); const fog = fogTexture(f); if (fog) { const fg = new Sprite(fog); fg.x = x; fg.y = y; fg.width = mw; fg.height = mh; this.view.addChild(fg); }
      const g = new Graphics(), at = (id: string): [number, number] => [x + (MAP_AT[id]?.[0] ?? 0.5) * mw, y + (MAP_AT[id]?.[1] ?? 0.5) * mh];
      if (m) { const [ax, ay] = at(m.from), [bx, by] = at(m.to); g.moveTo(ax, ay).lineTo(bx, by).stroke({ color: 0xd04020, width: 4, alpha: 0.9 }); }
      for (const q of rs) { if (!mapSeen(f, MAP_AT[q.id]?.[0] ?? 0.5, MAP_AT[q.id]?.[1] ?? 0.5)) continue; const [px, py] = at(q.id), o = owner(f, q.id); g.circle(px, py, q.fort || q.wild ? 5 : 7).fill({ color: o === "lee" ? 0xf0c040 : o === "wild" ? 0x8a7a5a : o === "rival" ? 0x8a50c0 : 0xc03020 }).stroke({ color: 0x1a1208, width: 2 }); if (q.id === r.id) g.circle(px, py, 12).stroke({ color: 0xffffff, width: 3 }); }
      this.view.addChild(g);
      // the key to the map, under it, where there is room
      if (wide) [["Lee's side", 0xf0c040], ["The Armada", 0xc03020], ["Bandits", 0x8a7a5a], ...(rs.some((q) => owner(f, q.id) === "rival") ? [["Fell out with Lee", 0x8a50c0]] : [])].reduce((kx, [t, col]) => { const ky = y + mh + 16; g.circle(kx, ky, 7).fill({ color: col as number }).stroke({ color: 0x1a1208, width: 2 }); return kx + 14 + this.text(t as string, kx + 12, ky - fs * 0.62, fs - 3, "#d8ccb4").width + 14; }, x + 8);
    } else if (!KINGDOM_LOADING) { KINGDOM_LOADING = true; Assets.load<Texture>(`${import.meta.env.BASE_URL}map/haloria.webp`).then((t) => { KINGDOM_MAP = t; if (this.open) this.draw(); }).catch(() => {}); }
    const under = { x, y: y + mh + 32, w: mw }; // the last news goes under the map, or at the foot where there is no room
    if (wide) { x += mw + 22; w -= mw + 22; } else y += mh + 8;
    y += this.text(r.name, x, y, fs + 5, "#fff4dc", true, w).height + 4;
    y += this.text(r.blurb, x, y, fs - 1, "#d8ccb4", false, w).height + 8;
    if (!kingdomOpen(f)) { this.text("Lee is far from home just now. His regions look after themselves until he's back.", x, y, fs - 1, "#e8b8a0", false, w); return; }
    if (owner(f, r.id) === "lee") {
      y += this.text(`Sends ${r.income} coin a day. Defence ${Math.round(defence(f, r.id, garrisonOf(f, r.id) ? this.host.officer?.(garrisonOf(f, r.id)!) : undefined))}.`, x, y, fs - 1, "#b8d0a0", false, w).height + 4;
      if (f.stage === "g110") y += this.text("The story is over, so days pass only when Lee says so: Buildings page, \"Let a day pass\".", x, y, fs - 1, "#d8ccb4", false, w).height + 4;
      const nd = need(f, r.id), gd = garrisonOf(f, r.id), hd = hold(f, r.id, gd ? this.host.officer?.(gd) : undefined);
      if (nd) y += this.text(hd >= nd ? `Held firmly (needs ${nd}, has ${Math.round(hd)}).` : `Not held firmly enough: needs ${nd}, has ${Math.round(hd)}. Build walls or put a stronger friend on guard, or it may rise up.`, x, y, fs - 1, hd >= nd ? "#b8d0a0" : "#e8b8a0", hd < nd, w).height + 4;
      if (f[`kd.rift.${r.land}`] && !f[`kd.broken.${r.land}`] && !f[`kd.own.${r.id}`]) y += this.text(`A rift with ${LANDS[r.land]}: make peace, or march on them (it breaks the alliance).`, x, y, fs - 1, "#e8c890", true, w).height + 4;
      if (m && m.to === r.id) y += this.text(`The Armada from ${the(m.from)} arrives in ${m.left} day${m.left === 1 ? "" : "s"} (strength ${strength(f, m.from)}).`, x, y, fs - 1, "#e8b8a0", true, w).height + 4;
    } else y += this.text(`Held by ${heldBy(f, r.id)}: strength ${strength(f, r.id)}. ${canAttack(f, r.id) ? `${verb(r.name, "Take it and it sends", "Take them and they send")} ${r.income} coin a day${need({ ...this.f, [`kd.was.${r.id}`]: owner(this.f, r.id), [`kd.own.${r.id}`]: "lee" }, r.id) ? `, but ${verb(r.name, "it", "they")} must be held` : ""}.` : owner(f, r.id) === "rival" ? `Lee can only march on ${LANDS[r.land]} once the Gloam is beaten. Say sorry before then, if they give him the chance, and they may be friends again.` : "Lee needs a region next to it before he can march on it."}`, x, y, fs - 1, "#e8b8a0", false, w).height + 4;
    y += 6;
    const acts = this.realmActs();
    acts.forEach((a, k) => {
      const on = this.sub === "realm" && k === this.part;
      if (on) this.view.addChild(new Graphics().roundRect(x - 6, y - 3, w, fs + 10, 5).fill({ color: 0x5a4018, alpha: 0.9 }));
      y += this.text(a.label, x, y, fs, on ? "#fff4dc" : "#e8dcc0", on, w).height + 2;
      if (on) y += this.text(a.note, x + 10, y, fs - 2, "#bfae8e", false, w - 10).height;
      y += 8;
    });
    if (acts.length && this.sub !== "realm") this.text(say("Enter to choose what to do here.", "Tap again to choose what to do here."), x, y, fs - 2, "#9a8e78", false, w);
    if (f["kd.lastNews"] && !choosing) this.text(String(f["kd.lastNews"]), wide ? under.x : x, wide ? under.y : b.y + b.h - fs * 3, fs - 2, "#cfe8b0", false, wide ? under.w : w);
  }

  private sendOff(): void {
    this.coachEvt.add("send");
    const e = EXPEDITIONS[this.i], id = this.host.kithHere()[this.part], k = id ? this.host.game.kith[id] : undefined; if (!e || !k) return;
    const no = cannotSend(this.f, k, e, reachable(this.f, e.land));
    if (no) { this.msg = no; sfx.bump(); return; }
    send(this.f, k, e); this.sub = "list"; this.part = 0; sfx.pickup();
    this.msg = `${k.name} sets off: ${e.name.toLowerCase()}. Back in ${e.days} day${e.days > 1 ? "s" : ""}.`;
  }

  /** The best kith keeper's skill at Thornwick (0 with nobody on the job). */
  private keeperSkill(): number {
    return Math.max(0, ...this.host.staying().filter((id) => jobOf(this.f, id) === "kith").map((id) => jobSkill(this.attrs(id), "kith")));
  }
  /** A row on the Training page: 0 spends time with the kith; a drill row attends it (Enter) or sets it as the daily drill (Left/Right). */
  private trainRow(daily: boolean): void {
    if (!daily && this.part > 0) this.coachEvt.add("drill");
    const g = this.host.game, id = this.host.kithHere()[this.i], k = id ? g.kith[id] : undefined; if (!k) return;
    if (this.part === 0) { const r = spendTime(this.f, k); this.msg = r.line; if (r.ok) sfx.heal(); else sfx.bump(); return; }
    const d = DRILLS[this.part - 1], lv = levelOf(this.f, PENS_AT);
    if (daily) {
      if (d.pens > lv) { this.msg = cannotTrain(this.f, k, d, lv) ?? ""; sfx.bump(); return; }
      const now = drillOf(this.f, k.id)?.id === d.id; setDrill(this.f, k.id, now ? null : d.id); sfx.bump();
      this.msg = now ? `${k.name} has no daily drill now.` : `${k.name}'s daily drill: ${d.name.toLowerCase()}. The keeper runs it each day it has the energy.`;
      return;
    }
    const no = cannotTrain(this.f, k, d, lv);
    if (no) { this.msg = no; sfx.bump(); return; }
    sfx.choose();
    this.host.attend(k, d, (o) => { this.msg = o.lines.join(" "); if (this.open) this.draw(); });
  }

  private canBreedHere(): boolean { return levelOf(this.f, PENS_AT) >= PENS.breedAt && this.host.kithHere().length >= 2; }
  private others(): string[] { const id = this.host.kithHere()[this.i]; return this.host.kithHere().filter((x) => x !== id); }
  private breedNow(): void {
    const g = this.host.game, a = g.kith[this.host.kithHere()[this.i]], b = g.kith[this.others()[this.mate % Math.max(1, this.others().length)]];
    if (!a || !b) return;
    const c = canBreed(a, b); if (!c.ok) { this.msg = c.why ?? ""; sfx.bump(); return; }
    const done = Number(this.f["base.bred.day"] ?? -1) === Number(this.f["base.day"] ?? 0);
    if (done) { this.msg = "The pens have had one litter today. Let a day pass."; return; }
    const pair = `${a.id}+${b.id}`;
    if (GODLEE && this.confirmBreed !== pair) { this.confirmBreed = pair; this.msg = `${a.name} and ${b.name} will go off to live happily in the wild meadows once their baby is born, and won't come back.${LORE.named[a.id] || LORE.named[b.id] ? " A story friend's baby is extra strong, with a rare gift." : ""} Press again to breed them.`; sfx.bump(); return; }
    this.confirmBreed = "";
    const foals = breedLitter(a, b, { rng: () => this.host.rng(), place: GODLEE ? "lighthouse" : "thornwick", wing: levelOf(this.f, PENS_AT), light: Number(this.f.glLight ?? 0), items: Object.keys(this.f).filter((x) => x.startsWith("have.") && this.f[x]).map((x) => x.slice(5)) });
    if (!foals.length) { this.msg = "They won't take to each other."; return; }
    this.f["base.bred.day"] = Number(this.f["base.day"] ?? 0);
    const n = Object.keys(g.kith).length, had = new Set(Object.values(g.kith).map((x) => x.species));
    const fresh = !had.has(foals[0].species) && ["hybrid", "mix"].includes(SPECIES[foals[0].species]?.kind ?? ""); // a cross nobody in the company has raised yet
    const used = new Set(Object.values(g.kith).map((x) => x.name)), petName = () => { const free = PET_NAMES.filter((x) => !used.has(x)), nm = free.length ? free[Math.floor(this.host.rng() * free.length)] : `Baby ${n + 1}`; used.add(nm); return nm; };
    foals.forEach((fo) => { const sp = spName(fo.species) ?? fo.species, k = foalToKith(fo, freshKithId("foal", fo.species, g.kith, this.f), GODLEE ? petName() : `${sp} foal`); this.host.addFoal(k); }); // God Lee: a baby gets a pet name of its own
    const sp = spName(foals[0].species) ?? foals[0].species, stars = (p: number[]) => p.reduce((x, y) => x + y, 0);
    const named = foals.map((fo) => Object.values(g.kith).find((x) => x.potential === fo.potential)?.name).filter(Boolean).join(" and ");
    this.msg = `${foals.length > 1 ? "Twins" : "A foal"}${GODLEE && named ? ` called ${named}` : ""}: ${sp.toLowerCase()}${foals[0].unseen ? " (never seen before!)" : fresh ? " (a new kind of kith!)" : foals[0].throwback ? " (it takes after a grandparent)" : ""}. Stars ${stars(foals[0].potential)} (parents ${stars(a.potential)} and ${stars(b.potential)}). ${foals.length > 1 ? "They join" : "It joins"} the company.`;
    if (GODLEE) { this.host.retireKith(a.id); this.host.retireKith(b.id); this.msg += ` ${a.name} and ${b.name} have gone to the wild meadows.`; this.i = 0; } // God Lee: the parents leave (Mathew 21 Dec)
    if (foals[0].unseen || fresh) sfx.join(); else sfx.pickup();
    this.sub = "list";
  }

  private cyclePen(d: number): void {
    this.coachEvt.add("cycled");
    const id = this.host.kithHere()[this.i]; if (!id) return;
    const lv = levelOf(this.f, PENS_AT), part = PEN_PARTS[this.part], list = penChoices(lv)[part], now = penPlan(this.f, id, lv)[part];
    setPenPlan(this.f, id, part, list[(list.indexOf(now) + d + list.length) % list.length]); sfx.bump();
  }

  // ---- drawing ----

  private text(t: string, x: number, y: number, size: number, fill: string, bold = false, wrap = 0): Text {
    if (GODLEE) size = readable(size);
    const o = new Text({ text: t, style: { ...serif(size, fill, bold), ...(wrap ? { wordWrap: true, wordWrapWidth: wrap, lineHeight: Math.round(size * 1.35) } : {}) } });
    o.x = x; o.y = y; this.view.addChild(o); return o;
  }
  private hit(x: number, y: number, w: number, h: number, on: () => void, selected = false): void {
    const g = new Graphics().roundRect(x, y, w, h, 5).fill({ color: selected ? SEL : 0, alpha: selected ? 0.95 : 0.001 });
    if (selected) { g.roundRect(x, y, w, h, 5).stroke({ color: GOLD, width: 1 }); this.focusSpan = [y, h]; }
    g.eventMode = "static"; g.cursor = "pointer"; g.on("pointertap", () => { if (this.scroller.dragged) return; this.msg = ""; on(); if (this.open) this.draw(); });
    this.view.addChild(g);
  }
  private bar(x: number, y: number, w: number, frac: number, color: number): void {
    this.view.addChild(new Graphics().roundRect(x, y, w, 8, 4).fill(0x2a201a).roundRect(x, y, Math.max(0, Math.min(1, frac)) * w, 8, 4).fill(color));
  }
  private list(items: { label: string; sub?: string }[], b: { x: number; y: number; w: number; h: number }, listW: number, fs: number, empty: string): void {
    const band = this.band;
    if (band) { b = band; listW = band.w; }
    const start = this.view.children.length;
    if (!items.length) { this.listNeed = this.text(empty, b.x + 4, b.y + 6, fs, "#a89a80", false, b.w - 8).height + 14; this.tagBand(start); return; }
    const rowH = band ? device.row : Math.max(fs * 2 + 18, device.touch ? device.row : 0);
    const max = Math.max(1, Math.floor(b.h / rowH)), from = Math.max(0, Math.min(this.i - max + 1, items.length - max));
    const paged = items.length > max && device.touch, arrowW = paged ? 40 : 0;
    this.listNeed = Math.max(2, items.length) * rowH + 4;
    items.slice(from, from + max).forEach((r, k) => {
      const idx = from + k, y = b.y + k * rowH, on = idx === this.i;
      this.hit(b.x, y, listW - arrowW, rowH - 4, () => { if (this.i === idx) this.choose(); else { this.i = idx; this.sub = "list"; } }, on);
      if (band) {
        const l = this.text(r.label, b.x + 10, y + (rowH - 4 - fs - 1) / 2 - 1, fs + 1, on ? "#fff4dc" : "#e8dcc0", on);
        if (r.sub) { const st = this.text(r.sub, l.x + l.width + 10, y + (rowH - 4 - fs + 2) / 2, fs - 2, "#a89a80"); const room = b.x + listW - arrowW - 6 - st.x; if (st.width > room) st.text = room > 30 ? st.text.slice(0, Math.max(0, Math.floor((room / st.width) * st.text.length) - 1)) + "…" : ""; }
      } else {
        this.text(r.label, b.x + 10, y + 6, fs + 1, on ? "#fff4dc" : "#e8dcc0", on);
        if (r.sub) this.text(r.sub, b.x + 10, y + 8 + fs + 2, fs - 2, "#a89a80");
      }
    });
    if (items.length > max && !paged) { // a pad or keys: say there is more above or below
      if (from > 0) this.text("\u25b2", b.x + listW - 26, b.y + 4, fs, "#f0c060");
      if (from + max < items.length) this.text("\u25bc", b.x + listW - 26, b.y + max * rowH - fs - 14, fs, "#f0c060");
    }
    if (paged) { // a long list pages with arrows on a touch screen
      const ax = b.x + listW - arrowW + 2, ah = Math.min(max, items.length) * rowH / 2 - 4;
      const arrow = (label: string, y: number, can: boolean, go: () => void) => {
        const g = new Graphics().roundRect(ax, y, arrowW - 4, ah, 6).fill({ color: 0x2a2016, alpha: can ? 0.95 : 0.4 }).roundRect(ax, y, arrowW - 4, ah, 6).stroke({ color: GOLD, width: 1, alpha: can ? 1 : 0.3 });
        if (can) { g.eventMode = "static"; g.cursor = "pointer"; g.on("pointertap", () => { if (this.scroller.dragged) return; go(); this.sub = "list"; this.draw(); }); }
        const t = new Text({ text: label, style: serif(16, can ? "#f0c060" : "#5a4e38", true) }); t.anchor.set(0.5); t.x = ax + (arrowW - 4) / 2; t.y = y + ah / 2; t.eventMode = "none";
        this.view.addChild(g, t);
      };
      arrow("▲", b.y, from > 0, () => { this.i = Math.max(0, from - max); });
      arrow("▼", b.y + ah + 4, from + max < items.length, () => { this.i = Math.min(items.length - 1, from + 2 * max - 1); });
    }
    this.tagBand(start);
  }
  private tagBand(start: number): void { if (this.band) for (const c of this.view.children.slice(start)) c.label = "band"; }

  private draw(): void {
    this.focusSpan = null;
    // the first look at a page that runs on its own rules gets its "How it works" card (over the ledger)
    const teachTab: Partial<Record<(typeof ALL_TABS)[number], string>> = { Forge: "gear", Pens: "pens", Train: "training", Roads: "roads" };
    const lesson = teachTab[this.pages[this.tab]]; if (lesson) teach(this.host.game, lesson);
    this.view.removeChildren().forEach((c) => c.destroy({ children: true }));
    const w = this.w, h = this.h, tall = h > w, far = GODLEE && sofa() && !tall, m = safe(w, h), W = far ? Math.min(1140, w - 2 * m.x) : Math.min(780, w - 16), H = far ? Math.min(760, h - 2 * m.y) : Math.min(tall ? 1100 : GODLEE ? 600 : 480, h - 16), x0 = Math.round((w - W) / 2), y0 = Math.round((h - H) / 2);
    const small = W < 620, touch = device.touch, fs = small ? (touch ? 14 : 13) : far ? 18 : 15, g = this.host.game;
    const dim = new Graphics().rect(0, 0, w, h).fill({ color: 0, alpha: 0.6 }); dim.eventMode = "static"; this.view.addChild(dim);
    this.view.addChild(new Graphics().roundRect(x0, y0, W, H, 10).fill({ color: INK, alpha: 0.97 }).roundRect(x0, y0, W, H, 10).stroke({ color: GOLD, width: 2 }));
    // title: what this is
    this.text(GODLEE ? (this.host.teamOnly ? "Lee's team" : "\u{1F4D6}  The lighthouse ledger") : "\u{1F4D6}  Thornwick ledger", x0 + 16, y0 + 10, small ? 18 : 22, "#f0c060", true);
    const sub = this.text(this.host.teamOnly ? "Who comes along" : small || GODLEE ? "Your home base" : "Your home base: party, buildings, jobs, weapons and kith", 0, y0 + (small ? 14 : 16), small ? 11 : device.tv ? 16 : 13, "#a89a80"); sub.x = x0 + W - sub.width - 16;
    const perRow = small ? 4 : this.pages.length, tw = (W - 24) / perRow, rowsH = Math.ceil(this.pages.length / perRow) * 40 - 6;
    this.pages.forEach((t, i) => {
      const tx = x0 + 12 + (i % perRow) * tw, ty = y0 + 44 + Math.floor(i / perRow) * 40, on = i === this.tab;
      this.view.addChild(new Graphics().roundRect(tx, ty, tw - 6, 34, 5).fill({ color: on ? 0x5a4018 : 0x221a12, alpha: 0.95 }).roundRect(tx, ty, tw - 6, 34, 5).stroke({ color: on ? GOLD : 0x4a3c28, width: on ? 2 : 1 }));
      this.hit(tx, ty, tw - 6, 34, () => { this.tab = i; this.i = 0; this.sub = "list"; });
      const label = new Text({ text: TAB_NAMES[t], style: serif(small ? 13 : far ? 17 : 14, on ? "#fff4dc" : "#c8b898", on) }); label.anchor.set(0.5, 0.5); label.x = tx + (tw - 6) / 2; label.y = ty + 17; this.view.addChild(label);
    });
    const short = h < 520;
    const help = this.text(`${TAB_HELP[this.pages[this.tab]]}  (${device.taps ? "The Guide explains" : `${keyFor("guide")}:`} how it all works)`, x0 + 16, y0 + 44 + rowsH + 8, fs, "#fff4dc", false, W - 32);
    // what Thornwick holds
    const building = this.f["base.build"];
    const status = `Coin ${g.coin}   ·   ${GODLEE ? `Recruits ${Number(this.f.glRecruits ?? 0)}` : `Supplies ${supplies(this.f)}`}   ·   Day ${Number(this.f["base.day"] ?? 0)}${building ? `   ·   Building: ${BUILDINGS[String(building)].name} (${Number(this.f["base.work"] ?? 0)} / ${BUILDINGS[String(building)].levels[levelOf(this.f, String(building)) + 1]?.work ?? 0})` : ""}`;
    const squeeze = short && touch; help.visible = !squeeze; // a short phone screen: the Guide has the words; the page needs the room
    const st = this.text(status, x0 + 16, squeeze ? help.y - 2 : help.y + help.height + 6, fs - 2, "#e0c070", true, W - 32);
    const top = st.y + st.height + 12;
    this.view.addChild(new Graphics().rect(x0 + 12, top - 6, W - 24, 1).fill({ color: GOLD, alpha: 0.4 }));
    const msgLines = GODLEE ? Math.max(1, Math.ceil(this.msg.length / 105)) : 1, coachOn = GODLEE && !this.f[`coach.${this.pages[this.tab]}`] && !!this.coachSteps();
    const footH = touch ? (short ? (this.msg ? 30 : 10) : 64) : (far ? 54 : 46) + (GODLEE ? (msgLines - 1) * Math.round(fs * 1.35) + (coachOn ? Math.round(fs * 2.8) + 24 : 0) : 0); // a long day report and the Try it box get room of their own
    let body = { x: x0 + 14, y: top, w: W - 28, h: y0 + H - footH - top };
    let listW = Math.round(small ? Math.min(160, body.w * 0.42) : Math.min(far ? 340 : 260, body.w * 0.33));
    if (this.tab !== this.lastPage) { this.lastPage = this.tab; this.scroller.reset(); }
    this.band = null;
    if (body.w < 480 && tall) { // narrow and upright: the list in a band on top, the page under it across the whole width
      const bandMax = Math.min(Math.round(body.h * 0.3), device.row * 4 + 8); this.bandMax = bandMax; const bandH = Math.min(bandMax, this.bandNeed[String(this.tab)] ?? bandMax);
      this.band = { x: body.x, y: body.y, w: body.w, h: bandH };
      this.view.addChild(new Graphics().rect(body.x, body.y + bandH + 4, body.w, 1).fill({ color: GOLD, alpha: 0.3 }));
      body = { x: body.x, y: body.y + bandH + 12, w: body.w, h: body.h - bandH - 12 };
      listW = -18;
    }
    this.listNeed = 0;
    const from = this.view.children.length;
    switch (this.pages[this.tab]) {
      case "Party": this.drawParty(body, listW, fs); break;
      case "Works": this.drawWorks(body, listW, fs); break;
      case "People": this.drawPeople(body, listW, fs); break;
      case "Forge": this.drawForge(body, listW, fs); break;
      case "Pens": this.drawPens(body, listW, fs); break;
      case "Train": this.drawTrain(body, listW, fs); break;
      case "Roads": this.drawRoads(body, listW, fs); break;
      case "Kingdom": this.drawKingdom(body, listW, fs); break;
      case "Buddies": this.drawBuddies(body, listW, fs); break;
      case "Book": this.drawBook(body, listW, fs); break;
      default: this.drawMake(body, listW, fs);
    }
    const listKids = this.view.children.filter((c) => c.label === "band");
    for (const k of listKids) this.view.removeChild(k);
    this.scroller.wrap(this.view, from, { x: body.x - 4, y: body.y - 4, w: body.w + 8, h: body.h + 6 });
    if (this.focusSpan && !device.taps) this.scroller.show(this.focusSpan[0], this.focusSpan[1]); // keys and pads: the highlighted row is always in view
    for (const k of listKids) this.view.addChild(k);
    const fy = y0 + H - footH + 4;
    this.view.addChild(new Graphics().rect(x0 + 12, fy - 4, W - 24, 1).fill({ color: GOLD, alpha: 0.4 }));
    const coachH = this.drawCoach(x0, fy, W, fs); // the Try it box sits in the footer's own room, never over the page
    if (coachOn && this.f[`coach.${this.pages[this.tab]}`]) { this.draw(); return; } // the lesson has just ended: give its room back to the page
    if (this.msg) this.text(this.msg, x0 + 16, fy + coachH, fs, "#cfe8b0", false, W - 32);
    const keys = this.text(padState.used ? "LB/RB or D-pad Left/Right: page · Up/Down: move · A: choose · B: close" : touch ? "Tap a row to choose it, again to use it · Drag to scroll" : small ? "Tap a page, tap a row" : "Left/Right: change page · Up/Down: move · Enter: choose · Esc: close", 0, fy + coachH + (touch ? 32 : 22) + (GODLEE ? (msgLines - 1) * Math.round(fs * 1.35) : 0), device.tv ? 16 : device.small(12), device.tv ? "#b8ac92" : "#8a7e68"); keys.x = x0 + W - keys.width - 16; // below the message, never across it
    if (touch && (keys.x < x0 + 16 || short)) keys.visible = false;
    const close = new Container(); close.x = x0 + W - (small ? 70 : 96); close.y = y0 + 8;
    if (!small) { sub.y = y0 + 16; sub.x = close.x - sub.width - 14; } else sub.visible = false;
    const cbw = small ? (touch ? 76 : 58) : 82, cbh = touch ? 34 : 28;
    if (touch) close.x = x0 + W - cbw - 12;
    const cbg = new Graphics().roundRect(0, 0, cbw, cbh, 6).fill(0x3a2c18).stroke({ color: GOLD, width: 1 }); const ct = new Text({ text: "Close ✕", style: serif(13, "#f0c060", true) }); ct.x = (cbw - ct.width) / 2; ct.y = (cbh - ct.height) / 2;
    close.addChild(cbg, ct); close.eventMode = "static"; close.cursor = "pointer"; close.on("pointertap", () => this.close()); this.view.addChild(close);
    // the band shrinks to fit a short list (or grows back for a longer one): draw once more at the right size
    if (this.band && this.listNeed > 0 && !this.refitting) { const want = Math.min(this.bandMax, this.listNeed); if (Math.abs(want - this.band.h) > 4) { this.bandNeed[String(this.tab)] = want; this.refitting = true; this.draw(); this.refitting = false; } }
  }

  private drawParty(b: { x: number; y: number; w: number; h: number }, listW: number, fs: number): void {
    const g = this.host.game, f = this.f, ids = this.members();
    const lvl = (id: string) => g.kith[id]?.level ?? g.progress(id).level;
    this.list(ids.map((id) => ({ label: `${this.travels(id) ? "\u2714 " : "    "}${this.name(id)}`, sub: `Level ${lvl(id)} · ${this.travels(id) ? (GODLEE ? "with Lee" : "with Rhea") : GODLEE ? "at the lighthouse" : "at Thornwick"}` })), b, listW, fs, GODLEE ? "Nobody has joined Lee yet." : "Nobody has joined Rhea yet.");
    const x = b.x + listW + 18, w = b.w - listW - 18, going = this.host.inParty().filter((id) => id !== "ash");
    let y = b.y;
    y += this.text(GODLEE ? `Travelling with Lee: ${going.length} of ${this.host.partyRoom()} (and Charlee, always)` : `Travelling with Rhea: ${going.length} of ${this.host.partyRoom()}${this.host.inParty().includes("ash") ? " (plus Ash)" : ""}`, x, y, fs + 2, "#e0c070", true, w).height + 4;
    y += this.text(going.length ? going.map((id) => this.name(id)).join(", ") : GODLEE ? "Nobody yet: just Lee and Charlee." : "Nobody yet: Rhea goes alone.", x, y, fs - 1, "#d8ccb4", false, w).height + 14;
    const id = ids[this.i]; if (!id) return;
    y += this.text(this.name(id), x, y, fs + 5, "#fff4dc", true).height + 4;
    const job = jobOf(f, id);
    if (GODLEE && RECRUIT[id]) y += this.text(`${RECRUIT[id].role}. ${RECRUIT[id].row === "front" ? "Fights at the front" : "Fights from the back"}. Moves: ${RECRUIT[id].skills.map((k) => (SKILL_BOOK as Record<string, { name: string }>)[k]?.name).filter(Boolean).join(", ")}.`, x, y, fs, "#d8ccb4", false, w).height + 6;
    y += this.text(this.travels(id) ? (GODLEE ? "Travels with Lee and fights beside him." : `Travels with Rhea and fights at her side.`) : `${GODLEE ? "Stays at the lighthouse" : "Waits at Thornwick"}${job ? `, working: ${JOB_NAMES[job].toLowerCase()}` : ""}.`, x, y, fs, "#d8ccb4", false, w).height + 12;
    const btnW = Math.min(w, 300), label = this.travels(id) ? (GODLEE ? "Leave at the lighthouse" : "Leave at Thornwick") : "Take along";
    this.view.addChild(new Graphics().roundRect(x, y, btnW, fs + 22, 8).fill(this.travels(id) ? 0x4a2a1a : 0x2c4a1c).stroke({ color: GOLD, width: 2 }));
    this.hit(x, y, btnW, fs + 22, () => this.choose());
    const t = this.text(device.taps ? label : `${label}  (${keyFor("confirm")})`, x, y + 10, fs + 1, "#fff4dc", true); t.x = x + (btnW - t.width) / 2;
    y += fs + 34;
    this.text(GODLEE ? this.host.teamSet?.() ?? "Choose well: this is Lee's team until he is back here, or at an inn." : "Party changes take effect straight away when the party is with Rhea; otherwise the next time she sets out.", x, y, fs - 2, "#9a8e78", false, w);
  }

  private drawWorks(b: { x: number; y: number; w: number; h: number }, listW: number, fs: number): void {
    const f = this.f, g = this.host.game;
    this.list([...BUILDING_IDS.map((id) => ({ label: BUILDINGS[id].name, sub: BUILDINGS[id].levels[levelOf(f, id)].name })), { label: "Let a day pass", sub: "Wait here while they work" }], b, listW, fs, "");
    const id = BUILDING_IDS[this.i];
    if (!id) { this.text(GODLEE ? "Wait a day at the lighthouse: everyone with a job does a day's work." + (this.f.stage === "g110" ? "" : " Away from home, a day passes each time the story moves on.") : "Stay a day at Thornwick: everyone at work does a day's work, and kith in the pens are raised. The story waits for you.", b.x + listW + 18, b.y, fs, "#d8ccb4", false, b.w - listW - 18); return; }
    const B = BUILDINGS[id], lv = levelOf(f, id), next = B.levels[lv + 1], x = b.x + listW + 18, w = b.w - listW - 18;
    let y = b.y;
    y += this.text(`${B.name}: ${B.levels[lv].name}`, x, y, fs + 5, "#fff4dc", true, w).height + 6;
    y += this.text(B.note, x, y, fs, "#d8ccb4", false, w).height + 8;
    y += this.text(`Now: ${B.levels[lv].gives}`, x, y, fs - 1, "#b8d0a0", false, w).height + 4;
    y += this.text(`Worked by: ${B.jobs.map((j) => JOB_NAMES[j].toLowerCase()).join(", ")}.`, x, y, fs - 1, "#bfae8e", false, w).height + 10;
    if (next) {
      y += this.text(`Next: ${next.name}`, x, y, fs + 1, "#e0c070", true, w).height + 4;
      y += this.text(next.gives, x, y, fs - 1, "#d8ccb4", false, w).height + 4;
      y += this.text(GODLEE ? `Costs ${next.coin} coin and needs ${next.recruits ?? 0} recruit${next.recruits === 1 ? "" : "s"}. Then the builders need to do ${next.work} work on it: more builders, fewer days.` : `Costs ${next.coin} coin and ${next.supplies} supplies, then ${next.work} days of building work.`, x, y, fs - 1, "#d8ccb4", false, w).height + 8;
      const c = canRaise(f, g.coin, id);
      this.text(c.ok ? say("Enter to start building it.", "Tap it again to start building it.") : c.why ?? "", x, y, fs - 1, c.ok ? "#cfe8b0" : "#e8b8a0", false, w);
    } else this.text("Built as far as it goes.", x, y, fs - 1, "#bfae8e");
  }

  private drawPeople(b: { x: number; y: number; w: number; h: number }, listW: number, fs: number): void {
    const f = this.f, ids = this.host.staying();
    this.list(ids.map((id) => ({ label: this.name(id), sub: JOB_NAMES[jobOf(f, id) ?? ""] ?? "Resting" })), b, listW, fs, GODLEE ? "Nobody is at the lighthouse yet. Friends who join and don't travel with Lee work here." : "Nobody is staying at Thornwick: everyone recruited is travelling with you.");
    const id = ids[this.i]; if (!id) return;
    const a = this.attrs(id), x = b.x + listW + 18, w = b.w - listW - 18, best = bestJob(a), now = jobOf(f, id);
    let y = b.y;
    y += this.text(this.name(id), x, y, fs + 5, "#fff4dc", true).height + 4;
    y += this.text(`Doing: ${now ? JOB_NAMES[now] : "Resting"}. Best at: ${JOB_NAMES[best]}.${say(" Enter to change.", " Tap again to change.")}`, x, y, fs - 1, "#d8ccb4", false, w).height + 10;
    const jobs = [...ALL_JOBS].sort((p, q) => jobSkill(a, q) - jobSkill(a, p));
    const top = Math.max(...jobs.map((j) => jobSkill(a, j)));
    for (const j of jobs) {
      if (y + fs + 8 > b.y + b.h) break;
      const where = buildingFor(j), open = j === "build" || (where && GODLEE ? ["cook", "kith"].includes(j) || levelOf(f, where) > 0 : where && (levelOf(f, where) > 0 || BUILDINGS[where].levels[0].coin === 0 && !["forge", "workshop", "infirmary", "school"].includes(where)));
      this.text(JOB_NAMES[j], x, y, fs - 1, j === now ? "#fff4dc" : "#e8dcc0", j === now);
      this.bar(x + fs * 9, y + fs / 2 - 2, Math.max(40, Math.min(160, w - fs * 9 - 120)), jobSkill(a, j) / top, j === best ? 0xe0c070 : 0x8ab0d0);
      this.text(`x${jobSkill(a, j).toFixed(2)}${open ? "" : "  (needs its building)"}`, x + fs * 9 + Math.min(170, w - fs * 9 - 110), y, fs - 2, "#a89a80");
      y += fs + 8;
    }
  }

  private drawForge(b: { x: number; y: number; w: number; h: number }, listW: number, fs: number): void {
    const g = this.host.game, ids = this.host.armed();
    this.list(ids.map((id) => ({ label: this.name(id), sub: weaponName(id, g.gear[id] ?? { tier: 0 }) })), b, listW, fs, "Nobody with a keepsake weapon yet.");
    const id = ids[this.i]; if (!id) return;
    const l = g.gear[id] ?? { tier: 0 }, k = keepsake(id)!, x = b.x + listW + 18, w = b.w - listW - 18;
    let y = b.y;
    y += this.text(weaponName(id, l), x, y, fs + 5, "#fff4dc", true, w).height + 6;
    y += this.text(`${k.name}. ${TIERS[l.tier].name} now, ${l.tier + 1} of ${TIERS.length}.`, x, y, fs, "#d8ccb4", false, w).height + 8;
    const smith = this.smith();
    y += this.text(smith ? `At the forge: ${this.host.staying().filter((p) => jobOf(this.f, p) === "forge").map((p) => this.name(p)).join(", ")} (better smiths cost less).` : "Nobody is set to smithing: reforging costs full price.", x, y, fs - 1, "#bfae8e", false, w).height + 10;
    const next = TIERS[l.tier + 1];
    if (!next) { this.text("It can't be improved further.", x, y, fs, "#bfae8e"); return; }
    const c = canReforge(l, { forgeLevel: forgeLevel(this.f), coin: g.coin, smith, named: !!this.f[`named.${id}`], branch: l.branch ?? "?" });
    y += this.text(`Next: ${next.name}, blows x${next.power.toFixed(2)}, ${c.cost} coin.`, x, y, fs + 1, "#e0c070", true, w).height + 6;
    if (this.sub === "branch") {
      y += this.text("Which way does it go?", x, y, fs, "#e0c070", true).height + 6;
      k.branches.forEach((br, i) => {
        const on = i === this.part, rh = fs * 2 + 16;
        this.hit(x, y, w, rh, () => { this.part = i; this.doForge(br.id); }, on);
        this.text(br.name, x + 10, y + 4, fs, on ? "#fff4dc" : "#e8dcc0", on); this.text(br.note, x + 10, y + fs + 6, fs - 2, "#a89a80", false, w - 20);
        y += rh + 4;
      });
    } else this.text(c.ok || c.why === "Choose which way the weapon goes." ? say("Enter to reforge.", "Tap again to reforge.") : c.why ?? "", x, y, fs - 1, c.ok ? "#cfe8b0" : "#e8b8a0", false, w);
  }

  private drawPens(b: { x: number; y: number; w: number; h: number }, listW: number, fs: number): void {
    const g = this.host.game, f = this.f, ids = this.host.kithHere(), lv = levelOf(f, PENS_AT);
    this.list(ids.map((id) => ({ label: g.kith[id].name, sub: `${spName(g.kith[id].species) ?? ""} · level ${g.kith[id].level}` })), b, listW, fs, "No kith are staying at Thornwick. Kith that don't travel with you stay here.");
    if (!ids.length) return; // the empty list's words use the whole page
    const x = b.x + listW + 18, w = b.w - listW - 18;
    let y = b.y;
    y += this.text(`${BUILDINGS[PENS_AT].levels[lv].name}: room for ${penSlots(f)}. ${ids.length > penSlots(f) ? "Too many: the extra ones are only fed." : ""}`, x, y, fs - 1, "#bfae8e", false, w).height + 8;
    const id = ids[this.i]; if (!id) return;
    const k = g.kith[id], plan = penPlan(f, id, lv);
    y += this.text(k.name, x, y, fs + 5, "#fff4dc", true).height + 4;
    y += this.text(`${spName(k.species) ?? ""} · level ${k.level} · stars ${k.potential.reduce((a, b) => a + b, 0)} of 35 (Menu > Party shows each one)`, x, y, fs - 2, "#e0c070", false, w).height + 4;
    y += this.text(readKith(k)[0], x, y, fs - 1, "#d8ccb4", false, w).height + 10;
    PEN_PARTS.forEach((p, i) => {
      const on = this.sub === "part" && this.part === i, rh = fs * 2 + 16;
      this.hit(x, y, w, rh, () => { this.sub = "part"; this.part = i; this.cyclePen(1); }, on);
      this.text(cap(p), x + 10, y + 4, fs - 2, "#a89a80");
      const src = SOURCES[plan[p]];
      this.text(`◂ ${src?.name ?? plan[p]} ▸`, x + 10, y + fs + 4, fs, on ? "#fff4dc" : "#e8dcc0", on);
      if (src?.hint) this.text(src.hint, x + 10 + fs * 12, y + fs + 5, fs - 3, "#9a8e78", false, w - fs * 12 - 20);
      y += rh + 4;
    });
    if (this.canBreedHere()) {
      const others = this.others(), mateId = others[this.mate % Math.max(1, others.length)], m = g.kith[mateId];
      const onM = this.sub === "part" && this.part === 3, rh = fs * 2 + 16;
      this.hit(x, y, w, rh, () => { this.sub = "part"; this.part = 3; this.mate = (this.mate + 1) % Math.max(1, others.length); }, onM);
      this.text("Breed with", x + 10, y + 4, fs - 2, "#a89a80");
      const c = m ? canBreed(k, m) : { ok: false, why: "" };
      this.text(`◂ ${m ? `${m.name} (${spName(m.species) ?? m.species})` : "nobody"} ▸`, x + 10, y + fs + 4, fs, onM ? "#fff4dc" : "#e8dcc0", onM, w - 20);
      y += rh + 4;
      if (!c.ok && c.why) y += this.text(c.why, x + 10, y, fs - 2, "#e8b8a0", false, w - 20).height + 4; // under the row: a long reason ran onto the next one
      if (m && c.ok) { // say what kind of foal this pair will most likely make, and whether the company has raised one before
        const o = breedOutlook(k, m), had = new Set(Object.values(g.kith).map((x) => x.species)), nm = (x: string) => spName(x) ?? x;
        const fresh = !had.has(o.likely), pct = Math.round(o.chance * 100);
        const secret = GODLEE && secretsFor(k, m, { rng: Math.random, light: Number(f.glLight ?? 0), items: Object.keys(f).filter((x) => x.startsWith("have.") && f[x]).map((x) => x.slice(5)) }).some((x) => x.parents[0] !== "any" || x.parents[1] !== "any");
        if (secret) y += this.text("Likely baby: ???  Something about these two feels special...", x + 10, y, fs - 2, "#e8c8ff", true, w - 20).height + 4; // a secret critter is possible: say nothing more (Mathew 21 Dec)
        else y += this.text(`Likely baby: ${nm(o.likely)}${pct < 100 ? ` (about ${pct} in 100)` : ""}${fresh ? ". NEW KIND!" : "."}${o.or.some((x) => nm(x) !== nm(o.likely)) ? ` Or: ${o.or.map(nm).filter((x) => x !== nm(o.likely)).join(", ")}.` : ""}`, x + 10, y, fs - 2, fresh ? "#b8e0a0" : "#d8ccb4", fresh, w - 20).height + 4;
        y += this.text(GODLEE ? "A baby's stars come from both parents, and the more they were trained, the more it can grow." : "A baby's stars come from both parents, so breed your best.", x + 10, y, fs - 3, "#9a8e78", false, w - 20).height + 6;
        if (onM && this.focusSpan) this.focusSpan[1] = y - this.focusSpan[0]; // choosing a partner scrolls the likely baby into view too
      }
      const onB = this.sub === "part" && this.part === 4;
      this.hit(x, y, w, fs + 16, () => { this.sub = "part"; this.part = 4; this.breedNow(); }, onB);
      const bredToday = Number(this.f["base.bred.day"] ?? -1) === Number(this.f["base.day"] ?? 0);
      this.text(!c.ok ? "Breed them (not this pair)" : bredToday ? `Bred today: wait a day (Buildings > ${GODLEE ? "Let a day pass" : "wait a day"})` : "Breed them (one litter a day)", x + 10, y + 6, fs, c.ok ? (onB ? "#fff4dc" : "#e0c070") : "#8a7e68", onB);
      y += fs + 20;
    }
    this.text(device.taps ? "Tap a line to change it." : kb(this.sub === "part" ? "Up and Down choose, Left and Right change. Esc when done." : "Enter to change how it's raised, or to breed."), x, y + 4, fs - 2, "#9a8e78");
  }

  private drawTrain(b: { x: number; y: number; w: number; h: number }, listW: number, fs: number): void {
    const g = this.host.game, f = this.f, ids = this.host.kithHere(), lv = levelOf(f, PENS_AT);
    this.list(ids.map((id) => { const k = g.kith[id], d = drillOf(f, id); return { label: k.name, sub: `${energyWord(energyOf(k))} · ${spiritsWord(spiritsOf(k))}${d ? ` · daily: ${d.attr}` : ""}` }; }), b, listW, fs, "No kith are staying at Thornwick. Leave a kith here (Party page) to look after and train it.");
    const id = ids[this.i]; if (!id) return;
    const k = g.kith[id], x = b.x + listW + 18, w = b.w - listW - 18;
    let y = b.y;
    y += this.text(`${k.name} · level ${k.level} · bond ${Math.round(k.bond)}`, x, y, fs + 4, "#fff4dc", true, w).height + 6;
    if (GODLEE) { // who runs the daily drills: a friend with the critter-keeping job
      const keepers = this.host.staying().filter((id) => jobOf(f, id) === "kith"), best = keepers.sort((p, q) => jobSkill(this.attrs(q), "kith") - jobSkill(this.attrs(p), "kith"))[0];
      y += this.text(best ? `Keeper: ${this.name(best)}. Daily drills go better with a good keeper, who also spots a critter that is unwell.` : "No keeper yet: give a friend the Critter keeping job (Jobs page) so daily drills go better.", x, y, fs - 3, best ? "#b8d0a0" : "#e8b8a0", false, w).height + 4;
    }
    const bw = Math.min(150, (w - 40) / 2);
    this.text("Energy", x, y, fs - 2, "#a89a80"); this.bar(x + 56, y + 5, bw, energyOf(k) / 100, energyOf(k) < 30 ? 0xd06a5a : 0x8ad07a);
    this.text(energyWord(energyOf(k)), x + 62 + bw, y, fs - 2, "#d8ccb4");
    y += fs + 4;
    this.text("Spirits", x, y, fs - 2, "#a89a80"); this.bar(x + 56, y + 5, bw, spiritsOf(k) / 100, spiritsOf(k) < 30 ? 0xd06a5a : 0xe0c070);
    this.text(spiritsWord(spiritsOf(k)), x + 62 + bw, y, fs - 2, "#d8ccb4");
    y += fs + 8;
    const warn = keeperWarning(k, this.keeperSkill());
    if (warn) y += this.text(warn, x, y, fs - 2, "#f2b090", false, w).height + 4;
    if (k.traits.includes("bone-sickness")) y += this.text(`${k.name} has the bone sickness: gentle drills only.`, x, y, fs - 2, "#f2b090", false, w).height + 4;
    const rows = [{ label: hadTimeToday(f, id) ? "Spent time together today" : "Spend time with it", sub: "Brush it, walk it, play. Bond and spirits. Once a day." },
      ...DRILLS.map((d) => {
        const no = cannotTrain(f, k, d, lv), daily = drillOf(f, id)?.id === d.id, star = f[`perfect.${d.id}.${id}`] ? " ★" : "";
        const ai = ATTRS.indexOf(d.attr), t = k.trained[ai] ?? 0, room = trainCap(k.potential[ai] ?? 3), full = t >= room; // what this drill can still add, and how far its stars let it go
        return { label: `${d.name}${star}`, sub: d.pens > lv ? no ?? "" : `${cap(d.attr)} ${kithAttrs(k)[d.attr]} ${"\u2605".repeat(k.potential[ai] ?? 3)} · ${full ? "learned all it can" : `drills ${t} / ${room}`} · ${d.energy} energy${daily ? " · daily" : ""}${drilledToday(f, id) ? " · trained today" : ""}`, d, daily, dim: d.pens > lv };
      })];
    const rh = Math.max(fs * 2 + 8, Math.min(fs * 2 + 14, (b.y + b.h - y - fs - 10) / rows.length - 3));
    rows.forEach((r, i) => {
      const on = this.sub === "train" && this.part === i, dbw = 76;
      this.hit(x, y, w - (i ? dbw + 6 : 0), rh, () => { this.sub = "train"; this.part = i; this.trainRow(false); }, on);
      this.text(r.label, x + 10, y + 3, fs - 1, "dim" in r && r.dim ? "#7a6e58" : on ? "#fff4dc" : "#e8dcc0", on);
      this.text(r.sub, x + 10, y + fs + 4, fs - 3, "#a89a80", false, w - dbw - 30);
      if (i) {
        const lit = "daily" in r && r.daily;
        this.view.addChild(new Graphics().roundRect(x + w - dbw, y + 4, dbw, rh - 8, 5).fill({ color: lit ? 0x3a4a1c : 0x1c1610, alpha: 0.95 }).roundRect(x + w - dbw, y + 4, dbw, rh - 8, 5).stroke({ color: lit ? 0xb8e0a0 : 0x4a3c28, width: 1 }));
        this.hit(x + w - dbw, y + 4, dbw, rh - 8, () => { this.sub = "train"; this.part = i; this.trainRow(true); });
        const t = this.text(lit ? "Daily ✔" : "Daily", x + w - dbw, y + rh / 2 - fs / 2 - 1, fs - 3, lit ? "#cfe8b0" : "#a89a80"); t.x = x + w - dbw + (dbw - t.width) / 2;
      }
      y += rh + 3;
    });
    this.text(device.taps ? "Tap a drill to play it, or Daily to make it the daily drill." : this.sub === "train" ? kb(`${keyFor("confirm")}: attend (play it) · Left/Right: set as daily drill · Esc: back`) : `${keyFor("confirm")} to look after and train ${k.name}.`, x, Math.max(y + 2, b.y + b.h - fs), fs - 3, "#9a8e78", false, w);
  }

  private drawRoads(b: { x: number; y: number; w: number; h: number }, listW: number, fs: number): void {
    const f = this.f, g = this.host.game;
    this.list(EXPEDITIONS.map((e) => ({ label: e.name, sub: !reachable(f, e.land) ? "The way isn't open yet" : f[`exp.done.${e.id}`] ? `Done once · ${e.days} day${e.days > 1 ? "s" : ""}` : `${e.days} day${e.days > 1 ? "s" : ""} · tests ${cap(e.test)}` })), b, listW, fs, "");
    const e = EXPEDITIONS[this.i]; if (!e) return;
    const x = b.x + listW + 18, w = b.w - listW - 18;
    let y = b.y;
    y += this.text(e.name, x, y, fs + 5, "#fff4dc", true, w).height + 6;
    y += this.text(e.text, x, y, fs, "#d8ccb4", false, w).height + 6;
    y += this.text(`Goal: ${e.goal.text}${f[`exp.done.${e.id}`] ? " (already met once; going again still trains it)" : ""}`, x, y, fs - 1, "#e0c070", false, w).height + 4;
    y += this.text(`On the way it gets better at ${cap(e.test)}, pass or fail. Needs level ${e.minLevel}.`, x, y, fs - 2, "#bfae8e", false, w).height + 4;
    if (GODLEE && e.finds?.length) y += this.text(`Wild critters there: ${e.finds.map((sp) => spName(sp) ?? sp).join(", ")}. Now and then one follows your critter home!`, x, y, fs - 2, "#b8e0a0", false, w).height + 10;
    const gone = awayIds(f);
    if (gone.length) { y += this.text(`On the road now: ${gone.map((id) => { const a = away(f, id); return `${g.kith[id]?.name ?? id} (${a?.exp.name.toLowerCase()}, ${a?.left} day${a?.left === 1 ? "" : "s"} left)`; }).join("; ")}.`, x, y, fs - 2, "#a8c0d8", false, w).height + 8; }
    const here = this.host.kithHere();
    if (this.sub !== "road") { this.text(here.length ? say(GODLEE ? "Enter to choose which critter goes." : "Enter to choose which kith goes.", GODLEE ? "Tap it again to choose which critter goes." : "Tap it again to choose which kith goes.") : "No kith staying at Thornwick to send.", x, y, fs - 2, "#9a8e78", false, w); return; }
    this.text(say("Who goes? (Enter sends, Esc back)", "Who goes? Tap one to send it."), x, y, fs - 1, "#e0c070", true); y += fs + 8;
    here.forEach((id, i) => {
      const k = g.kith[id], on = i === this.part, rh = fs + 14, no = cannotSend(f, k, e, reachable(f, e.land));
      this.hit(x, y, w, rh, () => { this.part = i; this.sendOff(); }, on); // the page scrolls to the lit row
      this.text(`${k.name} · level ${k.level}`, x + 10, y + 5, fs - 1, on ? "#fff4dc" : "#e8dcc0", on);
      this.text(no ?? `${Math.round(odds(k, e) * 100)}% to meet the goal`, x + w * 0.5, y + 6, fs - 3, no ? "#e8b8a0" : "#b8e0a0", false, w * 0.5 - 10);
      y += rh + 2;
    });
  }

  private drawMake(b: { x: number; y: number; w: number; h: number }, listW: number, fs: number): void {
    const f = this.f, rows = this.makeRows();
    this.list(rows.map((r) => ({ label: r.recipe ? `  ${ITEMS[r.recipe].name}` : BUILDINGS[r.where].name, sub: r.recipe ? `${RECIPES[r.recipe].work} work, ${RECIPES[r.recipe].supplies} supplies each` : levelOf(f, r.where) ? (f[`base.make.${r.where}`] ? `Making ${ITEMS[String(f[`base.make.${r.where}`])].name.toLowerCase()}` : "Making nothing") : "Not built yet" })), b, listW, fs, "");
    const r = rows[this.i]; if (!r) return;
    const x = b.x + listW + 18, w = b.w - listW - 18;
    let y = b.y;
    y += this.text(r.recipe ? ITEMS[r.recipe].name : BUILDINGS[r.where].name, x, y, fs + 5, "#fff4dc", true).height + 6;
    y += this.text(r.recipe ? ITEMS[r.recipe].text : BUILDINGS[r.where].note, x, y, fs, "#d8ccb4", false, w).height + 8;
    const who = BUILDINGS[r.where].jobs.map((j) => JOB_NAMES[j].toLowerCase()).join(" or ");
    this.text(r.recipe ? `${say("Enter", "Tap again")} to set the ${BUILDINGS[r.where].name.toLowerCase()} to making these. People on ${who} make them each day from supplies.` : say("Enter here to stop it making anything.", "Tap again to stop it making anything."), x, y, fs - 1, "#bfae8e", false, w);
  }
}
