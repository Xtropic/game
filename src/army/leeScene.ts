// God Lee's army battles on screen (def.simple in army.ts: match-ups, a trick, reserves). A short council, then the
// field: little soldiers led by the painted friends who command them, one long bar for who is winning, a card for each
// company, and one trick to play at the right moment.
//   Pad    the stick moves the cursor; A on one of ours picks it, on theirs attacks, on the ground moves there; A on the
//          company already picked digs in. RB / LB next or last company, Y the trick, X pause, LT speed, RT a faster cursor
//   Keys   arrows and Enter, Tab / J companies, R the trick, Space pause, T speed. Mouse and touch: tap
import { Container, Graphics, Sprite, Text, Texture, type FederatedPointerEvent } from "pixi.js";
import type { Game } from "../core/game";
import { padState } from "../core/input";
import { device } from "../core/device";
import { sfx } from "../audio/music";
import { teach } from "../guide/guideScene";
import { RECRUIT } from "../edition/company";
import { ArmyScene } from "./armyScene";
import { BEATS, TRICK_WAIT, brings, give, heart, led, live, matchUp, playTrick, standing, terrainAt, tick, timeLeft, worth, type Company, type Kind, type PowerKind } from "./army";
import { LOOKS, PLAIN } from "./looks";
import { paintGround } from "./ground";
import { FOOT, KIND_WORD, TALL, badge, grown, leader, paintArmy, soldier, type Troop } from "./troops";

const BLUE = 0x3a78e0, RED = 0xd83a2a, GOOD = 0x6fe06a, BAD = 0xff6a50, GOLD = 0xffd766;
const font = (size: number, fill: number | string, bold = true) => ({ fontFamily: "Georgia, serif", fontSize: size, fill, fontWeight: bold ? ("bold" as const) : ("normal" as const) });
const barColour = (hp: number): number => (hp > 0.5 ? 0x6fd06a : hp > 0.25 ? 0xf0b030 : 0xf04a30);
/** How a company looks between frames. */
interface Seen { ang: number; state: string; cheer: number; shown: number; shot: number; mark: string; /** 0 to 1: how far our bar has risen above their heads, out of a scrum. */ lift: number; /** A trick is working on them. */ trick: boolean; }
interface Bit { kind: "arrow" | "puff" | "word" | "paper" | "star"; t: number; life: number; x: number; y: number; dx: number; dy: number; col: number; text?: Text; big?: number; }
/** How a trick shows on the field: whose side it works on, what they say, the colour they turn and what drifts over them. */
const TRICK_LOOK: Record<PowerKind, { on: "ours" | "theirs"; say: string; tint: number; puff: number; puffs: number }> = {
  blind: { on: "theirs", say: "I can't see!", tint: 0x9aa4b8, puff: 0xe8ecf4, puffs: 16 }, slow: { on: "theirs", say: "So... slow...", tint: 0x88b4d8, puff: 0xffffff, puffs: 16 }, scare: { on: "theirs", say: "Eek!", tint: 0xd8c8ff, puff: 0xd8c8ff, puffs: 4 },
  charge: { on: "ours", say: "Faster!", tint: 0xffe08a, puff: 0xffd040, puffs: 14 }, cheer: { on: "ours", say: "Braver!", tint: 0xc8ffb0, puff: 0xffe070, puffs: 10 },
};
interface Spot { x: number; y: number; w: number; h: number; on: () => void; alt?: () => void; }

export class LeeArmyScene extends ArmyScene {
  private under = new Graphics(); private troops = new Container(); private over = new Graphics(); private words = new Container(); private bars = new Graphics(); private panel = new Container();
  private groundSprite?: Sprite; private readonly trees = new Container();
  private seen = new Map<string, Seen>();
  private figures = new Map<string, Sprite>();
  private names = new Map<string, Text>();
  private bits: Bit[] = [];
  private box = { mx: 10, my: 8, pw: 288, fx: 0, fy: 0, fw: 0, fh: 0, c: 20, w: 1, h: 1, wide: true };
  /** What the panel last showed; "" draws it afresh. */
  private key = "";
  private banner?: { text: Text; t: number };
  private spots: Spot[] = []; private focus = -1;
  private tipText?: Text;
  private fightTick = 0; private paperTick = 0; private overAt = 0; private swapped = 0; private last = 0; private pull = 0.5;
  private cardBars: { id: string; x: number; y: number; w: number }[] = []; private trickBar?: { x: number; y: number; w: number; h: number };
  private get them(): Troop { return this.def.coach ? "straw" : this.def.foe ?? "armada"; }
  /** Fighting people who were Lee's friends: no confetti, no cheering and no jokes. */
  private get sad(): boolean { return this.def.foe === "land"; }
  private get armada(): boolean { return this.them === "armada" || this.them === "gloam"; }

  override enter(game: Game): void {
    super.enter(game);
    this.view.removeChildren();
    const back = new Graphics().rect(0, 0, 4000, 4000).fill({ color: 0x0b0d10 }); back.eventMode = "static";
    back.on("pointertap", (e: FederatedPointerEvent) => { if (this.phase !== "field") return; const p = this.troops.toLocal(e.global); this.order(p.x / this.box.c, p.y / this.box.c); });
    this.troops.sortableChildren = true; void paintArmy().then(() => { if (this.game.scenes.top === (this as unknown)) { this.drawField(); this.key = ""; } }).catch(() => undefined);
    for (const l of [this.under, this.troops, this.over, this.words]) l.eventMode = "none";
    this.view.addChild(back, this.under, this.troops, this.over, this.words, this.panel, this.bars, this.coachBox);
  }

  override resize(w: number, h: number): void {
    const wide = w > h * 1.25, mx = device.tv ? Math.round(w * 0.05) : 10, my = device.tv ? Math.round(h * 0.05) : 8, pw = wide ? Math.min(292, Math.round(w * 0.27)) : w - 2 * mx;
    const cols = this.def.terrain[0].length, rows = this.def.terrain.length, top = 50, low = wide ? 30 : Math.round(h * 0.36), fw = wide ? w - 2 * mx - pw - 12 : w - 2 * mx;
    const c = Math.max(8, Math.floor(Math.min(fw / cols, (h - 2 * my - top - low) / rows)));
    this.box = { mx, my, pw, fx: Math.round(mx + (fw - cols * c) / 2), fy: Math.round(my + top + (h - 2 * my - top - low - rows * c) / 2), fw, fh: rows * c, c, w, h, wide };
    for (const l of [this.under, this.troops, this.over, this.words]) { l.x = this.box.fx; l.y = this.box.fy; }
    this.drawField(); this.key = ""; for (const t of this.names.values()) t.destroy(); this.names.clear();
  }

