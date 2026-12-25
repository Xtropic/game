// The battle scene: a stage where every move is animated, timed presses (hits, braces, song notes) are graded,
// and the rules engine (rules.ts) decides the outcome. Flow is written as generator coroutines driven by the
// fixed-step update, so animations, waits and timing windows read top to bottom.
import { GODLEE, PARTNER } from "../edition/edition";
import { CAP, drawCap, type Cap } from "../edition/caps";
import { keyFor, padState } from "../core/input";
import { device } from "../core/device";
import { readable, safe, sofa } from "../ui/safe";
import type { Loadout } from "../gear/weapons";
import { foeTheme, sfx } from "../audio/music";
import { keys as padKeys, openGuide, teach } from "../guide/guideScene";
import { settings } from "../core/settings";
import { buildOf, type Build } from "../art/build";
import { kithBaseline, type Kith } from "../kith/kith";
import { attrsAt, person } from "../cast/attributes";
import { Container, Graphics, Sprite, Text, Texture, type FederatedPointerEvent } from "pixi.js";
import type { Game } from "../core/game";
import type { Scene } from "../core/scene";
import {
  ART_COST, FOCUS_FULL, FORMS, formOf, setDifficulty, previewReaction, PARTNER_MOVES, type Difficulty, transformed, act, acting, alive, createBattle, endRound, foeAct, foeMove, foeQueue, gradePress, intentRead, kithOf, kithsOf, pressesFor, skillsFor, targetsFor, timingOf, unit,
  type BattleDef, type BattleEvent, type BattleState, type Grade, type Rng, type SkillBook, type Unit,
  autoChoice, canRelease, fleeChance, release, tryFlee } from "./rules";
import { flipToFace, paintedHeight, paintedLook } from "./painted";
import { battleBg } from "../world/painted";
import { steady } from "../core/steady";
import { IMPACT_LENGTH, cutInColour, cutInLength, drawCutIn, drawImpact, type CutIn } from "../cutscene/cutin";
import { portraitCut } from "../cutscene/kit";
import {
  CH, CW, HUD_FONT, LOOK_TOP, lookKind, backdrop, barFX, drawLook, dustFX, healFX, intentFX, markerFX, noteFX, projFX, ringFX, setScale, shieldFX,
  slashFX, smokeFX, sparkFX, textFX, withFlash, STATE_LOOK, stateFX, boltFX, flashFX,
} from "./art";

/** The story's hardest fights: the Old Mother, the Broodhouse yard, the palace guards, the gallery. */
const BOSS_FIGHTS = new Set(["thornwick-cistern", "broodhouse-yard", "road-palace", "road-gallery", "mire-guards", "lockside-guards-back", "road-vault"]);

/** After a loss and a retry, each ally starts no lower than this share of their health. */
const RETRY_FLOOR = 0.5;

type PoseName = "idle" | "run" | "lunge" | "brace" | "aim" | "cast" | "guard" | "down" | "cheer";
interface Vis { ox: number; oy: number; kx: number; hop: number; fall: number; flash: number; pose: PoseName; run: number; flee: boolean; out: boolean; fade: number; }
interface Fx { kind: string; x: number; y: number; x2?: number; y2?: number; t: number; dur: number; text?: string; col?: string; big?: boolean; dir?: number; size?: number; proj?: string; }
interface Qte { target: string; lead: number; t: number; mode: "hit" | "brace" | "note"; grade: Grade | null; }
type Co = Generator<number | Qte, void, unknown>;

export type BattleResult = "won" | "lost" | "fled" | "released";
export interface BattleOptions { rng?: Rng; /** A round in a League ring: letting the foes go would lose it. */ ring?: boolean; autoTiming?: boolean; levels?: Record<string, number>; gear?: Record<string, Loadout>; /** Owned kith by unit id: their raised attributes, level and build. */ kith?: Record<string, Kith>; /** What is left of each ally's health from earlier fights (0..1, by unit id). */ health?: Record<string, number>; /** Crafted arts carried (item id -> count); what was thrown comes back in the state's `used`. */ pack?: Record<string, number>; onDone?: (result: BattleResult, s: BattleState) => void; /** A fight the story doesn't need: the party may run, or let much weaker foes go. */ escape?: boolean; /** The Spire verses: the foal song reaches further. */ songBoost?: number; /** God Lee: how far Lee has come with the Light (0 none yet, 1..4; see Spark in rules.ts). */ spark?: number; /** God Lee: Nan's bracelet seals the Light away (no bursts, gadgets only). */ sealed?: boolean; /** God Lee: which cap floats over him as a halo (see edition/caps.ts). */ cap?: string; /** God Lee: a reaction went off (for the Combo Book). */ onReaction?: (name: string) => void; /** God Lee: the hands-on lesson on ordering a critter's move is still to do; called once Lee orders one. */ petCoach?: () => void; /** God Lee: what the lighthouse works add (see edition/hq.ts). */ hq?: { hqGadget: number; hqSight: boolean; hqCalls: number }; }

const readAuto = (): boolean => settings.get("autoTiming");

export class BattleScene implements Scene {
  readonly id = "battle";
  /** The fight's music: chance meetings on the road are lighter, the story's hardest fights get their own. */
  get music(): string { return (GODLEE ? foeTheme(this.def.id) : undefined) ?? (BOSS_FIGHTS.has(this.def.id) ? "boss" : this.opts.escape ? "skirmish" : "battle"); }
  readonly view = new Container();
  private builds: Record<string, Build> = {};
  private game!: Game;
  s: BattleState;
  private rng: Rng;
  autoTiming: boolean;

  // drawing
  private cv = document.createElement("canvas");
  private g = this.cv.getContext("2d")!;
  private bg = document.createElement("canvas");
  private tex: Texture | null = null;
  private stageSprite = new Sprite();
  private sx = 0; private sy = 0; private sw = 1; private sh = 1; private k = 4;
  private shake = 0;
  private time = 0;
  private vis = new Map<string, Vis>();
  private fx: Fx[] = [];
  private banner: { text: string; t: number; good?: boolean } | null = null;

  // flow
  private co: Co | null = null;
  private waitLeft = 0;
  private waitingQte: Qte | null = null;
  private dt = 0;
  qte: Qte | null = null;
  private pressesSeen = 0;
  mode: "busy" | "menu" | "target" | "over" = "busy";
  cursor = 0;
  tcursor = 0;
  private choice: { skill: string; target: string } | null = null;
  /** Auto battle: each ally's move is chosen for them (and timing is automatic). */
  private autoBattle = settings.get("autoBattle");
  private waveWarned = -1;
  private losses = 0;

