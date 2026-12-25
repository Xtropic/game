import { landing } from "../core/landing";
import { GODLEE, HERO, PARTNER } from "../edition/edition";
import { CITIES } from "../edition/cities";
import { capWorn, newCaps } from "../edition/caps";
import { lastHat } from "../edition/hats";
// Exploring: the pixel-art world at 320 x 180 scaled by a whole number, with the dialogue box and HUD drawn in
// HD on top. What happens here comes from the story data: who is where, what they say, what stepping on a door
// or singing near a kith does. The scene only moves people about and shows things; StoryRunner decides.
import { keyFor, padState, padWords } from "../core/input";
import { device, say } from "../core/device";
import { Assets, Container, Graphics, Sprite, Text, Texture } from "pixi.js";
import { FUNNY, newsSound, sfx, trackFor } from "../audio/music";
import { loadingCorner } from "../ui/loadingCorner";
import { CompanyPanel, JoinCards, glKindOf, joinerFor } from "../ui/joinCard";
import { LORE, PET_NAMES } from "../kith/lore";
import { PAL_COVER, foughtTogether } from "../kith/compat";
import companions from "../../data/kith/companions.json";
import { addKithXp, freshKithId, kithXpToNext, wildKith, type Temperament } from "../kith/kith";
import { COUNCIL, afterBattle, councilFits, seeded } from "../battle/rules";
import { MOVES_MOST, knownMoves, movesFor } from "../edition/moves";
import { RECRUIT, autoJoins, travelMost, companyUnits, seated, critterFightLevel, critterLook, compatWith, equippedOf, ownerOf, recruitAttrs, type Equipped } from "../edition/company";
import { paintedHeight, paintedImage, paintedLeft } from "../battle/painted";
import { hqBattle, hqLevel, syncHq, towerScouting, yardBonus } from "../edition/hq";
import { LANDS, REALM, REALMS, HOME_OF, canBetray, garrisonOf, holdsFast, kingdomDay, kingdomOpen, owner, spireArmy, strength, the, verb, wallOf } from "../edition/kingdom";
import { regionBattle } from "../army/fields";
import type { Game } from "../core/game";
import type { Scene } from "../core/scene";
import { TILE, WILD, WorldMap, type MapFile, BOX, blockedBy } from "./map";
import { REGIONS } from "./content";
import { encounter, partyUnits, type Traveller } from "../battle/encounters";
import type { BattleDef, BattleState } from "../battle/rules";
import { OFFERS, foodFor, lingerLine, trustChance } from "../kith/befriend";
import { bakeMap } from "../art/tiles";
import { pixelTexture } from "../art/pixel";
import { arrival, closedAt, findsNow, wayAt, wayBlocker, wayOpen, wayWhy } from "./gates";
import { MAPS } from "./content";
import { Aurora, Beams, Floods, aimNow, distances, placed, pushTo, resetPlace, slideFrom, slideTo, slippery, statesOn } from "./adventure";
import { Winds } from "./wind";

/** Where a town's map stands on the world map (its place there shares the map's id, less any "town-"), for its 3D surroundings. */
function aroundOf(id: string): Around | undefined {
  const pid = id.replace(/^town-/, "").split("--")[0]; // a district sits where its town does
  for (const m of Object.values(MAPS)) { const p = m.world ? m.places?.find((q) => q.id === pid) : undefined; if (p) return { land: m, x: p.x, y: p.y }; }
  return undefined;
}
import { blockerTexture } from "../art/worldTiles";
import { FITTINGS } from "../gear/weapons";
import { openGuide, teach, unreadCount } from "../guide/guideScene";
import { ITEMS } from "../gear/items";
import { atLeast } from "../command/ranks";
import { LOOKS, beastSheet, bodyOf, isBeast, glintTexture, noteTexture, personSheet, toneOf, type Facing } from "../art/people";
import { RECRUITS, recruit } from "../cast/recruits";

/** People who can join you: drawn bright so they stand out from the crowd. */
const RECRUITABLE = new Set(RECRUITS.map((r) => r.id));
import { BattleScene } from "../battle/battleScene";
import { BATTLES, SKILLS } from "../battle/data";
import { PEOPLE, attrsAt, xpForFoe, xpToNext } from "../cast/attributes";
import { DialogueBox } from "../ui/dialogueBox";
import { Atmosphere } from "./atmosphere";
import { World3D, type Around, type Fig } from "../three/world3d";
import { BasePanel } from "../ui/basePanel";
import { TrainingScene } from "../ui/trainingScene";
import { DerbyScene } from "../ui/derbyScene";
import { LeafScene, LightScene, PottleScene, ShadowScene, WhyScene } from "../ui/miniScenes";
import { CraneScene } from "../ui/craneScene";
import { OrganScene } from "../ui/organScene";
import { MINIGAMES } from "../edition/minigames";
import { IslandScene, MILESTONES } from "../ui/islandScene";
import { FIELD_NOTES } from "../edition/fieldNotes";
import { PaintedPlace, battleBg, hasFigure, paintedMap, poseFig, type Fig as PaintFig } from "./painted";
import { greyPerson, greyPlace } from "./grey";
import { TOWN, isTown } from "./town";
import { train } from "../kith/training";
import { ShopPanel } from "../ui/shopPanel";
import { TourneyPanel } from "../ui/tourneyPanel";
import { NAME_MOST, NamePanel } from "../ui/namePanel";
import { ringsClosing, rivalNews, champions, roundBattle, type Tourney } from "../kith/tourney";
import { away as awayOn, expeditionDay } from "../kith/expedition";
import type { Kith } from "../kith/kith";
import { DuelScene } from "../battle/duelScene";
import { DUELS } from "../battle/duel";
import { ArmyScene } from "../army/armyScene";
import { LeeArmyScene } from "../army/leeScene";
import { ARMY_BATTLES, terrainAt, withoutAbsent, type ArmyDef } from "../army/army";
import { rankOf, rankTick } from "../command/ranks";
import { allies, marched, nation, tribute } from "../command/diplomacy";
import { withWorks, worksKey } from "../base/look";
import { baseDay, baseOpen, coinForFoe, raidCheck, raidDue, raidOver } from "../base/base";
import { NAMED, keepsake } from "../gear/weapons";
import { settings } from "../core/settings";
import { CutsceneScene } from "../cutscene/cutsceneScene";
import { CUTSCENES } from "../cutscene/scenes";
import { MADE } from "../cutscene/moments";
import { ENDING } from "../cutscene/ending";
import { newTerm } from "../story/terms";
import { safe, sofa, stillNew } from "../ui/safe";
import { NotesPanel } from "../ui/notesPanel";
import { GameMenu } from "../ui/gameMenu";
import type { Slot } from "../core/save";
import { StoryRunner, goalFor, holds, partyOf, type Actor, type Hazard, type KithGift, type Step, type Story, type StoryHost, type Where } from "../story/story";

/** Where resting is free (home, friends), what an inn charges per wounded fighter, and how far a barn night heals. */
const FREE_REST = new Set(["camp", "umes", "thornwick", "gl-in-home", "gl-in-grans"]), INN_COST = 4, BARN_REST = 0.7;
/** Days the company may wait at Thornwick for each turn of the story. */
const WAIT_DAYS = 3;

export const VIEW_W = 320, VIEW_H = 180;
const WALK = 60, RUN = 104; // pixels per second
const NO_ANCHOR = { x: 0, y: 0 };
/** Rooms behind doors (gl-in-...), and the quarters of every city (their old town included). */
const inRoom = (id?: string): boolean => !!id?.startsWith("gl-in-");
const CITY_MAPS = new Set(CITIES.flatMap((c) => [...c.maps, ...c.from]));
/** God Lee: the inns where Lee can change his team (tools/godlee/tutorials.py gives each keeper the question). */
const TEAM_INNS = new Set(["gl-in-clanghammer-inn", "gl-in-cloudspire-inn", "gl-in-emberglen-bunk", "gl-in-frostmoor-post", "gl-in-sunmarch-inn"]);
/** Most travelling companions beside Rhea (Ash not counted): the battle line has six places. */
const MAX_TRAVEL = 5;
/** Story companions who fight with their own battle moves. */
const FIGHTERS = new Set(["tamsin", "brannoc", "ferris", "ketti", "oakes"]);
const FOLLOW_GAP = 16; // pixels of trail between each follower
const WORLD_PACE = 1.6; // the world map is walked faster: one tile there is a stretch of country
/** Tiles of wild ground walked between chance meetings on the world map: at least, plus up to. */
const ENCOUNTER_EVERY: [number, number] = [22, 26];

export interface ExploreState { map: string; x: number; y: number; facing: Facing; }


interface Shown { a: Actor; sprite: Sprite; frames: Record<Facing, Texture[]>; }

/** Which script starts the act after each ending. */
/** Where the story written so far runs out: one quiet line, then a new game. No acts, no chapter cards. */
export function ledger(id: string, f: Record<string, unknown>): string[] {
  if (GODLEE && id === "gl-finale") {
    const how = f.glEndSeal ? "The Quiet Island" : f.glEndGrey ? "The Lonely Grey" : "A Spark to Start Again";
    return ["GOD LEE", "", how, "", "Haloria is bright again, and the lanterns of Puddlebrook are lit.", "", "The end.", "", "Baby sounds: reinsamba (CC BY 3.0), Litlok (CC BY-SA 4.0) and stephan, from Wikimedia Commons.", "", say(`Press ${keyFor("confirm")} to keep exploring Haloria`, "Tap to keep exploring Haloria"), "", "(New Game is on the title screen.)"];
  }
  const end = ENDINGS[id];
  if (end) return [end.title, "", end.line, "", "The end.", "", say(`Press ${keyFor("confirm")} to begin again`, "Tap to begin again")];
  return ["The story goes on from here.", "This is as far as it has been written.", "", say(`Press ${keyFor("confirm")} to begin again`, "Tap to begin again")];
}

/** The five ways the story ends (data/story/act4.json "end" steps): a title and one line for the closing card. */
export const ENDINGS: Record<string, { title: string; line: string }> = {
  burning: { title: "The Burning", line: "The breeding lines are gone for ever. So is everyone who was in the Broodhouse." },
  empty: { title: "The Empty Valley", line: "Every harvest she sings on the empty terraces, and nothing comes." },
  table: { title: "The Long Table", line: "Three chairs, and a ring on the table that nobody has picked up yet." },
  green: { title: "The Green Year", line: "A year of weaning, and a country that comes out the other side." },
  guild: { title: "The New Guild", line: "The same trade, under new management." },
};