  /** The painted ground, with its walls, gates and trees standing on it. */
  private drawField(): void {
    const { w, h, fx, fy, c } = this.box, L = LOOKS[this.def.look ?? ""] ?? PLAIN, d = this.def, tex = Texture.from(paintGround(d, L, w, h, fx, fy, c));
    for (const t of this.trees.removeChildren()) t.destroy(); this.trees.removeFromParent(); // their pictures are shared: only the sprites go
    this.groundSprite?.destroy({ children: true, texture: true, textureSource: true });
    const sp = this.groundSprite = new Sprite(tex), g = new Graphics(); this.view.addChildAt(sp, 1); sp.eventMode = "none"; const trees = this.trees; trees.sortableChildren = true; sp.addChild(g, trees); trees.x = g.x = fx; trees.y = g.y = fy;
    const rows = d.terrain, at = (x: number, y: number) => d.legend[rows[y]?.[x]] ?? "open", hash = (x: number, y: number): number => ((x * 73856093) ^ (y * 19349663)) >>> 0;
    const lo = Math.ceil(fx / c), hi = Math.ceil((w - fx) / c);
    rows.forEach((r, y) => { for (let x = -lo; x < hi; x++) { // walls and trees run on past the field's edge, to the edge of the screen
      const inside = x >= 0 && x < r.length, k = at(Math.max(0, Math.min(r.length - 1, x)), y), X = x * c, Y = y * c, n = hash(x + 40, y);
      if (k === "wall") {
        const front = at(Math.max(0, Math.min(r.length - 1, x)), y + 1) !== "wall"; // the bottom row of a wall shows its stones; behind it is its flat top
        if (front) g.rect(X, Y + c * 0.7, c + 0.5, c * 0.5).fill({ color: 0x000000, alpha: 0.18 });
        g.rect(X, Y, c + 0.5, c + 0.5).fill({ color: L.edge.wall }); if (front) g.rect(X, Y + c * 0.36, c + 0.5, c * 0.64).fill({ color: L.ground.wall }); else if (n % 3 === 0) g.roundRect(X + c * 0.2, Y + c * (0.2 + (n % 5) * 0.1), c * 0.5, c * 0.16, 2).fill({ color: L.ground.wall, alpha: 0.4 });
        if (front && this.def.look === "reef") for (const by of [0.44, 0.62, 0.8]) g.rect(X, Y + by * c, c + 0.5, 2).fill({ color: 0x3a2818, alpha: 0.6 }); // planks: an old hull
        else if (front) for (const [bx, by] of [[0.1, 0.45], [0.58, 0.45], [0.34, 0.7], [0.82, 0.7]]) g.rect(X + bx * c, Y + by * c, c * (bx > 0.7 ? 0.18 : 0.34), c * 0.18).fill({ color: L.edge.wall, alpha: 0.28 });
        if (at(Math.max(0, Math.min(r.length - 1, x)), y - 1) !== "wall" && (n & 1)) g.rect(X + c * 0.15, Y - c * 0.2, c * 0.6, c * 0.28).fill({ color: L.edge.wall });
      } else if (k === "gate" && inside) g.rect(X, Y, c * 0.14, c).rect(X + c * 0.86, Y, c * 0.14, c).fill({ color: 0x4a3018 });
      else if (k === "woods") for (let i = 0; i < 2; i++) {
        const px = X + c * (0.25 + 0.5 * ((n >> (i * 4)) & 1)), py = Y + c * (0.35 + 0.35 * ((n >> (i * 4 + 2)) & 1)), t = grown(L.tree); if (!t) { this.growth(g, L, px, py, c * 0.42); continue; }
        const s = new Sprite(t), low = L.tree === "scrap" || L.tree === "bramble", k = (c * (low ? 1.15 : 1.5) * (0.85 + (n % 7) * 0.05)) / t.height; s.anchor.set(0.5, 0.97); s.scale.set((n >> i) & 1 ? k : -k, k); s.x = px; s.y = py + c * 0.42; s.zIndex = s.y; if (L.tree === "spike" && (L.leaf & 255) > 0x90) s.tint = L.leaf | 0x606060; /* ice */ trees.addChild(s);
      }
    } });
  }

  // ---------------- input ----------------
  /** Who a spot on the field means: in a crowd, someone to attack before one of ours, once a company is picked. */
  private aim(x: number, y: number): Company | undefined {
    const me = live(this.s, "ours").some((c) => c.id === this.sel), far = (q: Company) => Math.hypot(q.x - x, q.y - y);
    return live(this.s).filter((q) => far(q) < (q.side === "theirs" ? 2.1 : 1.5)).sort((a, b) => far(a) - far(b) + (me ? (a.side === "ours" ? 0.8 : 0) - (b.side === "ours" ? 0.8 : 0) : 0))[0];
  }
  /** A tap, or A on the cursor: pick one of ours, attack one of theirs, or go to the spot. */
  private order(x: number, y: number): void {
    const s = this.s, hit = this.aim(x, y);
    if (hit?.side === "ours") { if (hit.id === this.sel) this.dig(); else { this.sel = hit.id; sfx.bump(); } return; }
    const me = live(s, "ours").find((c) => c.id === this.sel);
    if (!me) { this.shout("Pick one of your blue companies first", 0xffffff); sfx.bump(); return; }
    if (hit) {
      give(s, me.id, { kind: "attack", target: hit.id }); sfx.choose();
      const m = matchUp(me.kind, hit.kind); this.word(me.x, me.y - 2.4, m > 0 ? "Good choice!" : m < 0 ? "Tricky!" : "Charge!", m > 0 ? GOOD : m < 0 ? BAD : 0xffffff);
      if (this.def.coach) this.lesson(`${me.kind}>${hit.kind}`);
      return;
    }
    const t = terrainAt(s, x, y);
    if (t === "wall" || t === "water") { this.word(x, y, "Can't go there", 0xffffff); sfx.bump(); return; }
    give(s, me.id, { kind: "move", to: [x, y] }); sfx.choose();
  }
  private dig(): void { const c = live(this.s, "ours").find((q) => q.id === this.sel); if (!c) return; give(this.s, c.id, { kind: "hold", dig: true }); this.word(c.x, c.y - 2.4, "Dig in!", GOLD); sfx.beat(true); }
  protected override hold(): void { this.dig(); }
  private trick(): void {
    if (!this.s.trick) return;
    if (!playTrick(this.s)) { this.word(this.def.terrain[0].length / 2, 2, `Ready in ${Math.ceil(this.s.ready)}`, 0xffffff); sfx.bump(); return; }
    this.unplayed = false; this.s.log.pop(); this.shout(`${this.s.trick.name}!`, GOLD); sfx.sing(); sfx.beat(true); if (this.def.coach) this.lesson("trick");
  }
  private pick(d: number): void {
    const ours = live(this.s, "ours"); if (!ours.length) return;
    const c = ours[(ours.findIndex((q) => q.id === this.sel) + d + ours.length) % ours.length]; this.sel = c.id; this.cur.x = c.x; this.cur.y = c.y; sfx.bump();
  }
  private stop(): void { this.paused = !this.paused; sfx.bump(); if (this.def.coach) this.lesson(this.paused ? "pause" : "go"); }

  override update(dt: number): void {
    const inp = this.game.input;
    if (!this.taught) { this.taught = true; if (!this.def.coach && teach(this.game, "army")) return; }
    this.clock += dt;
    if (this.phase === "intro") { if (inp.wasPressed("confirm")) this.next(); return; }
    if (this.phase === "council" || (this.phase === "over" && this.clock - this.overAt >= 1.6)) { this.menu(); return; }
    if (this.phase === "over") return;
    const a = inp.axis(), cols = this.def.terrain[0].length, rows = this.def.terrain.length;
    if (a.x || a.y) { this.cur.on = true; const sp = (inp.isHeld("run") ? 24 : 13) * dt; this.cur.x = Math.max(0, Math.min(cols - 0.01, this.cur.x + a.x * sp)); this.cur.y = Math.max(0, Math.min(rows - 0.01, this.cur.y + a.y * sp)); }
    if (inp.wasPressed("confirm")) { if (performance.now() - this.spaceAt < 400) { this.spaceAt = -1e9; this.stop(); } else if (this.cur.on) this.order(this.cur.x, this.cur.y); }
    if (inp.wasPressed("sing")) this.stop();
    if (inp.wasPressed("menu") || inp.wasPressed("ledger")) this.pick(1);
    if (inp.wasPressed("notes")) this.pick(-1);
    if (inp.wasPressed("timing")) { this.speed = this.speed % 3 + 1; sfx.bump(); }
    if (inp.wasPressed("company")) this.trick();
    if (this.paused) return;
    for (let i = 0; i < this.speed; i++) tick(this.s, dt, this.rng);
    for (const line of this.s.log.splice(0)) this.shout(line, line.startsWith("Here come") ? 0xffb8a0 : 0xffffff);
    if (!live(this.s, "ours").some((c) => c.id === this.sel)) this.sel = live(this.s, "ours")[0]?.id ?? null;
    this.fightTick -= dt * this.speed; if (this.fightTick <= 0 && live(this.s).some((c) => c.engaged > 0.5)) { this.fightTick = 0.55; sfx.swing(); }
    if (this.s.over && this.step()) { this.s.over = null; this.key = ""; } // the drill isn't done till every step is
    if (this.s.over) { this.phase = "over"; this.overAt = this.clock; this.focus = -1; this.spots = []; this.key = ""; this.banner?.text.destroy(); this.banner = undefined; if (this.s.over === "won") { if (this.sad) this.shout("It's over.", 0xffffff); else { sfx.join(); this.shout("Hooray! We did it!", GOLD); } } else sfx.miss(); }
  }
  /** The council and the result: move between the buttons, A presses, X the other thing a row can do. */
  private menu(): void {
    const inp = this.game.input, n = this.spots.length; if (!n) return;
    if (this.focus < 0 || this.focus >= n) { this.focus = this.phase === "over" ? 0 : n - 1; this.key = ""; }
    const f = this.spots[this.focus];
    if (inp.wasPressed("confirm")) { f.on(); this.key = ""; return; }
    if (inp.wasPressed("cancel") && this.phase === "council" && this.def.back) { this.leave(); return; }
    if (inp.wasPressed("sing") && f.alt) { f.alt(); this.key = ""; return; }
    const v = inp.wasPressed("up") ? [0, -1] : inp.wasPressed("down") ? [0, 1] : inp.wasPressed("left") ? [-1, 0] : inp.wasPressed("right") ? [1, 0] : null; if (!v) return;
    let best = -1, bd = Infinity;
    this.spots.forEach((o, i) => { if (i === this.focus) return; const dx = o.x + o.w / 2 - f.x - f.w / 2, dy = o.y + o.h / 2 - f.y - f.h / 2, on = dx * v[0] + dy * v[1], off = Math.abs(dx * v[1]) + Math.abs(dy * v[0]); if (on > 4 && on + off * 0.6 < bd) { bd = on + off * 0.6; best = i; } });
    if (best >= 0) { this.focus = best; sfx.bump(); this.key = ""; }
  }
  /** Not now: nothing has happened yet. After a loss he came back from, it counts as going home. */
  private leave(): void { sfx.bump(); if (this.tried) { this.finish(); return; } this.game.scenes.pop(); this.def.back?.(); }
  protected override next(): void { this.introAt++; if (this.introAt >= this.def.intro.length) { this.phase = "council"; this.focus = -1; this.spots = []; } this.key = ""; sfx.bump(); }
  /** To the field (the browser tests call this too). */
  protected override toField(): void {
    this.clear(); this.s = this.build(); this.unplayed = true; this.phase = "field"; this.sel = this.def.ours[0].id; this.paused = false; this.speed = 1; this.key = ""; this.stepNo = 0;
    const c = this.s.cos.find((q) => q.id === this.sel); this.cur = { x: c?.x ?? 0, y: c?.y ?? 0, on: !device.taps };
    sfx.count(true); if (!this.def.coach) this.shout(this.sad ? "Forward." : this.def.attack ? "Break them all!" : "Hold them off!", GOLD);
  }
  private tried = false; private unplayed = true;
  /** Every defeat makes the next try a little easier. */
  private again(): void { this.tried = true; this.def = { ...this.def, hard: Math.max(0.6, (this.def.hard ?? 1) * 0.94) }; this.clear(); this.phase = "council"; this.focus = -1; this.spots = []; this.s = this.build(); this.key = ""; sfx.choose(); }
  private clear(): void {
    for (const b of this.bits) b.text?.destroy();
    for (const m of [this.figures, this.names]) { for (const x of m.values()) x.destroy(); m.clear(); }
    this.bits = []; this.seen.clear(); this.over.clear(); this.banner?.text.destroy(); this.banner = undefined; this.pull = 0.5;
  }

