// God Lee: the screens for four minigames (rules in src/edition/minis.ts). Every one works from Input actions alone,
// so a controller plays them as well as a keyboard; prompts use keyFor(). Each ends with onDone(rank), 0 if left early.
import { Assets, Container, Graphics, Sprite, Text, Texture } from "pixi.js";
import type { Game } from "../core/game";
import type { Scene } from "../core/scene";
import { sfx } from "../audio/music";
import { device } from "../core/device";
import { keyFor } from "../core/input";
import { canvas, dropPictures, keep } from "../cutscene/pictures";
import { RANK_NAMES } from "../edition/minigames";
import { CHAINS, LEVELS, LightPuzzle, MOVE_KEY, MOVES, PottleGame, ShadowGame, WhyGame, lightRank, parOf, type Move, type Outline, type Shape } from "../edition/minis";

type Rng = () => number;
const FONT = "Georgia, serif";
const style = (size: number, fill = "#fff4dc") => ({ fontFamily: FONT, fontSize: size, fill, align: "center" as const, wordWrap: true, wordWrapWidth: 700, dropShadow: { color: 0, distance: 1, blur: 3, alpha: 0.9 } });
export const rankName = (r: number): string => (r ? RANK_NAMES[r - 1] : "");

/** What every minigame screen shares: a backdrop, a title/hint line, a bottom line, and leaving with a rank. */
export abstract class MiniScene implements Scene {
  abstract readonly id: string;
  readonly music = "town";
  readonly view = new Container();
  /** Paintings behind, the live drawing, painted people, a veil for the title and result cards, then the words. */
  protected wall = new Sprite();
  protected g = new Graphics();
  protected mid = new Container();
  protected veil = new Graphics();
  protected hud = new Text({ text: "", style: style(19) });
  protected foot = new Text({ text: "", style: style(16, "#e8d8b8") });
  protected game!: Game;
  protected W = 800; protected H = 450;
  protected phase = "intro";
  protected gone = false;
  constructor(protected best: number, private onDone: (rank: number) => void) {}
  enter(game: Game): void { this.game = game; this.view.addChild(this.wall, this.g, this.mid, this.veil, this.hud, this.foot); this.setup(); }
  exit(): void { for (const t of this.pics.values()) t.destroy(true); this.pics.clear(); dropPictures(); }
  private pics = new Map<string, Texture>();
  /** A piece of a place painting behind everything, cropped round fx, fy (0..1). */
  protected backdrop(id: string, fx: number, fy: number, zoom: number, dim = 0): void {
    const cv = keep(`mini|${id}`, `painted/${id}/ground.webp`, (im) => { const iw = im.naturalWidth, ih = im.naturalHeight, cw = Math.min(iw / zoom, (ih * 16) / 9), ch = (cw * 9) / 16, sx = Math.max(0, Math.min(iw - cw, fx * iw - cw / 2)), sy = Math.max(0, Math.min(ih - ch, fy * ih - ch / 2)); return canvas(1280, 720, dim ? `brightness(${1 - dim})` : "none", (c) => c.drawImage(im, sx, sy, cw, ch, 0, 0, 1280, 720)); });
    if (!cv) return;
    if (!this.pics.has(id)) { const t = Texture.from(cv); this.pics.set(id, t); this.wall.texture = t; }
    const k = Math.max(this.W / 1280, this.H / 720); this.wall.scale.set(k); this.wall.x = (this.W - 1280 * k) / 2; this.wall.y = (this.H - 720 * k) / 2;
  }
  /** A painting of somebody (feet at the sprite's x, y), h tall once it has loaded. */
  protected person(src: string): Sprite { const sp = new Sprite(); sp.anchor.set(0.5, 1); Assets.load<Texture>(src).then((t) => { if (!sp.destroyed) sp.texture = t; }).catch(() => undefined); this.mid.addChild(sp); return sp; }
  protected stand(sp: Sprite, x: number, y: number, h: number, flip = 1): void { const k = sp.texture.height > 1 ? h / sp.texture.height : 0; sp.x = x; sp.y = y; sp.scale.set(k * flip, k); }
  protected dimAll(a: number): void { this.veil.clear(); if (a) this.veil.rect(0, 0, this.W, this.H).fill({ color: 0x0a0610, alpha: a }); }
  resize(w: number, h: number): void { this.W = w; this.H = h; this.hud.style.wordWrapWidth = Math.min(760, w - 40); this.foot.style.wordWrapWidth = Math.min(760, w - 40); }
  protected setup(): void {}
  abstract update(dt: number): void;
  protected get inp() { return this.game.input; }
  protected ok(): boolean { return this.inp.wasPressed("confirm") || this.inp.wasPressed("timing"); }
  protected press(): string { return device.taps ? "Tap" : `Press ${keyFor("confirm")}`; }
  protected finish(rank: number): void { if (this.gone) return; this.gone = true; if ((this.game.scenes.top as unknown) === this) this.game.scenes.pop(); setTimeout(() => this.onDone(rank), 0); }
  protected place(): void {
    this.hud.x = (this.W - this.hud.width) / 2; this.hud.y = this.H * 0.06;
    this.foot.x = (this.W - this.foot.width) / 2; this.foot.y = this.H * 0.94 - this.foot.height;
    if (this.phase !== "intro" && this.phase !== "over" && this.phase !== "end") { this.plate(this.hud); this.plate(this.foot); }
  }
  /** The result card: everything else dimmed, the words on their own plate, a bit bigger. */
  protected card(y: number, x = (this.W - this.hud.width) / 2): void { this.dimAll(0.55); this.foot.text = ""; this.hud.x = x; this.hud.y = this.H * y; this.plate(this.hud); }
  /** A dark plate, so words can be read over any picture. */
  protected plate(t: Text): void { if (t.text) this.veil.roundRect(t.x - 18, t.y - 8, t.width + 36, t.height + 16, 14).fill({ color: 0x140c18, alpha: 0.76 }); }
  protected readonly prizes: boolean = true;
  /** A shared intro card. */
  protected intro(title: string, body: string): void {
    this.dimAll(0.68);
    this.hud.text = `${title}\n\n${body}\n\n${this.prizes ? `Reach Expert to win 2 honey salves. Reach Master to win a cap.${this.best ? `\nYour best so far: ${rankName(this.best)}.` : ""}\n\n` : ""}${this.press()} to start    ${keyFor("cancel")} to leave`;
    this.foot.text = "";
  }
  /** Up/down through a list of choices; returns the index chosen this frame, or -1. */
  protected listPick(n: number, sel: { i: number }): number {
    if (this.inp.wasPressed("up")) { sel.i = (sel.i + n - 1) % n; sfx.next(); }
    if (this.inp.wasPressed("down")) { sel.i = (sel.i + 1) % n; sfx.next(); }
    return this.ok() ? sel.i : -1;
  }
  /** Draws a column of choice boxes and returns their Text labels (reused between frames). */
  private labels: Text[] = [];
  protected drawList(items: string[], sel: number, x: number, y: number, w: number): number {
    while (this.labels.length < items.length) { const t = new Text({ text: "", style: { ...style(17), align: "left" as const } }); this.labels.push(t); this.view.addChild(t); }
    let yy = y;
    this.labels.forEach((t, i) => {
      t.visible = i < items.length; if (!t.visible) return;
      t.text = items[i]; t.style.wordWrapWidth = w - 36;
      const h = Math.max(40, t.height + 16);
      this.g.roundRect(x, yy, w, h, 10).fill({ color: i === sel ? 0x6a4a1a : 0x2a1e14, alpha: 0.92 }).stroke({ color: i === sel ? 0xf2c440 : 0x5a4630, width: i === sel ? 3 : 1.5 });
      if (i === sel) this.g.poly([x + 8, yy + h / 2 - 7, x + 18, yy + h / 2, x + 8, yy + h / 2 + 7]).fill(0xf2c440);
      t.x = x + 26; t.y = yy + (h - t.height) / 2; yy += h + 8;
    });
    return yy;
  }
  protected hideList(): void { for (const t of this.labels) t.visible = false; }
}