  // HUD
  private hud = new Container();
  private backFill = new Graphics();
  private sideFill = new Sprite();
  private sideTex: Texture | null = null;
  private panel = new Graphics();
  private cmdTitle = new Text({ text: "", style: { fontFamily: HUD_FONT, fontSize: 18, fill: "#f2e3c4", fontWeight: "700" } });
  private cmdItems: Text[] = [];
  private cmdNote = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 14, fill: "#bfae8e", fontStyle: "italic" } });
  private logText = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 15, fill: "#d8cdb6", wordWrap: true, wordWrapWidth: 300, lineHeight: 21 } });
  private party = new Graphics();
  private partyText: Text[] = [];
  private hint = new Text({ text: "", style: { fontFamily: HUD_FONT, fontSize: 14, fill: "#9a8e78" } });
  /** A wide screen (a TV, a computer): the battlefield fills it, and the moves and the party float over it in small boxes. */
  private wide = false;
  /** Where the stage's corner sits on the canvas, which is the whole screen when it's wide. */
  private ox = 0; private oy = 0;
  private boxes = new Graphics();
  private hudRect = { x: 0, y: 0, w: 0, h: 0 };
  /** How far the fight's words stay in from the sides and the bottom: clear of a TV's cut-off edges on the sofa. */
  private inset = { x: 20, y: 0 };
  private narrow = false;
  private barW = 110;
  /** Touch screens: commands are framed buttons big enough for a thumb, and there are buttons for what keys do. */
  private touchHud = false;
  private cmdBgs: Graphics[] = [];
  private touchBar = new Container();
  /** Where the party's health goes on a touch screen: beside the stage when there's room, else in the panel. */
  private partyAt: { x: number; y: number; w: number } | null = null;

  constructor(private def: BattleDef, private book: SkillBook, private opts: BattleOptions = {}) {
    this.rng = opts.rng ?? Math.random;
    this.autoTiming = opts.autoTiming ?? readAuto();
    this.s = createBattle(def, book, this.rng, opts.levels, opts.gear, opts.kith, opts.health, opts.pack); this.s.songBoost = opts.songBoost; if (opts.hq) Object.assign(this.s, opts.hq); this.light();
    // each fighter's look follows their attributes (cast and owned kith); the rest are drawn as designed
    for (const u of this.s.units) {
      const k = u.kith ? opts.kith?.[u.id] : undefined, start = u.cast ? person(u.cast)?.level : undefined;
      if (k) this.builds[u.id] = buildOf(u.stats!, { level: u.level, rings: k.lull ? 1 : 0, baseline: kithBaseline(k) });
      else if (u.stats && u.cast && start) this.builds[u.id] = buildOf(u.stats, { level: u.level, baseline: attrsAt(u.cast, start) });
    }
  }

  /** God Lee: the Old Light in Lee, if he has it yet. */
  private light(): void {
    const st = this.opts.spark ?? 0; if (st > 0 && this.s.units.some((u) => u.id === "rhea")) this.s.spark = { stage: st, meter: 0, burst: 0, dizzy: false, hero: "rhea", sealed: !!this.opts.sealed };
    if (GODLEE || this.s.spark) setDifficulty(this.s, settings.get("difficulty") as Difficulty);
  }

  enter(game: Game): void {
    this.game = game;
    this.backFill.eventMode = "static"; // also stops taps reaching the map underneath
    this.view.addChild(this.backFill, this.sideFill, this.stageSprite, this.hud);
    this.hud.addChild(this.panel, this.boxes, this.cmdTitle, this.cmdNote, this.logText, this.party, this.hint, this.touchBar);
    this.coachBox.addChild(this.coachBg, this.coachText); this.coachBox.eventMode = "none"; this.coachBox.visible = false; this.view.addChild(this.coachBox);
    this.hint.eventMode = "static"; this.hint.cursor = "pointer"; this.hint.on("pointertap", (e: FederatedPointerEvent) => { if (GODLEE) { if (this.autoBattle) this.toggleAutoBattle(); else if (this.autoTiming) this.toggleAuto(); return; } const lx = e.global.x - this.hint.x; if (lx > this.hint.width / 2) this.toggleAutoBattle(); else this.toggleAuto(); });
    this.stageSprite.eventMode = "static";
    this.stageSprite.on("pointerdown", (e: FederatedPointerEvent) => this.tapStage(e.global.x, e.global.y));
    this.reset();
  }
  exit(): void { this.tex?.destroy(true); for (const c of [this.cv, this.bg]) c.width = c.height = 0; }

  private reset(): void {
    // after a loss the party falls back and binds its wounds: the retry starts as hurt as they came in, but never below half
    const back = Object.fromEntries(Object.entries(this.opts.health ?? {}).map(([k, v]) => [k, Math.max(RETRY_FLOOR, v)]));
    this.s = createBattle(this.def, this.book, this.rng, this.opts.levels, this.opts.gear, this.opts.kith, back, this.opts.pack); this.s.songBoost = this.opts.songBoost; if (this.opts.hq) Object.assign(this.s, this.opts.hq); this.light();
    this.vis.clear(); this.fx = []; this.rescueTip = false;
    for (const u of this.s.units) this.vis.set(u.id, { ox: u.side === "ally" ? -70 : 80, oy: 0, kx: 0, hop: 0, fall: 0, flash: 0, pose: "run", run: 0, flee: false, out: !!u.benched, fade: u.benched ? 0 : 1 }); // a benched Charlee isn't drawn
    this.mode = "busy"; this.choice = null; this.qte = null;
    this.co = this.flow();
  }

  // ---------------- layout ----------------
  resize(w: number, h: number): void {
    this.touchHud = device.touch;
    let hudH = this.touchHud && w > h ? Math.round(Math.max(124, Math.min(170, h * 0.3))) : Math.round(Math.max(150, Math.min(210, h * 0.27)));
    this.inset = sofa() && !this.touchHud ? safe(w, h) : { x: 20, y: 0 };
    if (this.inset.y) hudH += 24; // room for the same rows above the edge
    this.wide = GODLEE && !this.touchHud && w > h * 1.25 && w >= 720; if (this.wide) hudH = 172 + this.inset.y;
    const ah = h - hudH;
    this.sw = Math.min(w, (ah * 16) / 9); this.sh = (this.sw * 9) / 16;
    this.sx = Math.round((w - this.sw) / 2); this.sy = Math.round(Math.max(0, (ah - this.sh) / 2));
    if (h > w * 1.2) { // tall phone: stage near the top, the HUD takes the rest of the screen
      this.sy = Math.round(Math.min(h * (this.touchHud ? 0.06 : 0.12), this.touchHud ? 50 : 90)); hudH = Math.max(hudH, Math.round(h - this.sy - this.sh - 8));
    }
    if (this.wide) { // everybody's feet (128 of the stage's 144 down) stand just above the boxes; up to 16 of its sky goes off the top
      this.sh = Math.min((ah * CH) / (128 - 16), (w * 9) / 16); this.sw = (this.sh * 16) / 9;
      this.sx = Math.round((w - this.sw) / 2); this.sy = Math.round(Math.min(ah - (this.sh * 128) / CH, h - this.sh > 0 ? h - this.sh : 0));
    }
    const res0 = Math.min(2, (window.devicePixelRatio || 1) * (device.zoom || 1));
    const cw = this.wide ? w : this.sw, ch = this.wide ? h : this.sh, res = Math.min(res0, 1800 / cw);
    const pw = Math.round(cw * res), ph = Math.round(ch * res);
    this.cv.width = pw; this.cv.height = ph; this.k = (this.sw * res) / CW; this.ox = this.wide ? this.sx * res : 0; this.oy = this.wide ? this.sy * res : 0;
    battleGround(this.bg, pw, ph, this.def.backdrop);
    this.tex?.destroy(true);
    this.tex = Texture.from(this.cv); this.stageSprite.texture = this.tex;
    this.stageSprite.x = this.wide ? 0 : this.sx; this.stageSprite.y = this.wide ? 0 : this.sy; this.stageSprite.width = cw; this.stageSprite.height = ch;
    this.hudRect = { x: 0, y: h - hudH, w, h: hudH };
    this.backFill.clear().rect(0, 0, w, h).fill({ color: 0x07080d });
    // God Lee on a wide screen: the painting carries on, dimmed, either side of the stage instead of black bars
    this.sideFill.visible = GODLEE && !!battleBg.src && !this.wide && this.sw < w - 4;
    if (this.sideFill.visible) { this.sideTex?.destroy(true); this.sideTex = Texture.from(this.bg); this.sideFill.texture = this.sideTex; const s = Math.max(w / pw, (h - hudH) / ph); this.sideFill.scale.set(s); this.sideFill.x = (w - pw * s) / 2; this.sideFill.y = this.sy + this.sh / 2 - (ph * s) / 2; this.sideFill.alpha = 0.45; }
    this.layoutHud(); this.coachShown = "\u0000"; // lay the prompt out again for the new size
  }

  private layoutHud(): void {
    const { x, y, w, h } = this.hudRect;
    this.panel.visible = !this.wide; this.boxes.visible = this.wide;
    this.panel.clear().rect(x, y, w, h).fill({ color: 0x110d0b }).moveTo(x, y + 0.5).lineTo(x + w, y + 0.5).stroke({ color: 0x6b5236, width: 2 });
    const narrow = w < 720;
    this.narrow = narrow;
    const col1 = Math.max(220, Math.min(340, w * 0.34)), col3 = Math.max(170, Math.min(280, w * 0.3));
    this.cmdTitle.x = x + this.inset.x; this.cmdTitle.y = y + 12;
    this.cmdNote.x = x + this.inset.x; this.cmdNote.y = y + h - (narrow ? 58 : 28) - Math.max(0, this.inset.y - 8); this.cmdNote.style.wordWrap = true; this.cmdNote.style.wordWrapWidth = narrow ? w - 40 : col1 + 260;
    this.logText.visible = !narrow;
    this.logText.x = x + col1 + 24; this.logText.y = y + 14; this.logText.style.wordWrapWidth = Math.max(120, w - col1 - col3 - 60);
    this.party.x = narrow ? x + Math.round(w * 0.5) : x + w - col3 - this.inset.x; this.party.y = y + (narrow ? 44 : 14);
    this.barW = narrow ? Math.max(50, Math.min(110, w * 0.5 - 100)) : 110;
    this.hint.style.fontSize = readable(14); this.cmdNote.style.fontSize = readable(this.cmdNote.style.fontSize as number); this.hint.x = x + w - this.inset.x; this.hint.y = y + h - 24 - Math.max(0, this.inset.y - 4); this.hint.anchor.set(1, 0);
    if (this.wide) { this.barW = 130; this.logText.style.lineHeight = 21; this.cmdNote.visible = false; this.hint.anchor.set(0, 0); this.hint.x = Math.max(20, this.inset.x); this.hint.y = Math.max(8, this.inset.y) + 26; } else this.cmdNote.visible = true;
    this.partyAt = null;
    if (this.touchHud) {
      this.logText.visible = false;
      const gutter = this.sx - 8, tall = this.game.height > this.game.width * 1.2;
      if (!tall && gutter >= 150) this.partyAt = { x: this.sx + this.sw + 10, y: 12, w: Math.min(220, gutter - 4) }; // beside the stage, right
      this.cmdNote.style.wordWrapWidth = w - 40;
    }
  }

  // ---------------- positions ----------------
  private pos(u: Unit): [number, number] { const v = this.vis.get(u.id)!; return [u.at[0] + v.ox + v.kx, u.at[1] + v.oy - v.hop]; }
  private top(u: Unit): number { const f = this.vform(u.id); return this.pos(u)[1] - (paintedHeight(lookKind(paintedLook(u.look, u.species) ?? "")) ?? LOOK_TOP[lookKind(u.look)] ?? 40) - (f === 4 ? 30 : f === 3 ? 16 : f === 2 ? 8 : 0); } // God Lee floats with a halo: markers go above it
  private dirOf(u: Unit): number { return u.side === "ally" ? 1 : -1; }

  // ---------------- coroutines ----------------
  private *frames(dur: number, step: (p: number) => void): Co {
    let e = 0; step(0);
    while (e < dur) { yield 0; e += this.dt; step(Math.min(1, e / dur)); }
  }
  private *moveTo(id: string, tx: number, ty: number, dur: number, hop = 0): Co {
    const u = unit(this.s, id), v = this.vis.get(id)!, fx0 = v.ox, fy0 = v.oy, gx = tx - u.at[0], gy = ty - u.at[1];
    v.pose = "run"; const ease = (p: number) => (p < 0.5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2);
    yield* this.frames(dur, (p) => { const e = ease(p); v.ox = fx0 + (gx - fx0) * e; v.oy = fy0 + (gy - fy0) * e; v.hop = hop ? Math.sin(p * Math.PI) * hop : 0; });
    v.hop = 0;
  }
  private *goHome(id: string): Co { const u = unit(this.s, id); yield* this.moveTo(id, u.at[0], u.at[1], 0.34); const v = this.vis.get(id)!; if (alive(u)) v.pose = "idle"; }
  /** Opens a timing ring on the target; resumes at the moment of impact with the grade. */
  private *timed(target: string, lead: number, mode: Qte["mode"]): Generator<number | Qte, Grade, unknown> {
    const q: Qte = { target, lead, t: 0, mode, grade: null };
    this.qte = q; yield q; this.qte = null;
    const g = q.grade ?? "none";
    const u = unit(this.s, target), [x] = this.pos(u), label = { perfect: mode === "brace" ? "Perfect brace!" : "Perfect!", good: mode === "brace" ? "Braced" : "Good", early: "Too early", late: "Late", none: "" }[g];
    if (label) this.fx = this.fx.filter((o) => !(o.kind === "grade" && o.x === x && o.y === this.top(u) - 4 && o.dur === 0.9)); // one grade word at a time
    if (label) this.addFx({ kind: "grade", x, y: this.top(u) - 4, dur: 0.9, text: label, col: g === "perfect" || g === "good" ? "#ffe39a" : "#c8b8a8", size: 6.5 });
    return g;
  }
  /** Big centred banners (BURST!, reactions, NERVE BROKEN) queue one after another, never two at once; a small note rides with the banner it belongs to. */
  private sparkLbl: Text | null = null;
  /** The form Lee is drawn in: the state may already have moved on (a one-blast Burst ends inside act()), so the change holds on screen while it plays. */
  private formHold: { id: string; f: number; until: number } | null = null;
  private vform(id: string): number { const h = this.formHold; return h && h.id === id && this.time < h.until ? h.f : formOf(this.s, id); }
  private addFx(f: Omit<Fx, "t">): void {
    let t = 0;
    const big = (o: { kind: string; size?: number }) => o.kind === "grade" && (o.size ?? 6) >= 7.5;
    if (big(f)) { // every big word (move names, combos, BURST!, reactions, ready banners) waits its turn: one at a time
      for (const o of this.fx) if (big(o)) t = Math.min(t, -(o.dur - o.t) * 0.92);
    } else if (f.kind === "grade" && f.x === CW / 2) {
      const live = this.fx.filter((o) => o.kind === "grade" && o.x === CW / 2), last = live[live.length - 1];
      if (last) t = Math.min(0, last.t);
    }
    this.fx.push({ ...f, t });
  }
  private bigBanner(): boolean { return this.fx.some((o) => o.kind === "grade" && o.x === CW / 2 && o.t >= 0 && (o.size ?? 6) > 6); }

  private *flow(): Co {
    // everyone runs onto the stage
    yield* this.frames(0.7, (p) => { const e = 1 - (1 - p) * (1 - p); for (const u of this.s.units) { const v = this.vis.get(u.id)!; v.ox = (u.side === "ally" ? -70 : 80) * (1 - e); } });
    for (const v of this.vis.values()) v.pose = "idle";
    this.say(this.s.def.name, false);
    for (;;) {
      if (this.s.phase === "ally") {
        const u = acting(this.s)!;
        if (this.waveWarned !== this.s.round && this.s.units.some((f) => f.side === "foe" && f.intent?.skill === "gl.greywave")) {
          this.waveWarned = this.s.round; sfx.hit();
          this.addFx({ kind: "grade", x: CW / 2, y: 22, text: "THE GREY GATHERS!", col: "#c8c8e8", dur: 2, size: 12 });
          this.addFx({ kind: "grade", x: CW / 2, y: 31, text: "Umbrax will hit Lee hard this round. Brace, or knock him off balance!", col: "#f2e3c4", dur: 2.4, size: 5 });
        }
        this.say(`${u.name}'s turn`, true);
        if (this.s.spark) { const gs = this.groups(u), li = gs.findIndex((g) => g.name === "Light"); if (li >= 0 && gs[li].ks.some((k) => k === "god.blast" || k === "god.rise" || k === "god.wave" || k === "god.spectrum") && this.s.spark.hero === u.id) { if (this.group !== li) this.cursor = 0; this.group = li; } }
        this.mode = "menu"; this.cursor = Math.min(this.cursor, this.cmds(u).length - 1); this.choice = null;
        let waited = 0;
        while (!this.choice) { if (this.autoBattle && (waited += this.dt) > 0.35) this.choice = autoChoice(this.s, this.book, u); yield 0; }
        this.mode = "busy";
        const c = this.choice as { skill: string; target: string }; this.coached(c.skill);
        if (c.skill === "run" || c.skill === "release") { if (yield* this.leave(c.skill)) return; continue; }
        yield* this.allyMove(u, c.skill, c.target);
      } else if (this.s.phase === "foe") {
        this.say(this.s.firstStrike ? "They move first" : "Their move", false);
        yield 0.35;
        for (const f of foeQueue(this.s).slice()) {
          if (this.s.phase !== "foe") break;
          if (!alive(f)) continue;
          yield* this.foeMove(f);
          yield 0.18;
        }
        if (this.s.phase === "foe") {
          endRound(this.s, this.book, this.rng);
          const back = this.s.units.filter((u) => alive(u) && (this.vis.get(u.id)!.ox !== 0 || this.vis.get(u.id)!.oy !== 0));
          for (const u of back) this.co2.push(this.goHome(u.id));
          yield 0.36;
        }
      } else {
        yield* this.finish();
        return;
      }
    }
  }
  /** Running, or letting the foes go. True when the fight is over. */
  private *leave(how: "run" | "release"): Generator<number | Qte, boolean, unknown> {
    if (how === "release") {
      for (const id of release(this.s)) { const u = unit(this.s, id); this.vis.get(id)!.flee = true; this.co2.push(this.moveTo(id, u.at[0] + 160, u.at[1], 1.1)); }
      this.say("You let them go", true); yield 1.2;
    } else {
      if (!tryFlee(this.s, this.rng)) { this.say("No way out!", false); yield 0.6; return false; }
      for (const u of this.s.units) if (u.side === "ally" && alive(u)) { this.vis.get(u.id)!.pose = "run"; this.co2.push(this.moveTo(u.id, u.at[0] - 150, u.at[1], 0.8)); }
      this.say("You get away", false); yield 1;
    }
    this.mode = "over";
    return true;
  }

  /** What the acting ally can choose: their skills, then Run and Let them go in fights the story doesn't need. */
  private cmds(u: Unit): string[] {
    let ks = skillsFor(this.s, u, this.book);
    if (this.s.spark) { // God Lee: moves come in groups (Moves, Team, Items, Light...); left and right switch group
      const gs = this.groups(u); if (!gs.length) return ks;
      if (this.group >= gs.length) this.group = 0;
      ks = gs[this.group].ks;
    }
    if (!this.opts.escape) return ks;
    return [...ks, "run", ...(canRelease(this.s) && !(GODLEE && this.opts.ring) ? ["release"] : [])];
  }
  /** God Lee's move groups that have something in them right now. */
  private group = 0;
  private groups(u: Unit): { name: string; ks: string[] }[] {
    const all = skillsFor(this.s, u, this.book), kindOf = (k: string) => this.book[k]?.kind;
    if (GODLEE && u.species && !u.bonded) { const items = all.filter((k) => this.s.pack[k] !== undefined && kindOf(k) === "heal"); return [{ name: "Moves", ks: all.filter((k) => !items.includes(k)) }, { name: "Items", ks: items }].filter((g) => g.ks.length); } // a critter's moves stay together
    const pets = all.filter((k) => k.startsWith("pet.")), petName = kithsOf(this.s, u).find((x) => x.species && x.id !== "ash")?.name ?? "Critter"; // the owner's critter's own moves
    all.splice(0, all.length, ...all.filter((k) => !pets.includes(k)));
    const light = all.filter((k) => k.startsWith("god.") || kindOf(k) === "finisher");
    const charlee = all.filter((k) => !light.includes(k) && (PARTNER_MOVES.includes(k) || kindOf(k) === "call" || kindOf(k) === "art" || kindOf(k) === "song"));
    const gadgets = all.filter((k) => !light.includes(k) && !charlee.includes(k) && (kindOf(k) === "ranged" || kindOf(k) === "craft" || kindOf(k) === "stun"));
    const council = all.filter((k) => kindOf(k) === "council");
    const items = all.filter((k) => !council.includes(k) && this.s.pack[k] !== undefined && kindOf(k) === "heal"); // salves and bandages from the pack
    const attack = all.filter((k) => !light.includes(k) && !charlee.includes(k) && !gadgets.includes(k) && !council.includes(k) && !items.includes(k));
    if (GODLEE) { const pots = gadgets.filter((k) => kindOf(k) === "craft"); items.push(...pots); attack.push(...gadgets.filter((k) => !pots.includes(k))); gadgets.length = 0; } // the few he picked fit on one page (edition/moves.ts); things thrown from the pack are Items
    return [{ name: GODLEE ? "Moves" : "Attack", ks: attack }, { name: "Gadgets", ks: gadgets }, { name: GODLEE ? "Team" : "Charlee", ks: charlee }, { name: "Council", ks: council }, { name: "Items", ks: items }, { name: "Light", ks: light }, { name: petName, ks: pets }].filter((g) => g.ks.length);
  }
  /** A move with nobody to use it on (a whistle with no critters about): greyed out, and it says so instead of asking who. */
  private idle(u: Unit, k: string): boolean { return !this.isCmd(k) && !targetsFor(this.s, this.book, u, k).length; }
  private aim(u: Unit, k: string): void {
    if (this.idle(u, k)) { this.mode = "menu"; sfx.bump(); return; }
    this.mode = "target"; this.tcursor = Math.max(0, targetsFor(this.s, this.book, u, k).findIndex((t) => t.side !== u.side));
  }
  private entry(k: string): { name: string; note: string; kind?: string } {
    if (k === "run") return { name: "Run", note: `Try to get away (about ${Math.round(fleeChance(this.s) * 100)}% chance). If it fails, they get a free turn.` };
    if (k === "release") return { name: "Let them go", note: "They're no match for you. Stand aside and let them leave. No fight, and nothing learned from it." };
    if (GODLEE && this.s.pack[k] !== undefined && this.book[k]?.kind === "heal") return { ...this.book[k], name: `${this.book[k].name} (${this.s.pack[k]} left)` };
    return this.book[k];
  }
  private isCmd(k: string): boolean { return k === "run" || k === "release"; }

  /** Side coroutines that run alongside the main flow (e.g. everyone walking home at once). */
  private co2: Co[] = [];

  /** The change itself: a white flash, the gold painting, its name in big letters, a held beat. */
  private *transformNow(id: string, f: number): Co {
        const r = unit(this.s, id), [x, y] = this.pos(r); this.shake = 6; sfx.heal(); this.addFx({ kind: "flash", x: 0, y: 0, col: "#fff8e0", dur: 0.6 });
        this.formHold = { id, f, until: this.time + 4 }; // the gold Lee shows before the blast and through it
        this.addFx({ kind: "grade", x: CW / 2, y: 22, text: `${FORMS[f]?.name || "GOD LEE"}!`, col: "#ffe680", dur: 2.2, size: 14 }); this.addFx({ kind: "heal", x, y, dur: 1.2 });
        yield 1.2;
  }

  /** Whether Lee has anyone to make a team move with: his own critter, or Charlee once he has run in. */
  private teamOn(): boolean { const hero = this.s.spark?.hero ?? "rhea"; return this.charleeIn() || this.s.units.some((x) => x.bonded === hero && x.species && x.id !== "ash" && !x.gone); }
  /** Whether Charlee is in this fight (he runs in only when Lee is in trouble). */
  private charleeIn(): boolean { const c = this.s.units.find((x) => x.id === "ash"); return !!c && !c.benched && !c.gone; }
  /** Whether Lee still has a wild critter to calm here (the whistle tip is the only one until he has). */
  private calming(): boolean { const lee = this.s.units.find((x) => x.id === (this.s.spark?.hero ?? "rhea")); return GODLEE && !!lee && skillsFor(this.s, lee, this.book).includes("gl.whistle") && this.s.units.some((x) => x.side === "foe" && x.species) && !this.s.units.some((x) => x.calmed); }
  /** The hands-on lesson the first time Lee (or a friend) has an equipped critter in a fight: order its move. */
  private petTip(u: Unit | null | undefined): string | undefined {
    if (!GODLEE || !this.opts.petCoach || !u || this.mode !== "menu") return undefined;
    const pet = kithsOf(this.s, u).find((x) => x.species && x.id !== "ash"); if (!pet || this.coachLine() || this.calming()) return undefined; // one tip at a time: the boxed one, and the whistle lesson, go first
    const onPet = this.groups(u)[this.group]?.name === pet.name;
    return onPet ? `Try it: pick one of ${pet.name}'s moves and press ${keyFor("confirm")}. ${pet.name} makes it, much harder than when it joins in by itself.` : `Try it: press Right until the ${pet.name} tab, to order ${pet.name}'s own moves!`;
  }
  private *allyMove(owner: Unit, k: string, tid: string): Co {
    if (k.startsWith("pet.") && this.opts.petCoach) { this.opts.petCoach(); this.opts.petCoach = undefined; this.addFx({ kind: "grade", x: CW / 2, y: 22, text: "You've got it!", col: "#fff4b0", dur: 1.6, size: 8 }); }
    // an ordered critter move: the critter runs out and makes it, though the turn is its owner's
    const u = (k.startsWith("pet.") ? kithsOf(this.s, owner).find((x) => x.species && x.id !== "ash" && x.skills.includes(k.slice(4))) : undefined) ?? owner;
    const sk = this.book[k], t = unit(this.s, tid), dir = this.dirOf(u), v = this.vis.get(u.id)!;
    const run = (grades: Grade[]) => this.play(act(this.s, this.book, owner.id, k, tid, grades, this.rng));
    const sp = this.s.spark;
    if (sp && sp.hero === u.id && k.startsWith("god.") && sp.stage < 4 && sp.burst === 0) yield* this.transformNow(u.id, Math.max(1, sp.stage)); // he changes first, then he strikes
    if (sk.kind === "melee" && sk.hits && sk.hits > 1) {
      // a combo string: a beat per hit, each one only if the last was in time
      const [tx, ty] = this.pos(t);
      yield* this.moveTo(u.id, tx - dir * 17, ty + 1, 0.3);
      const grades: Grade[] = [];
      for (let i = 0; i < sk.hits; i++) {
        v.pose = i % 2 ? "cast" : "lunge";
        const g = yield* this.timed(tid, i === 0 ? 0.46 : 0.32, "hit"); grades.push(g);
        const [hx, hy] = this.pos(t), good = g === "perfect" || g === "good";
        this.addFx({ kind: "slash", x: hx, y: hy - i * 3, dir: i % 2 ? -dir : dir, dur: 0.24, big: g === "perfect" });
        this.addFx({ kind: "spark", x: hx, y: hy - 16 - i * 3, dur: 0.25, big: g === "perfect" });
        if (i < sk.hits - 1) this.addFx({ kind: "grade", x: hx, y: this.top(t) - 10 - i * 7, text: good ? `${i + 1} HIT${i ? "S" : ""}!` : "Combo dropped", col: good ? "#ffe39a" : "#c8b8a8", dur: 0.7, size: good ? 6 + i : 5.5 });
        sfx.hit(); this.vis.get(tid)!.kx = dir * 5;
        if (g === "perfect") { this.shake = 2.5; yield 0.06; }
        if (!good) break;
      }
      if (sk.apply === "airborne") { this.vis.get(tid)!.kx = 0; }
      yield* run(grades);
      yield 0.26; yield* this.goHome(u.id);
    } else if (sk.kind === "melee" || sk.kind === "pounce") {
      const [tx, ty] = this.pos(t);
      yield* this.moveTo(u.id, tx - dir * 17, ty + 1, 0.38);
      v.pose = "lunge";
      const g = yield* this.timed(tid, 0.46, "hit");
      const [hx, hy] = this.pos(t);
      this.addFx({ kind: "slash", x: hx, y: hy, dir, dur: 0.28, big: g === "perfect" });
      if (g === "perfect") yield 0.09;
      yield* run([g]);
      yield 0.26; yield* this.goHome(u.id);
    } else if (sk.kind === "ranged") {
      v.pose = "aim"; yield 0.24;
      const [ax, ay] = this.pos(u), [tx, ty] = this.pos(t);
      this.addFx({ kind: "proj", proj: sk.proj ?? "stone", x: ax + dir * 6, y: ay - 30, x2: tx, y2: ty - 22, dur: 0.5 });
      const g = yield* this.timed(tid, 0.5, "hit");
      if (g === "perfect") yield 0.09;
      yield* run([g]);
      v.pose = "idle"; yield 0.26;
    } else if (sk.kind === "stun") {
      v.pose = "aim"; yield 0.2;
      const [ax, ay] = this.pos(u), [tx, ty] = this.pos(t);
      this.addFx({ kind: "proj", proj: "pot", x: ax, y: ay - 30, x2: tx, y2: ty - 14, dur: 0.52 });
      yield 0.52;
      this.addFx({ kind: "smoke", x: tx, y: ty, dur: 1.3 });
      yield* run([]); v.pose = "idle"; yield 0.45;
    } else if (sk.kind === "council") { // God Lee: a council member answers the lighthouse signal
      v.pose = "cast"; this.banner = { text: `COUNCIL CALL: ${sk.name.toUpperCase()}!`, t: 0, good: true };
      const [ax, ay] = this.pos(u); this.addFx({ kind: "ring", x: ax, y: ay, dur: 0.6 }); yield 0.6;
      if (!sk.ally) { const [tx, ty] = this.pos(t); this.addFx({ kind: "spark", x: tx, y: ty - 10, dur: 0.8, big: true }); }
      yield* run([]); yield 0.6; v.pose = "idle";
    } else if (sk.kind === "heal") {
      v.pose = "cast"; const [ax, ay] = this.pos(u); this.addFx({ kind: "ring", x: ax, y: ay, dur: 0.6 }); yield 0.32;
      yield* run([]); yield 0.5; v.pose = "idle";
    } else if (sk.kind === "guard") {
      const [tx, ty] = this.pos(t); yield* this.moveTo(u.id, tx + dir * 18, ty + 2, 0.38);
      yield* run([]); v.pose = "guard"; yield 0.42;
    } else if (sk.kind === "song") {
      v.pose = "cast"; const grades: Grade[] = [];
      for (let i = 0; i < 3; i++) {
        const g = yield* this.timed(tid, i === 0 ? 0.56 : 0.42, "note"); grades.push(g);
        const [x, y] = this.pos(u), [tx, ty] = this.pos(t); this.addFx({ kind: "note", x: x + 5, y: y - 46, x2: tx, y2: ty - 24, dur: 0.9 });
      }
      v.pose = "idle";
      yield* run(grades); yield 0.5;
    } else if (sk.kind === "finisher" || sk.kind === "craft") {
      // a moment of stillness, a flash of the move's name, then the blow or the throw
      if (sk.kind === "finisher") { const [tx0, ty0] = this.pos(t), [ux0] = this.pos(u); this.look((ux0 + tx0) / 2, ty0 - 18, 1.3); yield* this.cutIn(u, k); }
      const [ux, uy] = this.pos(u);
      v.pose = sk.kind === "craft" || sk.proj ? "aim" : "cast";
      this.addFx({ kind: "ring", x: ux, y: uy, dur: 0.5 });
      this.addFx({ kind: "grade", x: ux, y: this.top(u) - 16, text: sk.name, col: "#ffd890", dur: 1, size: 7.5 });
      yield 0.34;
      if (sk.kind === "craft" || sk.proj) {
        const [tx, ty] = this.pos(t);
        this.addFx({ kind: "proj", proj: sk.proj ?? "pot", x: ux + dir * 6, y: uy - 30, x2: tx, y2: ty - 18, dur: 0.5 });
        const g = yield* this.timed(tid, 0.5, "hit");
        if (sk.kind === "craft" && sk.proj === "pot") this.addFx({ kind: sk.stun ? "smoke" : "spark", x: tx, y: ty - 10, dur: 0.8, big: true });
        if (sk.kind === "finisher") yield* this.punch(tx, ty - 18, cutInColour(k));
        yield* run([g]); v.pose = "idle"; yield 0.4; this.look(CW / 2, CH / 2, 1);
      } else {
        const [tx, ty] = this.pos(t);
        yield* this.moveTo(u.id, tx - dir * 17, ty + 1, 0.28);
        v.pose = "lunge";
        const g = yield* this.timed(tid, 0.42, "hit");
        const [hx, hy] = this.pos(t); this.addFx({ kind: "slash", x: hx, y: hy, dir, dur: 0.32, big: true });
        yield* this.punch(hx, hy - 18, cutInColour(k));
        if (g === "perfect") yield 0.12;
        yield* run([g]); yield 0.3; this.look(CW / 2, CH / 2, 1); yield* this.goHome(u.id);
      }
    } else if (sk.kind === "art") {
      const kin = kithOf(this.s, u)!;
      { const [tx0, ty0] = this.pos(t); this.look(tx0 - 14, ty0 - 16, 1.3); yield* this.cutIn(u, k); }
      v.pose = "cast"; const [ux, uy] = this.pos(u); this.addFx({ kind: "note", x: ux + 5, y: uy - 46, x2: this.pos(kin)[0], y2: this.pos(kin)[1] - 24, dur: 0.7 });
      this.addFx({ kind: "grade", x: ux, y: this.top(u) - 16, text: sk.name, col: "#ffd890", dur: 1, size: 7.5 });
      yield 0.38; v.pose = "idle";
      const [fx0, fy0] = this.pos(t); yield* this.moveTo(kin.id, fx0 - 30, fy0 + 4, 0.34);
      const g = yield* this.timed(tid, 0.42, "hit");
      { const [hx, hy] = this.pos(t); yield* this.punch(hx, hy - 14, cutInColour(k)); }
      this.charging = kin.id;
      yield* run([g]);
      this.charging = null;
      yield 0.3; this.look(CW / 2, CH / 2, 1); yield* this.goHome(kin.id);
    } else if (sk.kind === "partner") {
      const kin = kithOf(this.s, u)!;
      v.pose = "cheer"; const [ux] = this.pos(u); this.addFx({ kind: "grade", x: ux, y: this.top(u) - 6, text: "Charlee!", col: "#ffd890", dur: 0.9, size: 8 });
      yield 0.3; v.pose = "idle";
      const [fx0, fy0] = this.pos(t); yield* this.moveTo(kin.id, fx0 - 26, fy0 + 4, 0.34);
      if (k === "ch.glide") { const [hx, hy] = this.pos(t); yield* this.punch(hx, hy - 14, "#ffe39a"); }
      this.charging = kin.id; yield* run(["good"]); this.charging = null;
      yield 0.3; yield* this.goHome(kin.id);
    } else if (sk.kind === "call") {
      const kin = kithOf(this.s, u)!, first = targetsFor(this.s, this.book, u, "call")[0];
      { const [tx0, ty0] = this.pos(first); this.look(tx0 - 14, ty0 - 16, 1.25); yield* this.cutIn(u, k); }
      v.pose = "cast"; const [ux, uy] = this.pos(u); this.addFx({ kind: "note", x: ux + 5, y: uy - 46, x2: this.pos(kin)[0], y2: this.pos(kin)[1] - 24, dur: 0.7 });
      this.addFx({ kind: "grade", x: ux, y: this.top(u) - 6, text: `${PARTNER}!`, col: "#ffd890", dur: 0.9, size: 8 });
      yield 0.38; v.pose = "idle";
      const [fx0, fy0] = this.pos(first); yield* this.moveTo(kin.id, fx0 - 30, fy0 + 4, 0.36);
      const g = yield* this.timed(first.id, 0.42, "hit");
      { const [hx, hy] = this.pos(first); yield* this.punch(hx, hy - 14, cutInColour("call")); }
      this.charging = kin.id;
      yield* run([g]);
      this.charging = null;
      yield 0.3; this.look(CW / 2, CH / 2, 1); yield* this.goHome(kin.id);
    }
  }
  private charging: string | null = null;

  // ---------------- cut-ins, impact frames and the camera ----------------
  private cut: { c: CutIn; t: number } | null = null;
  private impact: { x: number; y: number; t: number; col: string } | null = null;
  private cutsUsed = new Set<string>();
  private cam = { x: CW / 2, y: CH / 2, z: 1 };
  private camGoal = { x: CW / 2, y: CH / 2, z: 1 };
  private static cutInsOn(): boolean { return settings.get("moveCutIns") && !(navigator.webdriver && !location.search.includes("cut")); }
  /** The fight holds its breath: the fighter's face (or their kith) and the move's name tear across the stage. */
  private *cutIn(u: Unit, k: string): Co {
    if (!BattleScene.cutInsOn()) return;
    const sk = this.book[k], key = `${u.id}|${k}`, full = !this.cutsUsed.has(key) && !this.autoBattle;
    this.cutsUsed.add(key);
    const kin = sk.kind === "art" || sk.kind === "call" ? kithOf(this.s, u) : undefined;
    const face = !kin && u.cast && portraitCut(u.cast) ? u.cast : undefined;
    const fig = kin ? paintedLook(kin.look, kin.species) ?? kin.look : face ? undefined : paintedLook(u.look, u.species) ?? u.look;
    const c: CutIn = { face, fig, name: k === "call" ? `${kin?.name ?? PARTNER}!` : sk.name, by: kin ? `${u.name} and ${kin.name}` : u.name, col: cutInColour(k), dir: u.side === "ally" ? 1 : -1, full };
    this.cut = { c, t: 0 };
    sfx.swing(); if (full) setTimeout(() => sfx.door(), 90);
    while (this.cut && this.cut.t < cutInLength(c)) yield 0;
    this.cut = null;
  }
  /** Leans the camera in on a point (stage units); z 1 is the whole stage. */
  private look(x: number, y: number, z: number): void { this.camGoal = { x, y, z: BattleScene.cutInsOn() ? z : 1 }; }
  /** The blow lands: a beat of ink, the burst, the stage shaking, and a hair of stillness. */
  private *punch(x: number, y: number, col: string): Co {
    if (!BattleScene.cutInsOn()) return;
    this.impact = { x, y, t: 0, col }; this.shake = 5; sfx.hit();
    yield 0.09;
  }

  private *foeMove(f: Unit): Co {
    const mv = foeMove(this.s, this.book, f.id, this.rng), v = this.vis.get(f.id)!, dir = this.dirOf(f);
    if (mv === "stunned") {
      const [x] = this.pos(f); this.addFx({ kind: "grade", x, y: this.top(f) - 4, text: "Blinded: loses its move", col: "#c8b8a8", dur: 1, size: 6 });
      v.pose = "brace"; yield* this.play(foeAct(this.s, this.book, f.id, "none", this.rng)); yield 0.65; v.pose = "idle"; return;
    }
    if (!mv) return;
    const sk = this.book[mv.skill], t = unit(this.s, mv.target);
    const run = (g: Grade) => this.play(foeAct(this.s, this.book, f.id, g, this.rng));
    if (sk.kind === "melee" || sk.kind === "pounce") {
      const [tx, ty] = this.pos(t);
      yield* this.moveTo(f.id, tx - dir * 22, ty + 1, sk.kind === "pounce" ? 0.44 : 0.38, sk.kind === "pounce" ? 20 : 0);
      v.pose = "lunge";
      const g = yield* this.timed(t.id, 0.52, "brace");
      const [hx, hy] = this.pos(t); this.addFx({ kind: "slash", x: hx, y: hy, dir, dur: 0.28 });
      yield* run(g); f.intent = null;
      yield 0.26; if (alive(f)) yield* this.goHome(f.id);
    } else if (sk.kind === "ranged") {
      v.pose = "aim"; yield 0.24;
      const [ax, ay] = this.pos(f), [tx, ty] = this.pos(t);
      this.addFx({ kind: "proj", proj: sk.proj ?? "stone", x: ax + dir * 6, y: ay - 30, x2: tx, y2: ty - 22, dur: 0.56 });
      const g = yield* this.timed(t.id, 0.56, "brace");
      yield* run(g); v.pose = "idle"; yield 0.26;
    } else { yield* run("none"); }
  }

  /** Shows what the rules decided: numbers, flashes, knockback, falls, follow-ups, routs. */
  private *play(ev: BattleEvent[]): Co {
    for (const e of ev) {
      if (e.t === "hit") {
        const t = unit(this.s, e.target), by = unit(this.s, e.by), tv = this.vis.get(t.id)!;
        if (this.charging === by.id) { const [tx, ty] = this.pos(t); yield* this.moveTo(by.id, tx - 14, ty + 2, 0.15); this.vis.get(by.id)!.pose = "lunge"; this.addFx({ kind: "slash", x: tx, y: ty, dir: 1, dur: 0.28 }); }
        if (e.redirected) { const [cx] = this.pos(t); this.addFx({ kind: "shield", x: cx, y: this.pos(t)[1], dur: 0.5 }); this.addFx({ kind: "grade", x: cx, y: this.top(t) - 2, text: e.redirected === "cover" ? "Cover" : "Guard", col: "#a8d8ff", dur: 0.9, size: 6 }); }
        const [x, y] = this.pos(t);
        this.addFx({ kind: "num", x, y: this.top(t) + 8, text: String(e.amt), col: t.side === "ally" ? "#ff9a7a" : "#fff2c8", dur: 1, big: e.amt >= 12 });
        e.tags.forEach((tg, i) => this.addFx({ kind: "grade", x, y: this.top(t) - 2 - i * 6.5, text: tg, col: "#ffe39a", dur: 1, size: 5.5 }));
        this.addFx({ kind: "spark", x, y: y - 16, dur: 0.3, big: e.amt >= 12 });
        tv.flash = 1; tv.kx = this.dirOf(t) * -6; sfx.hit();
        this.shake = Math.min(3, 0.8 + e.amt * 0.12);
        yield 0.12;
      } else if (e.t === "dodge") {
        const t = unit(this.s, e.target), by = unit(this.s, e.by), tv = this.vis.get(t.id)!, [x] = this.pos(t);
        if (this.charging === by.id) { const [tx, ty] = this.pos(t); yield* this.moveTo(by.id, tx - 14, ty + 2, 0.15); this.vis.get(by.id)!.pose = "lunge"; }
        this.addFx({ kind: "grade", x, y: this.top(t) + 4, text: "Dodged", col: "#c8f0ff", dur: 1, size: 6 });
        this.co2.push(this.frames(0.3, (p) => { tv.kx = Math.sin(p * Math.PI) * this.dirOf(t) * -9; }));
        yield 0.12;
      } else if (e.t === "follow") {
        const kin = unit(this.s, e.by), t = unit(this.s, e.target), [tx, ty] = this.pos(t);
        yield* this.moveTo(kin.id, tx - 26, ty + 10, 0.3); this.vis.get(kin.id)!.pose = "lunge"; yield 0.14;
        this.co2.push((function* (self: BattleScene) { yield 0.35; yield* self.goHome(kin.id); })(this));
      } else if (e.t === "down") {
        // the fallen drop; beaten foes then fade from the field, allies stay down where they fell
        const v = this.vis.get(e.id)!, foe = unit(this.s, e.id).side === "foe"; v.pose = "down";
        this.co2.push((function* (self: BattleScene): Co { yield* self.frames(0.38, (p) => { v.fall = p; }); if (!foe) return; yield 0.35; yield* self.frames(0.6, (p) => { v.fade = 1 - p; }); v.out = true; })(this));
      } else if (e.t === "rescue") { // Charlee runs in from the side to save Lee
        this.saving = true;
        const v = this.vis.get(e.id)!; v.out = false; v.fade = 1; v.ox = -120; v.pose = "run"; sfx.heal(); // a short bell: the recruit fanfare lasts six seconds, too long in a fight
        this.banner = { text: `${PARTNER.toUpperCase()} TO THE RESCUE!`, t: 0, good: true };
        if (GODLEE && !this.game.flags["coach.rescue"]) { this.rescueTip = true; this.coachOffered.add("rescue"); } // first time: say what just happened
        yield* this.moveTo(e.id, unit(this.s, e.id).at[0], unit(this.s, e.id).at[1], 0.5); v.pose = "brace"; yield 0.45; // in front of Lee long enough to be seen
        const foe = this.s.units.find((x) => x.id === e.foe); if (foe && alive(foe)) { const [fx, fy] = this.pos(foe); yield* this.moveTo(e.id, fx - 26, fy + 6, 0.35); v.pose = "lunge"; }
      } else if (e.t === "bolt") {
        this.saving = false;
        const u = unit(this.s, e.id), v = this.vis.get(e.id)!; v.flee = true; this.co2.push(this.moveTo(u.id, u.at[0] - 140, u.at[1], 0.8));
        this.addFx({ kind: "grade", x: this.pos(u)[0], y: this.top(u), text: GODLEE && u.id === "ash" ? "Back to the side!" : `${u.name} bolts`, col: "#c8b8a8", dur: 1.1, size: 6 });
      } else if (e.t === "heal" || e.t === "steady") {
        const t = unit(this.s, e.target), [x, y] = this.pos(t);
        if (e.amt) this.addFx({ kind: "num", x, y: this.top(t) + 8, text: "+" + e.amt, col: "#a8e89a", dur: 1 });
        this.addFx({ kind: "heal", x, y, dur: 0.9 }); sfx.heal();
        if (e.t === "steady") this.addFx({ kind: "grade", x, y: this.top(t) - 4, text: "Steadied: next hit x1.5", col: "#ffe39a", dur: 1.3, size: 5.5 });
      } else if (e.t === "stun") {
        const t = unit(this.s, e.target), [x] = this.pos(t); this.addFx({ kind: "grade", x, y: this.top(t) - 4, text: "Blinded", col: "#c8c8b8", dur: 1, size: 6 });
      } else if (e.t === "guard") {
        const g = unit(this.s, e.by), [x, y] = this.pos(g); this.addFx({ kind: "shield", x, y, dur: 0.7 });
      } else if (e.t === "calm") {
        const t = unit(this.s, e.target), [x] = this.pos(t);
        this.addFx({ kind: "grade", x, y: this.top(t) - 4, text: e.left ? "Calmed" : `Calming ${Math.round(e.calm)}%`, col: "#ffe6a8", dur: 1.3, size: 6 });
        if (e.left) { const v = this.vis.get(t.id)!; v.flee = true; this.co2.push(this.moveTo(t.id, t.at[0] + 150, t.at[1], 0.9)); }
      } else if (e.t === "sparkReady") {
        this.addFx({ kind: "grade", x: CW / 2, y: 24, text: this.s.spark?.stage === 1 ? "Something is happening to Lee..." : "The Light is ready", col: "#ffe680", dur: 1.8, size: 8 });
      } else if (e.t === "transform") {
        if (!(this.formHold && this.formHold.id === e.id && this.time < this.formHold.until)) yield* this.transformNow(e.id, Math.max(1, Math.min(4, this.s.spark?.stage ?? 1)));
      } else if (e.t === "dizzy") {
        const r = unit(this.s, e.id); this.addFx({ kind: "grade", x: this.pos(r)[0], y: this.top(r) - 6, text: "Dizzy", col: "#c8c8e8", dur: 1.2, size: 6 });
      } else if (e.t === "bondReady") {
        if (this.charleeIn()) this.addFx({ kind: "grade", x: CW / 2, y: 24, text: `Call ready: ${PARTNER} will come`, col: "#ffd890", dur: 1.6, size: 8 });
      } else if (e.t === "rout") {
        this.addFx({ kind: "grade", x: CW / 2, y: 24, text: "NERVE BROKEN", col: "#ffd890", dur: 1.8, size: 10 });
        for (const id of e.ids) { const u = unit(this.s, id), v = this.vis.get(id)!; v.flee = true; this.co2.push(this.moveTo(id, u.at[0] + 160, u.at[1], 0.8)); }
      } else if (e.t === "state") {
        const t = unit(this.s, e.target), [x, y] = this.pos(t), look = STATE_LOOK[e.state];
        this.addFx({ kind: "grade", x, y: this.top(t) - 6, text: `${look.label}!`, col: look.col, dur: 1, size: 7 });
        this.addFx({ kind: "state", text: e.state, x, y, dur: 0.6, big: true });
        yield 0.1;
      } else if (e.t === "reaction") {
        // the big moment: the stage freezes, flashes, and the reaction's name slams in
        const t = unit(this.s, e.target), [x, y] = this.pos(t), col = REACT_COL[e.name] ?? "#ffe39a";
        this.opts.onReaction?.(e.name);
        this.look(x, y - 16, 1.25);
        this.addFx({ kind: "flash", x: 0, y: 0, col, dur: 0.45 });
        this.addFx({ kind: "grade", x: CW / 2, y: 22, text: e.name.toUpperCase() + "!", col, dur: 1.6, size: 13 });
        this.addFx({ kind: "grade", x: CW / 2, y: 31, text: e.note, col: "#f2e3c4", dur: 1.8, size: 5 });
        if (e.name === "Shock Chain") for (const o of this.s.units) if (o.side === t.side && o !== t && alive(o) && o.states?.wet) { const [ox, oy] = this.pos(o); this.addFx({ kind: "bolt", x, y: y - 16, x2: ox, y2: oy - 16, dur: 0.6 }); }
        yield* this.punch(x, y - 16, col);
        this.shake = 6; sfx.hit(); yield 0.32; this.look(CW / 2, CH / 2, 1);
      } else if (e.t === "combo") {
        const by = unit(this.s, e.by), [x] = this.pos(by);
        this.addFx({ kind: "grade", x, y: this.top(by) - 12, text: `${e.n} HIT COMBO!`, col: e.n >= 3 ? "#ffd23a" : "#ffe39a", dur: 1.3, size: 8 + e.n });
      } else if (e.t === "counter") {
        const by = unit(this.s, e.by), t = unit(this.s, e.target), [x, y] = this.pos(t);
        this.vis.get(by.id)!.pose = "lunge"; this.addFx({ kind: "slash", x, y, dir: -this.dirOf(t), dur: 0.3, big: true });
        this.addFx({ kind: "grade", x: this.pos(by)[0], y: this.top(by) - 8, text: "COUNTER!", col: "#9ad0ff", dur: 1.1, size: 8 });
        yield 0.15;
      } else if (e.t === "stumble") {
        /* shown by foeMove */
      }
    }
  }

  private *finish(): Co {
    const won = this.s.phase === "won";
    yield 0.9;
    for (let k = 0; k < 40 && this.fx.some((o) => o.kind === "grade" && o.x === CW / 2 && (o.size ?? 6) > 6); k++) yield 0.1; // the end banner waits for BURST! / NERVE BROKEN to finish
    if (won) for (const u of this.s.units) if (u.side === "ally" && alive(u)) this.vis.get(u.id)!.pose = "cheer";
    this.say(won ? (this.def.won ?? (this.s.routed ? "They break and run" : GODLEE ? "Victory!" : "The trail goes quiet")) : this.def.lost ?? (GODLEE ? "Beaten back" : "Driven back up the trail"), won);
    this.mode = "over";
  }

  private say(text: string, good: boolean): void { this.banner = { text, t: 0, good }; }

  // ---------------- input ----------------
  private press(): void {
    const q = this.qte; if (!q || q.grade || this.autoTiming) return; // auto timing presses for you: a stray press can't spoil it
    const presser = q.mode === "brace" ? unit(this.s, q.target) : acting(this.s); // finesse widens the window
    q.grade = gradePress(q.t - q.lead, presser ? timingOf(presser) : 1); this.pressesSeen++;
  }

  /** God Lee's hands-on tutorials: a friend's prompt over the stage for the step the player is on (BattleDef.coach),
   *  and, in any fight, the first time Charlee's big move, a finisher, something to throw or a council call is there to
   *  use (until it is used, or the fight ends: flags coach.call, coach.focus, coach.pack, coach.council). */
  private coachBox = new Container(); private coachBg = new Graphics();
  private coachText = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 22, fill: "#fff4dc", fontWeight: "bold", align: "center", wordWrap: true, wordWrapWidth: 600 } });
  private coachShown = ""; private coachFoot = 0;
  private coachOffered = new Set<string>();
  private rescueTip = false;
  /** Charlee's save plays at normal speed whatever the battle speed setting, so it can be seen. */
  private saving = false;
  /** Which first-time prompt each move answers. */
  private coachKind(k: string): string | undefined {
    const kind = this.book[k]?.kind;
    return kind === "art" ? "team" : k === "call" || PARTNER_MOVES.includes(k) ? "call" : kind === "finisher" ? "focus" : kind === "council" ? "council" : kind === "craft" ? "pack" : undefined;
  }
  /** The line for now: "Press Left or Right" first if what it asks for is in another move group. */
  private coachLine(): string {
    const c = this.def.coach, s = this.s, u = acting(s), f = this.game.flags;
    if (this.mode === "over") return this.easier() ? `Too tough? Press ${keyFor("cancel")} for gentler fights (Story). Menu > Settings changes it back.` : "";
    if (this.qte) return (this.qte.mode === "hit" ? c?.hit : this.qte.mode === "brace" ? c?.brace : undefined) ?? "";
    if (this.mode === "busy") return (s.phase === "foe" ? c?.brace : s.phase === "ally" ? c?.hit : undefined) ?? ""; // up before the ring, so there's time to read it
    if (!u || u.side !== "ally" || this.autoBattle || (this.mode !== "menu" && this.mode !== "target")) return "";
    if (this.mode === "target") return c?.target ?? "";
    const all = [...skillsFor(s, u, this.book), ...(this.opts.escape ? ["run"] : [])], here = this.cmds(u);
    const steer = (ks: string[], line: string): string => {
      if (ks.some((k) => here.includes(k))) return line;
      const g = this.s.spark ? this.groups(u).find((gr) => gr.ks.some((k) => ks.includes(k))) : undefined;
      return g ? `Press Left or Right to find ${g.name}.` : line;
    };
    if (c) {
      const given = Object.keys(this.def.pack ?? {}).filter((k) => (s.pack[k] ?? 0) > 0 && all.includes(k));
      if (given.length && c.pack) return steer(given, c.pack);
      if (this.def.pack && !given.length && c.run) return steer(["run"], c.run);
    }
    if (this.rescueTip) return `${PARTNER} took that blow for you, but he can only do it once a fight! Heal up, or finish them fast.`;
    if (all.includes("gl.whistle") && this.calming()) return steer(["gl.whistle"], "Pick Soft whistle to calm a critter, then it may make friends."); // the one tip that matters here, until one is calm
    if (GODLEE && !this.calming()) {
      const first: [string, (k: string) => boolean, (name: string) => string][] = [
        ["call", (k) => this.coachKind(k) === "call", (nm) => `${PARTNER} has raced in to help! Pick ${nm}.`],
        ["team", (k) => this.coachKind(k) === "team", (nm) => `The TEAM bar is full enough: your critter's big move! Pick ${nm}.`],
        ["focus", (k) => this.coachKind(k) === "focus", (nm) => `Your finisher is ready! Pick ${nm}.`],
        ["council", (k) => this.coachKind(k) === "council", () => "The Lantern Council can help! Pick someone to call."],
        ["pack", (k) => this.coachKind(k) === "pack", (nm) => `You can throw things from your pack! Try the ${nm}.`],
      ];
      for (const [id, is, say] of first) {
        if (f[`coach.${id}`]) continue;
        const ks = all.filter(is); if (!ks.length) continue;
        this.coachOffered.add(id);
        return steer(ks, say(this.entry(ks[0]).name));
      }
    }
    return c?.menu ?? "";
  }
  private drawCoach(): void {
    const line = this.coachLine(), by = this.def.coach?.by, text = line ? padKeys(by && !line.startsWith("Press Left") ? `${by}: ${line}` : line) : "";
    const from = this.wide ? Math.round(this.cmdTitle.x + this.cmdTitle.width + 70) : 0, key = `${text}|${from}`; // beside the move list, never over it
    if (key === this.coachShown) return;
    this.coachShown = key; this.coachBox.visible = !!text; if (!text) return;
    const fs = Math.max(16, Math.round(this.sh / 30)), w = this.wide ? Math.max(300, Math.min(this.game.width - 680, fs * 30)) : Math.min(this.sw - 24, fs * 30);
    this.coachText.text = text; this.coachText.style.fontSize = fs; this.coachText.style.wordWrapWidth = w - 28; this.coachText.anchor.set(0.5, 0);
    const bh = this.coachText.height + 16, y = this.wide ? this.game.height - this.inset.y - 72 - bh : this.sy + this.sh - bh - 8; // along the bottom of the stage: clear of the banners and the fighters' heads
    const x = this.wide ? Math.min(this.game.width - w - 16, Math.max(from, (this.game.width - w) / 2)) : this.sx + (this.sw - w) / 2;
    this.coachText.x = x + w / 2; this.coachText.y = y + 8; this.coachBox.y = 0; this.coachFoot = y + bh;
    this.coachBg.clear().roundRect(x, y, w, bh, 10).fill({ color: 0x14100c, alpha: 0.88 }).roundRect(x, y, w, bh, 10).stroke({ color: 0xe0c070, width: 2 });
  }
  /** The move picked answers a first-time prompt. */
  private coached(k: string): void { this.rescueTip = false; const id = this.coachKind(k); if (GODLEE && id) this.game.flags[`coach.${id}`] = true; }

  /** "How it works" cards: the basics before the first blow, the rest the first time each one is there to use,
   *  always between moves (never while a ring is closing). */
  private taughtStart = false;
  private teachNow(): boolean {
    const s = this.s, ids: string[] = [];
    if (!this.taughtStart) {
      this.taughtStart = true; ids.push("battles");
      if (this.opts.escape) ids.push("leaving");
      const sings = s.units.some((u) => u.side === "ally" && u.skills.some((k) => this.book[k]?.kind === "song"));
      if (sings && s.units.some((u) => u.side === "foe" && u.species)) ids.push("wild");
      if (Object.values(s.pack).some((n) => n > 0)) ids.push("thrown");
    } else if (this.mode === "menu") {
      const u = acting(s);
      if (u && (s.focus[u.id] ?? 0) >= FOCUS_FULL) ids.push("focus");
      if (u && kithOf(s, u) && s.bond >= ART_COST) ids.push("kithcall");
    }
    return ids.length > 0 && teach(this.game, ...ids);
  }

  private toggleAuto(): void {
    this.autoTiming = !this.autoTiming;
    settings.set("autoTiming", this.autoTiming);
    this.say(this.autoTiming ? "Auto timing on" : "Auto timing off", true);
  }

  private toggleAutoBattle(): void {
    this.autoBattle = !this.autoBattle;
    settings.set("autoBattle", this.autoBattle);
    this.say(this.autoBattle ? "Auto battle on" : "Auto battle off", true);
  }

  private tapStage(gx: number, gy: number): void {
    if (this.qte) { this.press(); return; }
    if (this.mode === "over") { this.done(); return; }
    if (this.mode !== "target" && this.mode !== "menu") return;
    const u = acting(this.s); if (!u) return;
    const k = this.cmds(u)[this.cursor]; if (this.isCmd(k)) return;
    const ts = targetsFor(this.s, this.book, u, k);
    const sx = ((gx - this.sx) / this.sw) * CW, sy = ((gy - this.sy) / this.sh) * CH;
    let best: Unit | null = null, bd = 30;
    for (const t of ts) { const [x, y] = this.pos(t), d = Math.hypot(x - sx, y - 18 - sy); if (d < bd) { bd = d; best = t; } }
    if (best) this.choice = { skill: k, target: best.id };
  }

  /** Lost twice: gentler fights are offered here, since a story fight can't be left to find the Settings page. */
  private easier(): boolean { return GODLEE && this.s.phase === "lost" && !this.s.escaped && !this.def.noRout && this.losses >= 1 && settings.get("difficulty") !== 0; }
  private done(): void {
    if (this.s.phase === "lost" && !this.s.escaped && !this.def.noRout) { // a League round is lost for good: the ring sends the team home with some advice
      this.losses++; this.reset();
      if (GODLEE && this.losses >= 2 && !this.autoTiming) { // a kid who keeps mistiming gets a hand, and is told how to get more
        this.autoTiming = true;
        this.addFx({ kind: "grade", x: CW / 2, y: 22, text: "Tough one! Auto timing is on", col: "#ffe39a", dur: 3, size: 9 });
        this.addFx({ kind: "grade", x: CW / 2, y: 33, text: `${keyFor("timing")} turns it off.`, col: "#f2e3c4", dur: 3.4, size: 5 });
      }
      return;
    }
    if (GODLEE) this.game.flags["seen.fight"] = true;
    for (const id of this.coachOffered) this.game.flags[`coach.${id}`] = true; // a first-time prompt lasts one fight
    const s = this.s, cb = this.opts.onDone;
    this.game.scenes.pop();
    cb?.(s.escaped ?? (s.phase === "lost" ? "lost" : "won"), s);
  }

  update(dt: number): void {
    const inp = this.game.input;
    if (!this.qte && this.teachNow()) return;
    if (GODLEE && this.inset.x !== (sofa() && !this.touchHud ? safe(this.game.width, this.game.height).x : 20)) this.resize(this.game.width, this.game.height); // a pad has just been picked up
    if ((inp.wasPressed("guide") || (GODLEE && inp.wasPressed("menu"))) && !this.qte) { openGuide(this.game, "battles"); return; }
    this.dt = dt; this.time += dt;
    // God Lee: these buttons only ever switch it off. One stray LB used to make every fight after it play itself (24 December); Menu > Settings switches it on.
    if (inp.wasPressed("timing") && (!GODLEE || this.autoTiming)) this.toggleAuto();
    if ((inp.wasPressed("auto") || inp.wasPressed("notes")) && (!GODLEE || this.autoBattle)) this.toggleAutoBattle(); // View or LB on a pad
    // a cut-in runs on real time; a press cuts it short
    if (this.cut) { this.cut.t += dt; if (inp.wasPressed("confirm")) this.cut.t = 99; }
    if (this.impact) { this.impact.t += dt; if (this.impact.t > IMPACT_LENGTH) this.impact = null; }
    { const c = this.cam, gl = this.camGoal, a = Math.min(1, dt * 7); c.x += (gl.x - c.x) * a; c.y += (gl.y - c.y) * a; c.z += (gl.z - c.z) * a; }
    // timing window
    if (this.qte) {
      const q = this.qte; q.t += dt;
      if (inp.wasPressed("confirm")) this.press();
      if (!q.grade && (this.autoTiming || this.autoBattle) && q.t >= q.lead) q.grade = "good";
      if (!q.grade && q.t >= q.lead + 0.17) q.grade = "none";
    } else if (this.mode === "menu" || this.mode === "target") {
      const u = acting(this.s)!, ks = this.cmds(u);
      if (this.mode === "menu") {
        if (this.s.spark && (inp.wasPressed("left") || inp.wasPressed("right"))) { const n = this.groups(u).length; if (n > 1) { this.group = (this.group + (inp.wasPressed("left") ? n - 1 : 1)) % n; this.cursor = 0; sfx.bump(); } }
        if (inp.wasPressed("up")) this.cursor = (this.cursor + ks.length - 1) % ks.length;
        if (inp.wasPressed("down")) this.cursor = (this.cursor + 1) % ks.length;
        if (inp.wasPressed("confirm") && this.isCmd(ks[this.cursor])) this.choice = { skill: ks[this.cursor], target: "" };
        else if (inp.wasPressed("confirm")) this.aim(u, ks[this.cursor]);
      } else {
        const ts = targetsFor(this.s, this.book, u, ks[this.cursor]);
        if (inp.wasPressed("left") || inp.wasPressed("up")) this.tcursor = (this.tcursor + ts.length - 1) % ts.length;
        if (inp.wasPressed("right") || inp.wasPressed("down")) this.tcursor = (this.tcursor + 1) % ts.length;
        if (inp.wasPressed("cancel")) this.mode = "menu";
        else if (inp.wasPressed("confirm") && ts.length) this.choice = { skill: ks[this.cursor], target: ts[Math.min(this.tcursor, ts.length - 1)].id };
      }
    } else if (this.mode === "over" && this.easier() && inp.wasPressed("cancel")) { settings.set("difficulty", 0); const was = this.autoTiming; this.done();
      this.fx = this.fx.filter((f) => f.kind !== "grade"); // one message for both helps, not two on top of each other
      this.addFx({ kind: "grade", x: CW / 2, y: 22, text: "Story fights are on: gentler from now", col: "#cfe8b0", dur: 3.4, size: 7 });
      if (this.autoTiming && !was) this.addFx({ kind: "grade", x: CW / 2, y: 32, text: `Auto timing is on too: ${keyFor("timing")} turns it off.`, col: "#f2e3c4", dur: 3.4, size: 5 });
      return; }
    else if (this.mode === "over" && inp.wasPressed("confirm")) { this.done(); return; }

    // the battle speed setting hurries the animations along, but never a timing ring
    if (!this.qte) { if (!this.saving) dt *= settings.get("battleSpeed"); this.dt = dt; }
    // coroutines
    this.co2 = this.co2.filter((c) => !c.next().done);
    if (this.co) {
      if (this.waitingQte) { if (this.waitingQte.grade && this.waitingQte.t >= this.waitingQte.lead) this.waitingQte = null; }
      else if (this.waitLeft > 0) this.waitLeft -= dt;
      if (!this.waitingQte && this.waitLeft <= 0) {
        const r = this.co.next();
        if (r.done) this.co = null;
        else if (typeof r.value === "number") this.waitLeft = r.value;
        else this.waitingQte = r.value;
      }
    }
    // decays
    for (const u of this.s.units) {
      const v = this.vis.get(u.id)!;
      v.flash = Math.max(0, v.flash - dt * 4); v.kx *= Math.pow(0.0005, dt);
      if (v.pose === "run") v.run += dt * 14;
      if (v.flee && Math.abs(v.ox) > 120) v.out = true;
    }
    for (const f of this.fx) f.t += dt;
    this.fx = this.fx.filter((f) => f.t < f.dur);
    this.shake = Math.max(0, this.shake - dt * 10);
    if (this.banner) { this.banner.t += dt; if (this.banner.t > 2.2 && this.mode !== "over") this.banner = null; }
    this.drawCoach();
  }

  // ---------------- drawing ----------------
  render(): void {
    if (!this.tex) return;
    const g = this.g, k = this.k; setScale(k);
    g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.fillStyle = "#1a1720"; g.fillRect(0, 0, this.cv.width, this.cv.height); // whatever happens to the ground, the last frame never shows through
    const cz = this.cam.z > 1.002 ? this.cam.z : 1, W = this.cv.width, H = this.cv.height;
    const cx = Math.max(CW / 2 / cz, Math.min(CW - CW / 2 / cz, this.cam.x)), cy = Math.max(CH / 2 / cz, Math.min(CH - CH / 2 / cz, this.cam.y));
    const tx = this.ox + (cz === 1 ? 0 : (CW / 2 - cx * cz) * k), ty = this.oy + (cz === 1 ? 0 : (CH / 2 - cy * cz) * k);
    g.setTransform(cz, 0, 0, cz, Math.min(0, Math.max(W - W * cz, tx - this.ox * cz)), Math.min(0, Math.max(H - H * cz, ty - this.oy * cz))); // the ground always covers the canvas
    g.drawImage(this.bg, 0, 0); g.setTransform(cz, 0, 0, cz, tx, ty);
    if (this.shake > 0.05) g.translate((Math.random() - 0.5) * this.shake * k, (Math.random() - 0.5) * this.shake * k * 0.6);
    const s = this.s, T = this.time;
    const order = s.units.filter((u) => !this.vis.get(u.id)!.out).sort((a, b) => this.pos(a)[1] - this.pos(b)[1]);
    for (const u of order) {
      const v = this.vis.get(u.id)!, [x, y] = this.pos(u);
      const paint = paintedLook(u.look, u.species);
      const flip = flipToFace(paint ?? u.look, (u.side === "foe") !== !!v.flee); // each side faces the other; whoever flees turns away
      const pose = { t: T + x * 0.1, run: v.pose === "run" ? v.run : 0, lunge: v.pose === "lunge", brace: v.pose === "brace" || v.pose === "guard" || (this.qte?.mode === "brace" && this.qte.target === u.id), bow: v.pose === "aim" && u.look === "archer" ? 1 : undefined, cast: v.pose === "cast" || v.pose === "aim" && u.look !== "archer" || v.pose === "cheer", shout: v.pose === "cheer", flash: v.flash, flip, fall: v.fall };
      g.save(); g.globalAlpha = v.fade;
      const form = this.vform(u.id), building = !form && s.spark?.hero === u.id && s.spark.stage === 1 && s.spark.meter >= 100;
      const st = u.states ?? {}, lift = (st.airborne ? 12 + Math.sin(T * 4) * 1.5 : 0) + (form === 3 ? 4 + Math.sin(T * 2.5) : form === 4 ? 10 + Math.sin(T * 1.6) * 2 : 0), wob = st.wobbly ? Math.sin(T * 9) * 1.6 : 0;
      if (form || building) formAura(g, x, y, lift, T, building ? 1 : form, building ? 0.35 + 0.25 * Math.sin(T * 20) : 1, k, false, CAP(this.opts.cap));
      if (lift) { g.fillStyle = "rgba(0,0,0,.25)"; g.beginPath(); g.ellipse(x * k, y * k, 7 * k, 1.6 * k, 0, 0, 7); g.fill(); }
      withFlash(g, x + wob, y - lift, v.flash, (gg, xx, yy) => drawLook(gg, form === 4 ? "glgod" : form === 3 ? "glblaze" : form === 2 ? "glspark" : form === 1 && GODLEE ? "godlee" : paint ?? u.look, xx, yy, pose, this.builds[u.id]), FORM_TINT(form, T));
      if (form && !settings.get("reduceFx")) formAura(g, x, y, lift, T, form, 1, k, true, CAP(this.opts.cap));
      if (u.states) for (const k2 of Object.keys(u.states)) stateFX(g, k2, x, y - lift, T);
      g.restore();
    }
    // foe HP bars and intents
    for (const u of s.units) {
      if (u.side !== "foe" || !alive(u)) continue;
      const [x, y] = this.pos(u), v = this.vis.get(u.id)!; if (v.flee) continue;
      barFX(g, x - 7, y + 3, 14, u.hp / u.maxHp, "#d06a5a", 1.4);
      if (u.kith && u.calm > 0) barFX(g, x - 7, y + 5.6, 14, u.calm / 100, "#ffe6a8", 0.9);
      if (u.shield && alive(u) && this.mode !== "target") textFX(g, "SHIELD", x, y + 14, "#9ad0ff", 4);
      { const sts = Object.keys(u.states ?? {}); if (u.brittle) sts.push("cracked"); sts.forEach((st, i) => { const l = STATE_LOOK[st] ?? { label: "CRACKED", col: "#e8d8c8" }; textFX(g, l.label, x, y + 9 + (u.kith && u.calm > 0 ? 2 : 0) + (i + (u.shield && i ? 1 : 0)) * 5, l.col, 4); /* one under another, round the word SHIELD */ }); }
      if (s.phase === "ally" && u.intent) {
        // how much the party can read depends on their sharpest wits against this foe's
        const sk = this.book[u.intent.skill], tgt = unit(s, u.intent.target), read = intentRead(s, u);
        if (u.stunned) intentFX(g, "smoke", x, this.top(u) - 3, "#b8b8a8");
        else if (read === 0) intentFX(g, "unknown", x, this.top(u) - 3, "#c8b8d8");
        else intentFX(g, sk.icon ?? "sword", x, this.top(u) - 3, sk.kind === "ranged" ? "#9ad0ff" : "#ff9a7a");
        if (!u.stunned && read === 2 && this.mode !== "busy") { const [tx] = this.pos(tgt); intentFX(g, "aim", tx + 0.01, this.top(tgt) - 3, "#ff7a6a"); }
      }
    }
    // turn marker / target cursor
    const u = acting(s);
    if (u && (this.mode === "menu" || this.mode === "target")) {
      const [ax] = this.pos(u); markerFX(g, ax, this.top(u) - 8 + Math.sin(T * 5) * 0.8);
      if (this.mode === "target") {
        const k = this.cmds(u)[this.cursor], ts = k && !this.isCmd(k) ? targetsFor(s, this.book, u, k) : [];
        ts.forEach((t, i) => {
          const [tx, ty] = this.pos(t), r = previewReaction(s, this.book, k, t);
          if (i === this.tcursor) { ringFX(g, tx, ty, 8 + Math.sin(T * 6) * 0.6, "#ffe39a"); markerFX(g, tx, this.top(t) - 8 + Math.sin(T * 5) * 0.8, "#fff2c8"); } else ringFX(g, tx, ty, 7, "rgba(255,227,154,.35)", true);
          if (r) textFX(g, `${r.name.toUpperCase()}!`, tx, this.top(t) - 14 + Math.sin(T * 5) * 0.6, REACT_COL[r.name] ?? "#ffe39a", i === this.tcursor ? 6 : 4.5); // the reaction preview: what this move would set off
          if (t.shield) textFX(g, "SHIELD", tx, ty + 14, "#9ad0ff", 4);
        });
      }
    }
    // effects
    const words: { x: number; y: number; w: number; h: number }[] = []; // words already up: the next one goes above them, never through them
    const wide = (t: string, size: number): number => { g.font = `800 ${size * 8}px ${HUD_FONT}`; return g.measureText(t).width / 8 + 2; };
    if (this.banner && !this.bigBanner() && this.banner.t < 2.2) words.push({ x: CW / 2, y: 22 + this.upTop() * 0.7, w: wide(this.banner.text, 8), h: 9 });
    { const out = this.wide ? (this.ox - Math.max(8, this.inset.x) * (this.cv.width / this.game.width)) / k : 0, y = this.wide ? 7 + this.upTop() : this.inset.y ? 13 : 7; words.push({ x: 224 + (this.wide ? out + 6 : 0), y, w: 80, h: 6 }, { x: 38 - out, y: 7 + this.upTop(), w: 66, h: 6 }); } // the NERVE and TEAM meters
    const clear = (t: string, x: number, y: number, size: number): number => {
      const w = wide(t, size), h = size * 1.15, lo = this.upTop() + size * 0.6, hits = (yy: number) => words.find((o) => Math.abs(o.x - x) < (o.w + w) / 2 && Math.abs(o.y - yy) < (o.h + h) / 2);
      let yy = Math.max(y, lo); for (let i = 0, up = 1; i < 8; i++) { const o = hits(yy); if (!o) break; const over = o.y - (o.h + h) / 2 - 0.1; if (up && over >= lo) yy = over; else { up = 0; yy = o.y + (o.h + h) / 2 + 0.1; } }
      words.push({ x, y: yy, w, h }); return yy;
    };
    for (const f of this.fx) {
      if (f.t < 0) continue;
      const p = f.t / f.dur;
      if (f.kind === "spark") sparkFX(g, f.x, f.y, p, f.big);
      else if (f.kind === "slash") slashFX(g, f.x, f.y, p, f.dir ?? 1, f.big);
      else if (f.kind === "heal") healFX(g, f.x, f.y, p);
      else if (f.kind === "smoke") smokeFX(g, f.x, f.y, p);
      else if (f.kind === "shield") shieldFX(g, f.x, f.y, p);
      else if (f.kind === "ring") ringFX(g, f.x, f.y, 6 + p * 10, `rgba(168,232,154,${1 - p})`);
      else if (f.kind === "dust") dustFX(g, f.x, f.y, p);
      else if (f.kind === "state") { g.save(); g.globalAlpha = 1 - p; stateFX(g, f.text ?? "", f.x, f.y, p * 3); stateFX(g, f.text ?? "", f.x + 3, f.y - 2, p * 3 + 0.5); g.restore(); }
      else if (f.kind === "bolt") boltFX(g, f.x, f.y, f.x2 ?? f.x, f.y2 ?? f.y, p);
      else if (f.kind === "flash") flashFX(g, CW, CH, f.col ?? "#fff", p);
      else if (f.kind === "note") { const e = p; noteFX(g, f.x + ((f.x2 ?? f.x) - f.x) * e, f.y + ((f.y2 ?? f.y) - f.y) * e - Math.sin(e * Math.PI) * 10, p); }
      else if (f.kind === "proj") { const x2 = f.x2 ?? f.x, y2 = f.y2 ?? f.y, arc = f.proj === "pot" ? 16 : f.proj === "stone" ? 6 : 3, x = f.x + (x2 - f.x) * p, y = f.y + (y2 - f.y) * p - Math.sin(p * Math.PI) * arc; const dy = (y2 - f.y) / Math.max(1, x2 - f.x) - Math.cos(p * Math.PI) * arc * Math.PI / Math.max(1, Math.abs(x2 - f.x)); projFX(g, f.proj ?? "stone", x, y, x2 >= f.x ? Math.atan(dy) : Math.PI + Math.atan(-dy)); }
      else if (f.kind === "num") textFX(g, f.text ?? "", f.x, clear(f.text ?? "", f.x, f.y - p * 10, f.big ? 10 : 8), f.col ?? "#fff", f.big ? 10 : 8, p > 0.75 ? (1 - p) * 4 : 1);
      else if (f.kind === "grade") textFX(g, f.text ?? "", f.x, clear(f.text ?? "", f.x, f.y - p * 5 + (f.x === CW / 2 && f.y < 30 ? this.upTop() * 0.7 : 0), f.size ?? 6), f.col ?? "#fff", f.size ?? 6, p > 0.8 ? (1 - p) * 5 : Math.min(1, p * 8));
    }
    // timing ring: closes on the target, press as it meets the inner ring
    if (this.qte) {
      const q = this.qte, t = unit(s, q.target), [x, y] = this.pos(t), cy = y - 16, rem = Math.max(0, q.lead - q.t);
      const col = q.mode === "brace" ? "#9ad0ff" : q.mode === "note" ? "#ffe6a8" : "#ffe39a";
      ringFX(g, x, cy, 6, col, true);
      ringFX(g, x, cy, 6 + (rem / q.lead) * 22, col);
      if (this.pressesSeen < 3 && !this.autoTiming) textFX(g, q.mode === "brace" ? (device.taps ? "Brace! Tap as the ring closes" : `Brace! Press ${keyFor("space")} as the ring closes`) : device.taps ? "Tap as the ring closes" : `Press ${keyFor("space")} as the ring closes`, CW / 2, CH - 8, "#f2e3c4", 5.5);
    }
    // meters along the top (and everything after) sit still while the camera leans in; on a wide screen they go to its corners
    g.setTransform(1, 0, 0, 1, this.ox, this.oy);
    const up = this.upTop(), side = this.wide ? (this.ox - Math.max(8, this.inset.x) * (this.cv.width / this.game.width)) / k : 0;
    if (GODLEE && !this.teamOn()) { /* no critter beside Lee and no Charlee yet: no TEAM bar */ } else if (GODLEE) { textFX(g, "TEAM", 17 - side, 7 + up, s.bond >= 100 ? "#ffd890" : "#d8c8a0", 4.5); barFX(g, 30 - side, 6 + up, 38, s.bond / 100, s.bond >= 100 && ((T * 4) | 0) % 2 ? "#ffe0a0" : "#e0905a", 2); } else textFX(g, "CALL", 14, 7, s.bond >= 100 ? "#ffd890" : "#d8c8a0", 5); if (!GODLEE) barFX(g, 24, 6, 44, s.bond / 100, s.bond >= 100 && ((T * 4) | 0) % 2 ? "#ffe0a0" : "#e0905a", 2);
    if (s.phase !== "won" && !s.def.noRout && !(GODLEE && s.def.boss)) { const ny = this.wide ? 7 + up : this.inset.y ? 13 : 7, nx = this.wide ? side + 6 : 0; textFX(g, "NERVE", 198 + nx, ny, "#d8c8a0", 5); barFX(g, 210 + nx, ny - 1, 40, s.resolve / 100, "#d06a5a", 2); }
    if (this.banner && (this.mode === "over" || !this.bigBanner())) { const b = this.banner, a = this.mode === "over" ? Math.min(1, b.t * 3) : b.t < 0.2 ? b.t * 5 : b.t > 1.8 ? Math.max(0, (2.2 - b.t) * 2.5) : 1; textFX(g, b.text, CW / 2, this.mode === "over" ? CH / 2 - 10 : 22 + up * 0.7, b.good ? "#ffe39a" : "#f2e3c4", this.mode === "over" ? 12 : 8, a); }
    g.setTransform(1, 0, 0, 1, 0, 0);
    if (this.impact) drawImpact(g, W, H, this.impact.x * cz * k + tx, this.impact.y * cz * k + ty, this.impact.t, this.impact.col);
    if (this.cut) drawCutIn(g, this.cv.width, this.cv.height, this.cut.c, this.cut.t);
    this.tex.source.update();
    this.drawHud();
  }

  private drawHud(): void {
    const s = this.s, u = acting(s), { x, y } = this.hudRect;
    // commands
    const ks = u && (this.mode === "menu" || this.mode === "target") ? this.cmds(u) : [];
    const gs = u && s.spark && (this.mode === "menu" || this.mode === "target") ? this.groups(u) : [];
    this.cmdTitle.text = gs.length > 1 && this.mode === "menu" ? `${u!.name}:  ${gs.map((g2, i) => (i === this.group ? `[ ${g2.name} ]` : g2.name)).join("   ")}   ${this.narrow || this.touchHud ? "" : "◀ ▶"}` : this.mode === "over" ? (s.escaped === "fled" ? "Got away" : s.escaped === "released" ? "Let go" : s.phase === "won" ? "Victory" : "Defeat") : u && ks.length ? `${this.mode === "target" ? (this.narrow ? "Choose a target" : `${u.name}: choose a target`) : u.name}` : this.qte ? (this.qte.mode === "brace" ? "Brace!" : "Time it!") : s.phase === "foe" ? "Their move" : "";
    if (!this.wide && !this.narrow && this.game.height <= this.game.width * 1.2) { const clash = this.cmdTitle.x + this.cmdTitle.width > this.logText.x - 8; this.logText.y = this.hudRect.y + 14 + (clash ? this.cmdTitle.height + 6 : 0); } // a long group title pushes the log down instead of writing over it
    while (this.cmdItems.length < ks.length) {
      const i = this.cmdItems.length, t = new Text({ text: "", style: { fontFamily: HUD_FONT, fontSize: 17, fill: "#e8dcc2" } });
      t.eventMode = "static"; t.cursor = "pointer";
      t.on("pointertap", () => { if (this.mode !== "menu" && this.mode !== "target") return; if (this.cursor === i && this.mode === "target") return; this.cursor = i; const uu = acting(this.s); if (!uu) return; const kk = this.cmds(uu)[i]; if (this.isCmd(kk)) { this.choice = { skill: kk, target: "" }; return; } this.aim(uu, kk); });
      this.hud.addChild(t); this.cmdItems.push(t);
    }
    this.cmdItems.forEach((t, i) => {
      t.visible = i < ks.length; if (!t.visible) return;
      const sk = this.entry(ks[i]), on = i === this.cursor;
      const big = ks[i] === "call" || sk.kind === "finisher" || sk.kind === "art";
      const ap = (sk as { apply?: string }).apply, stc = s.spark && ap ? STATE_LOOK[ap]?.col : undefined;
      t.text = `${on ? "▸ " : "   "}${sk.name}${sk.kind === "craft" ? ` ×${s.pack[ks[i]] ?? 0}` : ""}`; t.style.fill = this.idle(u!, ks[i]) ? "#7a7060" : big ? "#ffd890" : this.isCmd(ks[i]) ? (on ? "#bfe0ff" : "#9ab8d0") : stc ? (on ? "#ffffff" : stc) : on ? "#ffe39a" : "#cfc3aa";
      const per = this.wide ? 5 : Math.max(3, Math.floor((this.hudRect.h - 76) / 24)), col = Math.floor(i / per);
      t.x = x + this.inset.x + col * (this.narrow ? 150 : 180); t.y = y + 42 + (i % per) * 24;
    });
    if (this.touchHud) this.touchCommands();
    this.cmdNote.text = this.mode === "over" ? (device.taps ? (s.phase === "won" || s.escaped ? "Tap to go on" : this.def.noRout ? "Tap to leave the ring" : "Tap to try again") : s.phase === "won" || s.escaped ? `Press ${keyFor("confirm")} to go on` : this.def.noRout ? `Press ${keyFor("confirm")} to leave the ring` : `Press ${keyFor("confirm")} to try again${this.easier() ? `, or ${keyFor("cancel")} to try with gentler fights (Story)` : ""}`) : ks.length ? (this.idle(u!, ks[this.cursor]) ? "Nobody to use it on right now." : this.petTip(u) ?? this.entry(ks[this.cursor]).note) + (this.mode === "target" && !this.touchHud ? `   ·   ${keyFor("cancel")} to go back` : "") : "";
    // log
    this.logText.text = s.log.slice(-4).join("\n");
    if (!this.wide && !this.narrow && !this.touchHud) { // a long move list spills into a third column: keep the log clear of it
      const per = Math.max(3, Math.floor((this.hudRect.h - 76) / 24)), right = x + this.inset.x + Math.ceil(ks.length / per) * 180, col3 = Math.max(170, Math.min(280, this.hudRect.w * 0.3)), end = x + this.hudRect.w - col3 - this.inset.x - 16;
      const lx = Math.max(x + Math.max(220, Math.min(340, this.hudRect.w * 0.34)) + 24, right + 8);
      this.logText.x = lx; this.logText.style.wordWrapWidth = Math.max(0, end - lx); this.logText.visible = end - lx >= 140;
    }
    // party
    const p = this.party; p.clear();
    const rows = s.units.filter((a) => a.side === "ally" && !a.benched); // Charlee waits at the side until he runs in
    while (this.partyText.length < rows.length + 1) { const t = new Text({ text: "", style: { fontFamily: HUD_FONT, fontSize: 15, fill: "#e8dcc2" } }); this.hud.addChild(t); this.partyText.push(t); }
    let bw = this.barW, bx = this.narrow ? 80 : 96;
    if (this.touchHud) { const pa = this.partyAt ?? this.touchParty; p.x = pa.x; p.y = pa.y; this.party.x = pa.x; this.party.y = pa.y; bx = 84; bw = Math.max(50, Math.min(140, pa.w - bx - 4)); }
    // a big party squeezes its rows so the list (and the Call row) stays clear of the hint line
    const room = this.touchHud ? 26 * 7 : this.wide ? 156 : this.hint.y - this.party.y - 2, step = Math.max(17, Math.min(26, Math.floor(room / (rows.length + 1))));
    if (this.wide) { this.party.x = this.game.width - Math.max(20, this.inset.x) - bx - bw - (s.spark ? 74 : 0); this.party.y = this.game.height - Math.max(12, this.inset.y) - step * (rows.length + (this.teamOn() ? 1 : 0)); }
    for (const t of this.partyText) t.style.fontSize = step < 22 ? 13 : 15;
    rows.forEach((a, i) => {
      const t = this.partyText[i], yy = i * step, on = a === u;
      const spk = s.spark && s.spark.hero === a.id ? s.spark : null, fm = spk ? FORMS[Math.min(4, spk.stage)].name : "";
      t.text = `${a.name}${a.gone ? " (away)" : ""}`;
      if (spk) { // the Light's label sits on its own, right of the bars, never over the health bar
        if (!this.sparkLbl) { this.sparkLbl = new Text({ text: "", style: { fontFamily: HUD_FONT, fontSize: 12, fill: "#ffe39a" } }); this.hud.addChild(this.sparkLbl); }
        this.sparkLbl.text = transformed(s, a.id) ? `${FORMS[formOf(s, a.id)].name}!` : spk.meter >= 100 ? (spk.stage === 1 ? "BURST!" : `${fm} READY`) : `${fm} ${Math.round(spk.meter)}%`;
        this.sparkLbl.x = this.party.x + bx + bw + 6; this.sparkLbl.y = this.party.y + yy + 6; this.sparkLbl.visible = true;
      } t.style.fill = on ? "#ffe39a" : alive(a) ? "#e8dcc2" : "#7a7060"; t.x = this.party.x; t.y = this.party.y + yy;
      p.roundRect(bx, yy + 5, bw, 9, 4).fill({ color: 0x2a201a }); if (a.hp > 0) p.roundRect(bx, yy + 5, (bw * a.hp) / a.maxHp, 9, 4).fill({ color: a.hp / a.maxHp < 0.3 ? 0xd06a5a : 0x7fb069 });
      if (GODLEE) { // health as a number too, over the bar's right end, so nobody has to judge a bar's length
        while (this.hpText.length <= i) { const h = new Text({ text: "", style: { fontFamily: HUD_FONT, fontSize: 14, fill: "#fff6e0", fontWeight: "bold", stroke: { color: 0x1a1410, width: 3 } } }); this.hud.addChild(h); this.hpText.push(h); }
        const h = this.hpText[i]; h.text = `${Math.ceil(a.hp)}/${a.maxHp}`; h.x = this.party.x + bx + bw - h.width - 3; h.y = this.party.y + yy + 2; h.visible = true;
      }
      // focus: a thin bar under the health; gold when the finisher is ready
      if (s.spark && s.spark.hero === a.id) { const sp = s.spark, f = transformed(s, a.id) ? 1 : sp.meter / 100, on = f >= 1 && ((this.time * 4) | 0) % 2 === 0; p.roundRect(bx, yy + 16, bw, 4, 2).fill({ color: 0x2a201a }); if (f > 0) p.roundRect(bx, yy + 16, bw * f, 4, 2).fill({ color: on ? 0xfff4b0 : 0xffd23a }); }
      else if (!a.bonded) { const f = (s.focus[a.id] ?? 0) / FOCUS_FULL; p.roundRect(bx, yy + 16, bw, 3, 1.5).fill({ color: 0x2a201a }); if (f > 0) p.roundRect(bx, yy + 16, bw * f, 3, 1.5).fill({ color: f >= 1 ? 0xffd060 : 0x8ab0d0 }); }
    });
    for (let j = rows.length; j < this.hpText.length; j++) this.hpText[j].visible = false;
    const ct = this.partyText[rows.length]; ct.text = GODLEE ? (!this.teamOn() ? "" : this.charleeIn() && s.bond >= 100 ? "Call ready!" : s.bond >= ART_COST ? "Move ready!" : "Team") : s.bond >= 100 ? "Call ready" : "Call"; ct.style.fill = s.bond >= 100 ? "#ffd890" : "#bfae8e"; ct.x = this.party.x; ct.y = this.party.y + rows.length * step;
    if (!GODLEE || this.teamOn()) p.roundRect(bx, rows.length * step + 5, bw, 9, 4).fill({ color: 0x2a201a }); if (s.bond > 0 && (!GODLEE || this.teamOn())) p.roundRect(bx, rows.length * step + 5, (bw * s.bond) / 100, 9, 4).fill({ color: 0xe0905a });
    const autos = GODLEE ? [this.autoBattle ? `Auto battle is ON. ${keyFor("auto")}: stop` : "", this.autoTiming ? `Auto timing is ON. ${keyFor("timing")}: stop` : ""].filter(Boolean) : [];
    this.hint.visible = !this.touchHud && (autos.length > 0 || !(sofa() && this.game.flags["seen.fight"])); // with a controller, the first fight only, and whenever the fight is playing itself
    this.hint.text = `${this.narrow && !padState.used ? "Tap" : keyFor("timing")}: auto timing ${this.autoTiming ? "on" : "off"}   ·   ${this.narrow && !padState.used ? "" : `${keyFor("auto")}: `}auto battle ${this.autoBattle ? "on" : "off"}${this.narrow && !padState.used ? "" : `   ·   ${keyFor(GODLEE && padState.used ? "menu" : "guide")}: guide`}`;
    if (GODLEE) { this.hint.style.fill = autos.length ? "#ffd890" : "#9a8e78"; this.hint.style.stroke = { color: 0x1a120c, width: autos.length ? 5 : 0 }; this.hint.style.fontWeight = autos.length ? "bold" : "normal"; }
    if (GODLEE) this.hint.text = autos.join("   ·   ") || `${keyFor(padState.used ? "menu" : "guide")}: guide`;
    if (this.wide) { this.floatBoxes(ks.length, step * (rows.length + (this.teamOn() ? 1 : 0))); this.coachBox.y = Math.min(0, this.party.y - 16 - this.coachFoot); } // the hint stays above the names and health
    else if (this.inset.y) { this.cmdNote.style.wordWrapWidth = this.hint.x - this.hint.width - this.cmdNote.x - 24; this.cmdNote.y = this.hint.y + this.hint.height - this.cmdNote.height; } // the note fills the line up to the hints; a longer one grows upwards
  }

  /** How far down the stage (in its own units) the screen's top edge is, when its sky goes off the top. */
  private upTop(): number { return Math.max(0, -this.oy / this.k) + (this.wide && this.inset.y ? (this.inset.y * 0.6 * (this.cv.width / this.game.width)) / this.k : 0); }

  /** Wide screens: a dark see-through box behind the moves, one behind the party, and what a move does (or what just happened) between them. */
  private floatBoxes(moves: number, partyH: number): void {
    const b = this.boxes.clear(), w = this.game.width, h = this.game.height, pad = 12, low = h - Math.max(12, this.inset.y);
    const box = (x: number, y: number, bw: number, bh: number): void => { b.roundRect(x, y, bw, bh, 10).fill({ color: 0x110d0b, alpha: 0.72 }).roundRect(x, y, bw, bh, 10).stroke({ color: 0x6b5236, width: 1.5, alpha: 0.8 }); };
    const left = Math.max(20, this.inset.x), over = this.mode === "over"; let right = left;
    this.cmdTitle.visible = moves > 0;
    if (moves > 0) { // as tall as its moves, resting on the bottom edge
      const rows = Math.min(5, moves), top = low - 32 - rows * 24; this.cmdTitle.x = left; this.cmdTitle.y = top;
      this.cmdItems.forEach((t, i) => { if (!t.visible) return; t.x = left + Math.floor(i / 5) * 190; t.y = top + 30 + (i % 5) * 24; right = Math.max(right, t.x + t.width); });
      right = Math.max(right, left + 150, left + this.cmdTitle.width); box(left - pad, top - 8, right - left + pad * 2, low - top + 12);
    }
    const px = this.party.x; box(px - pad, this.party.y - 8, w - px - left + pad * 2, partyH + 14);
    const t = this.logText, from = (moves > 0 ? right + pad : left + 200) + 16, to = px - pad - 16, says = this.cmdNote.text || this.s.log.slice(-2).join("\n");
    t.visible = !!says && to - from >= 160; if (!t.visible) return;
    t.text = says; t.style.wordWrapWidth = Math.min(560, to - from - pad * 2); t.style.fontSize = over ? 18 : 16;
    t.x = Math.round((from + to - t.width) / 2); t.y = low - t.height; box(t.x - pad, t.y - 6, t.width + pad * 2, t.height + 10);
  }

  private hpText: Text[] = [];
  /** Where the party list goes in the panel on a touch screen (set by touchCommands). */
  private touchParty = { x: 0, y: 0, w: 200 };

  /** Touch screens: each command is a framed button (two columns upright, a row across on its side), with buttons
   *  for Back, auto timing and auto battle, which a keyboard does with keys. */
  private touchCommands(): void {
    const { x, y, w, h } = this.hudRect, tall = this.game.height > this.game.width * 1.2;
    while (this.cmdBgs.length < this.cmdItems.length) {
      const i = this.cmdBgs.length, g = new Graphics();
      g.eventMode = "static"; g.cursor = "pointer"; g.on("pointertap", () => this.cmdItems[i].emit("pointertap", undefined as never));
      this.hud.addChildAt(g, this.hud.getChildIndex(this.cmdItems[i])); this.cmdBgs.push(g);
    }
    const bh = 42, gap = 8, fs = 17;
    let cx = x + 14, cy = y + (tall ? 40 : 46);
    const right = this.partyAt ? x + w - 14 : tall ? x + w - 14 : x + w - 224;
    const colW = tall ? Math.floor((w - 28 - gap) / 2) : 0;
    this.cmdItems.forEach((t, i) => {
      const g = this.cmdBgs[i]; g.clear();
      if (!t.visible) { g.visible = false; return; }
      g.visible = true; t.style.fontSize = fs; t.eventMode = "none";
      t.text = t.text.replace(/^(▸ | {3})/, "");
      const on = i === this.cursor, bw = tall ? colW : Math.max(104, Math.ceil(t.width) + 30);
      if (tall) { cx = x + 14 + (i % 2) * (colW + gap); cy = y + 40 + Math.floor(i / 2) * (bh + gap); }
      else if (cx + bw > right && cx > x + 14) { cx = x + 14; cy += bh + gap; }
      g.roundRect(cx, cy, bw, bh, 8).fill({ color: on ? 0x4a3418 : 0x1c1610, alpha: 0.96 }).roundRect(cx, cy, bw, bh, 8).stroke({ color: on ? 0xffd890 : 0x8a6a40, width: on ? 2 : 1 });
      t.x = cx + (bw - t.width) / 2; t.y = cy + (bh - t.height) / 2;
      if (!tall) cx += bw + gap;
    });
    const shown = this.cmdItems.filter((t) => t.visible).length;
    const lastY = shown ? (tall ? y + 40 + Math.ceil(shown / 2) * (bh + gap) : cy + bh + 4) : y + 46;
    // the note under the buttons (upright) or after the title (on its side)
    this.cmdNote.style.fontSize = 14; this.cmdNote.style.wordWrapWidth = w - 28;
    // touch buttons: Back while choosing a target, and the two auto switches
    this.touchBar.removeChildren().forEach((c) => c.destroy({ children: true }));
    const pill = (label: string, px: number, py: number, lit: boolean, on: () => void): number => {
      const t = new Text({ text: label, style: { fontFamily: HUD_FONT, fontSize: 14, fill: lit ? "#2a1a08" : "#e8dcc2", fontWeight: "700" } });
      const pw = t.width + 24, ph = 34, g = new Graphics().roundRect(px - pw, py, pw, ph, 17).fill({ color: lit ? 0xf0c060 : 0x2a2016, alpha: 0.95 }).roundRect(px - pw, py, pw, ph, 17).stroke({ color: 0xe0c070, width: 1 });
      g.eventMode = "static"; g.cursor = "pointer"; g.on("pointertap", on); t.x = px - pw + 12; t.y = py + (ph - t.height) / 2; t.eventMode = "none";
      this.touchBar.addChild(g, t); return pw;
    };
    let px = x + w - 12;
    const py = tall ? y + h - 46 : y + 6;
    px -= pill(`Auto battle ${this.autoBattle ? "on" : "off"}`, px, py, this.autoBattle, () => this.toggleAutoBattle()) + 8;
    px -= pill(`Auto timing ${this.autoTiming ? "on" : "off"}`, px, py, this.autoTiming, () => this.toggleAuto()) + 8;
    if (this.mode === "target") pill("◀ Back", px, py, false, () => { if (this.mode === "target") this.mode = "menu"; });
    if (tall) {
      this.cmdNote.x = x + 16; this.cmdNote.y = lastY + 2;
      this.touchParty = { x: x + 16, y: lastY + 10 + (this.cmdNote.text ? this.cmdNote.height + 6 : 0), w: Math.min(360, w - 32) };
      // an upright phone has room under the party for what just happened
      const rows = this.s.units.filter((a) => a.side === "ally").length + 1, logY = this.touchParty.y + rows * 26 + 14;
      this.logText.visible = logY + 60 < py; this.logText.x = x + 16; this.logText.y = logY; this.logText.style.wordWrapWidth = w - 32;
    } else {
      this.cmdNote.x = x + 16; this.cmdNote.y = Math.min(y + h - 22, lastY);
      this.touchParty = { x: x + w - 214, y: y + 46, w: 200 };
    }
  }

  /** Read-only view for tests and debugging. */
  debug() {
    const u = acting(this.s);
    return {
      phase: this.s.phase, mode: this.mode, round: this.s.round, bond: this.s.bond, resolve: this.s.resolve, routed: this.s.routed,
      acting: u?.id ?? null, skills: u ? this.cmds(u) : [], auto: this.autoBattle, escaped: this.s.escaped ?? null, cursor: this.cursor, qte: this.qte ? { target: this.qte.target, mode: this.qte.mode } : null,
      units: this.s.units.map((x) => ({ id: x.id, hp: x.hp, gone: x.gone })), log: this.s.log.slice(-3), presses: pressesFor(this.book, u ? skillsFor(this.s, u, this.book)[this.cursor] ?? "strike" : "strike"),
    };
  }
}