  // ---------------- Snooze's drill ----------------
  private stepNo = 0;
  /** The step he is on; one that can't be done any more (those scarecrows are down already) is passed over. */
  private step(): { say: string; until: string } | undefined {
    const st = this.def.coach?.steps[this.stepNo], [a, b] = st?.until.split(">") ?? []; if (!st || !b) return st;
    if (live(this.s, "ours").some((c) => c.kind === a) && live(this.s, "theirs").some((c) => c.kind === b)) return st;
    this.stepNo++; return this.step();
  }
  private lesson(did: string): void {
    const st = this.step(); if (!st) return;
    if (st.until === did) { this.stepNo++; sfx.good(this.stepNo); if (this.step()?.until === "trick") this.s.ready = 0; } else if (did.includes(">") && st.until.includes(">")) { this.shout("Look again: which ones do they beat?", 0xffffff); sfx.miss(); }
    this.key = "";
  }
  private drawLesson(): void {
    this.coachBox.removeChildren().forEach((x) => x.destroy({ children: true }));
    const c = this.def.coach; if (!c || this.phase === "intro" || this.phase === "over") return;
    const line = this.phase === "council" ? c.council : this.step()?.say; if (!line) return; // drilled: the rest is theirs
    const say: Record<string, [string, string, string]> = { pick: ["press A", "press Enter", "tap"], next: ["Press RB", "Press Tab", "Tap a blue card"], trick: ["press Y", "press R", "tap the trick button"], pause: ["press X", "press Space", "tap Pause"] };
    const text = `${c.by}: ${line.replace(/\{(\w+)\}/g, (_, k: string) => say[k]?.[padState.used ? 0 : device.taps ? 2 : 1] ?? "")}`;
    const b = this.box, council = this.phase === "council", w = Math.min(council ? b.w - 2 * b.mx : b.fw - 20, 680), t = new Text({ text, style: { ...font(19, "#fff4dc"), align: "center", wordWrap: true, wordWrapWidth: w - 30 } });
    t.anchor.set(0.5, 0); t.x = council ? b.w / 2 : b.mx + b.fw / 2; t.y = council ? b.my + 4 : b.fy + b.fh - t.height - 22;
    const g = new Graphics().roundRect(t.x - w / 2, t.y - 9, w, t.height + 18, 12).fill({ color: 0x14100c, alpha: 0.94 }).stroke({ color: GOLD, width: 2.5 });
    this.coachBox.addChild(g, t); this.coachBox.eventMode = "none";
  }

  // ---------------- the field ----------------
  private shout(text: string, col: number): void {
    this.banner?.text.destroy(); const t = new Text({ text, style: { ...font(30, col), stroke: { color: 0x1a120c, width: 6 }, align: "center", wordWrap: true, wordWrapWidth: this.box.fw - 40 } });
    t.anchor.set(0.5); t.x = this.def.terrain[0].length * this.box.c / 2; t.y = this.box.my + 66 - this.box.fy; // just under the winning bar, clear of the companies
    this.words.addChild(t); this.banner = { text: t, t: 2.4 };
  }
  /** A few words over a company; not where somebody else's still hang, so they never pile up. */
  private word(x: number, y: number, text: string, col: number): void {
    if (this.bits.some((b) => b.kind === "word" && b.t < 0.9 && Math.abs(b.x - x) < 5 && Math.abs(b.y - Math.max(0.5, y)) < 1.1)) return;
    const t = new Text({ text, style: { ...font(17, col), stroke: { color: 0x1a120c, width: 4 } } }); t.anchor.set(0.5); this.words.addChild(t);
    this.bits.push({ kind: "word", t: 0, life: 1.3, x, y: Math.max(0.5, y), dx: 0, dy: -0.8, col, text: t });
  }
  private lookOf(co: { id: string; side: string; officer?: string }): string | undefined {
    if (co.side === "ours") return co.id === this.def.ours[0].id ? "rhea" : co.officer ? RECRUIT[co.officer]?.look : undefined;
    return this.def.coach ? "scarecrow" : this.them === "gloam" ? "gloamguard" : this.armada ? "greysailor" : undefined;
  }
  private whoIs(co: { id: string; side: string; name: string; officer?: string }): string {
    const n = co.side === "theirs" ? co.name : co.id === this.def.ours[0].id ? "Lee" : RECRUIT[co.officer ?? ""]?.short ?? co.name;
    return n.replace(/^The /, "").replace(/^./, (q) => q.toUpperCase());
  }
  private sprite(key: string, tex: Texture): Sprite { let s = this.figures.get(key); if (!s) { s = new Sprite(tex); this.troops.addChild(s); this.figures.set(key, s); } s.texture = tex; s.visible = true; return s; }

  override render(): void {
    if (!this.s || !this.game) return;
    const now = performance.now() / 1000, dt = Math.min(0.1, now - this.last); this.last = now;
    this.drawTroops(dt, this.paused || this.phase !== "field" ? 0 : dt * this.speed, now); this.drawBits(this.paused ? 0 : dt); this.drawBars(); this.drawPanel();
  }