// =============================================================== Mr Pottle Says
const MOVE_NAME: Record<Move, string> = { tip: "Tip", hop: "Hop", spin: "Spin", bow: "Bow" };

export class PottleScene extends MiniScene {
  readonly id = "pottle";
  private game2: PottleGame;
  private clock = 0; private showAt = 0; private flash = 0; private slipped = false; private lastPress: Move | null = null;
  /** A painted figure doing a move: k runs 0..1 through it. */
  private act(sp: Sprite, x: number, y: number, h: number, m: Move | null, hat: number, k: number): void {
    const t = Math.max(0, Math.min(1, k)), arc = Math.sin(t * Math.PI), c = Math.cos(t * Math.PI * 4), spun = (c < 0 ? -1 : 1) * Math.max(0.75, Math.abs(c)); // never edge-on, or he vanishes
    this.g.ellipse(x, y, h * 0.16, h * 0.03).fill({ color: 0x000000, alpha: 0.28 });
    this.stand(sp, x, y - (m === "hop" ? arc * h * 0.2 : 0), h, m === "spin" ? spun : 1);
    sp.rotation = m === "bow" ? arc * 0.62 : m === "tip" ? arc * -0.17 : 0; if (m === "bow") sp.scale.y *= 1 - arc * 0.12;
    if (m === "tip") for (const d of [-1, 0, 1]) { const a = -Math.PI / 2 - arc * 0.17 + d * 0.5, r = h * 0.1, cx = x - Math.sin(arc * 0.17) * h, cy = y - h * 0.95; this.hats.moveTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r).lineTo(cx + Math.cos(a) * r * (1.2 + arc * 0.7), cy + Math.sin(a) * r * (1.2 + arc * 0.7)).stroke({ color: hat, width: 5, cap: "round" }); } // a twinkle off his own hat
  }
  private bubble = new Text({ text: "Hmm.", style: { fontFamily: FONT, fontSize: 30, fontWeight: "bold", fill: "#2a2a2a" } });
  private hats = new Graphics();
  private pottle!: Sprite; private lee!: Sprite;
  protected setup(): void { this.pottle = this.person("painted/people/npc3.webp"); this.lee = this.person("painted/people/lee.webp"); this.mid.addChild(this.hats, this.bubble); }
  constructor(rng: Rng, best: number, onDone: (rank: number) => void) { super(best, onDone); this.game2 = new PottleGame(rng); }
  private stepTime(): number { return Math.max(0.5, 0.95 - this.game2.round * 0.04); }
  update(dt: number): void {
    const p = this.game2;
    if (this.phase === "intro") { if (this.ok()) { this.phase = "show"; this.showAt = 0; this.clock = -0.6; sfx.pickup(); } else if (this.inp.wasPressed("cancel")) this.finish(0); }
    else if (this.phase === "show") {
      this.clock += dt;
      if (this.clock >= this.stepTime()) { this.clock = 0; this.showAt++; if (this.showAt < p.shown.length && p.shown[this.showAt].hmm) sfx.next(); }
      if (this.showAt >= p.shown.length) { this.phase = "copy"; this.lastPress = null; }
      if (this.inp.wasPressed("cancel")) this.finish(p.best ? p.rank() : 0);
    } else if (this.phase === "copy") {
      if (this.inp.wasPressed("cancel")) { this.finish(p.best ? p.rank() : 0); return; }
      for (const m of MOVES) if (this.inp.wasPressed(MOVE_KEY[m])) {
        this.lastPress = m; this.flash = 0.35;
        const r = p.press(m);
        if (r === "wrong") {
          sfx.miss();
          if (!this.slipped && p.round <= 3) { this.slipped = true; p.over = false; p.at = 0; this.phase = "again"; this.clock = 0; } // one early slip is forgiven: he's still learning the game
          else this.phase = "over";
          break;
        }
        sfx.bump();
        if (r === "round") { sfx.pickup(); this.phase = "between"; this.clock = 0; break; }
      }
    } else if (this.phase === "between") { this.clock += dt; if (this.clock > 1.1) { p.next(); this.phase = "show"; this.showAt = 0; this.clock = -0.5; } }
    else if (this.phase === "again") { this.clock += dt; if (this.clock > 2) { this.phase = "show"; this.showAt = 0; this.clock = -0.5; } }
    else if (this.ok() || this.inp.wasPressed("cancel")) this.finish(p.rank());
    this.flash = Math.max(0, this.flash - dt);
    this.draw();
  }
  private draw(): void {
    if (this.gone) return;
    const { W, H } = this, g = this.g.clear(), p = this.game2;
    this.wall.visible = true; this.backdrop("harbour", 0.42, 0.3, 2.6); this.dimAll(0);
    this.hud.style.fontSize = this.phase === "intro" || this.phase === "over" ? 20 : 26;
    const showing = this.phase === "show" && this.showAt < p.shown.length && this.clock >= 0 && this.clock < this.stepTime() * 0.8 ? p.shown[this.showAt] : null;
    const doing = showing ? showing.move : this.phase === "copy" && this.flash > 0 ? this.lastPress : null;
    // whose turn it is: a warm pool of light at their feet
    const his = this.phase === "show" || this.phase === "between" || this.phase === "again", foot = H * 0.84, tall = H * 0.5;
    g.ellipse(W * (his ? 0.3 : 0.7), foot, W * 0.12, H * 0.045).fill({ color: 0xffe08a, alpha: 0.5 });
    this.hats.clear();
    this.act(this.pottle, W * 0.3, foot, tall, showing ? showing.move : null, 0x3a6a2a, showing ? this.clock / (this.stepTime() * 0.8) : 0);
    this.act(this.lee, W * 0.7, foot, tall * 1.02, this.phase === "copy" || this.phase === "over" ? doing : null, 0x6e4c2c, 1 - this.flash / 0.35);
    const by = H * 0.24, bx = W * 0.3 + 92;
    this.bubble.visible = !!showing?.hmm;
    if (showing?.hmm) { this.bubble.x = bx - this.bubble.width / 2; this.bubble.y = by - this.bubble.height / 2; this.hats.roundRect(bx - 62, by - 28, 124, 56, 22).fill(0xffffff).poly([bx - 40, by + 24, bx - 14, by + 24, bx - 44, by + 48]).fill(0xffffff); }
    this.foot.text = `${keyFor("up")} Tip   ${keyFor("left")} Hop   ${keyFor("right")} Spin   ${keyFor("down")} Bow`;
    if (this.phase === "intro") { this.intro("MR POTTLE SAYS", "Watch his moves. When he stops, copy them.\nIf he doesn't say \"Hmm.\", it doesn't count!"); this.place(); return; }
    this.hud.text = this.phase === "show" ? (showing ? `${MOVE_NAME[showing.move]}${showing.hmm ? "" : "  (no \"Hmm\")"}` : "Watch Mr Pottle...")
      : this.phase === "copy" ? `Your turn: ${p.at} of ${p.seq.length}`
      : this.phase === "again" ? "He raises one eyebrow. He'll show you once more."
      : this.phase === "between" ? "\"Hmm!\" (He nods. That's a lot, for him.)"
      : `${p.best ? `You copied ${p.best} moves.` : "Not quite."} The right move was ${MOVE_NAME[p.seq[p.at]]}.\nRank: ${rankName(p.rank())}\n\n${this.press()} to finish`;
    // dots for the string so far
    const n = p.seq.length, dw = 22, x0 = (W - n * dw) / 2;
    for (let i = 0; i < n; i++) g.circle(x0 + i * dw + dw / 2, H * 0.09 + 50, 8).fill(this.phase !== "show" && i < p.at ? 0xf2c440 : 0x3a3020).stroke({ color: 0xfff4dc, width: 1.5 });
    this.place();
    if (this.phase === "over") this.card(0.26);
  }
}