/** How each form washes the painting: Burst flickers white, Spark is lit gold, Blaze burns warmer, God Lee shines. */
function FORM_TINT(form: number, t: number): [string, number] | undefined {
  if (form === 1) return ["#fff4c0", 0.05 + 0.3 * Math.abs(Math.sin(t * 23) * Math.sin(t * 7))];
  if (form === 2) return ["#ffc840", 0.14];
  if (form === 3) return ["#ff9a30", 0.22];
  if (form === 4) return ["#fff0b8", 0.16 + 0.04 * Math.sin(t * 3)];
  return undefined;
}

const SPECTRUM = ["#ff4a4a", "#ff9a2a", "#ffe23a", "#5ae05a", "#3ab4ff", "#5a5aff", "#b45aff"];
/**
 * God Lee's forms, each a clear step up (see FORMS in rules.ts). front = the half drawn over the figure.
 *  1 Burst: raw light he can't hold: it flickers and crackles off him in jagged arcs.
 *  2 Spark: light gathered like a mirror (reflection): a steady gold glow and three bright glints circling his hands.
 *  3 Blaze: light focused like a lens (refraction): a rising flame of light with a rainbow edge, prism shards, he lifts off the ground.
 *  4 God Lee: all the light there is: he floats in a pillar of light, a sun-disc halo with turning rays behind his head,
 *    a ring of every colour round him, a tiny world in orbit, and stars glinting in his glow.
 */