  private drawTroops(dt: number, sim: number, now: number): void {
    const u = this.under.clear(), o = this.over.clear(), { c } = this.box, s = this.s, r = this.game.app.renderer, mid = this.def.terrain[0].length / 2;
    for (const p of this.figures.values()) p.visible = false;
    for (const t of this.names.values()) t.visible = false;
    if (this.tipText) this.tipText.visible = false;
    if (this.phase === "intro" || this.phase === "council") return;
    const told = new Set<PowerKind>(), placed: { x: number; y: number; hw: number }[] = [];
    const won = this.phase === "over" && s.over === "won", me = live(s, "ours").find((q) => q.id === this.sel);
    for (const co of s.cos) {
      let v = this.seen.get(co.id); if (!v || (v.state === "gone" && co.state === "ok")) { v = { ang: co.facing, state: co.state, cheer: 0, shown: 0, shot: 0, mark: "", lift: 0, trick: false }; this.seen.set(co.id, v); }
      if (v.state === "ok" && co.state === "routing") this.ran(co);
      v.state = co.state; if (co.state === "gone") continue;
      const foes = live(s, co.side === "ours" ? "theirs" : "ours").map((e) => ({ e, d: Math.hypot(e.x - co.x, e.y - co.y) })).sort((a, b) => a.d - b.d);
      let da = co.facing - v.ang; while (da > Math.PI) da -= Math.PI * 2; while (da < -Math.PI) da += Math.PI * 2; v.ang += da * Math.min(1, dt * 6);
      const big = co.kind === "horse", most = big ? 6 : 10, n = Math.max(1, Math.round(most * Math.min(1, co.men / co.max))), per = big ? 3 : 5, gx = c * (big ? 0.72 : 0.44), gy = c * (big ? 0.62 : 0.46);
      if (v.shown > n && co.state === "ok") for (let i = n; i < v.shown; i++) this.bits.push({ kind: "star", t: 0, life: 0.7, x: co.x + (Math.random() - 0.5) * 1.6, y: co.y - 0.4, dx: 0, dy: -1, col: GOLD });
      v.shown = n; v.cheer = Math.max(0, v.cheer - dt);
      const fx = Math.cos(v.ang), fy = Math.sin(v.ang), sx = -fy, sy = fx, right = Math.abs(fx) > 0.25 ? fx > 0 : co.side === "ours" ? co.x < mid : co.x > mid, rout = co.state === "routing";
      const moving = rout || co.shaken > 0 || (co.order.kind !== "hold" && co.engaged <= 0), fighting = co.engaged > 0.5 && !rout && co.shaken <= 0, party = (won && !this.sad && co.side === "ours") || v.cheer > 0;
      const power = s.power > 0 ? s.trick?.effect.power?.kind : undefined, trick = power && !rout && TRICK_LOOK[power].on === co.side ? power : undefined; // the trick shows on everybody it works on, for as long as it works
      const run = rout ? !right : right, scale = (c * (big ? 1.36 : 1.24)) / TALL, seed = co.id.length * 1.7 + co.id.charCodeAt(co.id.length - 1), troop = co.side === "ours" ? "ours" : this.them;
      for (let i = 0; i < n; i++) {
        const row = Math.floor(i / per), q = (i % per) - (per - 1) / 2 + (row % 2) * 0.35, ph = now * 9 + i * 2.1 + seed;
        const lunge = fighting ? Math.max(0, Math.sin(ph * 0.75)) * c * 0.22 : 0, hop = party ? Math.abs(Math.sin(now * 7 + i)) * c * 0.35 : moving && sim ? Math.abs(Math.sin(ph)) * c * 0.07 : 0;
        const x = co.x * c + sx * q * gx + fx * (0.25 * c - row * gy + lunge) + (rout ? Math.sin(i * 5 + now * 6) * c * 0.3 : 0), y = co.y * c + sy * q * gx + fy * (0.25 * c - row * gy + lunge);
        const sp = this.sprite(`${co.id}:${i}`, soldier(r, co.kind, troop, moving && sim > 0 && Math.sin(ph) > 0)); sp.anchor.set(FOOT.x, FOOT.y); sp.scale.set(run ? scale : -scale, scale);
        sp.x = x; sp.y = y - hop; sp.zIndex = y; sp.rotation = (fighting ? Math.sin(ph * 0.75) * 0.22 : 0) * (run ? 1 : -1); sp.tint = trick ? TRICK_LOOK[trick].tint : fighting && s.t - co.hitAt < 0.12 && i % 3 === Math.floor(now * 8) % 3 ? 0xffb0a0 : 0xffffff;
        if (i % 2 === 0) u.ellipse(x, y, c * 0.3, c * 0.1).fill({ color: 0x000000, alpha: 0.2 });
      }
      // whoever leads them, standing in front; Charlee stays at Lee's heels
      const look = this.lookOf(co), L = look ? leader(look, () => { this.key = ""; }) : undefined, bx = co.x * c + fx * c * 0.45, by = co.y * c + fy * c * 0.45 + c * 0.35;
      if (L) {
        const k = (c * 2.05) / L.h, ph = now * 8 + seed, sp = this.sprite(`${co.id}:L`, L.fig); sp.anchor.set(0.5, 0.98); sp.scale.set(k * (run !== L.left ? 1 : -1), k);
        sp.x = bx + (fighting ? fx * Math.max(0, Math.sin(ph * 0.7)) * c * 0.25 : 0); sp.y = by - (party ? Math.abs(Math.sin(now * 6)) * c * 0.4 : moving && sim ? Math.abs(Math.sin(ph)) * c * 0.08 : 0); sp.zIndex = by; sp.rotation = fighting ? Math.sin(ph * 0.7) * 0.1 : 0;
        u.ellipse(bx, by, c * 0.45, c * 0.14).fill({ color: 0x000000, alpha: 0.25 });
        const d = co.id === this.def.ours[0].id && co.side === "ours" ? leader("ash", () => {}) : undefined;
        if (d) { const q = this.sprite(`${co.id}:D`, d.fig), kd = (c * 1.05) / d.h; q.anchor.set(0.5, 0.98); q.scale.set(kd * (run !== d.left ? 1 : -1), kd); q.x = bx - (run ? 1 : -1) * c * 1.15; q.y = by + c * 0.12 - (party ? Math.abs(Math.sin(now * 8 + 1)) * c * 0.3 : 0); q.zIndex = by + 0.1; }
      }
      if (rout) { o.moveTo(bx, by - c * 1.6).lineTo(bx, by - c * 2.6).stroke({ color: 0x4a3018, width: 2.5 }).poly([bx, by - c * 2.6, bx + c * 0.8, by - c * 2.45 + Math.sin(now * 8) * 2, bx, by - c * 2.05]).fill({ color: 0xffffff }); continue; }
      // arrows
      if (co.kind === "bow" && sim && !fighting && co.shaken <= 0) {
        const t = foes.find((q) => q.d < 7 && (!co.order.target || co.order.target === q.e.id))?.e; v.shot -= sim;
        if (t && v.shot <= 0) { v.shot = 0.28; const life = 0.55, x = co.x + (Math.random() - 0.5) * 1.6, y = co.y - 0.5; this.bits.push({ kind: "arrow", t: 0, life, x, y, dx: (t.x + (Math.random() - 0.5) * 1.4 - x) / life, dy: (t.y - 0.3 - y) / life, col: co.side === "ours" ? 0xeaf4ff : 0xffe0d0 }); }
      }
      // dust where they meet, and a word the first time they do
      if (fighting && sim) {
        if (Math.random() < sim * 5) this.bits.push({ kind: "puff", t: 0, life: 0.6, x: co.x + fx * 0.7 + (Math.random() - 0.5) * 1.8, y: co.y + fy * 0.6 + 0.2, dx: 0, dy: -0.5, col: 0xffffff });
        const e = foes[0]?.e; if (co.side === "ours" && e && v.mark !== e.id) { v.mark = e.id; const m = matchUp(co.kind, e.kind); if (m) this.word(co.x, co.y - 2.2, `${KIND_WORD[m > 0 ? co.kind : e.kind]} beat ${KIND_WORD[m > 0 ? e.kind : co.kind].toLowerCase()}!`, m > 0 ? GOOD : BAD); }
      }
      if (trick && !v.trick && !told.has(trick)) this.word(co.x, co.y - 1.6, TRICK_LOOK[trick].say, co.side === "ours" ? GOOD : 0xffffff);
      if (trick) told.add(trick); v.trick = !!trick; // one of them says it for everybody
      if (trick && sim && Math.random() < sim * TRICK_LOOK[trick].puffs) this.bits.push({ kind: trick === "cheer" ? "star" : "puff", t: 0, life: 1.1, x: co.x + (Math.random() - 0.5) * 2.6, y: co.y + (Math.random() - 0.7) * 1.8, dx: 0.3, dy: -0.25, col: TRICK_LOOK[trick].puff, big: 2.6 });
      if (co.shaken > 0) o.circle(bx, by - c * 2.4, c * 0.3).fill({ color: 0xffffff }).rect(bx - 1.5, by - c * 2.58, 3, c * 0.2).fill({ color: RED }).circle(bx, by - c * 2.27, 1.8).fill({ color: RED });
      // the ring round the one picked, and where it's off to
      if (me && co === me && this.phase === "field") {
        u.ellipse(co.x * c, co.y * c + c * 0.1, c * 1.65, c * 1.05).stroke({ color: GOLD, width: 4, alpha: 0.75 + 0.25 * Math.sin(now * 5) });
        const od = co.pending?.order ?? co.order, tg = od.target ? s.cos.find((q) => q.id === od.target) : undefined, to = tg ? [tg.x, tg.y] : od.to;
        if (to) { const dx = to[0] - co.x, dy = to[1] - co.y, d = Math.hypot(dx, dy); for (let k = 1.7; k < d - 0.9; k += 0.8) u.circle((co.x + (dx * k) / d) * c, (co.y + (dy * k) / d) * c, 3).fill({ color: GOLD }); if (!tg) u.circle(to[0] * c, to[1] * c, c * 0.4).stroke({ color: GOLD, width: 3 }); }
      }
      // the badge, how they are bearing up, and who they are
      v.lift += ((co.side === "ours" && co.engaged > 0 ? 1 : 0) - v.lift) * Math.min(1, dt * 5);
      const w = c * 2.1, x0 = co.x * c - w / 2 + c * 0.35, y0 = co.y * c + c * (0.85 - v.lift * (L ? 3 : 2.5)), hp = heart(co);
      o.roundRect(x0 - 1.5, y0 - 1.5, w + 3, 9, 4).fill({ color: 0x1a120c }).roundRect(x0, y0, Math.max(3, w * hp), 6, 3).fill({ color: barColour(hp) });
      badge(o, co.kind, x0 - c * 0.2, y0 + 3, c * 0.42, co.side === "ours" ? BLUE : RED);
      if (me && co.side === "theirs" && this.phase === "field") { // who the one picked beats (green, up), and who beats it (red, down)
        const m = matchUp(me.kind, co.kind), ax = x0 - c * 0.62 - 12, ay = y0 + 3 + Math.sin(now * 5) * 2; // beside their own badge, so there's no doubt whose it is
        if (m > 0) o.poly([ax - 9, ay + 5, ax, ay - 8, ax + 9, ay + 5]).fill({ color: GOOD }).stroke({ color: 0x1a120c, width: 2 }); else if (m < 0) o.poly([ax - 9, ay - 6, ax, ay + 7, ax + 9, ay - 6]).fill({ color: BAD }).stroke({ color: 0x1a120c, width: 2 });
      }
      let t = this.names.get(co.id); if (!t) { t = new Text({ text: this.whoIs(co), style: { ...font(16, co.side === "ours" ? 0xe4f0ff : 0xffe0d4), stroke: { color: 0x1a120c, width: 4 } } }); t.anchor.set(0.5, 0); this.words.addChildAt(t, 0); this.names.set(co.id, t); }
      t.x = co.x * c; t.y = v.lift > 0.5 ? y0 - 24 : y0 + 8; // in a crowd, only the names there is room for, and the enemy's only while they aren't fighting (their badge says what they are)
      const hw = t.width / 2, hit = placed.some((q) => Math.abs(q.x - t!.x) < q.hw + hw && Math.abs(q.y - t!.y) < 16); t.visible = !hit && !(co.side === "theirs" && co.engaged > 0); if (t.visible) placed.push({ x: t.x, y: t.y, hw });
    }
    if (this.phase === "field" && this.cur.on) this.drawCursor(o, now, me);
  }