// =============================================================== Jude's Why Chain
/** What Jude says to a true answer, as they pile up. */
const IMPRESSED = ["Jolly good. But WHY?", "Hm. Very well. I'll allow it.", "Great galloping custard! Truly?", "Oh, that's rather splendid.", "I was about to say that myself.", "Marvellous! My head is getting fuller."];
export class WhyScene extends MiniScene {
  readonly id = "why";
  private w: WhyGame;
  private sel = { i: 0 };
  private clock = 0;
  private said = ""; private wasRight = false;
  private jude!: Sprite;
  protected setup(): void { this.jude = this.person("painted/people/jude.webp"); }
  constructor(rng: Rng, best: number, onDone: (rank: number) => void) { super(best, onDone); this.w = new WhyGame(rng); }
  /** Chains answered perfectly this game (their field notes are given out by the caller). */
  get perfect(): string[] { return this.w.perfect.map((c) => c.note); }
  update(dt: number): void {
    const w = this.w;
    if (this.phase === "intro") { if (this.ok()) { this.phase = "ask"; this.clock = 0; sfx.pickup(); } else if (this.inp.wasPressed("cancel")) this.finish(0); }
    else if (this.phase === "ask") {
      this.clock += dt;
      if (this.inp.wasPressed("cancel")) { this.finish(w.total ? w.rank() : 0); return; }
      const i = this.listPick(3, this.sel);
      if (i >= 0) {
        const step = w.step;
        this.wasRight = w.pick(i, this.clock);
        this.said = this.wasRight ? `Jude: "${IMPRESSED[w.right % IMPRESSED.length]}"` : `Jude: "Poppycock! You MADE THAT UP, old bean!"\nLee: "...Fine. ${step.right}"`;
        this.wasRight ? sfx.pickup() : sfx.miss();
        this.phase = "said"; this.sel.i = 0;
      }
    } else if (this.phase === "said") { if (this.ok()) { this.phase = w.done ? "over" : "ask"; this.clock = 0; } }
    else if (this.ok() || this.inp.wasPressed("cancel")) this.finish(w.rank());
    this.draw();
  }
  private draw(): void {
    if (this.gone) return;
    const { W, H } = this, g = this.g.clear(), w = this.w;
    this.backdrop("brookside", 0.62, 0.45, 2.6, 0.35); this.dimAll(0);
    // Jude himself: he hops when he's impressed and leans in when he's asking
    const now = performance.now() / 1000, up = this.phase === "said" && this.wasRight ? Math.abs(Math.sin(now * 7)) * H * 0.03 : 0;
    g.ellipse(W * 0.13, H * 0.9, W * 0.07, H * 0.02).fill({ color: 0, alpha: 0.35 });
    this.stand(this.jude, W * 0.13, H * 0.9 - up, H * 0.62); this.jude.rotation = this.phase === "said" && !this.wasRight ? Math.sin(now * 22) * 0.03 : Math.sin(now * 2) * 0.015;
    this.hideList();
    if (this.phase === "intro") {
      this.intro("JUDE'S WHY CHAIN", "Jude asks \"why?\" five times running.\nPick the TRUE answer. He can smell a made-up one.");
      this.place(); return;
    }
    if (this.phase === "over") {
      const r = w.rank();
      this.hud.text = `${w.right} of ${w.total} true answers.${r >= 4 ? "\nJude: \"Splendiferous! I have run out of whys. For now.\"" : r >= 2 ? "\nJude: \"Jolly good show, old chap.\"" : "\nJude: \"Utter tosh, old bean! Heaps of it!\""}\nRank: ${rankName(r)}\n\n${this.press()} to finish`;
      this.card(0.25, W * 0.24 + Math.max(0, (W * 0.72 - this.hud.width) / 2)); return;
    }
    const step = w.done ? null : w.step;
    const qn = w.ci * 5 + w.si + 1;
    if (this.phase === "ask" && step) {
      this.hud.text = `Jude: "${step.q}"`;
      const x = Math.max(20, W * 0.26), width = Math.min(W * 0.94 - x, 760);
      this.hud.x = x; this.hud.y = H * 0.12; this.plate(this.hud);
      this.drawList(w.options, this.sel.i, x, Math.max(this.hud.y + this.hud.height + 16, H * 0.3), width);
      this.foot.text = `Why number ${((qn - 1) % 5) + 1} of 5`;
      this.foot.x = (W - this.foot.width) / 2; this.foot.y = H * 0.94 - this.foot.height; this.plate(this.foot);
      return;
    }
    this.hud.text = `${this.said}\n\n${this.press()}`;
    this.foot.text = "";
    this.g.roundRect(W * 0.245, H * 0.22, this.hud.width + 44, this.hud.height + 40, 16).fill({ color: 0x1a1220, alpha: 0.86 }); this.hud.x = W * 0.245 + 22; this.hud.y = H * 0.22 + 20;
  }
}
export const CHAIN_NOTES = CHAINS.map((c) => c.note);