export class ExploreScene implements Scene, StoryHost {
  readonly id = "explore";
  readonly view = new Container();
  private world = new Container();
  private ground = new Sprite();
  /** God Lee: the painted version of this place, when it has one (src/world/painted.ts). */
  private painted: PaintedPlace | null = null;
  private paintedId = "";
  /** Painted figures standing in for pixel sprites, by the sprite they replace. */
  private figs = new Map<Sprite, PaintFig>();
  private paintedAt = 0;
  /** An adventure place's water and dark, drawn over the painted ground (src/world/adventure.ts). */
  private floods = new Floods();
  private aurora = new Aurora();
  /** Wind you can see, and the blanket it carries Lee on (src/world/wind.ts). */
  private beams = new Beams(); private winds = new Winds(); private windMap = "";
  /** Lee hopping off a ledge, riding a boat, or shoving a block: everything in `who` moves together, then done runs. */
  private glide: { t: number; dur: number; arc: number; who: { o: { x: number; y: number }; x: number; y: number; /** how far this one goes, if not as far as the rest (Lee lines himself up behind a crate) */ dx?: number; dy?: number }[]; dx: number; dy: number; ride: boolean; fly?: boolean; even?: boolean; done: () => void } | null = null;
  private shoving = 0; private landed: [number, number] | null = null; // which way a boat was going, till they are ashore
  /** A mine cart running along its track (the ride step). at: how far along it is, in pixels; eye: what the camera watches. */
  private rail: { pts: [number, number][]; len: number[]; at: number; v: number; solo: boolean; float: boolean; soft: boolean; who: string; clack: number; jump?: [number, number]; turn?: boolean; done: () => void } | null = null;
  /** Seconds of shaking left after a cart lands. */ private jolt = 0;
  /** How far the picture is tipped over just now (a map that leans). */
  private tilt = 0; private tiltV = 0; private tiltTo = 0; private tiltMap = ""; private tiltAt = 0;
  private eye: { x: number; y: number; back: boolean } | null = null;
  /** After each slide on the ice, a breath before the next; which way the last one went; and when he last bumped. */
  private iceRest = 0; private iceAcross = false; private iceBump = 0;
  /** How far each tile is from where a chasing flood starts, worked out as the chase begins. */
  private front: Map<string, number> | null = null;
  private people = new Container();
  private overlay = new Graphics();
  /** A small gold needle by the objective that points at the goal tile on this map. */
  private needle = new Graphics();
  private paws = new Graphics();
  private pawLine: { x: number; y: number; a: number; n: number; at: number } | null = null;
  private steamLayer = new Graphics();
  /** Light and air: lamps in the dark, embers, steam, snow, the vignette. */
  private atmos = new Atmosphere();
  /** The world drawn in 3D under the HUD; the Pixi world layer is the fallback when 3D is off or unavailable. */
  private w3: World3D | null = null;
  private w3Map: WorldMap | null = null;
  private w3Light = "";
  private w3FogKey = "";
  private fogCells: [number, number][] = [];
  private airAt = 0;
  private hud = new Container();
  private wounds = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 16, fill: "#e8b8a0", lineHeight: 21, dropShadow: { color: "#000000", alpha: 0.9, blur: 3, distance: 1, angle: Math.PI / 2 } } });
  private joins = new JoinCards();
  /** New critters waiting for Lee to name them (askName). */
  private nameQueue: string[] = [];
  private company = new CompanyPanel();
  private notes = new NotesPanel();
  private menu = new GameMenu();
  private cardDue = false;
  private base = new BasePanel();
  private shop = new ShopPanel();
  private ring = new TourneyPanel();
  private namer = new NamePanel();
  private baseStage = "";
  /** The Guide: always on screen, glowing with a count while there's a page the player hasn't read. */
  private guideButton = new Container();
  private guideButtonBg = new Graphics();
  private guideButtonLabel = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 16, fontWeight: "bold", fill: "#2a1a08" } });
  private guideShown = "";
  private teachAt = 0;
  private menuButton = new Text({ text: "☰ Menu", style: { fontFamily: "Georgia, serif", fontSize: 16, fill: "#f2e3c4", dropShadow: { color: 0, distance: 1, blur: 3, alpha: 0.9 } } });
  private map!: WorldMap;
  private game!: Game;
  private zoom = 1;
  private player = { x: 0, y: 0, facing: "down" as Facing, step: 0, moving: false, sprite: new Sprite() };
  private sheets: Record<string, Record<Facing, Texture[]>> = {};
  private shown: Shown[] = [];
  /** God Lee: a gold "SHOP" sign over each trader, so a player can tell who sells things. */
  private shopSigns: Text[] = [];
  private followers: { id: string; look: string; sprite: Sprite; facing: Facing }[] = [];
  private trail: { x: number; y: number; facing: Facing }[] = [];
  private dialog!: DialogueBox;
  private lineDone: (() => void) | null = null;
  private choiceDone: ((i: number) => void) | null = null;
  private runner!: StoryRunner;
  private toastLabel = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: GODLEE ? 18 : 16, fill: GODLEE ? "#fff6e0" : "#f2e3c4", ...(GODLEE ? { stroke: { color: 0x2a1a08, width: 4 } } : {}), wordWrap: true, wordWrapWidth: 520, dropShadow: { color: 0, distance: 1, blur: 2, alpha: 0.8 } } });
  private toastTime = 0;
  private openKey = "";
  private objective = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: GODLEE ? 16 : 14, fill: GODLEE ? "#fff6e0" : "#e8dcc0", wordWrap: true, wordWrapWidth: 420, dropShadow: { color: 0, distance: 1, blur: 2, alpha: 0.9 } } });
  private chapter = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 13, fill: "#c8b48a", fontStyle: "italic", dropShadow: { color: 0, distance: 1, blur: 2, alpha: 0.9 } } });
  private meter = new Graphics();
  private cover = new Graphics();
  private caption = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 22, fill: "#efe6d2", fontStyle: "italic", align: "center", wordWrap: true, wordWrapWidth: 640 } });
  private fading: { t: number; done: (() => void) | null } | null = null;
  private ended: Container | null = null;
  private lastTile = "";
  private zonesIn = new Set<number>();
  /** Someone bounding from one place to another in a chase. */
  private bound: { id: string; t: number; d: number; dx: number; dy: number } | null = null;
  private hopMap: WorldMap | null = null;
  private steam = new Set<string>();
  private steamT = 0;
  private hp = 100;
  private noteTex = noteTexture();
  private glintTex = glintTexture();
  /** After arriving somewhere, movement waits until the keys are let go, so holding a key doesn't walk straight back out. */
  private settle = false;
  private screen = { w: 0, h: 0 };
  /** Whole-number zoom; the world map is shown one step further out, so more of the country is in view. */
  private zoomFor(w: number, h: number): number {
    // God Lee's painted maps are high-definition art, so the zoom needn't be a whole number: show about 9 tiles
    // of height in landscape and about 7 tiles of width in portrait, so Lee stays big on a phone as well as a TV.
    if (GODLEE && !this.map?.file.world) {
      const z = Math.max(1, h > w ? w / (7 * TILE) : h / ((h < 500 ? 7 : isTown(this.map?.file.id ?? "") ? TOWN.tilesHigh : 9) * TILE)) / (this.map?.file.wide ?? 1); // a phone on its side: closer still
      // never any dead space past a place's edges (Mathew 2026-12-11): a small room is zoomed until it fills the screen
      const m = this.map, ap = this.painted?.apronPx ?? { x: 0, y: 0 }, b = this.roomBox();
      if (b && w >= h) return Math.min(w / b.w, h / b.h, h / (6.5 * TILE)); // a room that fits is shown whole: its back wall, everyone in it and its door
      return m ? Math.max(z, w / (m.width * TILE + 2 * ap.x), h / (m.height * TILE + 2 * ap.y)) : z;
    }
    const z = h > w ? Math.max(1, Math.round(w / 190)) : Math.max(1, Math.floor(Math.min(w / VIEW_W, h / VIEW_H))); return this.map?.file.world ? Math.max(1, z - 1) : z; }
  private roomOf: WorldMap | null = null;
  private roomBounds: { x: number; y: number; w: number; h: number } | null = null;
  /** The walls and floor of a small painted room, in map pixels; null outdoors, and in a hall too big to show whole. */
  private roomBox(): { x: number; y: number; w: number; h: number } | null {
    if (!GODLEE || !this.map || !this.painted?.apronPx.y) return null;
    if (this.roomOf !== this.map) {
      this.roomOf = this.map; this.roomBounds = null; const m = this.map;
      if (Object.values(m.file.legend).includes("iwall")) {
        let x0 = m.width, x1 = 0, y0 = m.height, y1 = 0;
        for (let y = 1; y < m.height - 1; y++) for (let x = 1; x < m.width - 1; x++) if (m.kindAt(x, y) !== "iwall") { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
        const w = x1 - x0 + 3, h = y1 - y0 + 4; // a wall each side, two tiles of back wall, and the doorway
        if (x1 >= x0 && w <= 18 && h <= 11.5) this.roomBounds = { x: (x0 - 1) * TILE, y: (y0 - 2) * TILE, w: w * TILE, h: h * TILE };
      }
    }
    return this.roomBounds;
  }
  private regionNow: string | null = null;
  private untilEncounter = 0;
  private fog = new Graphics();
  private barriers: Sprite[] = [];
  /** Over Dorrit's crates at Thornwick once it's theirs: where the ledger is. */
  private ledgerSign = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 12, fontWeight: "bold", fill: "#ffe2a0", align: "center", stroke: { color: 0x2a1a08, width: 3 } } });
  /** A gold panel behind the sign and a ring on the ground under the crates. */
  private ledgerMark = new Graphics();
  /** Always on screen once Thornwick is Rhea's: a big gold Ledger button (L), pulsing until she first opens it. */
  private ledgerButton = new Container();
  private ledgerButtonBg = new Graphics();
  private ledgerButtonLabel = new Text({ text: "\u{1F4D6} Ledger [L]", style: { fontFamily: "Georgia, serif", fontSize: 16, fontWeight: "bold", fill: "#2a1a08" } });
  private ledgerNew = new Text({ text: "NEW", style: { fontFamily: "Georgia, serif", fontSize: 12, fontWeight: "bold", fill: "#ffffff", stroke: { color: 0xa02010, width: 3 } } });
  private placeLabel = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 15, fill: "#fff6e0", fontStyle: "italic", ...(GODLEE ? { stroke: { color: 0x2a1a08, width: 4 } } : {}), dropShadow: { color: 0, distance: 1, blur: 3, alpha: 1 } } });
  private banner = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 20, fill: "#f2e3c4", align: "center", dropShadow: { color: 0, distance: 1, blur: 3, alpha: 0.9 } } });
  private bannerTime = 0;
  /** Random numbers for chance meetings; tests can replace it to make them predictable. */
  rng: () => number = Math.random;

  constructor(private story: Story, private maps: Record<string, MapFile>, private start?: Partial<ExploreState>) {}

  private sheet(look: string): Record<Facing, Texture[]> {
    return (this.sheets[look] ??= isBeast(look) ? beastSheet(look) : personSheet(LOOKS[look] ?? LOOKS.elder, bodyOf(look), toneOf(look, RECRUITABLE)));
  }

  get flags() { return this.game.flags; }
  where(): Where { return { flags: this.game.flags, map: this.map.file.id }; }
  private hero(): string { return String(this.flags.hero ?? "rhea"); }

  enter(game: Game): void {
    this.game = game;
    this.runner = new StoryRunner(this.story, this);
    if (!this.flags.stage) this.beginStory();
    this.world.addChild(this.ground, this.floods.under, this.steamLayer, this.paws, this.people, this.floods.over, this.beams.view, this.winds.view, this.atmos.air, this.fog, this.atmos.dark, this.atmos.glow, this.overlay);
    this.view.addChild(this.world, this.aurora.view, this.hud);
    this.dialog = new DialogueBox(game.voices, (id) => game.buildFor(id));
    this.hud.addChild(this.atmos.vignette, this.objBack, this.wounds, this.needle, this.objective, this.chapter, this.meter, this.toastLabel, this.placeLabel, this.ledgerMark, this.ledgerSign, this.ledgerButton, this.banner, this.dialog.view, this.joins.view, this.cover, this.caption, this.company.view, this.notes.view, this.menuButton, this.guideButton, this.menu.view, this.base.view, this.shop.view, this.ring.view, this.namer.view);
    this.hud.addChild(this.joins.view); // a new friend's card shows over the ledger too (a baby born in the pens)
    this.menuButton.eventMode = "static"; this.menuButton.cursor = "pointer"; this.menuButton.alpha = 0.8;
    this.menuButton.on("pointertap", () => { if (this.free()) this.openMenu(); });
    this.guideButton.addChild(this.guideButtonBg, this.guideButtonLabel); this.guideButtonLabel.x = 12; this.guideButtonLabel.y = 6;
    this.guideButton.eventMode = "static"; this.guideButton.cursor = "pointer";
    this.guideButton.on("pointertap", () => { if (this.game.scenes.top === this && !this.joins.showing) openGuide(this.game, this.base.open ? "thornwick" : undefined); });
    this.ledgerButtonLabel.x = 9; this.ledgerButtonLabel.y = 5;
    this.ledgerButton.addChild(this.ledgerButtonBg, this.ledgerButtonLabel, this.ledgerNew);
    this.ledgerButtonBg.roundRect(0, 0, this.ledgerButtonLabel.width + 18, 26, 7).fill(0xf0c060).stroke({ color: 0x6a4410, width: 2 });
    this.ledgerNew.x = this.ledgerButtonLabel.width - 22; this.ledgerNew.y = -9;
    this.ledgerButton.eventMode = "static"; this.ledgerButton.cursor = "pointer"; this.ledgerButton.visible = false;
    this.ledgerButton.on("pointertap", () => { if (this.free()) this.openLedger(); });
    this.placeLabel.anchor.set(0.5, 1); this.ledgerSign.anchor.set(0.5, 1); this.banner.anchor.set(0.5, 0);
    // passive, not static: a static parent makes every label inside it count as a hit, so a tap on a button's own words
    // (a ledger row, a menu item, the Daily button) went to the HUD and did nothing; the buttons themselves are static
    this.hud.eventMode = "passive";
    // full-screen overlays (the fade cover, the vignette, wounds) must never swallow taps meant for the dialogue box
    for (const o of [this.cover, this.atmos.vignette, this.wounds, this.caption, this.banner, this.ledgerMark, this.ledgerSign, this.toastLabel, this.objective, this.needle, this.placeLabel]) o.eventMode = "none";
    this.dialog.view.eventMode = "static";
    this.company.onTap = () => this.toggleCompany(); this.notes.onTap = () => this.toggleNotes();
    this.dialog.view.on("pointertap", (e) => this.tapDialog(e.global.x, e.global.y));
    const s = this.start ?? {};
    const sp = this.story.start;
    this.load(s.map && this.maps[s.map] ? s.map : sp.map, s.x, s.y, s.facing ?? sp.facing);
    if (s.x != null && s.y != null) Object.assign(this.player, landing(this.map, s.x, s.y, BOX, this.map.file.world ? null : [...this.story.zones.filter((z) => z.map === s.map).map((z) => z.area), ...this.story.steps.filter((q) => q.map === s.map).map((q) => [...q.at, ...q.at])])); // the place may have been redrawn since this save
    const fl = String(this.flags.follow ?? ""); if (fl) this.follow(fl.split(","));
    this.checkJoins(true);
    if (GODLEE) for (const k of Object.keys(this.flags)) if (k.startsWith("naming.") && this.flags[k] && this.game.kith[k.slice(7)] && !this.nameQueue.includes(k.slice(7))) this.nameQueue.push(k.slice(7)); // the game was closed before he had named it
    if (GODLEE && Number(this.flags["ring.fee"] ?? 0) > 0) { const fee = Number(this.flags["ring.fee"]); delete this.flags["ring.fee"]; this.game.coin += fee; setTimeout(() => this.toast(`The contest stopped when the game closed. You get your ${fee} coin back.`), 1500); }
    // a save made at the old end of the prologue carries straight on into the story, as it would now
    if (this.flags.ended === true || this.flags.ended === "prologue") { this.flags.ended = false; this.runner.run([{ run: "act1Start" }]); }
    else if (this.flags.ended === "act1") { this.flags.ended = false; this.runner.run([{ run: "act2Start" }]); } // a save made where Act I used to end
    else if (this.flags.ended === "act2") { this.flags.ended = false; this.runner.run([{ run: "act3Start" }]); } // ...or where Act II did
    else if (this.flags.ended === "act3") { this.flags.ended = false; this.runner.run([{ run: "act4Start" }]); } // ...or where Act III did
    else if (this.flags.ended) this.cardDue = true; /* the last card waits until the title screen has gone */ else this.save("auto");
  }

  private beginStory(): void {
    const sp = this.story.start;
    for (const k of Object.keys(this.flags)) delete this.flags[k];
    Object.assign(this.flags, sp.set ?? {}, { stage: sp.stage, hero: sp.hero });
    this.start = { map: sp.map, x: sp.x * TILE + 2, y: sp.y * TILE - 2, facing: sp.facing };
  }

  exit(): void {}

  /** Puts the player on a map, at pixel x, y (or the map's spawn), and rebuilds what's shown. */
  private load(id: string, x?: number, y?: number, facing?: Facing): void {
    const file = this.maps[id]; if (!file) throw new Error(`no map ${id}`);
    const from = this.map?.file.id; if (from && from !== id) sfx.door();
    if (file.rest && this.map && this.map.file.id !== id) queueMicrotask(() => this.rest(file.name));
    this.map = new WorldMap(withWorks(file, this.flags)); this.works = worksKey(this.flags);
    if (this.loaded) resetPlace(file, this.story.actors, this.flags); this.loaded = true; /* not when a saved game opens: his cart, raft or crate must be just where he left it, or he could be stranded */ this.slip = slippery(file); this.map.apply(statesOn(file, this.where())); this.glide = null; this.rail = null; this.eye = null; this.looking = null; this.front = null;
    this.atmos.setMap(this.map); if (id === "gl-garden" && !this.flags.glQanat) this.atmos.dry();
    if (inRoom(id)) this.banner.text = ""; // the street's name stays outside
    if (id === "thornwick" && raidDue(this.flags)) setTimeout(() => this.raidNow(), 1500);
    if (file.world) { const m = this.map; m.closed = (tx, ty) => closedAt(m, tx, ty, this.flags); }
    else {
      const doors = this.shutDoors();
      if (doors.size) this.map.closed = (tx, ty) => { const t = doors.get(`${tx},${ty}`); if (!t || this.standingOn(tx, ty)) return false; return !t.some((s) => holds(s.when as never, this.where())); };
    }
    if (this.flags.gateOpen) this.map.open.add("gate");
    const sp = this.map.spawn();
    this.player.x = x ?? sp.x * TILE + 2; this.player.y = y ?? sp.y * TILE - 2;
    if (facing) this.player.facing = facing;
    this.ground.texture?.destroy(true);
    this.ground.texture = pixelTexture(bakeMap(this.map, { burnt: id === "larkfold" && !!this.flags.ash }));
    this.setPainted(id);
    this.runaways.clear(); this.trail = []; this.pawLine = null; this.steam.clear(); this.hp = 100; this.zonesIn.clear(); this.settle = true;
    this.regionNow = this.currentRegion();
    if ((file.world || (from !== id && !inRoom(from) && CITY_MAPS.has(id))) && this.game?.flags) this.showBanner(file.name); // each quarter of a city says its name as Lee walks in
    if (this.regionNow && this.game?.flags && REGIONS[this.regionNow]?.kind === "hidden") this.enterRegion(this.regionNow); // arriving straight into a hidden land finds it
    if (this.untilEncounter <= 0) this.untilEncounter = this.encounterGap();
    this.lastTile = this.tileKey();
    if (this.screen.w) { this.zoom = this.zoomFor(this.screen.w, this.screen.h); this.world.scale.set(this.zoom); }
    for (const f of this.followers) { f.sprite.x = this.player.x; f.sprite.y = this.player.y; }
    this.refresh();
  }

  /** God Lee: swap the baked tiles for the place's painting once its pictures have loaded. */
  private setPainted(id: string, again = 0): void {
    this.clearFigs();
    const def = GODLEE ? paintedMap(id) : undefined;
    if (this.painted?.ready && this.paintedId === id) return; // the same place again (caught by the wave, back to the start): its painting is still up
    this.paintedId = id;
    if (this.painted) { this.painted.destroy(); this.painted = null; }
    this.ground.visible = true; this.world.renderable = true;
    if (!def) return;
    const sky = def.sky !== false && !def.cave && !Object.values(this.map.file.legend).includes("iwall"); // no cloud shadows in a room or under the ground
    const place = new PaintedPlace(def, this.map.width * TILE, this.map.height * TILE, sky); this.painted = place;
    if (isTown(id)) place.people = TOWN.people;
    place.looks = this.story.actors.filter((a) => a.map === id).map((a) => a.look);
    // never flash the old pixel tiles while the painting loads (Mathew 2026-12-11): the world stays dark until it's ready
    this.world.renderable = false;
    // a slow or dropped line gets the loading screen for as long as it takes, never the old tiles (25 December: they showed on the ferry)
    void place.load().then(() => {
      if (this.painted !== place) { place.destroy(); return; }
      this.world.renderable = true;
      this.ground.visible = false;
      this.world.addChildAt(place.under, this.world.getChildIndex(this.ground) + 1);
      this.world.addChildAt(place.over, this.world.getChildIndex(this.people) + 1);
      this.world.addChildAt(place.lit, this.world.getChildIndex(this.overlay));
      for (const d of place.depth) this.people.addChild(d.view);
      if (this.roomBox()) place.under.addChildAt(new Graphics().rect(-2000, -2000, 6000, 6000).fill(0x16110e), 0); // the dark of the rest of the house, as far as the screen goes
      { const b = this.roomBox(); if (b) place.carryWalls(b); }
      if (place.def.apron && this.screen.w) { this.zoom = this.zoomFor(this.screen.w, this.screen.h); this.world.scale.set(this.zoom); } // the apron changes what fills the screen
      this.refresh();
      // the places next door, while Lee looks round this one
      setTimeout(() => { if (this.painted === place) for (const m of new Set(this.story.steps.filter((s) => s.map === id).flatMap((s) => s.do.flatMap((d) => ("goto" in d && d.goto ? [(d.goto as { map: string }).map] : []))))) PaintedPlace.ahead(m); }, 1500);
    }).catch((e) => { console.warn(`${id}: its painting didn't load, trying again`, e); if (again >= 1) PaintedPlace.makeRoom(); setTimeout(() => { if (this.painted === place) this.setPainted(id, again + 1); }, Math.min(5000, 400 * (again + 1))); }); // it stays "on its way", so the loading screen is up and Lee waits
  }
  private figLook = new WeakMap<Sprite, string>();
  private dropFig(sp: Sprite): void { const f = this.figs.get(sp); if (f) { f.view.destroy({ children: true }); this.figs.delete(sp); } }
  private clearFigs(): void { for (const [sp, f] of this.figs) { f.view.destroy({ children: true }); sp.renderable = true; } this.figs.clear(); }
  /** The painted figure for a pixel sprite, made on first use; null if this look has no painting here. */
  private figFor(sprite: Sprite, look: string, grey = false): PaintFig | null {
    if (!this.painted?.ready) return null;
    if ((this.figLook.get(sprite) ?? look) !== look) this.dropFig(sprite); this.figLook.set(sprite, look); // Lee and Charlee swap places without leaving the map
    let f = this.figs.get(sprite);
    if (!f) { const made = this.painted.figure(look, grey); if (!made) { sprite.renderable = !hasFigure(look); return null; } f = made; this.figs.set(sprite, f); this.people.addChild(f.view); }
    sprite.renderable = false; return f;
  }

  /** True if the player's feet box overlaps tile tx, ty (a door shut behind them must not trap them). */
  private standingOn(tx: number, ty: number): boolean {
    const x = this.player.x + BOX.ox, y = this.player.y + BOX.oy;
    return tx * TILE < x + BOX.w && (tx + 1) * TILE > x && ty * TILE < y + BOX.h && (ty + 1) * TILE > y;
  }

  /** Doors that lead nowhere stay shut (Mathew 2026-11-27: a building is either a place to enter or it can't be
   *  entered at all). A door is open only while a story step or zone on it can fire; the rest are solid. */
  private shutDoors(): Map<string, Array<{ when?: unknown }>> {
    const id = this.map.file.id, doors = new Map<string, Array<{ when?: unknown }>>();
    const steps = this.story.steps.filter((s) => s.map === id), zones = this.story.zones.filter((z) => z.map === id);
    for (let y = 0; y < this.map.height; y++) for (let x = 0; x < this.map.width; x++) {
      if (this.map.kindAt(x, y) !== "door") continue;
      doors.set(`${x},${y}`, [...steps.filter((s) => s.at[0] === x && s.at[1] === y),
        ...zones.filter((z) => x >= z.area[0] && y >= z.area[1] && x <= z.area[2] && y <= z.area[3])]);
    }
    return doors;
  }

  private rungFor: string | null = null;
  /** A menu, shop, ledger, ring or list has the buttons, not Lee's feet. */
  get panelUp(): boolean { return [this.menu, this.base, this.shop, this.ring, this.company, this.notes, this.namer].some((p) => p.open); }
  /** Re-reads what has changed on this map (a rising tide, an opened gate). If the ground went from under Lee, he
   *  steps to the nearest dry tile, so nothing can ever trap him. */
  private restate(): void {
    const f = this.map.file, on = statesOn(f, this.where());
    this.map.apply(on); if (this.floods.show(this.map, on)) sfx.water();
    if (this.beams.show((f.beams ?? []).filter((q) => holds(q.when, this.where())), f.id)) FUNNY.ding?.();
    if (this.winds.show((f.winds ?? []).filter((q) => holds(q.when, this.where())), this.windMap !== f.id)) FUNNY.wind(); this.windMap = f.id;
    this.painted?.setSome((c) => holds(c, this.where()), (k) => Number(this.flags[k] ?? 0)); this.atmos.lit((f.lights ?? []).filter((l) => holds(l.when, this.where())));
    if (!f.states?.length) return;
    const p = this.player, stuck = (x: number, y: number) => this.map.boxBlocked(x + BOX.ox, y + BOX.oy, BOX.w, BOX.h) || this.blockedByActor(x + BOX.ox, y + BOX.oy);
    if (!stuck(p.x, p.y)) return;
    const [tx, ty] = this.feetTile(); let best: [number, number] | null = null, bd = 1e9;
    for (let y = 0; y < this.map.height; y++) for (let x = 0; x < this.map.width; x++) { const d = Math.hypot(x - tx, y - ty); if (d < bd && this.map.kindAt(x, y) !== "exit" && !stuck(x * TILE + 2, y * TILE - 2)) { bd = d; best = [x, y]; } }
    if (best) { p.x = best[0] * TILE + 2; p.y = best[1] * TILE - 2; this.trail = []; this.lastTile = this.tileKey(); }
  }

  /** Re-reads the story: who is on this map now, the objective, the light, the HUD. */
  refresh(): void {
    // God Lee: becoming God Lee is the wrench's story moment: it turns Golden, whatever upgrades Lee bought before
    if (GODLEE && this.flags.glGodLee && (this.game.gear.rhea?.tier ?? 0) < NAMED) {
      const l = this.game.gear.rhea ?? { tier: 0 }; this.game.gear.rhea = { ...l, tier: NAMED, branch: l.branch ?? "reaper" };
    }
    const were = new Set(this.shown.map((s) => s.a.id)), here = this.hopMap === this.map; this.hopMap = this.map; // on this same map a moment ago
    for (const s of this.shown) { this.dropFig(s.sprite); s.sprite.destroy(); }
    this.shown = [];
    for (const t of this.shopSigns) t.destroy(); this.shopSigns = [];
    const staged = new Set<string>(); // party members a scene has placed somewhere on this map (brannoc-dawn): their follower steps aside
    for (const a0 of [...this.story.actors, ...this.findActors()]) {
      const a1 = placed(a0, this.flags);
      if (a1.map !== this.map.file.id || !holds(a1.when, this.where())) continue;
      const a = a1.flee ? { ...a1, ...this.runaway(a1).at } : a1;
      if (this.followers.some((f) => f.id === a.id)) continue;
      if (a.home && !this.baseStaying().includes(a.home)) continue; // away with Lee, or guarding a realm
      staged.add(a.id.split("-")[0]);
      const frames = this.sheet(a.look === "glint" ? "elder" : a.look);
      const sprite = new Sprite(a.look === "note" ? this.noteTex : a.look === "glint" ? this.glintTex : frames.down[0]);
      this.placeActor(sprite, a);
      this.people.addChild(sprite); this.shown.push({ a, sprite, frames });
      if (a.from && here && !were.has(a.id)) { const dx = (a.from[0] - a.x) * TILE, dy = (a.from[1] - a.y) * TILE; this.bound = { id: a.id, t: 0, d: Math.max(0.5, Math.hypot(dx, dy) / 190), dx, dy }; }
      if (GODLEE && (a as Actor & { trader?: boolean }).trader) {
        const sign = new Text({ text: "SHOP", style: { fontFamily: "Georgia, serif", fontSize: 6, fontWeight: "bold", fill: "#ffd451", stroke: { color: 0x3a2208, width: 2 } }, resolution: 8 });
        sign.anchor.set(0.5, 1); sign.x = a.x * TILE + TILE / 2; sign.y = a.y * TILE - TILE * (a.look === "glint" ? 0 : 0.88); sign.zIndex = 1e6;
        this.people.addChild(sign); this.shopSigns.push(sign);
      }
    }
    for (const f of this.followers) f.sprite.visible = !staged.has(f.id);
    if (!this.player.sprite.parent) this.people.addChild(this.player.sprite);
    const stage = String(this.flags.stage ?? "");
    this.objective.text = this.objectiveFor(stage);
    if (this.rungFor !== null && this.rungFor !== stage && this.objective.text) sfx.quest(); // a goal done, and a new one on the screen
    this.rungFor = stage;
    const aim = aimNow(this.map.file, this.where()); this.goal = aim ? aim.at ?? null : this.patrol ? null : goalFor(this.story, this.where()); // an adventure place says what to try next
    this.chapter.text = this.flags.rank && this.flags.hero !== "corran" ? String(this.flags.rank) : "";
    if (this.game.width) this.chapter.x = this.game.width - this.chapter.width - this.edge.x - 8;
    this.atmos.setLight(String(this.flags.light ?? "day")); this.painted?.setGrey(greyPlace(this.map.file.id, this.flags));
    this.restate();
    this.drawFog();
    this.drawMeter(); this.drawWounds();
  }

  // ---- the world map: regions, hidden lands, places, chance meetings ----

  /** Rare finds lying on the world map right now, as things to pick up. */
  private findActors(): Actor[] {
    if (!this.map.file.world) return [];
    return findsNow(this.flags, this.map.file.id).map((f) => ({
      id: `find.${f.id}`, map: this.map.file.id, x: f.x, y: f.y, look: "glint", pickup: true,
      talk: [{ set: { [`found.${f.id}`]: true }, add: { [`have.${f.item ?? f.fitting}`]: f.count ?? 1 } }, { say: "", text: f.text },
        { toast: f.item ? `Found: ${ITEMS[f.item]?.name ?? f.item}. In the pack now (${keyFor("menu")}).` : `Found: ${FITTINGS[f.fitting!]?.name ?? f.fitting}. A fitting for a weapon (${keyFor("menu")}).` }],
    }));
  }

  /** What decides what stands across the roads: which ways are open, which finds are still lying about. */
  private accessKey(): string {
    return [...(this.map.file.ways ?? []).map((w) => (wayOpen(w.id, this.flags) ? "+" : "-") + w.id), ...findsNow(this.flags, this.map.file.id).map((f) => f.id)].join();
  }

  private currentRegion(): string | null { const [tx, ty] = this.feetTile(); return this.map.regionAt(tx, ty); }
  private encounterGap(): number { return ENCOUNTER_EVERY[0] + Math.floor(this.rng() * ENCOUNTER_EVERY[1]); }

  /** Hidden lands are under mist until someone walks into them; a shut way has something standing across it. */
  private drawFog(): void {
    this.fog.clear(); this.fogCells = [];
    for (const b of this.barriers) b.destroy();
    this.barriers = [];
    if (!this.map.file.world) return;
    for (const w of this.map.file.ways ?? []) {
      if (wayOpen(w.id, this.flags)) continue;
      const b = new Sprite(blockerTexture(wayBlocker(w.id), w.side));
      b.x = w.x * TILE + (w.side === "east" ? -TILE : 0) - (w.side === "north" || w.side === "south" ? TILE / 2 : 0);
      b.y = w.y * TILE + (w.side === "south" ? -TILE : 0) - (w.side === "west" || w.side === "east" ? TILE / 2 : 0);
      this.people.addChild(b); this.barriers.push(b);
    }
    const t = this.game.playSeconds;
    for (let ty = 0; ty < this.map.height; ty++) for (let tx = 0; tx < this.map.width; tx++) {
      const r = this.map.regionAt(tx, ty);
      if (!r || REGIONS[r]?.kind !== "hidden" || this.flags[`found.${r}`]) continue;
      this.fogCells.push([tx, ty]);
      this.fog.rect(tx * TILE, ty * TILE, TILE, TILE).fill({ color: 0xc8d0da, alpha: 0.86 + 0.06 * Math.sin(tx * 0.7 + ty * 0.5 + t) });
    }
  }

  /** Walking up to a shut way: say why Rhea can't go on. */
  private bumpBorder(ax: number, ay: number): void {
    const cx = this.player.x + BOX.ox + BOX.w / 2 + Math.sign(ax) * (BOX.w / 2 + 2), cy = this.player.y + BOX.oy + BOX.h / 2 + Math.sign(ay) * (BOX.h / 2 + 2);
    const tx = Math.floor(cx / TILE), ty = Math.floor(cy / TILE);
    if (!closedAt(this.map, tx, ty, this.flags)) return;
    const why = wayWhy(wayAt(this.map, tx, ty)!.id);
    if (this.toastTime <= 0 || this.toastLabel.text !== why) this.toast(why);
  }

  /** Names the region, and finds it if it's one of the hidden lands. */
  private enterRegion(r: string): void {
    const info = REGIONS[r]; if (!info) return;
    if (info.kind === "hidden" && !this.flags[`found.${r}`]) { this.flags[`found.${r}`] = true; this.drawFog(); this.showBanner(`You have found ${info.name}\n${info.biome}`); this.save("auto"); }
    else this.showBanner(`${info.name}\n${info.biome}`);
  }

  /** God Lee: the house Lee is standing in front of, by the name of the room behind its door (and whether it's a shop). */
  private houseBy(fx: number, fy: number): { name: string; x: number; y: number } | null {
    const id = this.map.file.id; if (!GODLEE || inRoom(id) || this.runner.busy || this.banner.text) return null;
    let best: { name: string; x: number; y: number } | null = null, near = TILE * 1.9;
    for (const st of this.story.steps) {
      if (st.map !== id) continue; const g = st.do[0]; if (!g || !("goto" in g) || !inRoom(g.goto.map)) continue;
      const d = Math.hypot(st.at[0] * TILE + 8 - fx, (st.at[1] + 1) * TILE + 4 - fy); if (d >= near) continue;
      const shop = this.story.actors.some((a) => a.map === g.goto.map && (a as Actor & { trader?: boolean }).trader);
      near = d; best = { name: (this.maps[g.goto.map]?.name ?? "") + (shop ? " (shop)" : ""), x: st.at[0] * TILE + 8, y: st.at[1] * TILE };
    }
    return best;
  }

  private showBanner(text: string): void { this.banner.text = text; this.bannerTime = 3.2; }

  /** On the world map, each new tile: a new region, a hidden land found, a place underfoot, or a chance meeting. */
  private worldStep(tx: number, ty: number): boolean {
    const r = this.map.regionAt(tx, ty);
    if (r && r !== this.regionNow) { this.regionNow = r; this.enterRegion(r); }
    const way = wayAt(this.map, tx, ty);
    if (way && wayOpen(way.id, this.flags)) {
      const to = arrival(MAPS, way);
      if (to) { this.load(to.map, to.x * TILE + 2, to.y * TILE - 2, to.facing); this.save("auto"); return true; }
    }
    const place = this.map.placeAt(tx, ty);
    if (place) { this.toast(`${place.name}. There is nothing for Rhea there yet.`); return true; }
    const k = this.map.kindAt(tx, ty);
    if (k && (WILD.has(k) || k === "road") && !this.flags.noWild && r) {
      this.untilEncounter -= k === "road" ? 0.5 : 1;
      if (this.untilEncounter <= 0) { this.untilEncounter = this.encounterGap(); this.meet(r, k); return true; }
    }
    return false;
  }

  /** A chance meeting: a fight drawn from the region and the ground, with whoever is travelling with the hero. */
  meet(region: string, ground: Parameters<typeof encounter>[1]): void {
    const def = encounter(region, ground, this.hero(), this.travellers(), this.rng);
    if (def.units.every((u) => u.side === "foe")) return;
    this.startBattle(def);
  }

  private placeActor(sprite: Sprite, a: Actor): void {
    const beast = isBeast(a.look);
    sprite.x = a.x * TILE + (beast ? 0 : 2); sprite.y = a.y * TILE + (beast ? 4 : -2);
  }

  private drawMeter(): void {
    this.meter.clear();
    const w = 140;
    if (this.map.file.id === "hatchery" && (this.flags.stage === "i2" || this.flags.stage === "i2b")) {
      this.meter.roundRect(0, 0, w + 4, 12, 4).fill({ color: 0x14100c, alpha: 0.85 }).roundRect(2, 2, (w * this.hp) / 100, 8, 3).fill(0xd06a5a);
    } else if (this.flags.showHold) {
      const h = Number(this.flags.hold ?? 50);
      this.meter.roundRect(0, 0, w + 4, 12, 4).fill({ color: 0x14100c, alpha: 0.85 }).roundRect(2, 2, (w * h) / 100, 8, 3).fill(h >= 55 ? 0x9ac08a : h >= 40 ? 0xd0b060 : 0xc06050);
    }
  }

  resize(w: number, h: number): void {
    this.screen = { w, h };
    this.zoom = this.zoomFor(w, h);
    this.world.scale.set(this.zoom);
    this.held?.sc.resize(w, h);
    this.atmos.resize(w, h);
    this.w3?.resize(w, h);
    this.dialog.resize(w, h); this.joins.resize(w, h);
    this.placeHud();
    this.menu.resize(w, h); this.base.resize(w, h); this.shop.resize(w, h); this.ring.resize(w, h); this.namer.resize(w, h);
    this.banner.x = w / 2; this.banner.y = 64;
    this.cover.clear().rect(0, 0, w, h).fill(0x000000); this.cover.alpha = 0;
    this.caption.style.wordWrapWidth = Math.min(640, w - 40); this.caption.anchor.set(0.5); this.caption.x = w / 2; this.caption.y = h / 2; this.caption.alpha = 0;
    if (this.ended instanceof Text) { this.ended.x = w / 2; this.ended.y = h / 2; }
  }

  /** The words over the map, clear of the edges a TV may cut off (src/ui/safe.ts). */
  private placeHud(): void {
    const { w, h } = this.screen, m = this.edge = safe(w, h), x = m.x + 8, right = w - x;
    this.objective.y = m.y + 4; this.objective.style.wordWrapWidth = Math.min(420, w - 180);
    this.chapter.x = right - this.chapter.width; this.chapter.y = m.y + 4;
    this.meter.x = w - m.x - 152; this.meter.y = m.y + 26;
    this.toastLabel.x = x; this.toastLabel.style.wordWrapWidth = Math.min(520, right - x);
    this.wounds.x = x; this.wounds.y = h - m.y - 46;
    this.menuButton.x = right - this.menuButton.width; this.menuButton.y = h - m.y - 24;
    this.ledgerButton.x = right - this.ledgerButtonBg.width; this.ledgerButton.y = h - m.y - 64;
    this.guideShown = ""; // re-place the Guide button
  }
  private edge = { x: 8, y: 8 };

  /** The music that fits where the hero is now. */
  musicNow(): string { return this.ended ? "home" : trackFor(this.map.file.id, this.map.file.music, this.front ? "skirmish" : String(this.flags.scene ?? ""), this.story.moods?.stages[String(this.flags.stage ?? "")], this.flags); }

  snapshot(): ExploreState { return { map: this.map.file.id, x: this.player.x, y: this.player.y, facing: this.player.facing }; }

  /** The Armada's patrol is searching the lighthouse cove (hqchallenges.py): that comes before the story's own goal, and is still said after a reload. */
  private get patrol(): boolean { return !!this.flags["inc.patrol"] && this.map.file.id === "gl-hq-cove"; }
  /** The goal line for a stage. "<stage>?<flag>" (first set flag wins) and "<stage>@<map>" refine the plain one. */
  private objectiveFor(stage: string): string {
    const aim = aimNow(this.map.file, this.where()); if (aim) return aim.text.replace("{confirm}", keyFor("confirm")); // an adventure place says what to try next
    if (this.patrol) return "Keep out of the lantern light. Get Perrin to the tunnel.";
    const o = this.story.objectives;
    for (const k of Object.keys(o)) if (k.startsWith(stage + "?") && this.flags[k.slice(stage.length + 1)]) return o[k];
    return o[`${stage}@${this.map.file.id}`] ?? o[stage] ?? "";
  }
  /** An autosave asked for in the middle of a scene: written once the scene is over, so a reload never lands half-way through one. */
  private pendingAuto = false;
  private sceneRan = false;
  /** Something has just changed in an adventure place: see whether that starts a scene where Lee is standing. */
  private settled = false;
  save(slot: Slot): void {
    if (this.game.atTitle) return; // nobody has started yet: a title screen left open mustn't say Continue next time
    if (slot === "auto" && (this.runner.busy || this.dialog.open)) { this.pendingAuto = true; return; }
    const s = this.snapshot();
    this.game.saves.write(slot, { playSeconds: this.game.playSeconds, place: { map: s.map, x: s.x, y: s.y, facing: s.facing }, flags: { ...this.game.flags, follow: this.followers.map((f) => f.id).join(",") }, party: { ...this.game.party }, gear: { ...this.game.gear }, coin: this.game.coin, kith: structuredClone(this.game.kith) });
    if (this.game.saves.failed) this.toast("Couldn't save the game! This browser isn't keeping saves.");
  }

  // ---- StoryHost: what the story asks the scene to do ----

  line(who: string, name: string, text: string, done: () => void): void {
    this.lineDone = done;
    if (GODLEE) text = text.replace("{hat}", () => lastHat(this.flags));
    // the story itself explains new words as they come up; Rhea's notebook (J) quietly keeps a note of each one
    const t = newTerm(text, (id) => !!this.flags[`learned.${id}`]);
    if (t) { this.flags[`learned.${t.id}`] = true; if (GODLEE) this.toast(`New field note: ${t.name}`); }
    else if (GODLEE) { const c = newCaps(this.flags); if (c.length) this.toast(`New cap: ${c.map((x) => x.name).join(", ")}!`); }
    this.heldLine();
    this.dialog.show({ who, name, text });
  }
  choose(prompt: string, options: { label: string; hint?: string }[], done: (i: number) => void): void { this.heldLine(); this.choiceDone = done; this.dialog.choose({ who: "narrator", name: "", text: prompt }, options); }
  /** Plays a cut scene over the world (unless they're switched off, or automated tests are driving without ?cut). */
  minigame(id: string, done: () => void): void {
    if (id === "island") {
      const form = Number(this.flags.glLight ?? 2), prevSp = Number(this.flags["isl.species"] ?? 0);
      this.game.scenes.push(new IslandScene(this.rng, form, this.flags.island as string | undefined, (save, reached, species) => {
        this.flags.island = save;
        const news: string[] = [];
        for (const m of reached) {
          if (this.flags[`isl.${m}`]) continue;
          this.flags[`isl.${m}`] = true;
          const note = MILESTONES[m].note; if (!this.flags[`learned.${note}`]) { this.flags[`learned.${note}`] = true; const t = FIELD_NOTES.find((f) => f.id === note); if (t) news.push(t.name); }
        }
        this.flags["isl.species"] = species.length;
        if (reached.length >= 4 && !this.flags.glCapIsland) { this.flags.glCapIsland = true; news.push("cap: Island Maker"); }
        if (news.length) this.toast(`New: ${news.join(", ")}`);
        else if (species.length > prevSp) this.toast(`${species.length} species on your island`);
        this.refresh(); this.save("auto"); done();
      }));
      return;
    }
    if (id === "leaves") { this.game.scenes.push(new LeafScene(this.rng, (n) => { this.flags.glLeaves = n; done(); })); return; }
    if (id === "crane") { this.game.scenes.push(new CraneScene((won) => { if (won) this.flags["won.crane"] = true; done(); })); return; }
    if (id === "organ") { this.game.scenes.push(new OrganScene((won) => { if (won) this.flags["won.organ"] = true; done(); })); return; }
    const game = MINIGAMES.find((m) => m.id === id);
    if (!game) { done(); return; }
    const best = Number(this.flags[`rank.${id}`] ?? 0);
    this.flags[`found.${id}`] = true;
    const CAPS: Record<string, string> = { derby: "glCapDucky", pottle: "glCapHmm", why: "glCapWhy", light: "glCapPrism", cave: "glCapShadow" };
    const NOTE: Record<string, string> = { pottle: "workingmemory", light: "reflection", cave: "projection" };
    /** Prizes, once each: Expert = two honey salves, Master = the game's cap, every game at Master = Professor Lee. */
    const result = (rank: number, notes: string[] = []) => {
      const names = ["", "Rookie", "Pro", "Expert", "Master", "Legend"], news: string[] = [];
      if (rank > best) { this.flags[`rank.${id}`] = rank; news.push(`${game.name}: ${names[rank]}!`); }
      if (rank >= 3 && !this.flags[`prize.${id}`]) { this.flags[`prize.${id}`] = true; this.flags["have.salve"] = Number(this.flags["have.salve"] ?? 0) + 2; news.push("2 honey salves"); }
      if (rank >= 4 && !this.flags[CAPS[id]]) { this.flags[CAPS[id]] = true; for (const c of newCaps(this.flags)) news.push(`cap: ${c.name}`); }
      if (rank >= 2 && NOTE[id]) notes = [...notes, NOTE[id]];
      for (const n of notes) if (!this.flags[`learned.${n}`]) { this.flags[`learned.${n}`] = true; const t = FIELD_NOTES.find((f) => f.id === n); if (t) news.push(`note: ${t.name}`); }
      if (!this.flags.glCapProf && MINIGAMES.every((m) => Number(this.flags[`rank.${m.id}`] ?? 0) >= 4)) { this.flags.glCapProf = true; newCaps(this.flags); news.push("PROFESSOR LEE cap"); }
      if (news.length) this.toast(news.join(" · "));
      this.refresh(); this.save("auto"); done();
    };
    if (id === "derby") this.game.scenes.push(new DerbyScene(this.rng, best, (r) => result(r)));
    else if (id === "pottle") this.game.scenes.push(new PottleScene(this.rng, best, (r) => result(r)));
    else if (id === "why") { const sc: WhyScene = new WhyScene(this.rng, best, (r) => result(r, sc.perfect)); this.game.scenes.push(sc); }
    else if (id === "cave") this.game.scenes.push(new ShadowScene(this.rng, best, (r) => result(r)));
    else if (id === "light") this.game.scenes.push(new LightScene(best, { cleared: Number(this.flags["lb.clr"] ?? 0), par: Number(this.flags["lb.par"] ?? 0) }, (r, rec) => { this.flags["lb.clr"] = rec.cleared; this.flags["lb.par"] = rec.par; result(r); }));
  }

  cutscene(id: string, done: () => void): void {
    const def = ENDING[id]?.(this.flags, Object.values(this.game.kith)) ?? MADE[id]?.(this.flags) ?? CUTSCENES[id];
    const off = !settings.get("cutscenes") || (navigator.webdriver && !location.search.includes("cut"));
    if (!def || off) { done(); return; }
    this.flags[`seen.cut.${id}`] = true;
    const sc = new CutsceneScene(def, () => {
      this.dropHeld(!!def.hold); // the next held picture uses the paintings this scene has just loaded
      if (def.hold) { this.held = { sc: new CutsceneScene(def, () => undefined).asStill(this.game, sc.time), lines: def.hold }; this.hud.addChildAt(this.held.sc.view, this.hud.getChildIndex(this.dialog.view)); this.hud.addChild(this.toastLabel); this.held.sc.render(); }
      if (this.game.scenes.top === sc) this.game.scenes.pop(); setTimeout(done, 0);
    });
    this.game.scenes.push(sc);
  }
  /** The last picture of a big moment, kept up behind the lines that tell it. */
  private held: { sc: CutsceneScene; lines: number } | null = null;
  private heldLine(): void { if (this.held) this.held.lines--; }
  private dropHeld(keepPictures = false): void { const h = this.held; if (!h) return; this.held = null; h.sc.exit(keepPictures); h.sc.view.destroy({ children: true }); }
  private wait = 0; private waitView = new Container(); private waitText = new Text({ text: "Loading...", style: { fontFamily: "Georgia, serif", fontSize: 30, fill: "#fff4dc" } }); private waitGlow = new Graphics();
  private goneNoted?: boolean;
  /** Skarra has carried Charlee off (Lee said no to Kade at the stair), and Lee hasn't found him in the cages yet. */
  private charleeGone(): boolean { const f = this.flags, n = Number(String(f.stage ?? "").slice(1)); return !!f.glRefusedKade && n >= 72 && n <= 91 && this.hero() !== "ash" && !this.followers.some((x) => x.id === "ash"); }
  /** The loading screen: Charlee walking in the corner (ui/loadingCorner.ts); in The Lull, a lantern glowing in the dark, whenever a place's pictures take more than a moment. */
  private loadingScreen(dt: number): void {
    const on = !!this.painted && !this.painted.ready && !this.world.renderable; this.wait = on ? this.wait + dt : 0;
    const gone = this.charleeGone(); if (GODLEE && gone !== this.goneNoted) { this.goneNoted = gone; loadingCorner.remember(gone); }
    if (!this.waitView.parent) { this.waitText.anchor.set(0.5); this.waitView.eventMode = "none"; this.waitView.addChild(this.waitGlow, this.waitText); this.hud.addChildAt(this.waitView, this.hud.getChildIndex(this.cover)); }
    this.waitView.visible = this.wait > 0.35; if (!this.waitView.visible) { if (GODLEE) loadingCorner.hide(); return; }
    if (GODLEE && loadingCorner.show(gone, this.wait > 20)) { this.waitText.visible = false; this.waitGlow.clear().rect(0, 0, this.screen.w, this.screen.h).fill(0x07060f); return; }
    const { w, h } = this.screen, k = 1 + Math.sin(this.wait * 3) * 0.08, x = w / 2, y = h * 0.44;
    this.waitGlow.clear().rect(0, 0, w, h).fill(0x120d0a); for (const [r, a] of [[90, 0.06], [62, 0.1], [40, 0.18]]) this.waitGlow.circle(x, y, r * k).fill({ color: 0xffc860, alpha: a });
    this.waitGlow.roundRect(x - 17, y - 22, 34, 44, 7).fill(0xffd98a).stroke({ width: 4, color: 0x6a4420 }).rect(x - 11, y - 31, 22, 8).fill(0x6a4420).rect(x - 21, y + 22, 42, 7).fill(0x6a4420);
    this.waitText.position.set(x, y + 78); const say = this.wait > 20 ? "Still loading. Is the internet on?" : "Loading..."; if (this.waitText.text !== say) this.waitText.text = say;
  }
  fade(caption: string, done: () => void): void { this.fading = { t: 0, done }; this.caption.text = caption; }
  goto(map: string, x: number, y: number, facing: Facing | undefined, done: () => void): void { this.dropHeld(); this.load(map, x * TILE + 2, y * TILE - 2, facing); this.save("auto");
    // the next words wait for the place to be drawn, so none is said over a blank screen
    const go = (): void => { const place = this.painted; if (!place || place.ready || this.map.file.id !== map) done(); else setTimeout(go, 50); }; go(); }
  sound(name: string): void { const f = (FUNNY as Record<string, (() => void) | undefined>)[name]; f?.(); }

  toast(t: string): void {
    if (this.game.touch && t.startsWith("Walk with the arrow keys")) t = "Tilt or drag to walk. Tap A to talk. Follow the gold needle.";
    else if (padState.used && t.startsWith("Walk with the arrow keys")) t = "Left stick to walk, RT to run, A to talk. Follow the gold needle.";
    if (padState.used) t = padWords(t.replace(/\bQ \(X on a controller\)/g, "X"));
    if (GODLEE && this.panelUp && this.toastTime > 0 && this.toastLabel.text !== t) { if (!this.toastNext.includes(t)) this.toastNext.push(t); return; } // told one after another once the menu is shut
    this.toastLabel.text = t; this.toastTime = Math.max(2.6, t.length / 14); newsSound(t); }
  private toastNext: string[] = [];
  changed(): void { this.settled = !!this.map.file.states; if (this.settled) this.sceneRan = true; /* a lever pulled is kept too */ if (this.flags.gateOpen) this.map.open.add("gate"); this.checkJoins(); this.commandTick(); this.baseTick(); this.refresh(); }

  /** Each time the story moves on: the rank's pay and what pacts and held nations send in. A promotion says what it opens. */
  private commandTick(): void {
    const f = this.flags, r = rankTick(f, String(f.stage ?? ""));
    if (r.moved) {
      const t = tribute(f);
      this.game.coin += r.pay + t.coin;
      if (t.supplies) f.supplies = (typeof f.supplies === "number" ? f.supplies : 0) + t.supplies;
    }
    if (r.promoted) this.toast(`${r.promoted.id}. ${r.promoted.opens.join(" ")}`);
  }

  /** Thornwick is held from the night the Old Mother is beaten. Each time the story moves on after that, a day of
   *  work passes there (see base/base.ts), and a short report shows. */
  private baseTick(): void {
    const f = this.flags, st = String(f.stage ?? ""), m = /^ab(\d+)/.exec(st);
    if (GODLEE) { syncHq(f); if (!f["base.open"] && f["chair.nan"]) { f["base.open"] = true; this.baseStage = st; return; } } // the lighthouse is Lee's once Nan takes her chair
    else if (!f["base.open"] && ((m && Number(m[1]) >= 4) || st.startsWith("ad"))) { f["base.open"] = true; this.baseStage = st; return; }
    if (!f["base.open"] || st === this.baseStage) return;
    if (!this.baseStage) { this.baseStage = st; return; } // a game just loaded: no day passes
    this.baseStage = st;
    const lines = this.baseWork(), n = Number(st.slice(1)); if (lines && !(GODLEE && n >= 70 && n < 110)) this.toast(GODLEE ? `The lighthouse: ${lines}` : `Thornwick: ${lines}`);
  }
  private works = "";
  /** Redraws Thornwick, or the lighthouse, in place when a building has gone up while the hero is standing in it. */
  private rebuildWorks(): void {
    if ((this.map?.file.id !== "thornwick" && this.map?.file.id !== "gl-lighthouse") || worksKey(this.flags) === this.works) return;
    const p = this.player; this.load(this.map.file.id, p.x, p.y, p.facing);
    for (let i = 0; i < 3 && this.map.boxBlocked(p.x + BOX.ox, p.y + BOX.oy, BOX.w, BOX.h); i++) p.y += TILE; // he was standing where it went up: he steps out to its front
  }
  /** A day of work at Thornwick; returns the first lines of its report. */
  private baseWork(idle = false): string {
    const f = this.flags;
    const back = expeditionDay(f, this.game.kith, this.rng);
    if (GODLEE && back.some((l) => /followed it all the way home/.test(l))) setTimeout(() => this.checkJoins(), 0); // a wild friend from a trip gets its welcome card
    const out = baseDay({ flags: f, coin: this.game.coin, workers: this.baseStaying().map((id) => ({ id, name: this.story.cast[id] ?? id, attrs: attrsAt(id, this.game.progress(id).level, this.game.modsOf(id)) })), kith: this.baseKith().map((id) => this.game.kith[id]), rng: this.rng });
    this.game.coin = out.coin;
    if (GODLEE && kingdomOpen(f) && !f["kd.told"]) { f["kd.told"] = true; this.toast("The lands Lee has helped now stand with the lighthouse. Ledger (RB): Kingdom page."); }
    if (GODLEE && kingdomOpen(f)) { const k = kingdomDay(f, this.game.coin, (id) => { const g = garrisonOf(f, id); return g ? recruitAttrs(g, this.game.progress(g).level) : undefined; }, hqLevel(f, "tower") + (f["have.tr-compass"] ? 1 : 0), () => this.rng(), idle); this.game.coin = k.coin; out.lines.unshift(...k.lines.reverse().filter((l) => !/regions send/.test(l)), ...k.lines.filter((l) => /regions send/.test(l))); }
    for (const [id, xp] of Object.entries(out.drill)) this.game.giveXp(id, xp, this.story.cast[id] ?? id);
    const raid = raidCheck(f, String(f.stage ?? ""), this.rng);
    if (raid && this.map.file.id === "thornwick") setTimeout(() => this.raidNow(), 1200);
    if (GODLEE) syncHq(f);
    this.save("auto"); setTimeout(() => this.rebuildWorks(), 0);
    const must = (l: string): boolean => /grumble|risen up|Armada| is finished\./.test(l) || l === f["kd.lastNews"]; // never left out, however busy the day
    const told = GODLEE ? out.lines.filter((l, i) => i < 2 || must(l)) : out.lines.slice(0, 3);
    if (raid) return [...back, raid].join(" ");
    if (GODLEE && back.length) return [...back, told.join(" ")].filter(Boolean).join("\n"); // each traveller's postcard or news on its own line, first
    const said = [...back, out.lines.length ? told.join(" ") : back.length ? "" : "A quiet day: nobody is set to work."].join(" ").trim();
    return said;
  }
  /** "Let a day pass": only at Thornwick, a few days per turn of the story, and every idle day eats the stores. */
  private waitDay(): string {
    const f = this.flags, here = this.map.file.id;
    if (GODLEE) {
      if (here !== "gl-lighthouse" && !here.startsWith("gl-in-hq-") && here !== "gl-hq-cove") return "Days only pass while you wait at the lighthouse. Away from home, a day passes each time the story moves on.";
      const [gs, gn] = String(f["base.waited"] ?? "").split(":"), done = gs === String(f.stage ?? "") ? Number(gn) || 0 : 0;
      if (done >= WAIT_DAYS && f.stage !== "g110") return "That's enough waiting for now. The lighthouse keeps working while Lee is away: a day passes each time the story moves on.";
      f["base.waited"] = `${String(f.stage ?? "")}:${done + 1}`;
      return `A day passes at the lighthouse.\n${this.baseWork(true)}`.trim();
    }
    if (here !== "thornwick" && !here.startsWith("thornwick-")) return "You can only wait out a day at Thornwick. On the road, days pass as you travel.";
    const st = String(f.stage ?? ""), [ws, wn] = String(f["base.waited"] ?? "").split(":"), waited = ws === st ? Number(wn) || 0 : 0;
    if (waited >= WAIT_DAYS) return "The company has waited long enough. Word keeps coming up the road: the story won't wait any longer. Move on, and Thornwick will keep working while you're away.";
    const mouths = Math.max(1, this.baseStaying().length + partyOf(f).length + 1), stores = typeof f.supplies === "number" ? f.supplies : 0;
    if (stores < mouths) return `An idle day costs ${mouths} supplies to feed everyone, and the stores hold ${stores}. Set someone to haul, or move on.`;
    f.supplies = stores - mouths; f["base.waited"] = `${st}:${waited + 1}`;
    const report = this.baseWork();
    return `A day passes (${mouths} supplies eaten; ${WAIT_DAYS - waited - 1} more before you must move on). ${report}`.trim();
  }
  /** People who stay at Thornwick: everyone recruited who isn't travelling. */
  private baseStaying(): string[] { const trav = new Set([this.hero(), ...this.followers.map((f) => f.id), ...partyOf(this.flags), ...(GODLEE ? REALMS.map((r) => garrisonOf(this.flags, r.id)).filter(Boolean) as string[] : [])]); return this.joinedIds().filter((id) => !trav.has(id) && !this.game.kith[id] && PEOPLE[id]); }
  /** The critters at the lighthouse: not the ones out with Lee or a friend beside him. A friend resting at home has left theirs in the kennel. */
  private baseKith(): string[] { const out = ["rhea", ...partyOf(this.flags)], trav = new Set([...this.followers.map((f) => f.id), ...partyOf(this.flags), "ash", ...(GODLEE ? Object.keys(this.flags).filter((k) => k.startsWith("buddy.") && out.includes(k.slice(6))).map((k) => String(this.flags[k])) : [])]); return this.joinedIds().filter((id) => this.game.kith[id] && !trav.has(id) && !awayOn(this.flags, id)); }
  openBase(tab?: string): void {
    this.flags.ledgerSeen = true;
    this.base.show({ game: this.game, names: this.story.cast, staying: () => this.baseStaying(), kithHere: () => this.baseKith(),
      armed: () => [this.hero(), ...this.joinedIds()].filter((id, i, a) => a.indexOf(id) === i && keepsake(id) && !this.game.kith[id]),
      addFoal: (k) => { this.game.kith[k.id] = k; this.checkJoins(); },
      retireKith: (id) => { const f = this.flags, sp = this.game.kith[id]?.species; if (sp) f[`seen.${sp}`] = true; /* the Critter Book never forgets a kind he has raised */ this.loseKith(id); f.company = this.joinedIds().filter((x) => x !== id).join(","); for (const x of Object.keys(f)) if ((x.startsWith("buddy.") && f[x] === id) || x === `drill.${id}`) delete f[x]; }, rng: () => this.rng(), passDay: () => this.waitDay(),
      company: () => this.joinedIds(), inParty: () => partyOf(this.flags), setTravelling: (id) => this.setTravelling(id), partyRoom: () => (GODLEE ? travelMost(this.flags) : Math.min(MAX_TRAVEL, rankOf(this.flags).party)), teamOnly: GODLEE && tab === "Party" && !this.atLighthouse(), teamSet: GODLEE ? () => this.teamSet() : undefined,
      attend: (k, d, done) => { if (GODLEE && this.painted?.ready) { const [fx, fy] = this.painted.fracOf(this.player.x, this.player.y); battleBg.fx = fx; battleBg.fy = fy; } this.game.scenes.push(new TrainingScene(d, k, (score) => { const o = train(this.flags, k, d, score, true, this.rng); this.save("auto"); setTimeout(() => done(o), 0); return o; }, this.rng)); },
      officer: (id) => recruitAttrs(id, this.game.progress(id).level),
      lead: (realm, attack, done, back) => setTimeout(() => { // a kingdom battle Lee leads himself, renamed for the realm and as strong as the Armada there
        const r = REALM[realm], str = attack ? strength(this.flags, realm) : strength(this.flags, String(this.flags["kd.march"] ?? "").split(">")[0] || realm), lv = Math.max(6, Math.round(str * 1.1) + 2);
        const id = attack ? "gl-assault" : "gl-defend", held = owner(this.flags, realm), holder = held === "wild" ? "bandits" : held === "rival" || canBetray(this.flags, realm) ? "land" : "armada";
        const battle = regionBattle(r, attack, attack ? holder : "armada", lv, ARMY_BATTLES[id], LANDS[r.land] ?? r.name);
        this.army(id, (won) => { done(won); const news = String(this.flags["kd.lastNews"] ?? ""); if (news) this.runner.run([{ say: "", text: news }]); this.save("auto"); },
          { ...battle, back, ...(attack ? { ...(holder === "land" ? { away: HOME_OF[r.land], stake: canBetray(this.flags, realm) ? `Win or lose, ${LANDS[r.land]} isn't Lee's friend any more.` : undefined } : {}) } : { hard: battle.hard! - 0.03 * wallOf(this.flags, realm) /* walls help the ones behind them */, stake: realm === "lighthouse" ? "If you go home now, they pull down one of the lighthouse's walls." : holdsFast(this.flags, realm) ? `If you go home now, the Armada raids ${the(realm)} and takes some of Lee's coin${wallOf(this.flags, realm) ? ", and pulls down a wall" : ""}.` : `If you go home now, ${the(realm)} ${verb(REALM[realm].name, "falls", "fall")} to the Armada.` }) });
      }, 200) }, this.screen.w, this.screen.h, tab);
  }

  /** Everyone recruited so far, in the order they joined: people (recruited.<id> or joined by the story) and kith. */
  private joinedIds(): string[] { return String(this.flags.company ?? "").split(",").filter(Boolean); }

  /** Shows a card for each person or kith who has just joined. On loading a game, notes them quietly instead. */
  private checkJoins(quiet = false): void {
    const f = this.flags, game = this.game;
    for (const [person, c] of Object.entries(companions as Record<string, { id: string; species: string; name: string; level: number; bond: number; temperament?: string } | string>)) {
      if (typeof c === "string" || !f[`recruited.${person}`] || game.kith[c.id]) continue;
      const k = wildKith(c.species, c.level, seeded(c.id.length * 7919), c.id); k.name = c.name; k.bond = c.bond; k.lull = false;
      if (c.temperament) k.temperament = c.temperament as Temperament;
      game.kith[c.id] = k;
    }
    if (GODLEE) for (const id of autoJoins(f, (w) => holds(w as never, this.where()))) f[`recruited.${id}`] = true; // council chairs, finished story parts
    const now = [
      ...Object.keys(f).filter((k) => (k.startsWith("recruited.") || k.startsWith("party.")) && f[k] === true).map((k) => k.split(".")[1]),
      ...Object.keys(game.kith),
    ];
    // someone who served with the Commons and has left it for good (Kane, arrested): out of the company and the party
    const gone = (id: string): boolean => (recruit(id)?.leaves ?? []).some((k) => !!f[k]);
    const have = this.joinedIds().filter((id) => !gone(id));
    if (partyOf(f).some(gone)) { f.party = partyOf(f).filter((id) => !gone(id)).join(","); this.follow(partyOf(f)); }
    for (const id of now) {
      if (gone(id)) continue;
      if (have.includes(id) || id === "rhea" || id === "corran" && f.hero === "corran") continue;
      have.push(id);
      if (!quiet && id !== "ash") this.joins.push(joinerFor(id, game.kith, this.story.cast));
      if (GODLEE && game.kith[id] && id !== "ash" && !equippedOf(f, "rhea") && !f["buddy.first"]) { f["buddy.first"] = true; f["buddy.rhea"] = id; } // Lee's first critter goes with him straight away
      if (GODLEE && !quiet && game.kith[id] && id !== "ash" && (!LORE.named[id] || id === "gl-starter") && !f[`named.${id}`]) { this.nameQueue.push(id); f[`naming.${id}`] = true; } // Lee names a new critter once its card has been seen
    }
    f.company = have.join(",");
    if (GODLEE) f.glRecruits = have.filter((id) => RECRUIT[id]).length; // the lighthouse works need people to run them
    if (GODLEE) { const lv = game.progress("rhea").level; for (const id of have) if (RECRUIT[id]) { if (game.progress(id).level < lv) game.party[id] = { level: lv, xp: 0 }; if (f[`base.job.${id}`] === undefined) f[`base.job.${id}`] = RECRUIT[id].job; } } // recruits keep pace with Lee, and can grow past him
  }

  /** Nothing else is on screen or running: the menu can open. */
  /** The player can walk about now (for the phone's tilt and stick). */
  canWalk(): boolean { return this.free() && !this.ended; }
  private free(): boolean { return !this.dialog.open && !this.runner.busy && !this.fading && !this.ended && !this.joins.showing && !this.company.open && !this.notes.open && !this.menu.open && !this.base.open && !this.shop.open && !this.ring.open && !this.namer.open && this.game.scenes.top === this; }

  openMenu(tab?: string): void {
    this.menu.show({
      hero: () => this.hero(),
      march: (id) => this.march(id),
      ledger: () => this.openLedger(),
      guide: (at) => openGuide(this.game, at),
      objective: () => this.objective.text, needle: () => this.needle.width > 0, here: () => this.map.file.id,
      game: this.game, names: this.story.cast,
      travelling: () => [this.hero(), ...this.followers.map((f) => f.id)],
      inParty: () => partyOf(this.flags),
      setTravelling: (id) => this.setTravelling(id),
      company: () => this.joinedIds(),
      health: () => this.health(), setHealth: (h) => this.setHealth(h),
      save: (slot) => this.save(slot),
      load: (slot) => { const d = this.game.saves.read(slot); if (!d) return; const { version: _v, savedAt: _s, ...rest } = d; if (slot !== "auto") { this.save("auto"); this.game.saves.shelve(); } /* the game being played is kept too */ this.game.saves.write("auto", rest); this.game.leaving = true; void this.game.saves.settled().then(() => location.reload()); },
    }, this.screen.w, this.screen.h, tab);
  }

  /** A page over the map: the buttons under it wait. */
  private get pageUp(): boolean { return this.menu.open || this.notes.open || this.shop.open || this.company.open; }
  private toggleNotes(): void { this.notes.toggle((id) => !!this.flags[`learned.${id}`], this.screen.w, this.screen.h, this.flags); }

  /** Whoever is walking with the hero now, as battle sees them: kith carry their species and level. */
  private travellers(): Traveller[] {
    return this.followers.filter((f) => !this.flags[`nofight.${f.id}`]).map((f) => { const k = this.game.kith[f.id]; return { id: f.id, name: k?.name ?? this.story.cast[f.id] ?? f.id, ...(k ? { kith: { species: k.species, level: k.level } } : {}) }; });
  }

  /** The party picker (menu, Party page): puts someone recruited into the travelling party, or leaves them at camp.
   *  The story's party list is what changes, so scenes that send people away or bring them back still work. While a
   *  scene has the hero on their own (at Thornwick, or on an errand), the choice holds until the party sets out again. */
  setTravelling(id: string): string {
    const f = this.flags, name = this.game.kith[id]?.name ?? this.story.cast[id] ?? recruit(id)?.name ?? id;
    if (this.hero() !== "rhea") return "Only Rhea chooses who travels with her.";
    if (id === "rhea") return "Rhea leads. She always goes.";
    if (id === "ash") return "Ash goes where Rhea goes.";
    const gone = awayOn(f, id); if (gone) return `${name} is away: ${gone.exp.name.toLowerCase()}, ${gone.left} day${gone.left === 1 ? "" : "s"} more.`;
    if (f[`nofight.${id}`]) return id === "brannoc" ? "Brannoc can't fight any more. His back never mended from Sallow. He keeps Thornwick's works." : `${name} can't fight any more.`;
    if (GODLEE) return this.teamSet() ?? this.glTravel(id, name);
    const r = recruit(id), fights = !!this.game.kith[id] || FIGHTERS.has(id) || r?.role === "party";
    if (!fights) return r?.role === "base" ? `${name} keeps things running at home, not on the road.` : `${name} serves with the Commons, not on the road.`;
    const list = partyOf(f), was = list.includes(id), walking = this.followers.map((x) => x.id);
    const together = walking.length === list.length && list.every((x) => walking.includes(x));
    const most = Math.min(MAX_TRAVEL, rankOf(f).party);
    if (!was && list.filter((x) => x !== "ash").length >= most) return `${["", "One", "Two", "Three", "Four", "Five"][most]} travel with Rhea at most${most < MAX_TRAVEL ? ` while she's a ${rankOf(f).id.toLowerCase()}` : ""}. ${GODLEE ? "Let someone rest at the lighthouse first." : "Leave someone at camp first."}`;
    const next = was ? list.filter((x) => x !== id) : [...list, id];
    f.party = next.join(",");
    if (together) this.follow(next);
    this.save("auto");
    sfx.pickup();
    if (was) return together ? `${name} stays behind ${GODLEE ? "at the lighthouse" : "at camp"}.` : `${name} will stay behind next time you set out.`;
    return together ? `${name} joins the party.` : `${name} will come with you when you next set out.`;
  }

  /** At the lighthouse, or in one of its rooms. */
  private atLighthouse(): boolean { const here = this.map?.file.id ?? ""; return here === "gl-lighthouse" || here === "gl-lamproom" || here === "gl-hq-cove" || here.startsWith("gl-in-hq-"); }
  /** God Lee: Lee picks his team at the lighthouse or an inn, and that is the team he has until he is back at one
   *  (Mathew, 24 December: "it should be something you can't do when you're in the middle of a mission"). Why not, if not here. */
  private teamSet(): string | undefined { return this.atLighthouse() || TEAM_INNS.has(this.map?.file.id ?? "") ? undefined : "This is Lee's team for now. He can change it back at the lighthouse, or at an inn."; }

  /** God Lee: up to travelMost recruits and one critter travel with Lee (Charlee always does). */
  private glTravel(id: string, name: string): string {
    const f = this.flags, list = partyOf(f), was = list.includes(id), critter = !!this.game.kith[id];
    if (critter) return this.glEquip(id, name);
    if (!critter && !RECRUIT[id]) return `${name} stays at home.`;
    if (!was) {
      const same = list.filter((x) => x !== "ash" && !!this.game.kith[x] === critter);
      if (critter && same.length >= 1) return `One critter travels with Lee at a time. Let ${this.game.kith[same[0]]?.name ?? "the other one"} rest first.`;
      if (!critter && same.length >= travelMost(f)) return travelMost(f) > 2 ? `Three friends travel with Lee at most. Let someone rest at the lighthouse first.` : `Two friends travel with Lee for now (a level 2 training yard makes room for a third). Let someone rest at the lighthouse first.`;
    }
    const walking = this.followers.map((x) => x.id), together = walking.length === list.length && list.every((x) => walking.includes(x));
    const next = was ? list.filter((x) => x !== id) : [...list, id];
    f.party = next.join(","); f[`travels.${id}`] = !was; // the story can ask who Lee chose (the party page tutorial)
    const st = Number(String(f.stage ?? "").slice(1)) || 0, apart = st >= 70 && st <= 92; // Parts 7-9: the story has split them up
    if (together || !apart) this.follow(next);
    this.save("auto"); sfx.pickup();
    if (was) return `${name} rests at the lighthouse.`;
    if (apart && !together) return `${name} will travel with Lee once he's back with his friends.`;
    return `${name} travels with Lee${critter ? "" : " and fights beside him"}!`;
  }

  /** God Lee: a new critter's name. Three friendly names to pick from, its kind's name, or Lee spells one
   *  out on the letter pad (ui/namePanel.ts). The choice lands in flag name.<id>, which applyNames turns into its name. */
  private askName(id: string): void {
    const k = this.game.kith[id]; if (!k) return;
    if (this.base.open) this.base.close(); // name it now, while it's new (a baby born in the pens)
    const done = { set: { [`named.${id}`]: true, [`naming.${id}`]: false } }; // only once it has a name: closing the game while he is choosing asks him again
    const used = new Set(Object.values(this.game.kith).map((x) => x.name)), pool = PET_NAMES.filter((x) => !used.has(x)), picks: string[] = [];
    while (picks.length < 3 && pool.length) picks.push(pool.splice(Math.floor(this.rng() * pool.length), 1)[0]);
    const kind = glKindOf(id, k.species), Kind = kind[0].toUpperCase() + kind.slice(1);
    this.runner.run([{ choose: `What will Lee call the new ${kind}?`, options: [
      ...picks.map((nm) => ({ label: nm, do: [{ set: { [`name.${id}`]: nm } }, done] })),
      ...(k.name !== Kind ? [{ label: `Keep "${k.name}"`, do: [done] }] : []),
      { label: `Just "${Kind}"`, do: [{ set: { [`name.${id}`]: Kind } }, done] },
      { label: "Spell out a name of my own", do: [{ set: { [`name.${id}`]: "?type" } }] },
    ] }]);
  }
  /** Gives critters the names Lee chose (askName). */
  private applyNames(): void {
    for (const key of Object.keys(this.flags)) {
      if (!key.startsWith("name.")) continue;
      const id = key.slice(5), k = this.game.kith[id], v = String(this.flags[key]); delete this.flags[key];
      if (!k) continue;
      const give = (typed: string): void => {
        const nm = typed.replace(/[^A-Za-z0-9' -]/g, "").trim().slice(0, NAME_MOST);
        if (nm) { this.flags[`named.${id}`] = true; this.flags[`naming.${id}`] = false; k.name = nm[0].toUpperCase() + nm.slice(1); this.toast(`Welcome, ${k.name}!`); this.save("auto"); }
      };
      if (v === "?type") this.namer.show(glKindOf(id, k.species), this.screen.w, this.screen.h, (nm) => (nm ? give(nm) : this.askName(id))); // backed out: the choice of names again
      else give(v);
    }
  }

  /** God Lee: a critter takes no party place; it is equipped to Lee or a travelling friend and fights in tandem
   *  beside them. Each choice moves it on to the next one: Lee, each friend in turn, then back to the kennel. */
  private glEquip(id: string, name: string): string {
    const f = this.flags, owners = ["rhea", ...partyOf(f).filter((x) => RECRUIT[x])], now = ownerOf(f, id);
    const next = owners[(now ? owners.indexOf(now) : -1) + 1], who = (o: string) => (o === "rhea" ? "Lee" : RECRUIT[o]?.short ?? o);
    if (now) delete f[`buddy.${now}`];
    let swapped = "";
    if (next) { const had = equippedOf(f, next); if (had && this.game.kith[had]) swapped = ` ${this.game.kith[had].name} goes back to the kennel.`; f[`buddy.${next}`] = id; }
    this.save("auto"); sfx.pickup();
    return next ? `${name} is with ${who(next)} now (compatibility ${compatWith(f, next, this.game.kith[id]).pct}%): it fights right beside ${next === "rhea" ? "him" : "them"} as a team.${swapped}` : `${name} rests at the lighthouse kennel.`;
  }
  /** God Lee, older saves: a critter that was in the party is equipped to Lee instead (critters take no party place). */
  private glCritterOutOfParty(): void {
    const f = this.flags, list = partyOf(f), pets = list.filter((x) => x !== "ash" && this.game.kith[x]);
    if (!pets.length) return;
    if (!equippedOf(f, "rhea") && !ownerOf(f, pets[0])) f["buddy.rhea"] = pets[0];
    f.party = list.filter((x) => !pets.includes(x)).join(",");
  }

  private toggleCompany(): void {
    const members = this.joinedIds().map((id) => joinerFor(id, this.game.kith, this.story.cast));
    this.company.toggle(members, this.screen.w, this.screen.h);
  }

  follow(ids: string[]): void {
    if (GODLEE) { this.glCritterOutOfParty(); ids = ids.filter((x) => x === "ash" || !this.game.kith[x]); } // critters travel with their owners, not in the party
    for (const f of this.followers) { this.dropFig(f.sprite); f.sprite.destroy(); }
    this.followers = ids.map((id) => {
      const a = this.story.actors.find((x) => x.id === id);
      const look = (GODLEE && RECRUIT[id]?.look) || (a?.look ?? id);
      const sprite = new Sprite(this.sheet(look).down[0]); sprite.x = this.player.x; sprite.y = this.player.y;
      if (GODLEE && this.game.kith[id] && id !== "ash") sprite.alpha = 0; // a travelling critter has no painted map figure yet: it comes along unseen rather than as a stand-in
      this.people.addChild(sprite);
      return { id, look, sprite, facing: "down" as Facing };
    });
    this.refresh();
  }

  battle(id: string, done: () => void): void {
    if (this.flags[`beaten.${id}`]) { delete this.flags[`beaten.${id}`]; this.toast("Lee has already won this one."); setTimeout(done, 400); return; }
    const purse = this.game.coin, practice = BATTLES[id]?.practice;
    this.startBattle(id, () => { if (!practice && !id.startsWith("gl-wild-") /* the treat for a calmed critter comes after the fight */) this.keepWin(id, this.game.coin - purse); done(); }, practice ? done : undefined);
  }
  /** A fight won part-way through a scene goes into the save from before the scene, so closing the game in the talk that
   *  follows never means fighting it again: the scene plays from its start, and goes straight past the fight. */
  private keepWin(id: string, coin: number): void {
    const d = this.game.saves.read("auto"); if (!d) return;
    const { version: _v, savedAt: _s, ...was } = d, kith = { ...was.kith };
    for (const k of Object.keys(kith)) if (this.game.kith[k]) kith[k] = structuredClone(this.game.kith[k]);
    this.game.saves.write("auto", { ...was, playSeconds: this.game.playSeconds, flags: { ...was.flags, [`beaten.${id}`]: true, [`won.${id}`]: true }, coin: was.coin + coin, party: { ...this.game.party }, kith });
  }
  /** The Warden column reaches Thornwick: the alarm, then the battle. Waits for a quiet moment. */
  private raidNow(): void {
    if (!raidDue(this.flags) || this.map.file.id !== "thornwick") return;
    if (!this.free()) { setTimeout(() => this.raidNow(), 1500); return; }
    this.runner.run([
      { say: "", text: "The bell on the gatehouse goes, and doesn't stop. Grey coats on the road below the ford: the Warden column the scouts saw." },
      { army: "thornwick-raid" },
    ]);
  }
  /** An army battle: the hero's company and everyone recruited as officers. */
  /** Marches the Commons on a nation (from the menu's Command page): the army battle, then what it leaves. */
  march(id: string): void {
    const n = nation(id); if (!n?.march) return;
    setTimeout(() => this.army(n.march!, (won) => {
      const r = marched(this.flags, this.game.coin, n, won); if (r.coin !== undefined) this.game.coin = r.coin;
      this.runner.run([{ say: "", text: r.text }]); this.save("auto");
    }), 150);
  }

  /** Allied companies from pacts join beside your own company, as many as the rank allows, on open ground nearby. */
  private withAllies(def: ArmyDef): ArmyDef {
    def = withoutAbsent(def, this.flags);
    if (this.hero() !== "rhea") return def;
    const list = allies(this.flags).slice(0, rankOf(this.flags).allies); if (!list.length) return def;
    const hq = def.ours[0], fake = { def } as Parameters<typeof terrainAt>[0], taken = def.ours.map((c) => c.at);
    const ours = [...def.ours];
    for (const a of list) {
      let spot: [number, number] | undefined;
      for (let r = 2; r < 14 && !spot; r++) for (const [dx, dy] of [[r, 0], [-r, 0], [r, 1], [-r, 1], [r, 2], [-r, 2]]) {
        const x = hq.at[0] + dx, y = hq.at[1] + dy, t = terrainAt(fake, x, y);
        if (x < 1 || x > def.terrain[0].length - 2 || t === "water" || t === "wall" || taken.some((p) => Math.hypot(p[0] - x, p[1] - y) < 1.6)) continue;
        spot = [x, y]; break;
      }
      if (!spot) continue;
      taken.push(spot);
      ours.push({ id: `ally-${a.nation}`, name: a.name, kind: a.kind, at: spot, officer: "warden", level: a.level });
    }
    return { ...def, ours };
  }

  army(id: string, done: (won: boolean) => void, over?: Partial<ArmyDef>): void {
    const base0 = ARMY_BATTLES[id]; if (!base0) throw new Error(`no army battle ${id}`);
    const base = over ? { ...base0, ...over } : base0;
    let def = this.withAllies(base); if (def.away) def = { ...def, ours: def.ours.filter((c) => !c.officer || !def.away!.includes(c.officer)) };
    if (GODLEE && id === "gl-spire") def = spireArmy(def, this.flags); // broken alliances: fewer friends, a harder last battle
    if (GODLEE && towerScouting(this.flags)) { const d = towerScouting(this.flags); def = { ...def, hard: (def.hard ?? 1) * (1 - 0.03 * d), theirs: def.theirs.map((c) => ({ ...c, level: Math.max(1, (c.level ?? 6) - d) })) }; } // the watchtower scouted them
    const off = (pid: string) => ({ id: pid, name: this.story.cast[pid] ?? pid, attrs: PEOPLE[pid] ? attrsAt(pid, this.game.progress(pid).level, this.game.modsOf(pid)) : recruitAttrs(pid, this.game.progress("rhea").level) });
    const hero = this.hero(), pool = this.joinedIds().filter((p) => p !== hero && !def.away?.includes(p) && !this.game.kith[p] && (PEOPLE[p] || (GODLEE && RECRUIT[p]))).map(off); // God Lee: every recruit can lead a company
    this.game.scenes.push(new (def.simple ? LeeArmyScene : ArmyScene)(def, pool, off(hero), (won, s) => {
      const lines: string[] = [];
      if (won) {
        const broken = s.cos.filter((c) => c.side === "theirs" && c.state !== "ok");
        const xp = broken.reduce((n, c) => n + xpForFoe(def.theirs.find((d) => d.id === c.id)?.level) * (def.simple && over ? 1 : 3), 0) + 20; // the kingdom's battles can be fought as often as he likes, so they teach a third as much as the story's
        const led = new Set([hero, ...s.cos.filter((c) => c.side === "ours").map((c) => c.officer).filter(Boolean) as string[]]);
        for (const p of led) if (PEOPLE[p]) lines.push(...this.game.giveXp(p, xp, this.story.cast[p] ?? p)); // only people with attributes level up (a stray id must never stop the story)
        this.game.flags[`won.army.${id}`] = true;
      }
      if (id === "thornwick-raid") { const r = raidOver(this.game.flags, this.game.coin, won); this.game.coin = r.coin; lines.unshift(r.line); }
      this.refresh(); done(won);
      if (GODLEE) { const lv = lines.map((t) => t.match(/^(.+?) reaches level (\d+)/)).filter((m): m is RegExpMatchArray => !!m).map((m) => `${m[1]} is now level ${m[2]}!`); if (lv.length) this.toast(lv.join("  ·  ")); } // one short line, as after a fight: boxes of numbers would cut into the scene
      else if (lines.length) this.runner.run(lines.map((text) => ({ say: "", text })));
      this.save("auto");
    }, () => this.rng(), { stratagems: this.hero() === "rhea" ? rankOf(this.flags).stratagems : 1 }));
  }
  /** A one-on-one duel for the hero; a win (or a yield) gives experience and any purse. */
  duel(id: string, done: (won: boolean) => void): void {
    const def = DUELS[id]; if (!def) throw new Error(`no duel ${id}`);
    const hero = this.hero(), attrs = attrsAt(hero, this.game.progress(hero).level, this.game.modsOf(hero));
    this.game.scenes.push(new DuelScene(def, { name: this.story.cast[hero] ?? hero, look: hero, attrs }, (r) => {
      if (r === "lost") { this.refresh(); done(false); return; }
      const first = !this.game.flags[`won.duel.${id}`]; this.game.flags[`won.duel.${id}`] = true;
      const ups = this.game.giveXp(hero, xpForFoe(def.foe.level) * 2, this.story.cast[hero] ?? hero);
      if (def.prize && first) { this.game.coin += def.prize; ups.push(`The purse is yours: ${def.prize} coin.`); }
      this.refresh(); done(true);
      if (ups.length) this.runner.run(ups.map((text) => ({ say: "", text })));
      this.save("auto");
    }, () => this.rng()));
  }

  /** Where the written story runs out. */
  end(id: string): void {
    if (GODLEE && id === "gl-finale") { this.endCard(); this.flags.ended = id; this.save("auto"); return; }
    const t = new Text({ text: ledger(id, this.flags).join("\n"), style: { fontFamily: "Georgia, serif", fontSize: 18, fill: "#efe6d2", align: "center", lineHeight: 28, wordWrap: true, wordWrapWidth: Math.min(700, this.game.width - 40) } });
    t.anchor.set(0.5); t.x = this.game.width / 2; t.y = this.game.height / 2;
    this.cover.alpha = 0.92; this.ended = t; this.hud.addChild(t);
    this.cover.eventMode = "static"; this.cover.once("pointertap", () => { if (this.ended) this.carryOn(); });
    this.flags.ended = id;
    this.save("auto");
  }

  /** God Lee's last card: the title in gold, the ending's name, God Lee himself, a dedication and the credits. */
  private endCard(): void {
    const W = this.game.width, H = this.game.height, c = new Container(), f = this.flags;
    const how = f.glEndSeal ? "The Quiet Island" : f.glEndGrey ? "The Lonely Grey" : "A Spark to Start Again";
    const sc = Math.min(1, W / 1100, H / 680);
    const txt = (t: string, size: number, fill: string, y: number, bold = false, x = W * 0.36): Text => { const o = new Text({ text: t, style: { fontFamily: "Georgia, serif", fontSize: size, fontWeight: bold ? "bold" : "normal", fill, align: "center", wordWrap: true, wordWrapWidth: W * 0.6, lineHeight: size * 1.35, stroke: bold ? { color: 0x3a2208, width: 6 } : undefined, dropShadow: bold ? { color: 0, distance: 3, blur: 6, alpha: 0.7 } : undefined } }); o.anchor.set(0.5, 0); o.scale.set(sc); o.x = x; o.y = y; c.addChild(o); return o; };
    const pic = new Sprite(); pic.anchor.set(0.5, 1); pic.x = W * 0.8; pic.y = H * 0.9; c.addChild(pic);
    Assets.load<Texture>("battle/glgod.webp").then((tx) => { if (pic.destroyed) return; pic.texture = tx; const k = (H * 0.76) / tx.height; pic.scale.set(k); }).catch(() => undefined);
    let y = H * 0.07;
    y += txt("GOD LEE", 76, "#ffd451", y, true).height + 6 * sc;
    y += txt(how, 30, "#ffe9a8", y, true).height + 22 * sc;
    y += txt("Haloria is bright again, and the lanterns of Puddlebrook are lit.", 20, "#f3ead6", y).height + 26 * sc;
    y += txt("Made for Lee, with love from Uncle Mathew.", 22, "#ffd9a0", y).height + 22 * sc;
    y += txt("With the voices of Lee, Orla, Daddy, Jude, Grandad, Granny and Amy.\nBaby sounds: reinsamba (CC BY 3.0), Litlok (CC BY-SA 4.0) and stephan, from Wikimedia Commons.", 16, "#efe6d0", y).height + 20 * sc;
    txt(say(`Press ${keyFor("confirm")} to keep exploring Haloria`, "Tap to keep exploring Haloria") .toUpperCase(), 24, "#ffd451", y, true);
    this.cover.alpha = 0.94; this.ended = c; this.hud.addChild(c); this.objective.visible = false;
    this.cover.eventMode = "static"; this.cover.once("pointertap", () => { if (this.ended) this.carryOn(); });
  }

  /** After the end of what's written: a new game. */
  private carryOn(): void {
    if (!GODLEE) { this.restart(); return; }
    // God Lee: the end card never wipes the finished game. Lee carries on exploring Haloria; New Game is on the title screen.
    this.ended?.destroy(); this.ended = null; this.cover.alpha = 0; this.cover.eventMode = "none"; this.cover.removeAllListeners("pointertap");
    this.flags.ended = false; this.flags.glAfter = true; this.flags.stage = "g110"; this.flags.light = "day"; this.objective.visible = true;
    this.load("gl-puddlebrook", 11 * TILE + 2, 9 * TILE - 2, "down"); this.refresh(); this.save("auto");
  }

  /** Starts a new run of the story from the top. */
  restart(): void {
    this.ended?.destroy(); this.ended = null; this.cover.alpha = 0; this.cover.eventMode = "none"; this.cover.removeAllListeners("pointertap");
    for (const f of this.followers) { this.dropFig(f.sprite); f.sprite.destroy(); } this.followers = [];
    this.beginStory();
    const s = this.start!;
    this.load(s.map!, s.x, s.y, s.facing);
    this.save("auto");
  }

  /** The nearest open ground to Lee, for a fight to stand on: never a roof, a wall or the water. The fighters fill about eleven tiles by five. */
  private clearGround(): [number, number] {
    const [px, py] = this.feetTile(); let best = Infinity, at: [number, number] = [px, py];
    for (let dy = -9; dy <= 9; dy++) for (let dx = -12; dx <= 12; dx++) {
      const x = px + dx, y = py + dy; if (x < 6 || y < 4 || x > this.map.width - 7 || y > this.map.height - 4) continue;
      let c = Math.hypot(dx, dy) * 0.35; for (let v = -3; v <= 1; v++) for (let u = -5; u <= 5; u++) if (this.map.solidAt(x + u, y + v)) c++;
      if (c < best) { best = c; at = [x, y]; }
    }
    return [at[0] * TILE, at[1] * TILE];
  }

  /** Puts a battle over the map; on a win, records it, shares out experience, and continues the story. */
  startBattle(which: string | BattleDef, onWin?: () => void, onLose?: () => void): void {
    this.dropHeld();
    const spot = this.painted?.def.fight, whole = this.painted?.photo;
    if (GODLEE && spot && this.painted?.ready && whole) { // in a city: a close view of open ground, not a slice of rooftops (paintBattleBg shows .42 of the width it's given)
      const d = this.painted.def, a = d.apron ?? 0, k = whole.w / (d.space[0] + 2 * a), w = 11 * k, h = (w * 9) / 16, c = document.createElement("canvas"); c.width = Math.round(w); c.height = Math.round(h);
      c.getContext("2d", { willReadFrequently: true })!.drawImage(whole.src, (spot[0] + a) * k - w / 2, (spot[1] + a) * k - h / 2, w, h, 0, 0, c.width, c.height);
      battleBg.src = c; battleBg.w = c.width / 0.42; battleBg.h = c.height; battleBg.fx = 0; battleBg.fy = 0;
    } else if (GODLEE) { if (this.painted?.ready) { const [fx, fy] = this.painted.fracOf(...this.clearGround()); battleBg.fx = fx; battleBg.fy = fy; } else battleBg.src = null; }
    const found = typeof which === "string" ? BATTLES[which] : which; if (!found) throw new Error(`no battle ${String(which)}`);
    if (GODLEE) for (const u of found.units) if (u.side === "foe" && u.species) this.flags[`seen.${u.species}`] = true; // the Critter Book notes every kind Lee meets
    // a written fight with "party": whoever is travelling with the hero fights it, against the foes it names
    let def: BattleDef = found.party ? { ...found, units: [...partyUnits(this.hero(), this.travellers()), ...found.units.filter((u) => u.side === "foe")] } : found;
    if (GODLEE && !found.practice && found.units.some((u) => u.id === "rhea" && u.side === "ally") && found.units.some((u) => u.id === "ash" && u.side === "ally")) { // Lee's travelling friends fight beside him, each with any critter they have equipped
      const trav = this.travellers();
      const friends = trav.filter((t) => !t.kith && RECRUIT[t.id]).map((t) => t.id), lee = this.game.levels().rhea ?? 1;
      const critters: Equipped[] = ["rhea", ...friends].map((owner) => { const c = this.game.kith[equippedOf(this.flags, owner) ?? ""]; return c && !awayOn(this.flags, c.id) ? { owner, id: c.id, name: c.name, species: c.species, look: critterLook(c.id, c.species), level: critterFightLevel(this.flags, c.level, lee), compat: compatWith(this.flags, owner, c).pct } as Equipped : undefined; }).filter((x): x is Equipped => !!x);
      const extra = companyUnits(def, friends, critters, lee + yardBonus(this.flags));
      if (extra.length) def = { ...def, units: [...def.units, ...extra] };
    }
    if (GODLEE) def = { ...def, units: seated(def.units) };
    const knew = knownMoves(this.flags).length;
    if (GODLEE && !found.coach) def = { ...def, units: def.units.map((u) => (u.id === "rhea" && u.side === "ally" ? { ...u, skills: movesFor(this.flags, u.skills) } : u)) }; // the moves he picked (a lesson gives him its own)
    if (def.units.some((u) => "states" in u)) def = { ...def, units: def.units.map((u) => { const c = structuredClone(u), st = (c as { states?: object }).states; return st ? Object.defineProperty(c, "states", { enumerable: true, get: () => ({ ...st }) }) : c; }) }; // foes that start wet or cold: a fresh copy each time the fight is set up, so a retry starts the same
    const id = def.id;
    this.game.scenes.push(new BattleScene(def, SKILLS, {
      levels: this.game.levels(),
      gear: this.game.gear,
      kith: this.game.kith,
      health: this.health(),
      pack: { ...Object.fromEntries(Object.keys(ITEMS).filter((k) => ITEMS[k].battle || (GODLEE && (k === "salve" || k === "bandage"))).map((k) => [k, Number(this.game.flags[`have.${k}`] ?? 0)])),
        ...(GODLEE ? Object.fromEntries(COUNCIL.filter((c) => this.flags[`chair.${c}`] && councilFits(c, def)).map((c) => [`council.${c}`, 1])) : {}) }, // God Lee: the lighthouse council, one call a fight
      ring: this.contest, escape: typeof which !== "string" || !!found.practice, // chance meetings on the road and practice rounds; never a fight the story needs
      songBoost: this.flags.spireSongs ? 1.35 : 1, spark: GODLEE ? Number(this.flags.glLight ?? 0) : 0, sealed: GODLEE && !!this.flags.glSealed, cap: GODLEE ? capWorn(this.flags).id : undefined,
      onReaction: (name) => { this.game.flags[`combo.${name}`] = true; },
      petCoach: GODLEE && !this.flags["coach.Battle"] ? () => { this.flags["coach.Battle"] = true; } : undefined,
      hq: GODLEE ? hqBattle(this.flags) : undefined,
      onDone: (r, s) => {
        for (const [k, n] of Object.entries(s.used)) if (ITEMS[k]) this.game.flags[`have.${k}`] = Math.max(0, Number(this.game.flags[`have.${k}`] ?? 0) - n);
        this.setHealth(afterBattle(s));
        if (r !== "won") { this.refresh(); this.save("auto"); onLose?.(); return; } // ran, or let them go: nothing won, nothing learned
        if (typeof which === "string") this.game.flags[`won.${id}`] = true;
        // experience: every foe beaten, shared in full by each cast member who fought
        const xp = s.units.filter((u) => u.side === "foe").reduce((n, u) => n + xpForFoe(u.stats ? u.level : undefined), 0);
        const ups = s.units.filter((u) => u.side === "ally" && u.cast).flatMap((u) => this.game.giveXp(u.cast!, xp, u.name));
        const purse = def.practice ? 0 : s.units.filter((u) => u.side === "foe").reduce((n, u) => n + coinForFoe(u.stats ? u.level : undefined, !!u.species || !!u.kith), 0);
        if (purse) { this.game.coin += purse; ups.push(`You take ${purse} coin from the field.`); }
        if (GODLEE && !found.coach && knownMoves(this.flags).length > Math.max(knew, MOVES_MOST)) ups.push(`Lee knows ${knownMoves(this.flags).length} moves now, and takes ${MOVES_MOST} into a fight. Menu > Moves chooses which.`);
        // owned kith that fought learn from what they did, and grow
        const pals: string[] = [], great: string[] = [];
        if (GODLEE) for (const u of s.units) if (u.side === "ally" && u.compat !== undefined && u.bonded && this.game.kith[u.id]) { // side by side: a little closer each fight, and Lee sees it grow
          const k = this.game.kith[u.id], was = compatWith(this.flags, u.bonded, k).pct; foughtTogether(this.flags, u.bonded, u.id);
          const pct = compatWith(this.flags, u.bonded, k).pct, who = u.bonded === "rhea" ? "Lee" : RECRUIT[u.bonded]?.short ?? u.bonded;
          if (pct > was) pals.push(`${who} and ${k.name} ${pct}% \u2665${was < PAL_COVER && pct >= PAL_COVER ? " Great friends!" : ""}`);
          if (was < PAL_COVER && pct >= PAL_COVER) great.push(`${who} and ${k.name} are great friends now! ${k.name} will jump in front of any blow for ${u.bonded === "rhea" ? "him" : "them"}, even a piercing one.`);
        }
        for (const u of s.units) if (u.side === "ally" && u.kith && this.game.kith[u.id]) ups.push(...this.game.kithFought(u.id, s.deeds[u.id], xp));
        // Wardens carry field dressings; now and then one is left on the road
        if (id.startsWith("patrol-") && this.rng() < 0.35) { this.game.flags["have.bandage"] = Number(this.game.flags["have.bandage"] ?? 0) + 1; ups.push("A roll of clean bandages lies where one of the Wardens fell. You take it."); }
        this.refresh();
        if (GODLEE) { // one short line straight away, not a list of numbers after the story has moved on
          const lv = ups.map((t) => t.match(/^(.+?) reaches level (\d+)/)).filter((m): m is RegExpMatchArray => !!m).map((m) => [m[1], m[2]]), same = lv.length > 2 && lv.every((m) => m[1] === lv[0][1]);
          const line = [pals.join("  ·  "), [purse ? `+${purse} coin` : "", ...(same ? [`Everyone is now level ${lv[0][1]}!`] : lv.map(([who, n]) => `${who} is now level ${n}!`))].filter(Boolean).join("  ·  ")].filter(Boolean).join("\n"); // the hearts first, on their own line
          if (line) this.toast(line);
          ups.length = 0; ups.push(...great);
        }
        onWin?.();
        this.runner.run([...ups.map((text) => ({ say: "", text })), ...this.befriendSteps(s)]);
        this.save("auto");
      },
    }));
  }

  /** After a fight, a wild kith the song calmed may still be at the edge of the field: Rhea can offer it food,
   *  and its temperament and the food decide whether it trusts her. One per fight. */
  private befriendSteps(s: BattleState): Step[] {
    const k = s.units.find((u) => u.side === "foe" && u.calmed && u.species);
    if (!k || (GODLEE ? this.hero() !== "rhea" : this.flags.hero !== "rhea") || s.phase !== "won") return [];
    const heart = s.units.find((u) => u.id === "rhea")?.stats?.heart ?? 10, roll = this.rng();
    const gift: KithGift = { species: k.species!, level: k.level ?? 3, id: freshKithId("wild", k.species!, this.game.kith, this.flags), temperament: k.temperament };
    const name = k.name.toLowerCase();
    if (GODLEE) { // Lee's words, his treats, and the critter keeps its Haloria name
      gift.name = k.name;
      const treats: [string, string][] = [["some dried fish", "dried fish"], ["a beetle cake", "beetle cake"], ["a salt lick", "salt lick"], ["honey bread", "honey bread"], ["a handful of pond weed", "pond weed"], ["grubs", "grubs"],
        ["a strip of kelp", "kelp"], ["sticky dates", "dates"], ["a clump of cave moss", "cave moss"], ["sweet hay", "sweet hay"], ["root mash", "root mash"], ["a cloudfruit", "cloudfruit"]]; // one each family likes best (kith/befriend.ts FOOD)
      const right = foodFor(k.species!), others = treats.filter((t) => t[1] !== right).sort(() => this.rng() - 0.5), offers = [treats.find((t) => t[1] === right) ?? treats[3], ...others].slice(0, 4).sort((p, q) => p[0].localeCompare(q[0]));
      const joinSteps = (label: string): Step[] => [{ say: "", text: `Lee crouches, holds out ${label} and keeps very still. The ${name} comes one step at a time, and takes it from his hand.` }, { kith: gift }, { toast: `The ${name} joins! It waits at the lighthouse kennel. Change who it goes with there, or at an inn.` }];
      // two goes with the treats: a refusal the first time leaves it still watching (critter audit 10: one refusal cost a whole new fight)
      const offer = (go: number, list: [string, string][], r: number): Step => ({ choose: go === 1 ? `Offer the ${name} a treat?` : `One more try?`, options: [
        ...list.map(([label, food]) => ({ label: `Hold out ${label}`, do: r < trustChance(k.species!, k.temperament, food, heart, k.soothe) + (this.flags["have.tr-honeycomb"] ? 0.15 : 0) + (go === 2 ? 0.1 : 0)
          ? joinSteps(label)
          : go === 1 ? [{ say: "", text: `Lee holds out ${label}. The ${name} sniffs, and backs off a step. ${food === right ? "It loves that, but it's still too shy to come close. Try again!" : "But it's still watching. Maybe it likes something else."}` }, offer(2, food === right ? list : list.filter((t) => t[0] !== label), this.rng())]
          : [{ say: "", text: `Lee holds out ${label}. The ${name} sniffs, and trots off into the grass. Maybe next time.` }] })),
        { label: "Let it go", do: [{ say: "", text: `Lee leaves the ${name} be. It watches him out of sight.` }] },
      ] });
      return [
        { say: "", text: `The ${name} hasn't gone far. It watches Lee. ${({ "dried fish": "Its nose twitches at something fishy.", "beetle cake": "It snaps at a passing beetle.", "salt lick": "It licks at a salty stone.", "honey bread": "It sniffs at the sweet air.", "pond weed": "It nibbles a bit of green weed.", grubs: "It scratches at the soil for grubs.", kelp: "It sniffs at a tangle of seaweed.", dates: "It noses at something sweet and sticky.", "cave moss": "It picks at a patch of damp moss.", "sweet hay": "It chews on a stalk of dry grass.", "root mash": "It digs at a fat root.", cloudfruit: "It gazes up at the fruit in a tree." } as Record<string, string>)[right] ?? ""}`.trim() },
        offer(1, offers, roll),
      ];
    }
    return [
      { say: "", text: lingerLine(k.species!) },
      { choose: `Offer the ${name} something?`, options: [
        ...OFFERS.map((food) => ({ label: `Hold out ${food}`, do: roll < trustChance(k.species!, k.temperament, food, heart, k.soothe)
          ? [{ say: "", text: `You crouch and hold out the ${food}, and keep still. The ${name} comes, one step at a time, and takes it from your hand.` }, { say: "", text: "When you stand to go, it follows." }, { kith: gift }]
          : [{ say: "", text: `You hold out the ${food}. The ${name} sniffs the air, and turns away into the ${"long grass"}.` }] })),
        { label: "Let it go", do: [{ say: "", text: `You leave the ${name} be. It watches you out of sight.` }] },
      ] },
    ];
  }

  /** A kith joins the company. */
  /** The roll-keeper's "menu" step: opens the party page once the line that led to it has closed. */
  healAll(): void { this.setHealth({}); sfx.heal(); }
  /** With done (a story step that waits), the script is held until the page is closed again. */
  openPage(page: "party" | "base" | `shop:${string}` | `tourney:${string}`, tab?: string, done?: () => void): void {
    const open = (): void => {
      if (done ? this.dialog.open || this.fading || this.game.scenes.top !== this : !this.free()) { if (done) setTimeout(open, 150); return; }
      if (page.startsWith("tourney:")) teach(this.game, "tourney");
      else if (page.startsWith("shop:")) teach(this.game, "items");
      if (page.startsWith("tourney:")) this.ring.show(this.game, page.slice(8), this.screen.w, this.screen.h, (id) => !!awayOn(this.flags, id), (t, team) => this.runTourney(t, team));
      else if (page.startsWith("shop:")) this.shop.show(this.game, page.slice(5), this.screen.w, this.screen.h);
      else if (page === "base") this.openBase(tab); else this.openMenu(tab);
      if (done) this.pageWait = done;
    };
    setTimeout(open, 150);
  }
  /** A story step waiting for a page to close (see openPage). */
  private pageWait: (() => void) | null = null;
  /** The card step: Guide topics shown now as cards, even ones met before; done when they're closed (this scene is on top again). */
  cards(ids: string[], done: () => void): void { for (const id of ids) delete this.flags[`guide.${id}`]; teach(this.game, ...ids); this.pageWait = done; }

  /** A contest is under way: between its rounds Lee waits at the ring (walking off, or entering again, would start two at once). */
  private contest = false;
  /** A tournament: the fee, then each round in turn; a loss or a forfeit ends it, the final makes champions. */
  private runTourney(t: Tourney, team: Kith[]): void {
    this.game.coin -= t.fee; this.contest = true; if (GODLEE && t.fee > 0) this.flags["ring.fee"] = t.fee; // handed back if the game is closed part way
    const over = (): void => { this.contest = false; delete this.flags["ring.fee"]; };
    for (const k of team) delete this.flags[`health.${k.id}`];
    const rival = (when: "before" | "after") => (t.rival ? [["", t.rival[when][0]], [t.rival.who, t.rival[when][1]]] : []).filter(([, text]) => text).map(([say, text]) => ({ say, text }));
    const round = (i: number): void => {
      if (i >= t.rounds.length) {
        over(); const c = champions(this.flags, t, team); this.game.coin += c.coin;
        sfx.join(); this.save("auto");
        this.runner.run([{ say: "", text: `${t.name}: your ${GODLEE ? "critters" : "kith"} win it. The crowd is on its feet.` }, ...c.lines.map((text) => ({ say: "", text })), ...rival("after")]);
        return;
      }
      const top = Math.max(...t.rounds[i].foes.map((x) => x.level));
      const fight = () => this.startBattle(roundBattle(t, i, team, () => this.rng()), () => setTimeout(() => round(i + 1), 400),
        () => { over(); this.runner.run([{ say: "", text: `Out in the ${t.rounds[i].name.toLowerCase()}. ${team.length === 1 ? team[0].name + " limps" : "Your kith limp"} out of the ring to a little applause.` },
          ...(GODLEE ? [{ say: "", text: `${top > Math.max(...team.map((k) => k.level)) ? `They were level ${top}. ` : ""}A few drills first will help (lighthouse ledger: Training). Good timing helps too.` }] : [])]); });
      if (t.rival && i === t.rounds.length - 1) { // the rival has her say before the final
        const wait = (): void => { if (this.runner.busy) setTimeout(wait, 150); else fight(); };
        setTimeout(() => { const news = t.needs ? rivalNews(String(this.flags.stage ?? "")) : ""; /* not at the first show: she has yet to say who she is */ const said = rival("before"); this.runner.run([...said.slice(0, -1), ...(news ? [{ say: t.rival!.who, text: news }] : []), ...said.slice(-1)]); wait(); }, 600);
      } else setTimeout(fight, i ? 600 : 200);
    };
    round(0);
  }

  /** Pays coin out of the purse for the story (a debt, a bribe, a fee); false if there isn't enough. */
  pay(coin: number): boolean {
    if (coin < 0) { this.game.coin -= coin; this.toast(`${-coin} coin into the purse.`); return true; }
    if (this.game.coin < coin) { this.toast(`Not enough coin: ${coin} needed, ${this.game.coin} in the purse.`); return false; }
    this.game.coin -= coin; this.toast(`Paid ${coin} coin.`); return true;
  }
  loseKith(id: string): void {
    if (!this.game.kith[id]) return;
    delete this.game.kith[id];
    const f = this.flags;
    f.party = partyOf(f).filter((x) => x !== id).join(",");
    delete f[`pen.${id}`]; delete f[`exp.${id}`];
    if (this.followers.some((x) => x.id === id)) this.follow(this.followers.map((x) => x.id).filter((x) => x !== id));
  }

  /** Weeks of road and drilling: whoever in the company is below this level catches up to it (never lowers anyone). */
  drill(level: number): void {
    let raised = 0;
    for (const id of [this.hero(), ...this.joinedIds()].filter((x, i, a) => a.indexOf(x) === i)) {
      const k = this.game.kith[id];
      if (k) {
        let need = 0; for (let l = k.level; l < level; l++) need += kithXpToNext(l);
        if (need > k.xp) { addKithXp(k, need - k.xp); raised++; }
        continue;
      }
      if (!PEOPLE[id]) continue;
      const p = this.game.progress(id);
      let need = 0; for (let l = p.level; l < level; l++) need += xpToNext(l);
      if (need > p.xp) { this.game.giveXp(id, need - p.xp); raised++; }
    }
    if (raised) this.toast(`Weeks of road and drilling: everyone in the company is level ${level} or better.`);
  }

  addKith(g: KithGift): void {
    if (this.game.kith[g.id]) return;
    const region = this.regionNow;
    const k = wildKith(g.species, g.level, this.rng, g.id, region ?? undefined); if (g.name) k.name = g.name; k.lull = false;
    if (g.temperament) k.temperament = g.temperament as Temperament;
    this.game.kith[g.id] = k;
  }

  /** What's left of each ally's health from earlier fights (0..1, by battle unit id). */
  private health(): Record<string, number> {
    const out: Record<string, number> = {};
    for (const [k, v] of Object.entries(this.flags)) if (k.startsWith("health.") && typeof v === "number") out[k.slice(7)] = v;
    return out;
  }
  private setHealth(h: Record<string, number>): void {
    for (const k of Object.keys(this.flags)) if (k.startsWith("health.")) delete this.flags[k];
    for (const [id, v] of Object.entries(h)) this.flags[`health.${id}`] = v;
    this.drawWounds();
  }
  /** Rest in a town, inn or camp: everyone's wounds are seen to. At home it's free; an inn wants paying, and
   *  without the coin the company sleeps in a barn and is only patched up. */
  private rest(where: string): void {
    const h = this.health(), hurt = Object.keys(h).length; if (!hurt) return;
    const id = this.map?.file.id ?? "";
    if (GODLEE || FREE_REST.has(id) || id.startsWith("thornwick")) { this.setHealth({}); if (GODLEE && this.flags.stage === "g72") return; /* carried into the lamp room in the middle of the raid: better, but nobody has a cosy rest */ this.toast(GODLEE ? `A good rest in ${where.replace(/^The /, "the ")}. Charlee curls up on Lee's feet. Everyone feels better.` : `The party rests in ${where}. Wounds are cleaned and bound.`); sfx.heal(); return; }
    const cost = INN_COST * hurt;
    if (this.game.coin >= cost) { this.game.coin -= cost; this.setHealth({}); this.toast(`Beds and a surgeon in ${where}: ${cost} coin. Wounds are cleaned and bound.`); sfx.heal(); return; }
    this.setHealth(Object.fromEntries(Object.entries(h).filter(([, v]) => v < BARN_REST).map(([k]) => [k, BARN_REST])));
    this.toast(`No coin for an inn in ${where} (${cost} needed). The company sleeps in a barn: wounds bound, but not healed.`);
    sfx.heal();
  }
  /** A small line in the corner while anyone is hurt, so the player knows to rest. */
  private drawWounds(): void {
    const h = this.health(), names: Record<string, string> = { rhea: HERO, tam: "Tamsin", ash: PARTNER, brannoc: "Brannoc", ferris: "Ferris", ketti: "Ketti", corran: "Corran", oakes: "Oakes" };
    const parts = Object.entries(h).filter(([, v]) => v < (GODLEE ? 0.9 : 0.995)).map(([id, v]) => `${names[id] ?? this.game.kith[id]?.name ?? RECRUIT[id]?.short ?? this.story.cast[id] ?? id} ${Math.round(v * 100)}%`);
    this.wounds.text = parts.length ? `Wounded: ${parts.join("  ·  ")}\n${GODLEE ? this.map?.file.states ? "Rest by a camp fire, or sleep in a bed at home, to heal." : "Sleep in a bed at home or at a friend's to heal." : "Rest in a town or camp to heal fully."}` : "";
  }

  // ---- input and movement ----

  private tapDialog(x: number, y: number): void {
    if (this.dialog.choosing) { const i = this.dialog.pick(x, y); if (i >= 0) this.picked(i); return; }
    if (this.dialog.open && this.dialog.advance()) this.lineClosed();
  }

  private picked(i: number): void { const d = this.choiceDone; this.choiceDone = null; d?.(i); }
  private lineClosed(): void { this.sceneRan = true; const d = this.lineDone; this.lineDone = null; d?.(); }

  /** The actor on or next to the tile the player is facing, if any. */
  private facingActor(): Shown | undefined {
    const cx = this.player.x + BOX.ox + BOX.w / 2, cy = this.player.y + BOX.oy + BOX.h / 2;
    const d = { down: [0, 1], up: [0, -1], left: [-1, 0], right: [1, 0] }[this.player.facing];
    const fx = cx + d[0] * 10, fy = cy + d[1] * 10;
    let best: Shown | undefined, bd = this.map.file.states ? 25 : 20; // in an adventure place, standing right beside a thing is enough, whichever way he faces
    for (const s of this.shown) { if (!s.a.talk) continue; const ax = s.a.x * TILE + 8, ay = s.a.y * TILE + 8, dist = Math.min(Math.hypot(ax - fx, ay - fy), Math.hypot(ax - cx, ay - cy) + 4); if (dist < bd) { bd = dist; best = s; } }
    return best;
  }

  /** Where the ledger lies (the crates at Thornwick), when Rhea can open it here; else undefined. */
  /** While the player is free to walk: any system they've just come to gets its "How it works" card. */
  private teachNow(dt: number): boolean {
    this.teachAt -= dt; if (this.teachAt > 0) return false; this.teachAt = 0.5;
    const f = this.flags, ids = ["basics"];
    if (Object.keys(f).some((k) => k.startsWith("won.")) || Object.keys(this.game.party).length) ids.push("levels");
    if (this.wounds.text) ids.push("wounds"); // once somebody is hurt, not on top of the first fight's own card
    if (this.joinedIds().some((id) => id !== "ash" && !this.game.kith[id])) ids.push("company");
    if (Object.keys(ITEMS).some((id) => Number(f[`have.${id}`] ?? 0) > 0 && !ITEMS[id].battle)) ids.push("items");
    if (baseOpen(f)) ids.push("thornwick", "gear");
    if (f.rank) ids.push("ranks");
    if (f.rank && atLeast(f, "Lieutenant")) ids.push("nations");
    return teach(this.game, ...ids);
  }

  private ledgerCell(): { x: number; y: number } | undefined {
    if (this.map.file.id !== "thornwick" || !baseOpen(this.flags) || this.hero() !== "rhea") return undefined;
    for (let y = 0; y < this.map.height; y++) for (let x = 0; x < this.map.width; x++) if (this.map.kindAt(x, y) === "crate") return { x, y };
    return undefined;
  }

  /** Opens Thornwick's ledger from the menu, wherever Rhea is, once Thornwick is hers. */
  openLedger(): string | undefined {
    if (GODLEE) {
      if (!baseOpen(this.flags)) return "The lighthouse has no ledger yet.";
      const n = Number(String(this.flags.stage ?? "").slice(1));
      if (this.hero() !== "rhea" || (n > 70 && n <= 99)) return "Lee is too far from home to run the lighthouse just now. Everyone there keeps working.";
    }
    else if (!baseOpen(this.flags)) return "Thornwick isn't yours yet.";
    else if (this.hero() !== "rhea") return "Only Rhea keeps Thornwick's ledger.";
    this.flags.ledgerSeen = true;
    this.menu.close(); this.openPage("base"); return undefined;
  }

  private facingTile(): { kind: string | null } {
    const cx = this.player.x + BOX.ox + BOX.w / 2, cy = this.player.y + BOX.oy + BOX.h / 2;
    const d = { down: [0, 1], up: [0, -1], left: [-1, 0], right: [1, 0] }[this.player.facing];
    return { kind: this.map.kindAt(Math.floor((cx + d[0] * 16) / TILE), Math.floor((cy + d[1] * 16) / TILE)) };
  }

  private interact(): void {
    const s = this.facingActor();
    if (s) { if (s.a.pickup) { this.dropFig(s.sprite); s.sprite.destroy(); this.shown = this.shown.filter((x) => x !== s); } if (s.a.flee) this.runaway(s.a).shy = 1.8; this.runner.run(s.a.talk!); return; }
    const k = this.facingTile().kind;
    const look = this.story.looks.find((l) => l.tile === k && (!l.map || l.map === this.map.file.id) && holds(l.when, this.where()));
    if (look) this.runner.run(look.do);
  }

  private sing(): void {
    if (GODLEE) { if (!this.sniff()) this.toast(`${PARTNER} isn't here to sniff about.`); return; } // this button is Charlee's nose, and nothing else
    const w = this.where(), px = this.player.x + 6, py = this.player.y + 12;
    for (const s of this.story.songs) {
      if (!holds(s.when, w)) continue;
      if (s.near) { const a = this.shown.find((x) => x.a.id === s.near); if (!a || Math.hypot(a.a.x * TILE + 8 - px, a.a.y * TILE + 8 - py) > (s.range ?? 3) * TILE) continue; }
      this.runner.run(s.do); return;
    }
    this.toast("Rhea sings the foal song."); sfx.sing();
  }

  /** God Lee: Lee's equipped critter walks beside him on the map, in its battle painting (scaled to a person's height
   *  the way it is in battle), trotting a step behind whichever way he goes. */
  private pet?: { id: string; spr: Sprite; x: number; y: number; t: number; dir: number };
  /** Water or empty air at a spot, where nobody walking with Lee may be drawn. */
  private wet(x: number, y: number): boolean { return ["water", "cloud"].includes(this.map.kindAt(Math.floor(x / TILE), Math.floor((y - 1) / TILE)) ?? ""); }
  private placePet(px: number, py: number, facing: Facing, moving: boolean, dt: number, depth: { o: Container; k: number }[]): void {
    const id = equippedOf(this.flags, "rhea"), k = id ? this.game.kith[id] : undefined;
    const look = k ? critterLook(k.id, k.species) : "", [fig, coat] = look.split(":"), img = fig ? paintedImage(fig) : undefined;
    if (!k || !img || !img.width) { if (this.pet) this.pet.spr.visible = false; return; }
    if (!this.pet || this.pet.id !== id || this.pet.spr.destroyed) {
      if (this.pet && !this.pet.spr.destroyed) this.pet.spr.destroy();
      const spr = new Sprite(Texture.from(img)); spr.anchor.set(0.5, 1); this.people.addChild(spr);
      this.pet = { id: id!, spr, x: px - 14, y: py, t: 0, dir: 1 };
    }
    const s = this.pet, spr = s.spr;
    if (spr.parent !== this.people) this.people.addChild(spr);
    const hp = (this.figs.get(this.player.sprite) as PaintFig | undefined)?.hpx ?? 24, h = (hp * (paintedHeight(fig) ?? 28)) / 54;
    const back: [number, number] = facing === "left" ? [30, -3] : facing === "right" ? [-30, -3] : facing === "up" ? [13, 7] : [-15, -3];
    let to: [number, number] = [px + back[0], py + back[1]]; if (this.wet(...to)) { const t = this.behind(FOLLOW_GAP * (this.followers.length + 1)); to = t ? [t.x + BOX.ox + BOX.w / 2, t.y + BOX.oy + BOX.h] : [px, py - 6]; } // along the planks behind everybody, never on the water
    const a = Math.min(1, dt * 5); s.x += (to[0] - s.x) * a; s.y += (to[1] - s.y) * a; s.t += dt;
    if (facing === "left") s.dir = -1; else if (facing === "right") s.dir = 1;
    const sc = h / img.height; spr.scale.set(sc * s.dir * (paintedLeft(fig) ? -1 : 1), sc);
    spr.tint = coat ? coat : 0xffffff;
    spr.x = s.x; spr.y = s.y - (moving ? Math.abs(Math.sin(s.t * 11)) * 1.5 : 0);
    spr.visible = this.player.sprite.visible && !this.map.file.world;
    depth.push({ o: spr, k: s.y });
  }

  /** God Lee: Charlee sniffs for treasure, things to pick up and hiding critters nearby (Mathew 21 Dec), and points
   *  his nose the way: which way and about how many steps. Needs Charlee with Lee. */
  private sniffs = 0; private sniffedAt = -1e9;
  private sniff(): boolean {
    if (!this.followers.some((f) => f.id === "ash")) return false;
    const px = this.player.x + 6, py = this.player.y + 12;
    const notFlag = (x: Shown): string | undefined => { const n = (x.a.when as { not?: string | string[] } | undefined)?.not; return Array.isArray(n) ? n[0] : n; };
    const finds = this.shown.filter((x) => x.sprite.visible && x.a.look === "glint" && (/^wild-|^q-.*-find$/.test(x.a.id) || (!!notFlag(x) && !this.flags[notFlag(x)!] && /^(hat\.|have\.tr-|glFossil)/.test(notFlag(x)!)))) // hats, treasure, the fossil, quest finds and critters: never scenery, chores or story props
      .map((x) => ({ x, d: Math.hypot(x.a.x * TILE + 8 - px, x.a.y * TILE + 8 - py) })).sort((p, q) => p.d - q.d);
    sfx.bump();
    if (!finds.length) { this.toast(`${PARTNER} sniffs all around... nothing here. He wags at Lee anyway.`); return true; }
    const rank = (x: Shown): number => (x.a.id.startsWith("q-") ? 0 : x.a.id.startsWith("wild-") ? 2 : 1); finds.sort((p, q) => rank(p.x) - rank(q.x) || p.d - q.d); // what a friend asked for first, then treasure, then critters
    this.sniffs = performance.now() - this.sniffedAt < 12000 ? this.sniffs + 1 : 0; this.sniffedAt = performance.now(); // press again: the next smell
    const { x: f, d } = finds[this.sniffs % finds.length], dx = f.a.x * TILE + 8 - px, dy = f.a.y * TILE + 8 - py, steps = Math.max(1, Math.round(d / TILE));
    if (steps <= 1) { this.toast(`${PARTNER} sits and stares at the spot right in front of Lee. It's right here!`); return true; }
    const ns = Math.abs(dy) > Math.abs(dx) * 0.4 ? (dy < 0 ? "north" : "south") : "", ew = Math.abs(dx) > Math.abs(dy) * 0.4 ? (dx < 0 ? "west" : "east") : "";
    const way = `${ns}${ns && ew ? "-" : ""}${ew}`;
    const nf = notFlag(f) ?? "", what = f.a.id.startsWith("wild-") ? "a wild critter, rustling" : f.a.id.startsWith("q-") ? "something a friend asked Lee about" : nf.startsWith("hat.") ? "a lost hat" : nf.startsWith("have.tr-") ? "old treasure" : /fossil/i.test(nf) ? "something buried in the rock" : "something hidden";
    this.pawLine = { x: px, y: py, a: Math.atan2(dy, dx), n: Math.min(7, steps), at: performance.now() }; // paw prints lead off the right way, too
    this.toast(`${PARTNER} sniffs, then points his nose. He smells ${what}, about ${steps} steps ${way}!${finds.length > 1 ? ` (${keyFor("sing")} again: something else)` : ""}`);
    return true;
  }

  private tileKey(): string { const [tx, ty] = this.feetTile(); return `${this.map.file.id}:${tx},${ty}`; }
  /** Where the goal needle points (worked out when the story changes, not every frame). */
  private goal: [number, number] | null = null;
  private lift = 0;
  private objBack = new Graphics();
  /** Glowing paw prints from Lee's feet towards what Charlee smells: they appear one by one, then fade. */
  private drawPaws(): void {
    const g = this.paws, l = this.pawLine; g.clear(); if (!l) return;
    const t = (performance.now() - l.at) / 1000; if (t > 4.5) { this.pawLine = null; return; }
    const ux = Math.cos(l.a), uy = Math.sin(l.a);
    for (let i = 0; i < l.n; i++) {
      const alpha = Math.min(1, Math.max(0, (t - i * 0.18) * 5)) * Math.min(1, (4.5 - t) * 1.2); if (alpha <= 0) continue;
      const side = i % 2 ? 2.5 : -2.5, d = 16 + i * 13, x = l.x + ux * d - uy * side, y = l.y + uy * d + ux * side;
      const paw = (grow: number, fill: number): void => { g.circle(x, y, 2.4 + grow).fill({ color: fill, alpha }); for (const k of [-0.75, 0, 0.75]) g.circle(x + Math.cos(l.a + k) * 3.9, y + Math.sin(l.a + k) * 3.9, 1.15 + grow).fill({ color: fill, alpha }); };
      paw(0.8, 0x3a2408); paw(0, 0xffd860);
    }
  }
  private drawNeedle(): void {
    const n = this.needle; n.clear();
    const goal = this.objective.text && !this.runner.busy ? this.goal : null;
    if (safe(this.screen.w, this.screen.h).x !== this.edge.x) this.placeHud(); // a pad has just been picked up
    const ox = this.edge.x, oy = this.edge.y;
    this.objective.x = ox + (goal ? 38 : 8);
    this.toastLabel.y = oy + Math.max(48, this.objective.height + 26); // under the goal, however long that is
    // God Lee: a dark backing so the goal reads from the sofa over sky, snow or sand
    this.objBack.clear();
    if (GODLEE && this.objective.text && this.objective.visible) this.objBack.roundRect(ox - 2, oy - 4, this.objective.x + this.objective.width + 14 - ox, Math.max(this.objective.height, 22) + 14, 8).fill({ color: 0x120c08, alpha: 0.55 });
    if (GODLEE && this.toastLabel.text && this.toastLabel.visible) this.objBack.roundRect(ox - 2, this.toastLabel.y - 6, this.toastLabel.width + 20, this.toastLabel.height + 12, 8).fill({ color: 0x120c08, alpha: 0.55 });
    if (GODLEE && this.wounds.text && this.wounds.visible) this.objBack.roundRect(ox - 2, this.wounds.y - 6, this.wounds.width + 20, this.wounds.height + 12, 8).fill({ color: 0x120c08, alpha: 0.55 });
    if (GODLEE && this.menuButton.visible) this.objBack.roundRect(this.menuButton.x - 8, this.menuButton.y - 5, this.menuButton.width + 16, this.menuButton.height + 10, 8).fill({ color: 0x120c08, alpha: 0.55 });
    // place names too: pale letters can't be read on sand, snow or cloud
    if (GODLEE) for (const l of [this.banner, this.placeLabel]) if (l.text) this.objBack.roundRect(l.x - l.width / 2 - 10, l.y - l.height * l.anchor.y - 6, l.width + 20, l.height + 12, 8).fill({ color: 0x120c08, alpha: 0.62 * l.alpha });
    if (!goal) return;
    const [fx, fy] = this.feetTile(), dx = goal[0] - fx, dy = goal[1] - fy, near = Math.abs(dx) + Math.abs(dy) <= 1;
    const cx = ox + 18, cy = oy + 4 + Math.min(this.objective.height, 18) / 2 + 1, r = 11;
    n.circle(cx, cy, r + 2).fill({ color: 0x1a1612, alpha: 0.75 }).stroke({ color: 0xc8a050, width: 1.5 });
    if (near) { n.circle(cx, cy, 4 + Math.sin(performance.now() / 180) * 1.5).fill(0xf2c94c); n.position.set(0, 0); n.rotation = 0; return; }
    const a = Math.atan2(dy, dx), ux = Math.cos(a), uy = Math.sin(a), px = -uy, py = ux;
    n.poly([cx + ux * r, cy + uy * r, cx + px * 4, cy + py * 4, cx - ux * r * 0.55, cy - uy * r * 0.55, cx - px * 4, cy - py * 4]).fill(0xf2c94c);
    n.poly([cx - ux * r * 0.55, cy - uy * r * 0.55, cx + px * 4, cy + py * 4, cx - px * 4, cy - py * 4]).fill(0x8a6a2a);
    n.circle(cx, cy, 1.8).fill(0x1a1612);
  }
  private feetTile(): [number, number] { return [Math.floor((this.player.x + BOX.ox + BOX.w / 2) / TILE), Math.floor((this.player.y + BOX.oy + BOX.h / 2) / TILE)]; }

  /** A map has been walked into since this scene began (the first one is where a save was made). */
  private loaded = false;
  private slip = new Set<string>();
  /** On ice or wet leaves Lee can't stop: he slides on the way he was going, with Charlee spinning along behind. */
  private slide(tx: number, ty: number): boolean {
    const [dx, dy] = { down: [0, 1], up: [0, -1], left: [-1, 0], right: [1, 0] }[this.player.facing], w = this.where(), full = (x: number, y: number) => this.shown.some(({ a }) => !a.pickup && a.x === x && a.y === y);
    const stop = (x: number, y: number) => ["exit", "door"].includes(this.map.kindAt(x, y) ?? "") || this.story.steps.some((s) => s.map === w.map && s.at[0] === x && s.at[1] === y && holds(s.when, w));
    const [ex, ey] = slideFrom(this.slip, (x, y) => !this.map.solidAt(x, y) && !full(x, y), stop, tx, ty, dx, dy); if (ex === tx && ey === ty) return false;
    this.hop(ex, ey, undefined, () => { this.lastTile = ""; const s = this.slip; this.slip = new Set(); this.arrived(); this.slip = s; }, false, "slide"); return true;
  }

  /** After moving: doors and other step triggers, zones, and anyone the player has walked into. */
  private arrived(): void {
    const key = this.tileKey(), w = this.where(), [tx, ty] = this.feetTile();
    if (key !== this.lastTile) {
      this.lastTile = key;
      if (this.slip.size && this.slide(tx, ty)) return;
      const st = this.story.steps.find((s) => s.map === w.map && s.at[0] === tx && s.at[1] === ty && holds(s.when, w));
      if (st) { this.runner.run(st.do); return; }
      if (this.map.file.world && this.worldStep(tx, ty)) return;
    }
    this.zones(w, tx, ty);
    const px = this.player.x + 6, py = this.player.y + 14;
    const hit = this.shown.find((s) => s.a.touch && Math.hypot(s.a.x * TILE + 8 - px, s.a.y * TILE + 8 - py) < 14);
    if (hit) this.runner.run(hit.a.touch!);
  }
  /** Scenes that start when Lee is somewhere: checked as he walks, and in an adventure place also as soon as something there changes (the water rises, and out pops a professor). */
  private zones(w = this.where(), tx = this.feetTile()[0], ty = this.feetTile()[1]): void {
    this.story.zones.forEach((z, i) => {
      if (z.map !== w.map) return;
      const inside = tx >= z.area[0] && ty >= z.area[1] && tx <= z.area[2] && ty <= z.area[3];
      if (inside && !this.zonesIn.has(i) && holds(z.when, w)) { this.zonesIn.add(i); this.runner.run(z.do); }
      if (!inside) this.zonesIn.delete(i);
    });
  }

  /** Lee hops to a tile here, or rides there on an actor (the hop step). */
  hop(x: number, y: number, ride: string | undefined, done: () => void, fly = false, how?: "bounce" | "slide"): void {
    const p = this.player, dx = x * TILE + 2 - p.x, dy = y * TILE - 2 - p.y, far = Math.hypot(dx, dy), boat = this.shown.find((s) => s.a.id === ride);
    if (Math.abs(dx) > 4 || Math.abs(dy) > 4) p.facing = Math.abs(dx) > Math.abs(dy) ? (dx > 0 ? "right" : "left") : dy > 0 ? "down" : "up";
    const who = [p, ...(boat ? [boat.sprite] : [])].map((o) => ({ o, x: o.x, y: o.y }));
    if (ride) for (const f of this.followers) f.sprite.visible = false; // squeezed in beside him
    if (fly) FUNNY.wind(); else if (how === "bounce") sfx.boing(); else if (how === "slide") sfx.slide(); else if (!ride) sfx.swing();
    this.glide = { t: 0, dur: ride ? Math.max(0.6, far / 52) : fly ? Math.max(0.9, far / 70) : how === "bounce" ? Math.max(0.65, far / 95) : how === "slide" ? Math.max(0.3, far / 135) : Math.max(0.35, far / 90), arc: ride || how === "slide" ? 0 : fly ? 16 + Math.max(0, far - 200) * 0.12 : how === "bounce" ? 30 : 9, who, dx, dy, ride: !!ride, fly, done };
  }
  /** Walking into something he can shove: after a moment's push it slides one tile, and Lee with it. */
  private shove(ax: number, ay: number, dt: number): void {
    const p = this.player, cx = p.x + BOX.ox + BOX.w / 2, cy = p.y + BOX.oy + BOX.h / 2, s = (ax === 0) !== (ay === 0) ? this.shown.find(({ a }) => a.push && !this.flags[`set.${a.id}`] && Math.abs(a.x * TILE + 8 + Math.sign(-ax) * TILE - cx) < (ax ? 8 : 9) && Math.abs(a.y * TILE + 11 + Math.sign(-ay) * (TILE - 4) - cy) < (ay ? 8 : 10)) : undefined;
    if (!s) { this.shoving = 0; return; }
    this.shoving += dt; if (this.shoving < 0.18) return;
    this.shoving = 0; const dx = Math.sign(ax), dy = Math.sign(ay), to = pushTo(this.map, (x, y) => this.shown.some(({ a }) => a !== s.a && a.x === x && a.y === y), s.a.x, s.a.y, dx, dy);
    if (!to) { sfx.bump(); this.shoving = -0.4; return; }
    const alone = this.map.kindAt(s.a.x + dx, s.a.y + dy) === "ice", far = Math.abs(to[0] - s.a.x) + Math.abs(to[1] - s.a.y); // on ice it shoots off by itself
    sfx.bump(); this.glide = { t: 0, dur: alone ? 0.1 + far * 0.09 : 0.26, arc: 0, even: alone, who: [...(alone ? [] : [{ o: p, x: p.x, y: p.y, dx: s.a.x * TILE + 2 - p.x, dy: s.a.y * TILE - 2 - p.y }]), { o: s.sprite, x: s.sprite.x, y: s.sprite.y }], dx: dx * (alone ? far : 1) * TILE, dy: dy * (alone ? far : 1) * TILE, ride: false, done: () => { this.flags[`at.${s.a.id}`] = to.join(); this.changed(); this.runner.run(s.a.push!); } };
  }
  /** Sets Lee sliding from ice tile x, y (he is on it, or has just stepped onto it), to come to rest exactly on a tile. */
  private iceSlide(x: number, y: number, dx: number, dy: number): boolean {
    const p = this.player, [tx, ty] = slideTo(this.map, (u, v) => this.shown.some(({ a }) => !a.pickup && a.x === u && a.y === v), x, y, dx, dy), gx = tx * TILE + 2 - p.x, gy = ty * TILE - 2 - p.y, far = Math.hypot(gx, gy);
    if (far < 1) return false;
    if (far > TILE) sfx.swing();
    this.iceAcross = dx !== 0; this.shoving = 0;
    this.glide = { t: 0, dur: Math.max(0.06, far / 150), arc: 0, even: true, who: [{ o: p, x: p.x, y: p.y }], dx: gx, dy: gy, ride: false, done: () => { this.iceRest = 0.09; this.lastTile = ""; this.arrived(); } };
    return true;
  }
  /** Standing on ice: a push off in one of four directions. */
  private onIce(ax: number, ay: number, dt: number): void {
    this.iceBump -= dt; if ((this.iceRest -= dt) > 0) return;
    const [tx, ty] = this.feetTile(), ways: [number, number][] = [[Math.sign(ax), 0], [0, Math.sign(ay)]]; if (this.iceAcross) ways.reverse(); // both keys held: the one he isn't already going
    for (const [dx, dy] of ways) if ((dx || dy) && this.iceSlide(tx, ty, dx, dy)) { this.player.facing = dx ? (dx > 0 ? "right" : "left") : dy > 0 ? "down" : "up"; return; }
    if (!ax !== !ay) this.shove(ax, ay, dt);
    if (this.iceBump <= 0 && !this.glide) { sfx.bump(); this.iceBump = 0.5; }
  }
  private seen = { x: 0, y: 0, t: 0 };
  /** Where the camera looks: at Lee, or at a cart he has sent off by itself, sliding there and back rather than jumping. */
  private watch(p: { x: number; y: number }): { x: number; y: number } {
    const e = this.eye, s = this.seen, t = this.game.playSeconds, k = Math.min(1, Math.max(0, t - s.t) * 5); s.t = t;
    if (!e) { s.x = p.x; s.y = p.y; return p; }
    const to = e.back ? p : e; s.x += (to.x - s.x) * k; s.y += (to.y - s.y) * k;
    if (e.back && Math.hypot(p.x - s.x, p.y - s.y) < 1.5) this.eye = null;
    return s;
  }
  private looking: { t: number; stay: boolean; done: () => void } | null = null;
  /** The camera slides away to show Lee what he has just done, then comes back to him. */
  lookAt(x: number, y: number, secs: number, done: () => void, stay = false): void { this.eye = { x: x * TILE + 2, y: y * TILE - 2, back: false }; this.looking = { t: secs, stay, done }; }
  /** Runs a cart along a path of tiles: quick on the straight, slowing for the end, Lee and Charlee peering over the front. */
  roll(who: string, path: [number, number][], solo: boolean, done: () => void, float = false, jump?: [number, number], soft = false, turn = false): void {
    const pts = path.map(([x, y]) => [x * TILE + 2, y * TILE - 2] as [number, number]), len = [0]; for (let i = 1; i < pts.length; i++) len.push(len[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
    if (!solo) for (const f of this.followers) f.sprite.visible = f.id === "ash";
    this.rail = { pts, len, at: 0, v: 14, solo, who, clack: 0, float, soft, jump, turn, done }; if (float) sfx.water(); else if (!soft) FUNNY.clank();
  }
  private rollOn(dt: number): void {
    if (this.painted && !this.painted.ready && this.world.renderable === false) return; // a ride on a new map waits for its picture
    const r = this.rail!, end = r.len[r.len.length - 1], top = r.soft ? 44 : r.float ? 62 : 150; r.v = Math.max(18, Math.min(r.v + 130 * dt, top, 24 + (end - r.at) * 2.6)); r.at = Math.min(end, r.at + r.v * dt);
    let i = 1; while (i < r.len.length - 1 && r.len[i] < r.at) i++;
    const [ax, ay] = r.pts[i - 1] ?? r.pts[0], [bx, by] = r.pts[i] ?? r.pts[0], k = r.len.length > 1 ? (r.at - r.len[i - 1]) / Math.max(0.01, r.len[i] - r.len[i - 1]) : 1, x = ax + (bx - ax) * k, y = ay + (by - ay) * k, p = this.player;
    const from = r.jump ? r.len[r.jump[0]] : 0, fly = r.jump ? (r.at - from) / (r.len[r.jump[1]] - from) : -1, air = fly > 0 && fly < 1, up = air ? Math.sin(fly * Math.PI) * 26 : 0; if (air && r.clack < 900) { r.clack = 900; sfx.swing(); } else if (!air && r.clack >= 900) { r.clack = 0; FUNNY.clank(); this.jolt = 0.45; }
    if (!r.float && !r.soft && !air && (r.clack += r.v * dt) > 26) { r.clack = 0; sfx.rail(r.v / top); }
    const sway = Math.sin(r.at * (r.float ? 0.13 : 0.24)) * (r.float ? 1.6 : 0.5) * (r.v / top) - up; const cart = this.shown.find((s) => s.a.id === r.who)?.sprite; /* looked up every time: everybody is made afresh when a late picture arrives */ if (cart) { cart.x = x; cart.y = y + sway; }
    if (r.solo) this.eye = { x, y, back: false };
    else {
      if (Math.abs(bx - ax) > Math.abs(by - ay)) p.facing = bx > ax ? "right" : "left"; else if (by !== ay) p.facing = by > ay ? "down" : "up";
      p.x = x; p.y = y - 4 + sway; this.trail = []; for (const f of this.followers) if (f.id === "ash") { f.sprite.x = x + (p.facing === "left" ? -3 : 3); f.sprite.y = y - 1 + sway; }
    }
    if (r.at < end) return;
    this.rail = null; this.sceneRan = true; /* the camera comes back when the scene ends, or goes on to the next look */ if (this.eye && !this.runner.busy) this.eye.back = true;
    if (!r.solo) { p.y = y; for (const f of this.followers) { f.sprite.x = p.x; f.sprite.y = p.y; f.sprite.visible = true; } this.lastTile = this.tileKey(); }
    r.done();
  }
  private glideOn(dt: number): void {
    const g = this.glide!; g.t = Math.min(g.dur, g.t + dt); const k = g.ride || g.even ? g.t / g.dur : 0.5 - 0.5 * Math.cos((g.t / g.dur) * Math.PI);
    for (const w of g.who) { if ((w.o as Partial<Sprite>).destroyed) continue; w.o.x = w.x + (w.dx ?? g.dx) * k; w.o.y = w.y + (w.dy ?? g.dy) * k - g.arc * Math.sin(k * Math.PI); }
    if (g.fly) { this.trail = []; for (const f of this.followers) { f.sprite.x = this.player.x + (g.dx < 0 ? -15 : 15); f.sprite.y = this.player.y + (isBeast(f.look) ? 6 : 0); } } // whoever is with him flies too, hanging on beside him
    else if (g.ride) this.trail = []; else this.trail.unshift({ x: this.player.x, y: this.player.y, facing: this.player.facing });
    if (!g.ride) for (const o of [this.player.sprite, ...this.followers.map((f) => f.sprite)]) { // his shadow stays on the ground, small and faint, while he's up in the air
      const sh = this.figs.get(o)?.view.children[0], up = g.t < g.dur ? Math.sin(k * Math.PI) : 0; if (sh) { sh.y = Math.min(32, g.arc + (g.fly ? 14 : 0)) * up; sh.alpha = 0.8 - 0.15 * up; }
    }
    if (g.t < g.dur) return;
    this.glide = null; if (g.ride) { this.landed = [Math.sign(Math.round(g.dx / TILE)), Math.sign(Math.round(g.dy / TILE))]; for (const f of this.followers) { f.sprite.x = this.player.x; f.sprite.y = this.player.y; f.sprite.visible = true; } }
    else if (this.landed) { const [lx, ly] = this.landed; this.landed = null; this.trail = []; for (const f of this.followers) { f.sprite.x = this.player.x + lx * 15; f.sprite.y = this.player.y + (lx ? 2 : ly * 14); } } // off the boat: they land on the bank with him, not in the water
    this.lastTile = this.tileKey(); if (g.ride) this.refresh(); if (g.fly || g.arc === 30) this.beside(); this.settled = !!this.map.file.states; g.done(); // whatever waits where he lands starts at once
  }

  /** After a flight whoever is with Lee comes down next to him, on ground, not trailing back over the gap. */
  private beside(): void {
    const [tx, ty] = this.feetTile(), at = [[1, 0], [-1, 0], [0, -1], [0, 1]].find(([a, b]) => !this.map.solidAt(tx + a, ty + b)) ?? [0, 0];
    this.trail = []; for (const f of this.followers) { f.sprite.x = this.player.x + at[0] * TILE; f.sprite.y = this.player.y + at[1] * TILE + (isBeast(f.look) ? 6 : 0); }
  }

  private runaways = new Map<string, { at: { x: number; y: number }; to: [number, number]; ran: number; puffed: number; shy: number; dodges: number; path: [number, number][] }>();
  private runaway(a: Actor) { let r = this.runaways.get(a.id); if (!r) this.runaways.set(a.id, r = { at: { x: a.x, y: a.y }, to: [a.x, a.y], ran: 0, puffed: 0, shy: 0, dodges: 0, path: [] }); return r; }
  /** Those who run away (Actor.flee): off when Lee comes near, always to the neighbouring tile furthest from him, a little slower than he runs. Cornered, they
   *  shoot past him, twice at most; and every few seconds they stop for breath, so nobody is ever too quick to catch. Touching one starts its talk; if it still wants to run after that, it gets a head start. */
  private runAway(dt: number): void {
    for (const s of this.shown) {
      const box = s.a.flee; if (!box) continue;
      const r = this.runaway(s.a), [fx, fy] = this.feetTile(), far = Math.hypot(r.at.x - fx, r.at.y - fy);
      if (r.shy > 0) r.shy -= dt;
      else if (!r.path.length && Math.hypot(r.at.x * TILE + 8 - (this.player.x + 6), r.at.y * TILE + 8 - (this.player.y + 14)) < 15) { r.shy = 1.8; r.puffed = 0; r.ran = 0; if (s.a.flee) this.runaway(s.a).shy = 1.8; this.runner.run(s.a.talk!); return; }
      if (r.puffed > 0) { r.puffed -= dt; continue; }
      const [tx, ty] = r.to, gap = Math.hypot(tx - r.at.x, ty - r.at.y), go = dt * (r.shy > 0 || r.path.length ? 8.5 : 5);
      if (gap > go) { r.at.x += ((tx - r.at.x) / gap) * go; r.at.y += ((ty - r.at.y) / gap) * go; r.ran += dt; }
      else {
        r.at.x = tx; r.at.y = ty;
        if (r.path.length) r.to = r.path.shift()!;
        else if (r.ran > 5 && r.shy <= 0) { r.ran = 0; r.puffed = 2.4; this.toast(`${s.a.name ?? "It"} has run out of puff. Now!`); }
        else if (far < 5 || r.shy > 0) {
          const open = (x: number, y: number) => x >= box[0] && x <= box[2] && y >= box[1] && y <= box[3] && !this.map.solidAt(x, y) && !["door", "exit"].includes(this.map.kindAt(x, y) ?? "") && !this.shown.some((o) => o !== s && o.a.x === x && o.a.y === y);
          if (r.shy <= 0 && far < 2.6 && r.dodges < 2 && ![[1, 0], [-1, 0], [0, 1], [0, -1]].some(([dx, dy]) => open(tx + dx, ty + dy) && Math.hypot(tx + dx - fx, ty + dy - fy) > far + 0.2)) {
            const from = new Map<string, [number, number] | null>([[`${tx},${ty}`, null]]), all: [number, number][] = [[tx, ty]]; // every tile it could get to: off to the far end, straight past him
            for (const [x, y] of all) for (const [dx, dy] of [[0, 1], [1, 0], [0, -1], [-1, 0]]) { const k = `${x + dx},${y + dy}`; if (!from.has(k) && open(x + dx, y + dy)) { from.set(k, [x, y]); all.push([x + dx, y + dy]); } }
            for (let at: [number, number] | null = all[Math.floor(all.length * 0.8)]; at; at = from.get(`${at[0]},${at[1]}`)!) r.path.unshift(at);
            r.dodges++; this.sound("squeal"); this.toast(`${s.a.look === "ch-trolley" ? "TOOT! " : ""}Straight between Lee's legs!`); continue;
          }
          const steps = new Map<string, number>([[`${fx},${fy}`, 0]]), todo: [number, number][] = [[fx, fy]];
          for (const [x, y] of todo) for (const [dx, dy] of [[0, 1], [1, 0], [0, -1], [-1, 0]]) { const k = `${x + dx},${y + dy}`; if (!steps.has(k) && open(x + dx, y + dy)) { steps.set(k, steps.get(`${x},${y}`)! + 1); todo.push([x + dx, y + dy]); } }
          let best = steps.get(`${tx},${ty}`) ?? -1;
          for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const d = steps.get(`${tx + dx},${ty + dy}`); if (d !== undefined && d > best) { best = d; r.to = [tx + dx, ty + dy]; } }
        }
      }
      s.a.x = r.at.x; s.a.y = r.at.y; this.placeActor(s.sprite, s.a);
    }
  }

  /** Actors block like walls, except notes lying on the ground. Someone the player is already standing in never blocks
   *  (a story step can put a person where he is), so he can always walk out of them. */
  private blockedByActor(x: number, y: number): boolean {
    return blockedBy(this.shown.map((s) => s.a), x, y, this.player.x + BOX.ox, this.player.y + BOX.oy);
  }

  /** Water coming down the passages behind Lee: a rounded front with foam at its lip. Caught, he's washed back to try again. */
  private chase(hz: Hazard, dt: number): void {
    if (!this.front) { this.front = distances(this.map, hz.sources); this.steamT = 0; sfx.water(); }
    this.steamT += dt; const lee = this.front.get(this.feetTile().join()), lag = lee === undefined || !hz.heel || this.steamT < (hz.wait ?? 0) ? 0 : lee - hz.heel - (this.steamT - (hz.wait ?? 0)) / hz.spreadEvery;
    if (lag > 0) this.steamT += Math.min(lag * hz.spreadEvery, dt * 1.6); // it never falls far behind him: he can always see it coming
    const reach = (this.steamT - (hz.wait ?? 0)) / hz.spreadEvery, t = this.game.playSeconds, g = this.steamLayer, wet: [number, number, number][] = [];
    for (const [k, d] of this.front) if (d < reach) { const [x, y] = k.split(",").map(Number); wet.push([x * TILE + 8, y * TILE + 8, Math.min(1, reach - d)]); }
    for (const [x, y, s] of wet) g.circle(x + Math.sin(t * 5 + y) * 0.8, y, 14.5 * s).fill(0xe4fbff);
    for (const [x, y, s] of wet) g.circle(x + Math.sin(t * 5 + y) * 0.8, y, 12.5 * s).fill(0x2f93ad);
    for (const [x, y, s] of wet) if (s === 1 && Math.sin(t * 6 + x * 1.3 + y * 0.7) > 0.5) g.ellipse(x + Math.sin(t * 3 + y) * 4, y + Math.cos(t * 2 + x) * 3, 4, 1).fill({ color: 0xd8f6ff, alpha: 0.8 });
    // what the wave has picked up on its way: soap, socks, bubbles, all tumbling along at its lip
    for (const [x, y, s] of wet) {
      const h = Math.abs(Math.sin(x * 12.9 + y * 78.2) * 43758.5) % 1, near = this.front.get(`${(x - 8) / TILE},${(y - 8) / TILE}`)! > reach - 5; if (!near || h > 0.75) continue;
      const a = t * (3 + h * 5) + h * 9, cx = x + Math.sin(t * 4 + h * 20) * 5, cy = y + Math.cos(t * 5 + h * 30) * 4, col = [0xf4a0be, 0xaadcd2, 0xf6e296, 0xbeb4e8, 0xe8823c][Math.floor(h * 50) % 5], u = Math.cos(a), v = Math.sin(a);
      if (h < 0.3) g.poly([[-4, -2.5], [4, -2.5], [4, 2.5], [-4, 2.5]].flatMap(([p, q]) => [cx + p * u - q * v, cy + p * v + q * u])).fill(col).stroke({ color: 0x3e2618, width: 0.5 });
      else if (h < 0.42) g.poly([[-4, -4], [0, -4], [0, 1], [5, 1], [5, 4], [-4, 4]].flatMap(([p, q]) => [cx + p * u - q * v, cy + p * v + q * u])).fill(col).stroke({ color: 0x3e2618, width: 0.5 });
      else g.circle(cx, cy - 2 * s, 1.5 + h * 3).fill({ color: 0xffffff, alpha: 0.45 }).stroke({ color: 0xffffff, width: 0.5 });
    }
    if (reach > 0 && Math.floor(this.steamT / 0.8) !== Math.floor((this.steamT - dt) / 0.8)) sfx.water();
    const [tx, ty] = this.feetTile(), d = this.front.get(`${tx},${ty}`);
    if (d !== undefined && d + 0.6 < reach) { this.front = null; g.clear(); this.runner.run(hz.fail); }
  }

  private hazard(dt: number): void {
    const hz = this.story.hazards.find((h) => h.map === this.map.file.id && holds(h.when, this.where()));
    this.steamLayer.clear();
    if (!hz) { this.front = null; if (this.w3) this.w3.setHazard(new Set(), false); return; }
    if (hz.kind === "flood") { this.chase(hz, dt); return; }
    if (!this.steam.size) for (const [x, y] of hz.sources) this.steam.add(`${x},${y}`);
    this.steamT += dt;
    if (this.steamT > hz.spreadEvery) {
      this.steamT = 0;
      const cells = [...this.steam];
      for (let n = 0; n < hz.spreadBy; n++) {
        const [x, y] = cells[Math.floor(Math.random() * cells.length)].split(",").map(Number);
        const [dx, dy] = [[1, 0], [-1, 0], [0, 1], [0, -1]][Math.floor(Math.random() * 4)];
        if (this.map.kindAt(x + dx, y + dy) === hz.on && this.steam.size < hz.max) this.steam.add(`${x + dx},${y + dy}`);
      }
    }
    const t = this.game.playSeconds;
    const fire = hz.kind === "fire";
    this.w3?.setHazard(this.steam, fire);
    for (const c of this.steam) { const [x, y] = c.split(",").map(Number); const fl = Math.sin(t * (fire ? 9 : 3) + x * 1.7 + y); this.steamLayer.rect(x * TILE, y * TILE, TILE, TILE).fill(fire ? { color: fl > 0.3 ? 0xf2a040 : 0xd0501a, alpha: 0.55 + 0.2 * fl } : { color: 0xeef2f4, alpha: 0.5 + 0.15 * fl }); }
    const [tx, ty] = this.feetTile();
    if (this.steam.has(`${tx},${ty}`)) {
      this.hp -= hz.burn * dt; this.drawMeter();
      if (this.hp <= 0) { this.hp = 100; this.steam.clear(); this.runner.run(hz.fail); }
    }
  }

  update(dt: number): void {
    // a new game opens with someone calling Rhea over, and a hint on the controls
    if (!this.flags.opened && this.flags.stage === this.story.start.stage && this.story.scripts.opening && !this.runner.busy) { this.flags.opened = true; this.runner.run([{ run: "opening" }]); }
    this.loadingScreen(dt);
    if (this.waitView.visible && !this.fading) return; // nothing is said or pressed behind it
    const inp = this.game.input;
    if (this.map.file.world) { const k = this.accessKey(); if (k !== this.openKey) { this.openKey = k; this.drawFog(); } }
    if (this.held || (GODLEE && this.panelUp)) this.toastLabel.visible = false; // small notices wait until the big picture has gone, or the menu is shut
    else if (this.toastTime > 0) { this.toastLabel.visible = true; this.toastTime -= dt; this.toastLabel.y = Math.max(56, this.objective.visible && this.objective.text ? this.objective.y + this.objective.height + 12 : 56); if (this.toastTime <= 0) { this.toastLabel.text = ""; const next = this.toastNext.shift(); if (next) this.toast(next); } }
    if (this.bannerTime > 0) { this.bannerTime -= dt; this.banner.alpha = Math.min(1, this.bannerTime / 0.6); if (this.bannerTime <= 0) this.banner.text = ""; }
    this.drawNeedle(); this.drawPaws();
    if (this.held) { const v = this.held.sc.view; if (this.held.lines < 0) v.alpha -= dt * 2.5; if ((this.runner.busy || this.dialog.open) && v.alpha > 0) this.held.sc.idle(dt); else this.dropHeld(); }
    this.player.moving = false;
    if (this.fading) {
      const f = this.fading; f.t += dt;
      if (f.t > 0.9 && f.t < 1.8 && inp.wasPressed("confirm")) f.t = 1.8; // hurried on
      const a = f.t < 0.5 ? f.t / 0.5 : f.t < 2.0 ? 1 : Math.max(0, 1 - (f.t - 2.0) / 0.5);
      this.cover.alpha = a; this.caption.alpha = f.t < 0.6 ? 0 : f.t < 1.9 ? Math.min(1, (f.t - 0.6) / 0.3) : Math.max(0, 1 - (f.t - 1.9) / 0.3);
      if (f.t >= 0.5) this.dropHeld();
      if (f.t >= 1.8 && f.done) { const d = f.done; f.done = null; d(); }
      if (f.t >= 2.5) { this.fading = null; this.cover.alpha = 0; this.caption.alpha = 0; }
      return;
    }
    if (this.rail) { if (!this.rail.solo && inp.wasPressed("confirm")) FUNNY.ding(); this.rollOn(dt); return; } // a bell to ring on the way
    if (this.looking) { const l = this.looking; if ((l.t -= dt) <= 0) { this.looking = null; if (this.eye && !l.stay) this.eye.back = true; l.done(); } return; }
    if (this.eye && !this.eye.back && !this.runner.busy) this.eye.back = true; // the scene is over: back to Lee
    if (this.glide) { this.glideOn(dt); return; }
    this.joins.update(dt);
    if (this.joins.showing) { if (this.joins.canClose && (inp.wasPressed("confirm") || inp.wasPressed("cancel"))) this.joins.close(); return; }
    if (GODLEE) this.applyNames();
    if (this.namer.open) { if (!this.namer.update(inp)) this.settle = true; return; }
    if (GODLEE && (this.flags.stage === "g64" || this.flags.stage === "g65") && !this.flags["tip.rings"] && this.flags["won.tourney.puddle-show"] && this.free()) { this.flags["tip.rings"] = true; const c = ringsClosing(this.flags); if (c) this.toast(`The Critter League: ${c}`); }
    if (GODLEE && !this.flags["tip.sniff"] && this.flags.stage !== "g1" && this.followers.some((f) => f.id === "ash") && this.free()) { this.flags["tip.sniff"] = true; this.toast(`New: press ${keyFor("sing")} and ${PARTNER} sniffs out treasure, things to find and hiding critters nearby.`); }
    if (GODLEE && this.nameQueue.length && !this.runner.busy && !this.dialog.open && !this.menu.open && this.game.scenes.top === this) this.askName(this.nameQueue.shift()!);
    if (inp.wasPressed("guide")) { openGuide(this.game, this.base.open ? "thornwick" : this.shop.open ? "items" : this.ring.open ? "tourney" : undefined); return; }
    if (this.company.open) { if (inp.wasPressed("cancel") || inp.wasPressed("company")) this.toggleCompany(); else if (inp.wasPressed("up")) this.company.scroll(-1); else if (inp.wasPressed("down")) this.company.scroll(1); return; }
    if (this.notes.open) { if (!this.notes.update(inp)) this.toggleNotes(); return; }
    if (this.pageWait && !this.menu.open && !this.base.open && !this.shop.open && !this.ring.open && !this.namer.open) { const d = this.pageWait; this.pageWait = null; d(); }
    if (this.menu.open) { if (!this.menu.update(inp)) this.settle = true; return; }
    if (this.base.open) { if (!this.base.update(inp)) this.settle = true; return; }
    if (this.shop.open) { if (!this.shop.update(inp)) this.settle = true; return; }
    if (this.ring.open) { if (!this.ring.update(inp)) this.settle = true; return; }
    if (this.cardDue) { this.cardDue = false; this.end(String(this.flags.ended)); return; }
    if (this.ended) { if (inp.wasPressed("confirm")) this.carryOn(); return; }
    if (this.dialog.open) {
      this.dialog.update(dt);
      if (this.dialog.choosing) {
        if (inp.wasPressed("up") || inp.wasPressed("left")) { this.dialog.move(-1); sfx.bump(); }
        if (inp.wasPressed("down") || inp.wasPressed("right")) { this.dialog.move(1); sfx.bump(); }
        if (inp.wasPressed("confirm")) this.picked(this.dialog.pick());
        return;
      }
      if ((inp.wasPressed("confirm") || inp.wasPressed("cancel")) && this.dialog.advance()) this.lineClosed();
      return;
    }
    if (this.runner.busy) { this.sceneRan = true; return; }
    if (GODLEE && this.sceneRan && !this.fading && !this.ended) { this.sceneRan = false; this.pendingAuto = true; }
    if (this.settled) { this.settled = false; this.zones(); if (this.runner.busy) return; } // God Lee: every finished scene is kept, so a reload never repeats it
    if (this.pendingAuto && !this.fading) { this.pendingAuto = false; this.save("auto"); }
    this.runAway(dt); if (this.runner.busy) return;
    if (!this.world.renderable) { if (inp.wasPressed("menu") || inp.wasPressed("cancel")) this.openMenu(); return; } // the painting hasn't arrived: nobody walks about in the dark
    this.hazard(dt);
    if (this.runner.busy) return;
    if (this.teachNow(dt)) return;
    if (this.contest) return;
    if (inp.wasPressed("confirm")) { this.interact(); return; }
    if (inp.wasPressed("sing")) { this.sing(); return; }
    if (inp.wasPressed("company")) { this.toggleCompany(); return; }
    if (inp.wasPressed("notes")) { this.toggleNotes(); return; }
    if (inp.wasPressed("menu")) { this.openMenu(); return; }
    if (inp.wasPressed("ledger")) { if (GODLEE && !baseOpen(this.flags)) return; /* nothing to open yet, and no word of what is to come */ const why = this.openLedger(); if (why) this.toast(why); return; }
    if (inp.wasPressed("cancel")) { this.openMenu(); return; } // B on the open world: the menu (Edge on Xbox may keep the Menu button for itself)
    const a = inp.axis();
    if (this.settle) { if (a.x || a.y) return; this.settle = false; }
    this.player.moving = a.x !== 0 || a.y !== 0;
    if (!this.player.moving) return;
    if (a.x) this.player.facing = a.x > 0 ? "right" : "left"; else this.player.facing = a.y > 0 ? "down" : "up";
    const [ix, iy] = this.feetTile(); if (this.map.kindAt(ix, iy) === "ice") { this.player.moving = false; this.onIce(a.x, a.y, dt); return; }
    const len = Math.hypot(a.x, a.y), sp = (inp.isHeld("run") ? RUN : WALK) * dt * (this.map.file.world ? WORLD_PACE : 1);
    const bx = this.player.x + BOX.ox, by = this.player.y + BOX.oy;
    const moved = this.map.move(bx, by, BOX.w, BOX.h, (a.x / len) * sp, (a.y / len) * sp);
    let nx = moved.x, ny = moved.y;
    // corner help: walking straight into a gap a few pixels off line slides Lee into it instead of stopping him dead
    if (Math.abs(nx - bx) < 0.01 && Math.abs(ny - by) < 0.01 && (a.x === 0) !== (a.y === 0)) {
      const dx = (a.x / len) * sp, dy = (a.y / len) * sp;
      for (const off of [1, -1, 2, -2, 3, -3, 4, -4, 5, -5, 6, -6, 7, -7]) {
        const ox = a.x ? 0 : off, oy = a.x ? off : 0, t = this.map.move(bx + ox, by + oy, BOX.w, BOX.h, dx, dy);
        if (Math.abs(t.x - (bx + ox)) > 0.01 || Math.abs(t.y - (by + oy)) > 0.01) {
          const slid = this.map.move(bx, by, BOX.w, BOX.h, Math.sign(ox) * Math.min(Math.abs(ox), sp), Math.sign(oy) * Math.min(Math.abs(oy), sp));
          nx = slid.x; ny = slid.y; break;
        }
      }
    }
    if (this.blockedByActor(nx, by)) nx = bx;
    if (this.blockedByActor(nx, ny)) ny = by;
    if (Math.abs(nx - bx) < 0.01 && Math.abs(ny - by) < 0.01) this.shove(a.x, a.y, dt); else this.shoving = 0;
    if (this.glide) return;
    const was = { x: this.player.x, y: this.player.y };
    if (this.map.file.world && Math.abs(nx - bx) < 0.01 && Math.abs(ny - by) < 0.01) this.bumpBorder(a.x, a.y);
    this.player.x = nx - BOX.ox; this.player.y = ny - BOX.oy;
    const strides = Math.floor(this.player.step / 2);
    this.player.step += dt * (inp.isHeld("run") ? 12 : 8);
    if (this.player.x !== was.x || this.player.y !== was.y) {
      if (GODLEE && Math.floor(this.player.step / 2) !== strides) { const [tx, ty] = this.feetTile(); sfx.step(this.map.kindAt(tx, ty) ?? ""); }
      this.trail.unshift({ x: this.player.x, y: this.player.y, facing: this.player.facing });
      if (this.trail.length > 200) this.trail.length = 200;
    }
    const [jx, jy] = this.feetTile();
    if (this.map.kindAt(jx, jy) === "ice") { // stepped onto the ice: off he goes, the way he stepped
      if (jx !== ix && jy !== iy) { this.player.x = was.x; this.player.y = was.y; return; }
      if (this.iceSlide(jx, jy, jx - ix, jy - iy)) return;
    }
    this.arrived();
  }

  /** The trail point about `dist` pixels behind the player. */
  private behind(dist: number): { x: number; y: number; facing: Facing } | null {
    let d = 0, prev = { x: this.player.x, y: this.player.y };
    for (const p of this.trail) { d += Math.hypot(p.x - prev.x, p.y - prev.y); prev = p; if (d >= dist) return p; }
    return null;
  }

  /** People stand on frame 0 and walk on 1-4; kith have two frames, repeated. */
  private walkFrame(look: string, moving: boolean, step: number): number { return !moving ? 0 : isBeast(look) ? Math.floor(step) % 4 : 1 + (Math.floor(step) % 4); }

  render(): void {
    this.dialog.render();
    const p = this.player;
    p.sprite.texture = this.sheet(this.hero())[p.facing][this.walkFrame(this.hero(), p.moving, p.step)]; p.sprite.anchor.copyFrom(p.sprite.texture.defaultAnchor ?? NO_ANCHOR);
    p.sprite.x = Math.round(p.x); p.sprite.y = Math.round(p.y);
    this.followers.forEach((f, i) => {
      const at = this.behind(FOLLOW_GAP * (i + 1));
      const beast = isBeast(f.look);
      if (at) { f.sprite.x = Math.round(at.x) - (beast ? 2 : 0); f.sprite.y = Math.round(at.y) + (beast ? 6 : 0); f.facing = at.facing; }
      f.sprite.texture = this.sheet(f.look)[f.facing][this.walkFrame(f.look, p.moving, p.step)]; f.sprite.anchor.copyFrom(f.sprite.texture.defaultAnchor ?? NO_ANCHOR);
    });
    // idle actors breathe: kith shift their weight now and then
    const t = this.game.playSeconds;
    for (const s of this.shown) if (s.a.look === "glint") s.sprite.alpha = this.flags[`seen.${s.a.id}`] ? 0.3 : 1; // looked at already
    for (const s of this.shown) if (isBeast(s.a.look)) s.sprite.texture = s.frames.down[Math.floor(t * 1.5 + s.a.x) % 2];
    // depth: things lower on screen draw in front
    const feetOf = (x: number, y: number): [number, number] => [x + BOX.ox + BOX.w / 2, y + BOX.oy + BOX.h];
    const depth: { o: Container; k: number }[] = [p.sprite, ...this.shown.map((n) => n.sprite), ...this.followers.map((f) => f.sprite)].map((o) => ({ o, k: o.y + o.height }));
    this.beams.update(Math.max(0, Math.min(0.1, t - this.airAt)), t); this.winds.update(t, { x: -this.world.x / this.zoom, y: -this.world.y / this.zoom, w: this.game.width / this.zoom, h: this.game.height / this.zoom }); this.winds.carry(this.glide?.fly ? { x: p.x + BOX.ox + BOX.w / 2, y: p.y - 6 } : null, t);
    this.floods.update(Math.max(0, Math.min(0.1, t - this.airAt)), t);
    this.aurora.update(!!this.map.file.aurora && holds(this.map.file.aurora, this.where()), Math.max(0, Math.min(0.1, t - this.airAt)), t, this.screen.w, this.screen.h, p.x);
    if (this.painted?.ready) {
      const dt = Math.max(0, Math.min(0.1, t - this.paintedAt)); this.paintedAt = t;
      this.painted.update(dt, t);
      const stage = String(this.flags.stage ?? ""), lit = this.flags.light === "dusk" || this.flags.light === "night";
      this.painted.setWellBroken(!!this.flags.glWellBroken);
      this.painted.setBuilt((k) => (k[0] === "!" ? !this.flags[k.slice(1)] : !!this.flags[k])); this.painted.setSome((c) => holds(c, this.where())); // "!flag": there until it's set
      this.painted.setFestival(lit && ["g3", "g4", "g5", "g6", "g7", "g108"].includes(stage), lit && (stage === "g3" || stage === "g108")); // g108: the second Lantern Night
      const place = (sp: Sprite, look: string, fx: number, fy: number, facing: Facing, moving: boolean, grey = false): void => {
        const f = this.figFor(sp, look, grey); if (!f) return;
        f.view.visible = sp.visible;
        const dist = Math.hypot(fx - f.view.x, fy - f.view.y), first = f.view.x === 0 && f.view.y === 0;
        poseFig(f, fx, fy, first || dist > 12 ? 0 : dist, moving && dist > 0.01, facing === "left" ? -1 : facing === "right" ? 1 : 0, dt);
        depth.push({ o: f.view, k: fy });
      };
      const deck = this.glide?.ride ? this.shown.find((s) => s.a.deck && Math.hypot(s.sprite.x - p.x, s.sprite.y - p.y) < 12)?.a.deck ?? 0 : 0; const [px, py0] = feetOf(p.x, p.y), py = py0 - deck; place(p.sprite, this.hero(), px, py, p.facing, p.moving);
      if (GODLEE) { // God Lee for good: a soft gold light round him wherever he walks
        const pf = this.figs.get(p.sprite) as (PaintFig & { glow?: Graphics }) | undefined, on = !!this.flags.glGodLee;
        if (pf && on && !pf.glow) { const g = new Graphics(), hp = pf.hpx ?? 24; for (let k = 6; k >= 1; k--) g.ellipse(0, -hp * 0.45, hp * 0.22 * k / 3, hp * 0.36 * k / 3).fill({ color: 0xffd860, alpha: 0.16 }); pf.glow = g; pf.view.addChildAt(g, 0); }
        if (pf?.glow) { pf.glow.visible = on; pf.body.tint = on ? 0xfff2c4 : 0xffffff; pf.glow.alpha = 0.8 + Math.sin(performance.now() / 400) * 0.2; }
      }
      const stood: [number, number][] = []; // two followers never stand on the same spot (they did until Lee had walked far enough to string them out)
      for (const f of this.followers) {
        const beast = isBeast(f.look); let [fx, fy] = feetOf(f.sprite.x + (beast ? 2 : 0), f.sprite.y - (beast ? 6 : 0));
        // never stand right behind Lee's head: a follower just north of him steps to his side
        const aboard = !!this.rail && !this.rail.solo; // in the cart with Lee: peering over the front, his feet and his shadow out of sight
        if (GODLEE && !aboard && Math.abs(fx - px) < 14 && py - fy > -14 && py - fy < 22) { const y = Math.max(fy, py - 4), to = [fx >= px ? 15 : -15, fx >= px ? -15 : 15].map((d) => px + d).find((x) => !this.wet(x, y)); if (to !== undefined) { fx = to; fy = y; } else if (Math.hypot(fx - px, fy - py) < 9) { const n = 14 + 10 * stood.length, y = [py - n, py + n].find((v) => !this.wet(px, v)); if (y !== undefined) { fx = px; fy = y; } } } // on a narrow jetty he walks behind Lee instead
        if (GODLEE && !aboard) { const side = fx >= px ? 14 : -14; for (let i = 0; i < 4 && stood.some(([x, y]) => Math.abs(x - fx) < 12 && Math.abs(y - fy) < 10); i++) { if (this.wet(fx + side, fy)) break; fx += side; } stood.push([fx, fy]); }
        place(f.sprite, f.look, fx, fy, aboard ? p.facing : f.facing, !aboard && p.moving);
        const fig = this.figs.get(f.sprite); if (fig?.dog && fig.view.children[0]) fig.view.children[0].visible = !aboard;
      }
      if (GODLEE) this.placePet(px, py, p.facing, p.moving, dt, depth);
      const h = this.bound; if (h) { h.t += dt; if (h.t >= h.d) this.bound = null; }
      for (const n of this.shown) { let [fx, fy] = feetOf(n.sprite.x, n.sprite.y);
        if (h && h.id === n.a.id && h.t < h.d) { const k = h.t / h.d, hops = Math.max(2, Math.round(Math.hypot(h.dx, h.dy) / 40)); fx += h.dx * (1 - k); fy += h.dy * (1 - k) - Math.abs(Math.sin(k * Math.PI * hops)) * 14; } // bounding along to its new place
        place(n.sprite, n.a.look, fx, fy, "down", false, greyPerson(n.a.id, this.map.file.id, this.flags));
        const ball = this.figs.get(n.sprite) as (PaintFig & { over?: boolean }) | undefined, rolls = !!this.rail?.turn && this.rail.who === n.a.id; // a ball turns over as it rolls, about its own middle, and never leaves its groove
        if (ball && (rolls || ball.over)) { const r = this.rail, hh = (ball.hpx ?? 16) / 2; let i = 1; if (r) while (i < r.len.length - 1 && r.len[i] < r.at) i++; const a = rolls && r ? (r.at / hh) * (r.pts[i] && r.pts[i][0] < r.pts[i - 1][0] ? -1 : 1) : 0; ball.over = rolls; ball.body.rotation = a; ball.body.position.set(-Math.sin(a) * hh, (Math.cos(a) - 1) * hh); }
        if (n.a.deck) depth[depth.length - 1].k = fy - 18; /* what he stands on is always behind him */ }
      for (const d of this.painted.depth) depth.push({ o: d.view, k: d.feet });
    }
    depth.sort((a, b) => a.k - b.k).forEach((d, i) => { if (d.o.parent === this.people) this.people.setChildIndex(d.o, i); });
    // camera: centre on the player, clamped to the map, whole pixels only
    const vw = this.game.width / this.zoom, vh = this.game.height / this.zoom;
    // a painting with an apron shows the land round the place: the camera may roam over it, never past it
    const ap = this.painted?.apronPx ?? { x: 0, y: 0 };
    const mw = this.map.width * TILE + 2 * ap.x, mh = this.map.height * TILE + 2 * ap.y;
    const see = this.watch(p);
    const rb = this.roomBox();
    const cx = rb && rb.w <= vw + 1 ? rb.x + (rb.w - vw) / 2 : (mw <= vw ? (mw - vw) / 2 : Math.max(0, Math.min(mw - vw, see.x + ap.x + 6 - vw / 2))) - ap.x;
    let cy = rb && rb.h <= vh + 1 ? rb.y + (rb.h - vh) / 2 : (mh <= vh ? (mh - vh) / 2 : Math.max(0, Math.min(mh - vh, see.y + ap.y + 9 - (this.map.file.lift ?? 0) * TILE - vh / 2))) - ap.y;
    const airDt = Math.max(0, Math.min(0.1, t - this.airAt)); this.airAt = t;
    // something very tall (a geyser going off): the view slides up to show it, and back down after. "view.up" is in tiles
    this.lift += (Number(this.flags["view.up"] ?? 0) * TILE - this.lift) * Math.min(1, airDt * 3); if (Math.abs(this.lift) < 0.05) this.lift = 0;
    cy = Math.max(Math.min(cy, -ap.y), cy - this.lift);
    // whole SCREEN pixels, not whole map pixels: at zoom 5 map-pixel snapping moved the view in 5 px jumps, and walking
    // diagonally the two axes snapped on different frames, so the screen shook
    this.world.x = -Math.round(cx * this.zoom); this.world.y = -Math.round(cy * this.zoom); if (this.jolt > 0) { this.jolt -= 1 / 60; this.world.y += Math.round(Math.sin(this.jolt * 70) * this.jolt * 14); }
    const leans = this.map.file.leans; // aboard a ship that leans, the picture tips with her, about the middle of the screen (and a touch bigger, so no corner shows)
    if (leans || this.tilt) {
      const to = leans ? (Number(this.flags[leans] ?? 0) - 1) * 0.04 : 0; if (this.tiltMap !== this.map.file.id) { this.tiltMap = this.map.file.id; this.tilt = this.tiltTo = to; this.tiltV = 0; } if (to !== this.tiltTo) { this.tiltTo = to; this.jolt = 0.5; }
      if (!leans) this.tilt = this.tiltV = 0; else for (let left = Math.min(t - this.tiltAt, 0.25); left > 0; left -= 1 / 60) { this.tiltV += ((to - this.tilt) * 30 - this.tiltV * 5.5) / 60; this.tilt += this.tiltV / 60; } // over she goes, a little too far, and settles
      this.tiltAt = t;
      const r = this.tilt, k = 1 + Math.abs(r) * 1.9, mx = this.game.width / 2, my = this.game.height / 2, dx = (this.world.x - mx) * k, dy = (this.world.y - my) * k;
      this.world.rotation = r; this.world.scale.set(this.zoom * k); this.world.position.set(mx + dx * Math.cos(r) - dy * Math.sin(r), my + dx * Math.sin(r) + dy * Math.cos(r));
    }
    const in3d = this.render3d(airDt, t);
    if (!in3d) this.atmos.update(airDt, t, this.game.app.renderer, p, { x: cx, y: cy, w: vw, h: vh });
    // Thornwick's ledger: a sign over Dorrit's crates, bobbing, so nobody has to hunt for it
    this.ledgerSign.text = ""; this.ledgerMark.clear();
    const owns = baseOpen(this.flags) && this.hero() === "rhea";
    this.ledgerButton.visible = owns && this.game.scenes.top === this && !this.menu.open && !this.base.open && !this.dialog.open && !this.pageUp;
    this.ledgerButton.visible = stillNew(this.flags, "ledger", this.ledgerButton.visible, airDt);
    this.wounds.visible = !this.dialog.open;
    if (this.joins.showing) this.dialog.view.visible = false; else if (this.dialog.open) this.dialog.view.visible = true;
    if (this.ledgerButton.visible) {
      const fresh = !this.flags.ledgerSeen, pulse = fresh ? 0.5 + 0.5 * Math.sin(this.game.playSeconds * 5) : 0;
      this.ledgerNew.visible = fresh;
      const lbl = device.taps ? "\u{1F4D6} Ledger" : `\u{1F4D6} Ledger [${keyFor("ledger")}]`;
      if (this.ledgerButtonLabel.text !== lbl) { this.ledgerButtonLabel.text = lbl; this.ledgerButtonBg.clear().roundRect(0, 0, this.ledgerButtonLabel.width + 18, 26, 7).fill(0xf0c060).stroke({ color: 0x6a4410, width: 2 }); this.ledgerNew.x = this.ledgerButtonLabel.width - 22; this.ledgerButton.x = this.screen.w - this.ledgerButtonBg.width - this.edge.x - 8; }
      this.ledgerButton.scale.set(1 + pulse * 0.06);
      this.ledgerButtonBg.tint = fresh ? (pulse > 0.5 ? 0xffffff : 0xffe8b0) : 0xffffff;
    }
    // the Guide button, by the menu: a gold badge with the count of pages not read yet
    const unread = unreadCount(this.flags), gk = device.taps ? "" : ` [${keyFor("guide")}]`, gl = unread ? `\u{1F4DC} Guide${gk}  ${unread} new` : `\u{1F4DC} Guide${gk}`;
    if (gl !== this.guideShown) {
      this.guideShown = gl; this.guideButtonLabel.text = gl;
      this.guideButtonLabel.style.fill = unread ? "#2a1a08" : "#f2e3c4";
      this.guideButtonBg.clear().roundRect(0, 0, this.guideButtonLabel.width + 24, this.guideButtonLabel.height + 12, 8).fill(unread ? 0xf0c060 : 0x1a140e).stroke({ color: unread ? 0x6a4410 : 0xe0c070, width: 2 });
      this.guideButton.x = this.menuButton.x - this.guideButtonBg.width - 14; this.guideButton.y = this.screen.h - this.guideButtonBg.height - this.edge.y - 2;
    }
    this.guideButton.visible = !sofa() && (this.game.scenes.top === this && !this.menu.open && !this.ended && !this.dialog.open && !this.pageUp); // with a controller it's in the menu, and nowhere else (Mathew, 24 December)
    this.menuButton.visible = stillNew(this.flags, "menu", !this.dialog.open && !this.pageUp && !this.ended, airDt);
    const gp = unread ? 0.5 + 0.5 * Math.sin(this.game.playSeconds * 4) : 0;
    this.guideButtonBg.tint = unread ? (gp > 0.5 ? 0xffffff : 0xffe0a0) : 0xffffff; this.guideButton.alpha = unread ? 1 : 0.85;
    const lc = this.ledgerCell();
    if (lc) {
      const near = Math.hypot(lc.x * TILE + 8 - (p.x + 6), lc.y * TILE + 8 - (p.y + 12)) < TILE * 1.8;
      this.ledgerSign.text = near ? `\u{1F4D6} Ledger${stillNew(this.flags, "sign", true, airDt, 15) ? ` [${keyFor("confirm")}]` : ""}` : "\u{1F4D6}";
      const bob = near ? 0 : Math.sin(this.game.playSeconds * 3) * 2;
      let gx: number, gy: number;
      if (in3d && this.w3) {
        const at = this.w3.project(lc.x * TILE + 8, lc.y * TILE + 8, 1.1); this.ledgerSign.x = at.x; this.ledgerSign.y = at.y + bob - 10;
        const g = this.w3.project(lc.x * TILE + 8, lc.y * TILE + 8, 0); gx = g.x; gy = g.y;
      } else {
        this.ledgerSign.x = (lc.x * TILE + 8 - Math.round(cx)) * this.zoom; this.ledgerSign.y = (lc.y * TILE - 8 - Math.round(cy)) * this.zoom + bob;
        gx = this.ledgerSign.x; gy = (lc.y * TILE + 12 - Math.round(cy)) * this.zoom;
      }
      const sw = this.ledgerSign.width + 12, sh = this.ledgerSign.height + 6;
      this.ledgerMark.roundRect(this.ledgerSign.x - sw / 2, this.ledgerSign.y - sh + 4, sw, sh, 6).fill({ color: 0x1a1208, alpha: 0.72 }).stroke({ color: 0xf0c060, width: 1 });
      const r = 10 + Math.sin(this.game.playSeconds * 4) * 2;
      this.ledgerMark.ellipse(gx, gy, r * 1.6, r * 0.7).stroke({ color: 0xffd070, width: 2, alpha: 0.8 });
    }
    // on the world map, name the nearest place within two tiles
    this.placeLabel.text = "";
    const by = this.map.file.dark || this.map.file.states ? (this.free() && !this.glide && !this.rail ? this.facingActor()?.a : undefined) : undefined; // in an adventure place, whatever Lee can use says which button
    if (by?.name) { this.placeLabel.text = stillNew(this.flags, "use", true, airDt, 20) ? `${keyFor("confirm")}: ${by.name}` : by.name; this.placeLabel.style.fontSize = 18; this.placeLabel.x = (by.x * TILE + 8 - Math.round(cx)) * this.zoom; this.placeLabel.y = Math.max(60, (by.y * TILE - 16 - Math.round(cy)) * this.zoom); }
    if (this.map.file.world) {
      const fx = p.x + 6, fy = p.y + 12;
      const near = (this.map.file.places ?? []).map((pl) => ({ pl, d: Math.hypot(pl.x * TILE + 8 - fx, pl.y * TILE + 8 - fy) })).filter((x) => x.d < TILE * 2.2).sort((a, b) => a.d - b.d)[0];
      if (near) {
        this.placeLabel.text = near.pl.name;
        if (in3d && this.w3) { const at = this.w3.project(near.pl.x * TILE + 8, near.pl.y * TILE + 8, 0.9); this.placeLabel.x = at.x; this.placeLabel.y = at.y; }
        else { this.placeLabel.x = (near.pl.x * TILE + 8 - Math.round(cx)) * this.zoom; this.placeLabel.y = (near.pl.y * TILE - 2 - Math.round(cy)) * this.zoom; }
      }
    }
    const house = this.houseBy(p.x + 6, p.y + 12);
    if (house) { this.placeLabel.text = house.name; this.placeLabel.x = (house.x - Math.round(cx)) * this.zoom; this.placeLabel.y = (house.y - 27 - Math.round(cy)) * this.zoom; }
  }

  /** Draws the world in 3D when it is switched on (the default) and the browser can. Returns false to fall back to 2D. */
  private render3d(dt: number, t: number): boolean {
    // God Lee is drawn from paintings: the old 3D mode (extruded tiles) would cover them, so it never runs there
    const want = !GODLEE && settings.get("world3d") && this.game.scenes.top === this;
    if (!want || (!this.w3 && !World3D.available())) { this.world.visible = true; this.atmos.vignette.visible = !navigator.webdriver; return false; }
    if (!this.w3) {
      const host = this.game.app.canvas.parentElement; if (!host) { this.world.visible = true; return false; }
      try { this.w3 = new World3D(host); } catch { this.world.visible = true; return false; }
      this.w3.buildFor = (id) => this.game.buildFor(id);
      this.w3.resize(this.game.width, this.game.height);
    }
    const w3 = this.w3;
    if (this.w3Map !== this.map) { w3.setMap(this.map, { burnt: this.map.file.id === "larkfold" && !!this.flags.ash, around: aroundOf(this.map.file.id) }); this.w3Map = this.map; this.w3Light = ""; this.w3FogKey = ""; }
    const light = String(this.flags.light ?? "day"); if (light !== this.w3Light) { w3.setLight(light); this.w3Light = light; }
    const fk = this.fogCells.map((c) => c.join(",")).join(";"); if (fk !== this.w3FogKey) { w3.setFog(this.fogCells); this.w3FogKey = fk; }
    this.world.visible = false;
    this.atmos.vignette.visible = false; // the flat view's round vignette reads as a ring on top of the 3D scene
    const p = this.player, figs: Fig[] = [];
    const add = (key: string, sprite: Sprite, look?: string, facing?: Facing) => {
      const tex = sprite.texture, src = tex?.source?.resource as (CanvasImageSource & { width: number; height: number }) | undefined;
      if (!tex || !src) return;
      const fw = tex.frame.width, fh = tex.frame.height, ax = sprite.anchor.x, ay = sprite.anchor.y;
      const left = sprite.x - ax * fw, top = sprite.y - ay * fh;
      figs.push({ key, look, facing, canvas: src, frame: { x: tex.frame.x, y: tex.frame.y, w: fw, h: fh }, x: left + fw / 2, y: top + fh, visible: sprite.visible });
    };
    add("hero", p.sprite, this.hero(), p.facing);
    this.followers.forEach((f) => add(`f:${f.id}`, f.sprite, f.look, f.facing));
    this.shown.forEach((n, i) => add(`a:${n.a.id}:${i}`, n.sprite, n.a.look, n.a.x * TILE < p.x ? "left" : "right"));
    this.barriers.forEach((b, i) => add(`b:${i}`, b));
    w3.figures(figs, "hero");
    w3.frame(t, dt, { x: p.x + 6, y: p.y + 17 });
    return true;
  }

  /** Back (Edge on Xbox, Android): on the open world (nothing else showing) it opens the menu; anywhere else it is Esc. */
  backOpensMenu(): boolean {
    return this.game.scenes.top === this && !this.fading && !this.joins.showing && !this.company.open && !this.notes.open && !this.menu.open
      && !this.base.open && !this.shop.open && !this.ring.open && !this.namer.open && !this.ended && !this.dialog.open && !this.runner.busy;
  }

  /** Read-only view for tests and debugging. */
  debug() {
    return { three: this.w3 && !this.world.visible ? this.w3.moodNow : null, map: this.map.file.id, x: this.player.x, y: this.player.y, facing: this.player.facing, dialog: this.dialog.text, note: this.dialog.noteShown, choosing: this.dialog.choosing, speaking: this.dialog.speaking, zoom: this.zoom,
      region: this.map.regionAt(...this.feetTile()), stage: String(this.flags.stage ?? ""), objective: this.objective.text, followers: this.followers.map((f) => f.id), seen: this.followers.filter((f) => f.sprite.visible).map((f) => f.id), busy: this.runner.busy || !this.world.renderable, fading: !!this.fading, ended: !!this.ended, hp: this.hp, joining: this.joins.showing };
  }
}