  /** A company gives up and runs: say so, and let the others cheer. */
  private ran(co: Company): void {
    for (const c of live(this.s, co.side === "ours" ? "theirs" : "ours")) { const v = this.seen.get(c.id); if (v && !this.sad) v.cheer = 1.6; }
    if (co.side === "theirs") { if (!this.sad) sfx.good(this.s.cos.filter((c) => c.side === "theirs" && c.state !== "ok").length); } else sfx.miss();
    const said = this.def.coach ? ["Flump!"] : this.sad ? ["Fall back!"] : ["Run away!", "Leg it!", "I want my tea!", "We're going home!", "Not the hat!"];
    this.word(co.x, co.y - 1, co.side === "theirs" ? said[Math.floor(Math.random() * said.length)] : "Back to camp!", 0xffffff);
    for (let i = 0; i < 6; i++) this.bits.push({ kind: "puff", t: 0, life: 0.7, x: co.x + (Math.random() - 0.5) * 2, y: co.y, dx: Math.random() - 0.5, dy: -0.7, col: 0xffffff });
  }

  private drawCursor(o: Graphics, now: number, me?: Company): void {
    const { c } = this.box, x = this.cur.x * c, y = this.cur.y * c, r = c * 0.75, near = this.aim(this.cur.x, this.cur.y);
    const t = terrainAt(this.s, this.cur.x, this.cur.y), no = !near && (t === "wall" || t === "water"), m = me && near?.side === "theirs" ? matchUp(me.kind, near.kind) : 0;
    const say = near ? near.side === "ours" ? (near.id === this.sel ? "Dig in here" : "Pick them") : !me ? near.name : m > 0 ? `Attack! ${KIND_WORD[me.kind]} beat ${KIND_WORD[near.kind].toLowerCase()}` : m < 0 ? `Careful! ${KIND_WORD[near.kind]} beat ${KIND_WORD[me.kind].toLowerCase()}` : "Attack: a fair fight"
      : no ? "Can't go there" : t === "hill" ? "Go here: high ground, safer" : t === "woods" ? "Go here: cover from arrows" : t === "ford" ? "Go here: slow, and easy to hit" : t === "gate" ? "Go here: a good spot to hold" : "Go here";
    const col = near ? (near.side === "ours" ? 0x9ad0ff : m > 0 ? GOOD : m < 0 ? BAD : 0xffffff) : no ? 0xaaaaaa : 0xfff0b0;
    o.circle(x, y, r).stroke({ color: 0x000000, width: 6, alpha: 0.5 }).circle(x, y, r).stroke({ color: col, width: 3.5, alpha: 0.75 + 0.25 * Math.sin(now * 6) });
    for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) o.moveTo(x + dx * r * 0.6, y + dy * r * 0.6).lineTo(x + dx * r * 1.4, y + dy * r * 1.4).stroke({ color: col, width: 3.5 });
    if (!this.tipText) { this.tipText = new Text({ text: "", style: { ...font(17, "#ffffff"), stroke: { color: 0x1a120c, width: 5 } } }); this.tipText.anchor.set(0.5); this.words.addChild(this.tipText); }
    const q = this.tipText; q.visible = !(near?.side === "ours" && near.engaged > 0); if (q.text !== say) q.text = say; q.tint = col; const half = q.width / 2 + 4; q.x = Math.max(half, Math.min(this.def.terrain[0].length * c - half, x)); q.y = near && near.engaged > 0 ? this.box.fh - 14 : y - r - 16 < 8 ? y + r + 18 : y - r - 16; // in a scrum the words go to the foot of the field
  }

  private drawBits(dt: number): void {
    const o = this.over, { c } = this.box; this.paperTick += dt;
    if (this.phase === "over" && this.s.over === "won" && !this.sad && this.paperTick > 0.035) { this.paperTick = 0; this.bits.push({ kind: "paper", t: 0, life: 3.2, x: Math.random() * this.def.terrain[0].length, y: -1.5, dx: (Math.random() - 0.5) * 2, dy: 4 + Math.random() * 3, col: [GOLD, BLUE, 0xff7ab0, GOOD, 0xffffff][Math.floor(Math.random() * 5)] }); }
    this.bits = this.bits.filter((b) => {
      b.t += dt; b.x += b.dx * dt; b.y += b.dy * dt; const f = b.t / b.life; if (f >= 1) { b.text?.destroy(); return false; }
      const x = b.x * c, y = b.y * c;
      if (b.kind === "arrow") { const lift = Math.sin(f * Math.PI) * c * 1.3, a = Math.atan2(b.dy - Math.cos(f * Math.PI) * 7, b.dx), k = c * 0.35; o.moveTo(x - Math.cos(a) * k, y - lift - Math.sin(a) * k).lineTo(x + Math.cos(a) * k, y - lift + Math.sin(a) * k).stroke({ color: b.col, width: 2.4, cap: "round" }); }
      else if (b.kind === "puff") o.circle(x, y, c * (0.15 + f * 0.35) * (b.big ?? 1)).fill({ color: b.col, alpha: 0.4 * (1 - f) });
      else if (b.kind === "star") o.star(x, y, 5, c * 0.28, c * 0.12, f * 4).fill({ color: b.col, alpha: 1 - f });
      else if (b.kind === "paper") o.rect(x + Math.sin(b.t * 5 + b.x) * c * 0.3, y, 6, 4 + 5 * Math.abs(Math.sin(b.t * 9))).fill({ color: b.col, alpha: Math.min(1, (1 - f) * 3) });
      else if (b.text) { b.text.x = x; b.text.y = y; b.text.alpha = Math.min(1, (1 - f) * 2.5); }
      return true;
    });
    if (this.banner) { const b = this.banner; b.t -= dt; b.text.alpha = Math.max(0, Math.min(1, b.t * 2)); b.text.scale.set(1 + Math.max(0, b.t - 2.2) * 2); if (b.t <= 0) { b.text.destroy(); this.banner = undefined; } }
  }

  // ---------------- the bar at the top, and the bars on the cards ----------------
  private barAt(): { x: number; y: number; w: number } { const { fw, mx, my } = this.box, w = Math.min(560, fw - 230); return { x: mx + fw / 2 - w / 2, y: my + 14, w }; }
  private drawBars(): void {
    const g = this.bars.clear(); if (this.phase !== "field" && this.phase !== "over") return;
    const { x, y, w } = this.barAt(), a = standing(this.s, "ours"), b = standing(this.s, "theirs"); this.pull += ((a + b > 0 ? a / (a + b) : 0.5) - this.pull) * 0.08;
    g.roundRect(x - 4, y - 4, w + 8, 28, 14).fill({ color: 0x14100c, alpha: 0.95 }).stroke({ color: GOLD, width: 2 }).roundRect(x, y, w, 20, 10).fill({ color: RED }).roundRect(x, y, Math.max(20, w * this.pull), 20, 10).fill({ color: BLUE });
    g.rect(x + 8, y + 3, Math.max(4, w * this.pull - 16), 5).fill({ color: 0xffffff, alpha: 0.25 }).moveTo(x + w / 2, y - 4).lineTo(x + w / 2, y + 24).stroke({ color: 0xffffff, width: 2, alpha: 0.5 }).circle(x + w * this.pull, y + 10, 13).fill({ color: GOLD }).stroke({ color: 0x14100c, width: 3 });
    if (this.phase === "over") return;
    for (const q of this.cardBars) { const co = this.s.cos.find((k) => k.id === q.id); if (co) { const hp = heart(co); g.roundRect(q.x, q.y, q.w, 6, 3).fill({ color: 0x3a2c20 }).roundRect(q.x, q.y, Math.max(4, q.w * hp), 6, 3).fill({ color: barColour(hp) }); } }
    const t = this.trickBar; if (t && this.s.trick) { const f = 1 - this.s.ready / (TRICK_WAIT + (this.s.trick.effect.power?.secs ?? 0)); g.roundRect(t.x, t.y, Math.max(4, t.w * f), t.h, 4).fill({ color: f >= 1 ? GOLD : 0x8a7a50 }); }
  }

  // ---------------- the panel, the council and the result ----------------
  private status(co: Company): [string, number] {
    if (this.phase === "over") return this.s.over === "won" && !this.sad ? ["Hooray!", GOLD] : ["Getting their puff back", 0xffe39a];
    if (co.shaken > 0) return ["Frightened!", BAD];
    if (heart(co) < 0.28) return ["Nearly done in!", BAD];
    if (co.engaged > 0 && !led(this.s, co)) return ["Needs an order!", 0xffb060];
    if (co.engaged > 0) { const e = live(this.s, "theirs").sort((a, b) => Math.hypot(a.x - co.x, a.y - co.y) - Math.hypot(b.x - co.x, b.y - co.y))[0], m = e ? matchUp(co.kind, e.kind) : 0; return m > 0 ? ["Good fight", GOOD] : m < 0 ? ["In a bad fight!", 0xffb060] : ["Fighting", 0xffffff]; }
    return co.order.dig ? ["Dug in", GOLD] : co.order.kind === "hold" ? ["Waiting for you", 0xffe39a] : ["On the way", 0xb8d8ff];
  }
  private drawPanel(): void {
    const s = this.s, ours = s.cos.filter((c) => c.side === "ours" && c.state === "ok"), left = Math.ceil(timeLeft(s) / 5) * 5;
    const key = [this.phase, this.introAt, this.focus, this.stepNo, this.sel, this.paused, this.speed, left, padState.used, s.ready > 0, s.power > 0, s.waiting.map((c) => c.id).join(), ours.map((c) => c.id + this.status(c)[0]).join(), this.stratagem.join(), JSON.stringify(this.officerOf), this.def.ours.map((c) => c.id).join(), this.phase === "over" && Math.min(4, Math.floor((this.clock - this.overAt) / 0.8))].join("|");
    if (key === this.key) return; this.key = key;
    this.panel.removeChildren().forEach((x) => x.destroy({ children: true })); this.spots = []; this.cardBars = []; this.trickBar = undefined; this.drawLesson(); this.bars.eventMode = "none";
    if (this.phase === "intro") this.drawIntro(); else if (this.phase === "council") this.drawCouncil(); else { const f = this.focus; if (this.phase === "over") this.focus = -1; this.drawCards(ours, left); if (this.phase === "over") { this.focus = f; this.spots = []; if (this.s.over !== "won" || this.clock - this.overAt >= 1.6) this.drawOver(); } } // only the result's own buttons take the focus
  }
  private txt(t: string, x: number, y: number, size: number, fill: number | string = 0xf2e3c4, bold = true, wrap = 0, line = 0): Text { const o = new Text({ text: t, style: { ...font(size, fill, bold), ...(wrap ? { wordWrap: true, wordWrapWidth: wrap } : {}), ...(line ? { stroke: { color: 0x1a120c, width: line } } : {}), lineHeight: Math.round(size * 1.28) } }); o.x = x; o.y = y; this.panel.addChild(o); return o; }
  private fit(t: Text, w: number): Text { if (t.width > w) t.scale.set(w / t.width); return t; }
  private frame(x: number, y: number, w: number, h: number): void { const g = new Graphics().roundRect(x, y, w, h, 14).fill({ color: 0x14100c, alpha: 0.95 }).roundRect(x, y, w, h, 14).stroke({ color: GOLD, width: 2.5 }); g.eventMode = "static"; this.panel.addChild(g); }
  private button(label: string, x: number, y: number, w: number, h: number, on: () => void, lit = false, alt?: () => void): void {
    const menu = this.phase !== "field", focus = menu && this.spots.length === this.focus; if (menu) this.spots.push({ x, y, w, h, on, alt });
    const g = new Graphics().roundRect(x, y, w, h, 9).fill({ color: focus ? 0x7a5a24 : lit ? 0x4a3818 : 0x2a2018 }).stroke({ color: focus ? 0xfff6c8 : lit ? GOLD : 0x8a7038, width: focus ? 4 : 2 });
    g.eventMode = "static"; g.cursor = "pointer"; g.on("pointertap", (e) => { e.stopPropagation(); on(); this.key = ""; }); this.panel.addChild(g);
    if (label) { const t = this.fit(this.txt(label, 0, 0, 18, 0xfff4dc), w - 16); t.x = x + (w - t.width) / 2; t.y = y + (h - t.height) / 2; }
  }
  private face(co: { id: string; side: string; officer?: string }, x: number, y: number, size: number): void {
    const look = this.lookOf(co), L = look ? leader(look, () => { this.key = ""; }) : undefined; this.panel.addChild(new Graphics().roundRect(x, y, size, size, 8).fill({ color: co.side === "ours" ? 0x2a4a80 : 0x7a2a20 }));
    if (L) { const s = new Sprite(L.head), m = new Graphics().roundRect(x, y, size, size, 8).fill(0xffffff); s.x = x; s.y = y; s.width = s.height = size; this.panel.addChild(m, s); s.mask = m; }
    else { const s = new Sprite(soldier(this.game.app.renderer, "foot", co.side === "ours" ? "ours" : this.them, false)); s.anchor.set(0.5); s.scale.set(size / 40); s.x = x + size / 2; s.y = y + size * 0.36; this.panel.addChild(s); }
  }
  /** What beats what, as a little row. */
  private chart(x: number, y: number, w: number): void {
    const g = new Graphics(), ks: Kind[] = ["foot", "pike", "horse", "bow", "foot"], slim = w < 340, x1 = x + (slim ? 28 : 15), d = (w - (slim ? 43 : 30)) / 4; this.panel.addChild(g); // slim: the second Swords needs no word
    ks.forEach((k, i) => { badge(g, k, x1 + i * d, y + 15, 14, 0x5a6a80); if (i < 4) { const a = x1 + i * d + 19, b = a + d - 38; g.moveTo(a, y + 15).lineTo(b, y + 15).stroke({ color: GOOD, width: 3 }).poly([b - 1, y + 9, b + 7, y + 15, b - 1, y + 21]).fill({ color: GOOD }); } });
    ks.forEach((k, i) => { if (slim && i === 4) return; const t = this.fit(this.txt(KIND_WORD[k], 0, y + 31, 16, 0xd8ccb4, !slim), d - 5); t.x = Math.max(x, Math.min(x + w - t.width, x1 + i * d - t.width / 2)); });
  }

  private drawCards(ours: Company[], left: number): void {
    const { w, h, mx, my, pw, wide, fw, fy, fh } = this.box, pad = padState.used, x = wide ? w - mx - pw : mx, H = wide ? h - 2 * my : Math.round(h * 0.34), y0 = wide ? my : h - my - H, bar = this.barAt();
    // each side's name at its end of the bar
    const room = (fw - bar.w) / 2 - 18, a = this.fit(this.txt("Lee", 0, my + 12, 19, 0xcfe4ff, true, 0, 4), room); a.x = bar.x - 14 - a.width;
    this.fit(this.txt(this.def.coach ? "Straw" : this.them === "gloam" ? "The Gloam" : this.armada ? "Armada" : this.def.foeName ?? "Them", bar.x + bar.w + 12, my + 12, 19, 0xffd4c8, true, 0, 4), room);
    this.frame(x, y0, pw, H); let y = y0 + 10; const st = this.s.trick, ready = this.s.ready <= 0, k = (kb: string, pd: string) => (device.taps ? "" : `${pad ? pd : kb}: `);
    if (!wide) { this.button(this.paused ? "Go!" : "Pause", x + 10, y, 90, 40, () => this.stop()); if (st) this.button(ready ? st.name : "Getting ready...", x + 110, y, pw - 120, 40, () => this.trick(), ready); y += 50; ours.slice(0, Math.floor((H - 70) / 44)).forEach((c) => { this.card(c, x + 8, y, pw - 16, 40); y += 44; }); return; }
    const t = this.fit(this.txt(this.def.name, x + 14, y, 20, 0xfff4dc), pw - 28); y += t.height + 2;
    this.txt(this.def.coach ? "Practice" : left <= 0 ? "Time's up" : `${left >= 60 ? `${Math.floor(left / 60)} min ` : ""}${left % 60 ? `${left % 60} sec ` : ""}till ${this.def.hold ? "dark" : "sunset"}`, x + 14, y, 16, 0xe0c070); y += 25;
    for (const c of ours) { this.card(c, x + 8, y, pw - 16, 49); y += 54; }
    const rest = this.s.waiting.filter((c) => c.side === "ours"); if (rest.length) this.txt(`Waiting at camp: ${rest.length}`, x + 14, y + 2, 16, 0xbfd4f0);
    // from the bottom up: the chart, the buttons, the trick
    let b = y0 + H - 60; this.chart(x + 6, b, pw - 12); b -= 48;
    this.button(`${k("Space", "X")}${this.paused ? "Go!" : "Pause"}`, x + 10, b, (pw - 28) / 2, 40, () => this.stop(), this.paused); this.button(`${k("T", "LT")}Speed ${this.speed}`, x + 18 + (pw - 28) / 2, b, (pw - 28) / 2, 40, () => { this.speed = this.speed % 3 + 1; });
    if (st) { b -= 92; this.button("", x + 10, b, pw - 20, 84, () => this.trick(), ready); this.trickBar = { x: x + 18, y: b + 72, w: pw - 36, h: 7 };
      this.fit(this.txt(`${k("R", "Y")}${st.name}`, x + 20, b + 5, 19, ready ? GOLD : 0xa89878), pw - 40); const d = this.txt(this.s.over ? this.s.over === "won" ? this.sad ? "" : "Well done, everybody." : "Better luck next time." : this.s.power > 0 ? "It's working!" : ready ? st.effect.power!.does : "Getting ready again...", x + 20, b + 28, 16, ready || this.s.power > 0 ? 0xf2e3c4 : 0xa89878, false, pw - 40); d.style.lineHeight = 19; }
    if (this.paused && this.phase === "field" && !this.def.coach) { const p = this.txt("PAUSED: give your orders, then carry on", 0, fy + fh - 44, 24, 0xffffff, true, 0, 6); p.x = mx + fw / 2 - p.width / 2; }
    if (this.phase === "field") { const hint = this.fit(this.txt(pad ? "Stick: move     A: pick, attack or go     RB: next company     Y: trick     X: pause" : device.taps ? "Tap a blue company, then where it should go, or who to attack" : "Arrows: move     Enter: pick, attack or go     Tab: next company     R: trick     Space: pause", 0, h - my - 24, 17, 0xfff4dc, true, 0, 4), fw - 10); hint.x = mx + fw / 2 - hint.width / 2; this.panel.addChildAt(new Graphics().roundRect(hint.x - 10, hint.y - 3, hint.width + 20, hint.height + 6, 8).fill({ color: 0x1a120c, alpha: 0.72 }), 0); }
  }
  private card(c: Company, x: number, y: number, w: number, h: number): void {
    const on = c.id === this.sel, g = new Graphics().roundRect(x, y, w, h, 9).fill({ color: on ? 0x5a4420 : 0x241c14 }).stroke({ color: on ? GOLD : 0x5a4a2c, width: on ? 3 : 1.5 }); g.eventMode = "static"; g.cursor = "pointer";
    g.on("pointertap", (e) => { e.stopPropagation(); this.sel = c.id; this.cur.x = c.x; this.cur.y = c.y; this.key = ""; sfx.bump(); }); this.panel.addChild(g);
    this.face(c, x + 4, y + 4, h - 8); const b = new Graphics(); badge(b, c.kind, x + h + 8, y + 15, 10, BLUE); this.panel.addChild(b);
    const [say, col] = this.status(c); const tx = x + h + 23, room = x + w - 8 - tx; this.fit(this.txt(this.whoIs(c), tx, y + 1, 17, 0xfff4dc), room); this.fit(this.txt(say, tx, y + h * 0.4 - 1, 16, col, false), room);
    this.cardBars.push({ id: c.id, x: x + h + 2, y: y + h - 10, w: w - h - 12 });
  }

  private drawIntro(): void {
    const { w, h } = this.box, bw = Math.min(700, w - 40), body = this.txt(this.def.intro[this.introAt], 0, 0, 22, 0xf2e3c4, false, bw - 48), bh = body.height + 130, x = (w - bw) / 2, y = (h - bh) / 2;
    this.panel.removeChild(body); this.frame(x, y, bw, bh); this.panel.addChild(body); this.fit(this.txt(this.def.name, x + 24, y + 18, 27, 0xfff4dc), bw - 48); body.x = x + 24; body.y = y + 62; this.focus = 0;
    this.button(device.taps ? "Go on" : `${padState.used ? "A" : "Enter"}: Go on`, x + bw - 184, y + bh - 58, 160, 42, () => this.next());
  }

  /** The council: who has come, who starts, what they're up against, one trick, and off. */
  private drawCouncil(): void {
    const { w, h, mx, my } = this.box, s = this.s, one = w < 760, bw = Math.min(1150, w - 2 * mx), bh = h - 2 * my, x = (w - bw) / 2, top = this.def.coach ? 48 : 0, y0 = my + top, foot = my + bh, all = [...s.cos, ...s.waiting];
    this.frame(x, y0, bw, bh - top); this.fit(this.txt(`War council: ${this.def.name}`, x + 22, y0 + 10, 26, 0xfff4dc), bw - 44);
    const col = one ? bw - 32 : Math.round(bw * 0.5), rx = one ? x + 16 : x + col + 38, rw = one ? bw - 32 : bw - col - 58; let y = y0 + 50;
    const ours = this.def.ours.slice(0, brings(this.def)), most = this.def.most ?? 5, rowH = Math.min(54, Math.floor((foot - y - 58) / Math.max(ours.length, 6))), avg = all.filter((c) => c.side === "ours").reduce((n, c) => n + worth(c), 0) / Math.max(1, ours.length);
    this.txt("Your side", x + 22, y, 19, GOLD); const hint = this.txt(device.taps ? "Tap one to change who leads" : `${padState.used ? "A" : "Enter"}: change leader${this.def.ours.length > most ? `   ${padState.used ? "X" : "Q"}: swap` : ""}`, 0, y + 1, 16, 0xbfae8e, false); hint.x = x + 16 + col - hint.width; y += 29;
    ours.forEach((cd, i) => {
      if (i === most) { this.txt("Waiting at camp: they march on when someone tires", x + 22, y, 16, 0xbfd4f0, false); y += 23; }
      const co = all.find((q) => q.id === cd.id); if (!co) return; const my2 = y + (rowH - 5) / 2;
      this.button("", x + 16, y, col, rowH - 5, () => this.cycleOfficer(cd.id), false, i ? () => this.swap(cd.id) : undefined);
      this.face({ ...co, officer: this.officerOf[cd.id] }, x + 20, y + 4, rowH - 13); const g = new Graphics(); badge(g, cd.kind, x + rowH + 24, my2, 12, BLUE);
      const stars = Math.max(1, Math.min(5, Math.round((worth(co) / avg) * 3))); for (let k = 0; k < 5; k++) g.star(x + 16 + col - 92 + k * 18, my2, 5, 8, 3.6).fill({ color: k < stars ? GOLD : 0x4a3e28 });
      this.panel.addChild(g);
      const who = i ? this.officerOf[cd.id] ? RECRUIT[this.officerOf[cd.id]]?.short ?? this.nameOf(this.officerOf[cd.id]) : cd.officer === "mayor" ? "" /* the Mayor leads his own */ : "needs a leader" : "", room = col - rowH - 150, nm = this.fit(this.txt(cd.name, x + rowH + 42, my2 - 12, 18, 0xfff4dc), who && !cd.name.includes(who) ? room * 0.6 : room);
      if (who && !cd.name.includes(who)) this.fit(this.txt(who === "needs a leader" ? who : `led by ${who}`, x + rowH + 50 + nm.width, my2 - 10, 16, 0xbfae8e, false), room - nm.width - 8);
      y += rowH;
    });
    // their side, the ground, and the trick
    let ry = one ? y + 10 : y0 + 50; this.txt(this.them === "gloam" ? "The Gloam's side" : this.armada ? "The Armada's side" : "Their side", rx, ry, 19, 0xff9a86); ry += 29;
    const g = new Graphics(); this.panel.addChild(g); let tx = rx + 14;
    for (const k of ["foot", "pike", "horse", "bow"] as Kind[]) { const n = all.filter((c) => c.side === "theirs" && c.kind === k).length; if (!n) continue; badge(g, k, tx, ry + 13, 13, RED); const t = this.txt(`${n} ${n === 1 ? { foot: "sword", pike: "spear", bow: "bow", horse: "rider" }[k] : KIND_WORD[k].toLowerCase()}`, tx + 19, ry + 2, 17, 0xfff4dc); tx += t.width + 42; } ry += 36;
    this.txt("What beats what", rx, ry, 17, GOOD); ry += 25; this.chart(rx, ry, Math.min(rw, 420)); ry += 62;
    if (this.def.tip) ry += this.txt(`The ground: ${this.def.tip}`, rx, ry, 17, 0xcfe8b0, false, rw).height + 10;
    this.txt("Pick a trick to play in the battle", rx, ry, 19, GOLD); ry += 29;
    for (const st of this.def.stratagems) {
      const on = this.stratagem.includes(st.id), H = on ? 124 : 42; this.button("", rx, ry, rw, H, () => { this.stratagem = [st.id]; this.s = this.build(); sfx.choose(); }, on); this.fit(this.txt(st.name, rx + 14, ry + 8, 19, on ? GOLD : 0xf2e3c4), rw - 28);
      if (on) { const a = this.txt(st.text, rx + 14, ry + 34, 16, 0xd8ccb4, false, rw - 28); if (a.height > 60) a.scale.set(60 / a.height); this.fit(this.txt(st.effect.power?.does ?? "", rx + 14, ry + 97, 16, 0xffe39a), rw - 28); } ry += H + 8;
    }
    if (this.def.back) this.button(device.taps ? this.tried ? "Go home" : "Not now" : `${padState.used ? "B" : "Esc"}: ${this.tried ? "Go home" : "Not now"}`, x + bw - 234 - 186, foot - 60, 170, 46, () => this.leave());
    this.button(device.taps ? "To battle!" : `${this.focus === this.spots.length ? (padState.used ? "A: " : "Enter: ") : ""}To battle!`, x + bw - 234, foot - 60, 210, 46, () => this.toField(), true);
  }
  /** Swaps a company with one waiting (or one waiting with the last that starts). */
  private swap(id: string): void {
    const most = this.def.most ?? 5, ours = [...this.def.ours], i = ours.findIndex((c) => c.id === id), n = Math.min(ours.length, brings(this.def)); if (n <= most) { sfx.bump(); return; }
    const j = i < most ? most + (this.swapped++ % (n - most)) : most - 1; [ours[i], ours[j]] = [{ ...ours[j], at: ours[i].at }, { ...ours[i], at: ours[j].at }];
    this.def = { ...this.def, ours }; this.s = this.build(); sfx.choose();
  }

  private drawOver(): void {
    const { mx, fw, h } = this.box, s = this.s, won = s.over === "won", bw = Math.min(640, fw - 20), x = mx + (fw - bw) / 2, bh = won ? 268 : this.def.stake ? 340 : 290, y = (h - bh) / 2;
    this.frame(x, y, bw, bh); const mid = (t: string, yy: number, size: number, fill: number, bold = false) => { const o = this.txt(t, 0, yy, size, fill, bold, bw - 50); o.style.align = "center"; o.x = x + (bw - o.width) / 2; return o.height; };
    let yy = y + 14; yy += mid(won ? this.sad ? "The battle is won" : "VICTORY!" : "Everyone fall back!", yy, won && !this.sad ? 54 : 34, won ? GOLD : 0xffc8b8, true) + 4;
    yy += mid(won ? `${this.def.won}. ${this.def.wonNote ?? ""}` : `${this.def.lost}. Nobody is hurt, only out of puff.`, yy, 20, 0xf2e3c4) + 8;
    if (won && this.sad) mid("Nobody is hurt. Nobody feels much like cheering, either.", yy, 20, 0xf2e3c4); else if (won) { const star = [...s.cos, ...s.waiting].filter((c) => c.side === "ours").sort((a, b) => b.broke * 100 + b.kills - a.broke * 100 - a.kills)[0]; if (star) mid(`Star of the battle: ${star.name}${star.broke ? `, who sent ${star.broke} running` : ""}!`, yy, 20, GOLD, true); }
    else { yy += mid(`Tip: ${this.tip()}`, yy, 19, 0xcfe8b0) + 8; if (this.def.stake) mid(this.def.stake, yy, 19, 0xffc8b8, true); }
    if (this.clock - this.overAt < (won ? 2.4 : 1.6)) return; // a moment to see it, so a button being mashed doesn't skip it
    const ok = device.taps ? "" : padState.used ? "A: " : "Enter: ";
    if (won) this.button(`${ok}${this.sad ? "Go on" : "Hooray!"}`, x + bw / 2 - 90, y + bh - 60, 180, 44, () => this.finish(), true);
    else { this.button(`${this.focus === 1 ? "" : ok}Try again`, x + bw / 2 - 210, y + bh - 60, 200, 44, () => this.again(), true); this.button(`${this.focus === 1 ? ok : ""}${this.def.quit ?? "Go home"}`, x + bw / 2 + 10, y + bh - 60, 200, 44, () => this.finish()); }
  }
  /** One useful thing to try next time, from what went wrong. */
  private tip(): string {
    const s = this.s, mine = new Set([...s.cos, ...s.waiting].filter((c) => c.side === "ours").map((c) => c.kind)), kinds = Object.keys(BEATS) as Kind[], worst = s.cos.filter((c) => c.side === "ours").sort((a, b) => b.badHurt / b.max - a.badHurt / a.max)[0];
    if (this.unplayed && s.trick) return `don't forget your trick, ${s.trick.name}. Play it when the fighting starts.`;
    if (worst && worst.badHurt > worst.max * 0.25) { const foe = kinds.find((k) => BEATS[k] === worst.kind)!, help = kinds.find((k) => BEATS[k] === foe)!; if (!mine.has(help)) return `${KIND_WORD[foe].toLowerCase()} beat ${KIND_WORD[worst.kind].toLowerCase()}. Keep your ${KIND_WORD[worst.kind].toLowerCase()} away from them, and go where the arrows are green.`; return `${KIND_WORD[foe].toLowerCase()} beat ${KIND_WORD[worst.kind].toLowerCase()}. Send your ${KIND_WORD[help].toLowerCase()} at them instead, and look for the green arrows.`; }
    return "pick each company a fight it is good at: follow the green arrows.";
  }
}