// =============================================================== Light Bender
export interface LightRecord { cleared: number; par: number; }
const bits = (n: number) => { let c = 0; for (let i = 0; i < 16; i++) if (n & (1 << i)) c++; return c; };

export class LightScene extends MiniScene {
  readonly id = "light";
  private li: number;
  private puzzle!: LightPuzzle;
  private cur = 0;
  private clock = 0;
  private pars = LEVELS.map(parOf);
  constructor(best: number, private rec: LightRecord, onDone: (rank: number, rec: LightRecord) => void) {
    super(best, (r) => onDone(r, this.rec));
    const first = LEVELS.findIndex((_, i) => !(rec.cleared & (1 << i)));
    this.li = first < 0 ? 0 : first;
    this.load();
  }
  private load(): void { this.puzzle = new LightPuzzle(LEVELS[this.li]); this.cur = 0; }
  private rank(): number { return lightRank(bits(this.rec.cleared), bits(this.rec.par)); }
  update(dt: number): void {
    if (this.phase === "intro") { if (this.ok()) { this.phase = "play"; sfx.pickup(); } else if (this.inp.wasPressed("cancel")) this.finish(0); }
    else if (this.phase === "play") {
      if (this.inp.wasPressed("cancel")) { this.finish(this.rec.cleared ? this.rank() : 0); return; }
      const ps = this.puzzle.pieces(), at = ps[this.cur];
      for (const [a, dx, dy] of [["left", -1, 0], ["right", 1, 0], ["up", 0, -1], ["down", 0, 1]] as const) {
        if (!this.inp.wasPressed(a)) continue;
        // jump to the nearest piece that way
        let bestI = -1, bestD = Infinity;
        ps.forEach((p, i) => { const ex = p.x - at.x, ey = p.y - at.y, along = ex * dx + ey * dy, side = Math.abs(ex * dy) + Math.abs(ey * dx); if (along > 0) { const d = along + side * 2; if (d < bestD) { bestD = d; bestI = i; } } });
        if (bestI >= 0) { this.cur = bestI; sfx.next(); }
      }
      if (this.ok() && at) { this.puzzle.turn(at.x, at.y); sfx.bump(); if (this.puzzle.solved()) { this.phase = "lit"; this.clock = 0; sfx.win();
        this.rec.cleared |= 1 << this.li; if (this.puzzle.turns <= this.pars[this.li]) this.rec.par |= 1 << this.li; } }
    } else if (this.phase === "lit") { if (this.inp.wasPressed("cancel")) { this.finish(this.rank()); return; } this.clock += dt; if (this.clock > 1.4 && this.ok()) { if (this.li + 1 >= LEVELS.length) this.phase = "over"; else { this.li++; this.load(); this.phase = "play"; } } }
    else if (this.ok() || this.inp.wasPressed("cancel")) this.finish(this.rank());
    this.draw();
  }
  private draw(): void {
    if (this.gone) return;
    const { W, H } = this, g = this.g.clear(), P = this.puzzle, rows = P.grid.length, cols = P.grid[0].length;
    this.backdrop("lamproom", 0.5, 0.45, 2, 0.72); this.dimAll(0);
    const cell = Math.floor(Math.min((W - 40) / cols, (H - 150) / rows)), ox = (W - cell * cols) / 2, oy = 76 + (H - 150 - cell * rows) / 2;
    const cx = (x: number) => ox + x * cell + cell / 2, cy = (y: number) => oy + y * cell + cell / 2;
    const t = performance.now() / 1000, { segs, lit } = P.trace();
    P.grid.forEach((row, y) => row.forEach((c, x) => {
      const px = ox + x * cell, py = oy + y * cell;
      if (c === "#") { g.roundRect(px + 1, py + 1, cell - 2, cell - 2, 4).fill(0x3a3428); return; }
      g.rect(px, py, cell, cell).fill((x + y) % 2 ? 0x22242e : 0x262833);
    }));
    for (const [x1, y1, x2, y2] of segs) { g.moveTo(cx(x1), cy(y1)).lineTo(cx(x2), cy(y2)).stroke({ color: 0xffe9a0, width: 10, alpha: 0.18 }); g.moveTo(cx(x1), cy(y1)).lineTo(cx(x2), cy(y2)).stroke({ color: 0xfff6d0, width: 3 }); }
    const ps = P.pieces(), at = ps[this.cur];
    P.grid.forEach((row, y) => row.forEach((c, x) => {
      const X = cx(x), Y = cy(y), r = cell * 0.38;
      if (c === "L") { g.circle(X, Y, r).fill(0xf2c440); g.circle(X, Y, r * 0.55).fill(0xfff6d0); }
      else if (c === "T") { const on = lit.has(`${x},${y}`); g.circle(X, Y, r).fill(on ? 0x8af06a : 0x2a3a2a).stroke({ color: on ? 0xd8ffc8 : 0x5a7a5a, width: 3 }); if (on) g.circle(X, Y, r * (1.3 + 0.15 * Math.sin(t * 6))).stroke({ color: 0x8af06a, width: 2, alpha: 0.5 }); }
      else if ("/\\AB".includes(c)) { const s = c === "/" || c === "A" ? 1 : -1, fixed = c === "A" || c === "B"; g.moveTo(X - r, Y + r * s).lineTo(X + r, Y - r * s).stroke({ color: fixed ? 0x8a8a9a : 0xd8e8f8, width: 6, cap: "round" }); g.moveTo(X - r + 3, Y + r * s - 3 * s).lineTo(X + r + 3, Y - r * s - 3 * s).stroke({ color: fixed ? 0x4a4a5a : 0x5a7a9a, width: 3, cap: "round" }); }
      else if (c === "s" || c === "z") { const s = c === "s" ? 1 : -1; g.moveTo(X - r, Y + r * s).lineTo(X + r, Y - r * s).stroke({ color: 0x9ad8f0, width: 5, alpha: 0.75, cap: "round" }); }
    }));
    if (at && this.phase === "play") g.roundRect(ox + at.x * cell + 2, oy + at.y * cell + 2, cell - 4, cell - 4, 6).stroke({ color: 0xf2c440, width: 3 });
    this.foot.text = `${keyFor("move")} pick a mirror · ${keyFor("confirm")} turn it · ${keyFor("cancel")} leave`;
    if (this.phase === "intro") { this.intro("LIGHT BENDER", "Turn the mirrors until the beam lights every green lamp.\nBlue glass splits the beam in two."); this.place(); return; }
    this.hud.text = this.phase === "over" ? `Every lamp lit!\nRank: ${rankName(this.rank())}\n\n${this.press()} to finish`
      : this.phase === "lit" ? `Lit! ${P.turns <= this.pars[this.li] ? "In the fewest turns." : `${P.turns} turns (it can be done in ${this.pars[this.li]}).`}${this.clock > 1.4 ? `  ${this.press()}` : ""}`
      : `Puzzle ${this.li + 1} of ${LEVELS.length} · turns ${P.turns}`;
    this.place();
    if (this.phase === "over") this.card(0.3);
  }
}