function formAura(g: CanvasRenderingContext2D, x: number, y: number, lift: number, t: number, form: number, a: number, k: number, front: boolean, cap: Cap): void {
  g.save(); g.globalCompositeOperation = "lighter";
  const cy = y - lift - 24, P = (v: number) => v * k;
  const glow = (r: number, c0: string, c1: string, al: number, yy = cy) => { const gr = g.createRadialGradient(P(x), P(yy), P(2), P(x), P(yy), P(r)); gr.addColorStop(0, c0.replace("A", String(al))); gr.addColorStop(0.5, c1.replace("A", String(al * 0.45))); gr.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = gr; g.fillRect(P(x - r), P(yy - r), P(r * 2), P(r * 2)); };
  const orbit = (i: number, n: number, speed: number, rx: number, ry: number, yy: number): [number, number, boolean] => { const ang = t * speed + (i / n) * Math.PI * 2; return [x + Math.cos(ang) * rx, yy + Math.sin(ang) * ry, Math.sin(ang) > 0]; };
  if (form === 1) {
    if (!front) { const fl = a * (0.55 + 0.45 * Math.abs(Math.sin(t * 31))); glow(30 + Math.sin(t * 17) * 5, "rgba(255,250,220,A)", "rgba(255,220,120,A)", 0.5 * fl); }
    else { // jagged arcs crackle off him, new ones every few frames
      const seed = Math.floor(t * 12); g.strokeStyle = `rgba(255,252,230,${0.85 * a})`; g.lineWidth = P(0.6); g.shadowColor = "#fff0a0"; g.shadowBlur = P(3);
      for (let i = 0; i < 3; i++) { const r0 = (n: number) => Math.abs(Math.sin(seed * 12.9898 + i * 78.233 + n * 37.719) * 43758.5453) % 1; if (r0(0) < 0.35) continue;
        let px = x + (r0(1) - 0.5) * 10, py = cy + (r0(2) - 0.5) * 30; const dx = (r0(3) - 0.5) * 2, dy = (r0(4) - 0.5) * 2; g.beginPath(); g.moveTo(P(px), P(py));
        for (let j = 0; j < 5; j++) { px += dx * 5 + (r0(5 + j) - 0.5) * 6; py += dy * 5 + (r0(9 + j) - 0.5) * 6; g.lineTo(P(px), P(py)); } g.stroke(); }
      for (let i = 0; i < 6; i++) { const ph = (t * 1.6 + i * 0.29) % 1, sx = x + Math.sin(i * 5.1 + t * 9) * 14 * ph, sy = cy + 10 - ph * 40; g.fillStyle = `rgba(255,246,200,${(1 - ph) * a})`; g.fillRect(P(sx), P(sy), P(1.2), P(1.2)); }
    }
  } else if (form === 2) {
    if (!front) { glow(34 + Math.sin(t * 6) * 3, "rgba(255,236,140,A)", "rgba(255,200,60,A)", 0.55); for (let i = 0; i < 10; i++) { const ph = (t * 0.9 + i * 0.37) % 1, sx = x + Math.sin(i * 7.3 + t * 2) * 12, sy = y - lift - ph * 54; g.fillStyle = `rgba(255,240,170,${1 - ph})`; g.fillRect(P(sx), P(sy), P(1.2), P(2.4)); } }
    for (let i = 0; i < 3; i++) { const [ox, oy, near] = orbit(i, 3, 2.4, 13, 4, cy + 2); if (near !== front) continue; glow(4, "rgba(255,255,240,A)", "rgba(255,220,120,A)", 0.9, oy); g.fillStyle = "#fffbe8"; g.beginPath(); g.ellipse(P(ox), P(oy), P(1.6), P(1), 0, 0, 7); g.fill(); }
  } else if (form === 3) {
    if (!front) {
      glow(40, "rgba(255,210,110,A)", "rgba(255,150,40,A)", 0.55);
      // a flame of light: each colour of the spectrum a little wider, so the edge shows a rainbow (light split by a prism)
      for (let c = SPECTRUM.length - 1; c >= -1; c--) {
        const w = 13 + c * 0.9, base = y - lift + 2, top = y - lift - 62 - c * 1.2, col = c < 0 ? "255,246,216" : SPECTRUM[c].slice(1).match(/../g)!.map((h) => parseInt(h, 16)).join(",");
        const fg = g.createLinearGradient(0, P(top), 0, P(base)); fg.addColorStop(0, `rgba(${col},0)`); fg.addColorStop(0.3, `rgba(${col},${c < 0 ? 0.2 : 0.11})`); fg.addColorStop(0.75, `rgba(${col},${c < 0 ? 0.12 : 0.06})`); fg.addColorStop(1, `rgba(${col},0.02)`);
        g.fillStyle = fg; g.beginPath(); g.moveTo(P(x - w), P(base));
        // three licking tongues of light: the side ones shorter, all of them flickering
        const tips: [number, number][] = [[-0.55, 0.62], [0, 1], [0.55, 0.7]];
        let px = x - w;
        for (const [o, hgt] of tips) { const tx = x + o * w + Math.sin(t * 7 + o * 5) * 2.5, ty = base - (base - top) * hgt * (0.9 + 0.1 * Math.sin(t * 11 + o * 3)); g.quadraticCurveTo(P((px + tx) / 2 - 2), P(base - (base - ty) * 0.55), P(tx), P(ty)); px = tx; g.quadraticCurveTo(P(tx + 3), P(base - (base - ty) * 0.5), P(tx + w * 0.28), P(base - (base - ty) * 0.35)); px = tx + w * 0.28; }
        g.quadraticCurveTo(P(x + w + 2), P(base - 20), P(x + w), P(base)); g.closePath(); g.fill();
      }
      g.globalAlpha = 1;
      for (let i = 0; i < 14; i++) { const ph = (t * 1.2 + i * 0.23) % 1, sx = x + Math.sin(i * 7.3 + t * 3) * 16, sy = y - lift - ph * 66; g.fillStyle = SPECTRUM[i % 7]; g.globalAlpha = 1 - ph; g.fillRect(P(sx), P(sy), P(1.3), P(1.3)); }
      g.globalAlpha = 1;
    }
    for (let i = 0; i < 5; i++) { const [ox, oy, near] = orbit(i, 5, 1.6, 17, 6, cy); if (near !== front) continue; const sp = t * 3 + i; g.fillStyle = SPECTRUM[(i * 2) % 7]; g.globalAlpha = 0.9; g.beginPath(); g.moveTo(P(ox + Math.cos(sp) * 2.4), P(oy + Math.sin(sp) * 2.4)); g.lineTo(P(ox + Math.cos(sp + 2.1) * 2.4), P(oy + Math.sin(sp + 2.1) * 2.4)); g.lineTo(P(ox + Math.cos(sp + 4.2) * 2.4), P(oy + Math.sin(sp + 4.2) * 2.4)); g.closePath(); g.fill(); }
    g.globalAlpha = 1;
  } else if (form >= 4) {
    if (!front) {
      // a pillar of light from the ground, and the ground lit beneath him
      const pg = g.createLinearGradient(0, P(y - 90), 0, P(y)); pg.addColorStop(0, "rgba(255,250,220,0)"); pg.addColorStop(0.6, "rgba(255,246,200,0.14)"); pg.addColorStop(1, "rgba(255,240,180,0.28)");
      g.fillStyle = pg; g.fillRect(P(x - 11), P(y - 90), P(22), P(90));
      g.fillStyle = "rgba(255,240,170,0.35)"; g.beginPath(); g.ellipse(P(x), P(y), P(20), P(4.5), 0, 0, 7); g.fill();
      glow(52, "rgba(255,255,240,A)", "rgba(255,220,120,A)", 0.3, cy + 6);
      // stars glinting in his glow, like a sky map
      for (let i = 0; i < 9; i++) { const sx = x + Math.sin(i * 12.7) * 22, sy = cy + Math.cos(i * 5.3) * 22, tw = 0.5 + 0.5 * Math.sin(t * 3 + i * 2); g.fillStyle = `rgba(255,255,255,${tw})`; g.fillRect(P(sx - 0.4), P(sy - 1.4), P(0.8), P(2.8)); g.fillRect(P(sx - 1.4), P(sy - 0.4), P(2.8), P(0.8)); }
    }
    // a ring of every colour round him, tilted, half behind and half in front
    for (let c = 0; c < SPECTRUM.length; c++) { g.strokeStyle = SPECTRUM[c]; g.globalAlpha = 0.55; g.lineWidth = P(0.55); const rx = 22 + c * 0.7, ry = 5.5 + c * 0.18; g.beginPath(); g.ellipse(P(x), P(cy + 6), P(rx), P(ry), -0.12, front ? 0 : Math.PI, front ? Math.PI : Math.PI * 2); g.stroke(); }
    g.globalAlpha = 1;
    // a tiny world in orbit: blue sea, green land
    { const [ox, oy, near] = orbit(0, 1, 0.9, 25, 6, cy + 6); if (near === front) { g.globalCompositeOperation = "source-over"; g.fillStyle = "#3a8ae0"; g.beginPath(); g.arc(P(ox), P(oy), P(2.6), 0, 7); g.fill(); g.fillStyle = "#5ac85a"; g.beginPath(); g.ellipse(P(ox - 0.6 + Math.sin(t) * 0.8), P(oy - 0.5), P(1.1), P(0.8), 0.5, 0, 7); g.fill(); g.beginPath(); g.ellipse(P(ox + 1 + Math.sin(t) * 0.8), P(oy + 1), P(0.7), P(0.5), 0, 0, 7); g.fill(); g.globalCompositeOperation = "lighter"; glow(4, "rgba(160,210,255,A)", "rgba(80,150,255,A)", 0.5, oy); } }
  }
  if (form >= 2 && !front) capHalo(g, x, y - lift - 54, form, t, k, cap);
  g.restore();
}