// =============================================================== Shadow Cave
export class ShadowScene extends MiniScene {
  readonly id = "cave";
  private s: ShadowGame;
  private past: ShadowGame["round"] | null = null; // the one just answered: the game itself has already moved on
  private sel = { i: 0 };
  private said = "";
  constructor(rng: Rng, best: number, onDone: (rank: number) => void) { super(best, onDone); this.s = new ShadowGame(rng); }
  update(_dt: number): void {
    const s = this.s;
    if (this.phase === "intro") { if (this.ok()) { this.phase = "ask"; sfx.pickup(); } else if (this.inp.wasPressed("cancel")) this.finish(0); }
    else if (this.phase === "ask") {
      if (this.inp.wasPressed("cancel")) { this.finish(s.at ? s.rank() : 0); return; }
      const items = s.topLit ? 3 : 4, i = this.listPick(items, this.sel);
      if (i >= 0) {
        if (!s.topLit && i === 0) { s.lightTop(); sfx.door(); this.sel.i = 0; }
        else {
          const k = s.topLit ? i : i - 1, rd = s.round, ok = s.pick(k); this.past = rd;
          this.said = ok ? `Yes! It was ${rd.answer.name}.` : `No: it was ${rd.answer.name}.`;
          ok ? sfx.pickup() : sfx.miss();
          this.phase = "said"; this.sel.i = 0;
        }
      }
    } else if (this.phase === "said") { if (this.ok()) this.phase = s.done ? "over" : "ask"; }
    else if (this.ok() || this.inp.wasPressed("cancel")) this.finish(s.rank());
    this.draw();
  }
  private outline(o: Outline, x: number, y: number, size: number, col: number, alpha: number, flat = false): void {
    const g = this.g, h = size; void flat; // floor shadows drawn true to shape, so a square stays square
    if (o === "circle") g.ellipse(x, y, size / 2, h / 2).fill({ color: col, alpha });
    else if (o === "square") g.rect(x - size / 2, y - h / 2, size, h).fill({ color: col, alpha });
    else if (o === "rect") g.rect(x - size * 0.75, y - h * 0.32, size * 1.5, h * 0.64).fill({ color: col, alpha });
    else g.poly([x, y - h / 2, x + size / 2, y + h / 2, x - size / 2, y + h / 2]).fill({ color: col, alpha });
  }
  /** A small drawing of the object itself, for the answer list. */
  private icon(sh: Shape, x: number, y: number, r: number): void {
    const g = this.g, c = 0xd8b878, d = 0x9a7a48, l = 0xf2dca8;
    switch (sh.id) {
      case "ball": g.circle(x, y, r).fill(c); g.circle(x - r * 0.35, y - r * 0.35, r * 0.3).fill(l); break;
      case "can": g.rect(x - r, y - r * 0.6, r * 2, r * 1.3).fill(d); g.ellipse(x, y - r * 0.6, r, r * 0.35).fill(l); break;
      case "log": g.rect(x - r * 0.3, y - r * 0.9, r * 1.3, r * 1.4).fill(d); g.circle(x - r * 0.3, y, r * 0.75).fill(c); g.circle(x - r * 0.3, y, r * 0.35).stroke({ color: d, width: 2 }); break;
      case "cube": g.poly([x - r * 0.8, y - r * 0.4, x - r * 0.3, y - r, x + r, y - r, x + r * 0.5, y - r * 0.4]).fill(l); g.rect(x - r * 0.8, y - r * 0.4, r * 1.3, r * 1.3).fill(c); g.poly([x + r * 0.5, y - r * 0.4, x + r, y - r, x + r, y + r * 0.3, x + r * 0.5, y + r * 0.9]).fill(d); break;
      case "brick": g.poly([x - r * 1.2, y - r * 0.1, x - r * 0.8, y - r * 0.6, x + r * 1.2, y - r * 0.6, x + r * 0.8, y - r * 0.1]).fill(l); g.rect(x - r * 1.2, y - r * 0.1, r * 2, r * 0.7).fill(0xb85a3a); break;
      case "cone": g.poly([x, y - r, x + r * 0.8, y + r * 0.6, x - r * 0.8, y + r * 0.6]).fill(c); g.ellipse(x, y + r * 0.6, r * 0.8, r * 0.25).fill(d); break;
      case "pyramid": g.poly([x, y - r, x + r * 0.9, y + r * 0.5, x - r * 0.3, y + r * 0.8]).fill(c); g.poly([x, y - r, x - r * 0.3, y + r * 0.8, x - r * 0.9, y + r * 0.4]).fill(d); break;
      case "tent": g.poly([x - r * 0.4, y - r * 0.8, x + r, y - r * 0.4, x + r * 1.1, y + r * 0.6, x + r * 0.1, y + r * 0.6]).fill(0x5a8a3a); g.poly([x - r * 0.4, y - r * 0.8, x + r * 0.1, y + r * 0.6, x - r * 1.0, y + r * 0.6]).fill(0x7ab04a); break;
    }
  }
  private draw(): void {
    if (this.gone) return;
    const { W, H } = this, g = this.g.clear(), s = this.s;
    this.backdrop("qanat", 0.3, 0.25, 2.2, 0.55); this.dimAll(0);
    const wallX = W * 0.06, wallW = W * 0.4, wallY = H * 0.14, wallH = H * 0.42;
    g.roundRect(wallX, wallY, wallW, wallH, 18).fill(0x7a5638); for (let i = 6; i > 0; i--) g.ellipse(wallX + wallW / 2, wallY + wallH / 2, (wallW / 2) * (i / 6.2), (wallH / 2) * (i / 6.2)).fill({ color: 0xffc878, alpha: 0.11 }); // cave wall, lit by the lamp in front
    g.ellipse(wallX + wallW / 2, wallY + wallH + H * 0.16, wallW / 2, H * 0.12).fill(s.topLit || this.phase === "said" ? 0x7a5a3a : 0x2a2018); // the floor patch under the overhead lamp
    this.hideList();
    if (this.phase === "intro") {
      this.intro("SHADOW CAVE", "Something is making a shadow on the wall. What is it?\nCan't tell? Light the lamp above it for a second shadow.\nBut only if you need to!");
      this.place(); return;
    }
    if (this.phase === "over") {
      this.hud.text = `${s.right} of ${s.rounds.length} right.${s.wasted ? `\nYou lit the overhead lamp ${s.wasted} time${s.wasted > 1 ? "s" : ""} when the wall already told you.` : ""}${s.guesses ? `\nYou guessed ${s.guesses} time${s.guesses > 1 ? "s" : ""} when one shadow couldn't tell you.` : ""}\nRank: ${rankName(s.rank())}\n\n${this.press()} to finish`;
      this.card(0.25); return;
    }
    const rd = this.phase === "said" && this.past ? this.past : s.done ? s.rounds[s.rounds.length - 1] : s.round, size = Math.min(wallW, wallH) * 0.5;
    this.outline(rd.answer.front, wallX + wallW / 2, wallY + wallH / 2, size, 0x1a1008, 0.9);
    if (s.topLit || this.phase === "said") this.outline(rd.answer.top, wallX + wallW / 2, wallY + wallH + H * 0.16, size * 0.6, 0x1a1008, 0.85, true);
    if (this.phase === "said") {
      this.icon(rd.answer, wallX + wallW / 2, wallY - 4 + wallH * 0.12, 22);
      this.hud.text = `${this.said}\n\n${this.press()}`; this.hud.x = W * 0.53; this.hud.y = H * 0.3; this.plate(this.hud); this.foot.text = ""; return;
    }
    const items = [...(s.topLit ? [] : ["Light the overhead lamp"]), ...rd.options.map((o) => o.name[0].toUpperCase() + o.name.slice(1))];
    const lx = W * 0.5, lw = Math.min(W * 0.46, 420);
    this.hud.text = `What casts this shadow?  (${s.at + 1} of ${s.rounds.length})`; this.hud.x = lx; this.hud.y = H * 0.1;
    const top = this.hud.y + this.hud.height + 14, end = this.drawList(items, this.sel.i, lx, top, lw);
    // icons beside the object choices
    let yy = top; const per = (end - top) / items.length;
    items.forEach((_, i) => { const k = s.topLit ? i : i - 1; if (k >= 0) this.icon(rd.options[k], lx + lw - 30, yy + per / 2 - 4, 13); yy += per; });
    this.foot.text = `${keyFor("move")} choose · ${keyFor("confirm")} pick · ${keyFor("cancel")} leave`;
    this.foot.x = (W - this.foot.width) / 2; this.foot.y = H * 0.94 - this.foot.height; this.plate(this.foot);
  }
}

// =============================================================== Leaf Catch (Cloudspire chore)
/** Nan's chore on Cloudspire: catch falling leaves in a basket for 25 seconds. Leaves don't fall straight: they swing
 *  side to side as the air tips them, so the trick is to move to where a leaf WILL be. Ends with the number caught. */
export class LeafScene extends MiniScene {
  readonly id = "mini-leaves";
  protected readonly prizes = false;
  private lee!: Sprite;
  private bg = new Sprite();
  private scenery = new Graphics();
  private t = 0; private left = 25; private caught = 0; private missed = 0;
  private x = 0.5; private spawn = 0;
  private leaves: { x0: number; y: number; amp: number; freq: number; ph: number; vy: number; col: number; rot: number }[] = [];
  constructor(private rng: Rng, onDone: (caught: number) => void) { super(0, onDone); }
  protected setup(): void {
    this.lee = this.person("painted/people/lee.webp"); this.view.setChildIndex(this.mid, 1);
    this.view.addChildAt(this.scenery, 0); this.view.addChildAt(this.bg, 0);
    const c = document.createElement("canvas"); c.width = 2; c.height = 256; const x = c.getContext("2d")!; const gr = x.createLinearGradient(0, 0, 0, 256);
    gr.addColorStop(0, "#5a8ec8"); gr.addColorStop(0.7, "#bcd8ec"); gr.addColorStop(1, "#f4e8c8"); x.fillStyle = gr; x.fillRect(0, 0, 2, 256);
    this.bg.texture = Texture.from(c); this.fit();
  }
  resize(w: number, h: number): void { super.resize(w, h); this.fit(); }
  private fit(): void {
    const { W, H } = this; this.bg.width = W; this.bg.height = H;
    this.scenery.clear();
    // clouds below the mountain's edge, a tree on each side, the terrace grass
    for (let i = 0; i < 9; i++) this.scenery.ellipse(((i * 0.137 + 0.05) % 1) * W, H * (0.55 + (i % 3) * 0.05), W * 0.12, H * 0.05).fill({ color: 0xffffff, alpha: 0.7 });
    this.scenery.rect(0, H * 0.9, W, H * 0.1).fill(0x6a9a4a);
    for (const tx of [W * 0.04, W * 0.96]) { this.scenery.rect(tx - W * 0.012, H * 0.25, W * 0.024, H * 0.66).fill(0x6a4a2a); for (let i = 0; i < 26; i++) { const a = i * 2.4, r = Math.sqrt(i / 26) * W * 0.085; this.scenery.circle(tx + Math.cos(a) * r, H * 0.2 + Math.sin(a) * r, W * (0.03 + (i % 3) * 0.006)).fill([0x8a4a20, 0xb8682a, 0xd8922e, 0xa8562a, 0xe0aa40][i % 5]); } }
  }
  update(dt: number): void {
    if (this.gone) return;
    const { W, H } = this; this.g.clear();
    if (this.phase === "intro") {
      this.dimAll(0); this.intro("LEAF CATCH", "Catch the leaves in the basket before they land.\nThey swing as they fall, so go to where a leaf is GOING to be.");
      this.place();
      if (this.ok()) { this.phase = "play"; sfx.choose(); }
      if (this.inp.wasPressed("cancel")) this.finish(0);
      return;
    }
    this.dimAll(0);
    if (this.phase === "play") {
      this.t += dt; this.left -= dt; if (this.inp.wasPressed("cancel")) this.left = 0; // enough leaves: straight to the count
      const sp = 0.75 * dt;
      if (this.inp.isHeld("left")) this.x = Math.max(0.06, this.x - sp);
      if (this.inp.isHeld("right")) this.x = Math.min(0.94, this.x + sp);
      this.spawn -= dt;
      if (this.spawn <= 0 && this.left > 1.5) { this.spawn = 0.55 + this.rng() * 0.45; this.leaves.push({ x0: 0.12 + this.rng() * 0.76, y: -0.05, amp: 0.05 + this.rng() * 0.07, freq: 1.6 + this.rng() * 1.2, ph: this.rng() * 6.28, vy: 0.16 + this.rng() * 0.06, col: [0xd8902a, 0xc0502a, 0xe8c040, 0x8aa040][Math.floor(this.rng() * 4)], rot: 0 }); }
      const by = 0.86;
      for (const l of this.leaves) {
        l.y += l.vy * dt; const lx = l.x0 + Math.sin(this.t * l.freq + l.ph) * l.amp; l.rot = Math.cos(this.t * l.freq + l.ph) * 0.9;
        if (l.y >= by - 0.02 && l.y <= by + 0.03 && Math.abs(lx - this.x) < 0.075) { l.y = 9; this.caught++; sfx.pickup(); }
        else if (l.y > 1 && l.y < 2) { l.y = 9; this.missed++; }
      }
      this.leaves = this.leaves.filter((l) => l.y < 2);
      if (this.left <= 0) { this.phase = "end"; this.leaves = []; sfx.win(); }
    }
    // leaves
    for (const l of this.leaves) {
      const lx = (l.x0 + Math.sin(this.t * l.freq + l.ph) * l.amp) * W, ly = l.y * H, r = Math.max(14, H * 0.032);
      const c = Math.cos(l.rot), s = Math.sin(l.rot);
      const pt = (px: number, py: number) => [lx + px * c - py * s, ly + px * s + py * c];
      this.g.poly([...pt(-r * 1.4, 0), ...pt(0, -r * 0.6), ...pt(r * 1.4, 0), ...pt(0, r * 0.6)]).fill(l.col).stroke({ color: 0x5a3010, width: 1.5 });
      this.g.moveTo(...(pt(-r * 1.4, 0) as [number, number])).lineTo(...(pt(r * 1.4, 0) as [number, number])).stroke({ color: 0x5a3010, width: 1 });
    }
    this.stand(this.lee, this.x * W, H * 0.925, H * 0.3); // Lee behind his basket
    // basket
    const bx = this.x * W, byy = 0.86 * H, bw = W * 0.075;
    this.g.poly([bx - bw, byy, bx + bw, byy, bx + bw * 0.75, byy + H * 0.07, bx - bw * 0.75, byy + H * 0.07]).fill(0xa8783a).stroke({ color: 0x5a3a14, width: 3 });
    for (let k = 1; k < 4; k++) this.g.moveTo(bx - bw + (k * bw) / 2, byy).lineTo(bx - bw * 0.75 + (k * bw * 0.75) / 2, byy + H * 0.07).stroke({ color: 0x6a4618, width: 2 });
    this.g.ellipse(bx, byy, bw, H * 0.012).fill(0x6a4618);
    if (this.phase === "play") {
      this.hud.text = `Leaves caught: ${this.caught}     Time: ${Math.ceil(Math.max(0, this.left))}\n${keyFor("left")} / ${keyFor("right")}: move   ·   ${keyFor("cancel")}: stop`;
      this.foot.text = "";
    } else {
      this.dimAll(0.55);
      this.hud.text = `${this.t >= 24.9 ? "Time's up!" : "That's plenty."}\n\nLee caught ${this.caught} leaves.${this.caught >= 20 ? " Nan's twenty, and more!" : this.caught >= 12 ? " Not bad at all." : " The rest blew off the mountain."}\n\n${this.press()} to carry on`;
      this.foot.text = "";
      if (this.ok() || this.inp.wasPressed("cancel")) { this.finish(this.caught); return; }
    }
    this.place();
  }
}