/**
 * Lee's flat cap, floating above his head as a halo (Mathew's idea): it grows with every form.
 * Spark: a small tweed cap with a gold glow. Blaze: bigger, its rim burning. God Lee: biggest, turned to gold, with rays.
 */
function capHalo(g: CanvasRenderingContext2D, x: number, headTop: number, form: number, t: number, k: number, cap: Cap): void {
  const sc = form === 2 ? 1 : form === 3 ? 1.45 : 2.1, P = (v: number) => v * k, gold = form >= 4;
  const cy = headTop + 1 - 1.6 * sc + Math.sin(t * 2.2) * 0.7, tilt = -0.08 + Math.sin(t * 1.3) * 0.05;
  const rim = form === 3 ? "rgba(255,160,60,0.95)" : "rgba(255,240,170,0.95)";
  g.save(); g.translate(P(x), P(cy)); g.rotate(tilt);
  const ring = (from: number, to: number) => { g.globalCompositeOperation = "lighter"; g.strokeStyle = rim; g.shadowColor = form === 3 ? "#ff9a30" : "#ffe680"; g.shadowBlur = P(2 + form); g.lineWidth = P(0.5 + 0.3 * form); g.beginPath(); g.ellipse(0, P(0.4 * sc), P(8 * sc), P(2.2 * sc), 0, from, to); g.stroke(); g.shadowBlur = 0; g.globalCompositeOperation = "source-over"; };
  if (gold) { // rays turning behind the cap
    g.globalCompositeOperation = "lighter";
    for (let i = 0; i < 14; i++) { const ang = t * 0.4 + (i / 14) * Math.PI * 2; if (Math.sin(ang) > 0.2) continue; const r1 = 6 * sc, r2 = (i % 2 ? 9 : 11) * sc; g.strokeStyle = `rgba(255,240,180,${i % 2 ? 0.45 : 0.75})`; g.lineWidth = P(0.8); g.beginPath(); g.moveTo(P(Math.cos(ang) * r1), P(Math.sin(ang) * r1 * 0.75)); g.lineTo(P(Math.cos(ang) * r2), P(Math.sin(ang) * r2 * 0.75)); g.stroke(); }
    g.globalCompositeOperation = "source-over";
  }
  const gl = g.createRadialGradient(0, 0, 0, 0, 0, P(9 * sc)); gl.addColorStop(0, `rgba(255,230,140,${0.3 + 0.1 * form})`); gl.addColorStop(1, "rgba(255,210,100,0)");
  g.globalCompositeOperation = "lighter"; g.fillStyle = gl; g.fillRect(P(-9 * sc), P(-9 * sc), P(18 * sc), P(18 * sc)); g.globalCompositeOperation = "source-over";
  ring(Math.PI, Math.PI * 2); // the back of the halo ring
  g.shadowColor = form === 3 ? "#ff9a30" : "#ffe680"; g.shadowBlur = P(1 + form);
  drawCap(g, cap, sc, k, gold); // whichever cap Lee has chosen (Menu > Cap)
  g.shadowBlur = 0;
  ring(0, Math.PI); // the front of the ring, over the cap's brim
  g.restore();
}

/** Battles 2.0: each reaction's colour. */
const REACT_COL: Record<string, string> = { "Shock Chain": "#ffe23a", "Flash Freeze": "#bfefff", "Thermal Crack": "#ff9a5a", "Pop!": "#b8f0a0", "Sticky Slam": "#d8a8f0", "Domino": "#ffb8d8", "Rainbow Glare": "#fff4c0", "Overcharge": "#ffe680", "Ear Glide Drop": "#ffd890", "Puddle Shake": "#5ab4ff", "Mirror Bounce": "#dff4ff", "Grey Drain": "#a8a8b0", "Sniff!": "#ffd890", "Fetch!": "#ffd890" };

/** God Lee: a 16:9 window of the place's painting around where Lee stood, softened so the fighters stand out,
 *  with a darker band of ground at the bottom where they stand. */
export function battleGround(cv: HTMLCanvasElement, pw: number, ph: number, drawn: string): void {
  const plain = (g: CanvasRenderingContext2D): void => { g.imageSmoothingEnabled = false; g.drawImage(backdrop(drawn), 0, 0, pw, ph); };
  if (GODLEE && battleBg.src) steady(cv, pw, ph, (g) => paintBattleBg(g, pw, ph), (g) => paintBattleBg(g, pw, ph, false), plain); else steady(cv, pw, ph, plain);
}
function paintBattleBg(g: CanvasRenderingContext2D, pw: number, ph: number, soft = true): void {
  const b = battleBg; if (!b.src) return;
  let cw = b.w * 0.42, chh = (cw * ph) / pw;
  if (chh > b.h) { chh = b.h; cw = (chh * pw) / ph; }
  const cx = Math.max(0, Math.min(b.w - cw, b.fx * b.w - cw / 2)), cy = Math.max(0, Math.min(b.h - chh, b.fy * b.h - chh * 0.62));
  g.save(); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = "high";
  if (soft) g.filter = `blur(${Math.max(1, Math.round(pw / 600))}px) saturate(1.08) brightness(0.92)`;
  g.drawImage(b.src, cx, cy, cw, chh, -pw * 0.02, -ph * 0.02, pw * 1.04, ph * 1.04);
  g.filter = "none";
  const gr = g.createLinearGradient(0, 0, 0, ph);
  gr.addColorStop(0, "rgba(255,240,210,0.10)"); gr.addColorStop(0.55, "rgba(0,0,0,0)"); gr.addColorStop(1, "rgba(20,12,6,0.45)");
  g.fillStyle = gr; g.fillRect(0, 0, pw, ph);
  g.restore();
}
