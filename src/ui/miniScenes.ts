// God Lee: the screens for four minigames (rules in src/edition/minis.ts). Every one works from Input actions alone,
// so a controller plays them as well as a keyboard; prompts use keyFor(). Each ends with onDone(rank), 0 if left early.
import { Container, Graphics, Sprite, Text, Texture } from "pixi.js";
import type { Game } from "../core/game";
import type { Scene } from "../core/scene";
import { sfx } from "../audio/music";
import { device } from "../core/device";
import { keyFor } from "../core/input";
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
  protected g = new Graphics();
  protected hud = new Text({ text: "", style: style(19) });
  protected foot = new Text({ text: "", style: style(16, "#e8d8b8") });
  protected game!: Game;
  protected W = 800; protected H = 450;
  protected phase = "intro";
  protected gone = false;
  constructor(protected best: number, private onDone: (rank: number) => void) {}
  enter(game: Game): void { this.game = game; this.view.addChild(this.g, this.hud, this.foot); this.setup(); }
  exit(): void {}
  resize(w: number, h: number): void { this.W = w; this.H = h; this.hud.style.wordWrapWidth = Math.min(760, w - 40); this.foot.style.wordWrapWidth = Math.min(760, w - 40); }
  protected setup(): void {}
  abstract update(dt: number): void;
  protected get inp() { return this.game.input; }
  protected ok(): boolean { return this.inp.wasPressed("confirm") || this.inp.wasPressed("timing"); }
  protected press(): string { return device.taps ? "Tap" : `Press ${keyFor("confirm")}`; }
  protected finish(rank: number): void { if (this.gone) return; this.gone = true; if ((this.game.scenes.top as unknown) === this) this.game.scenes.pop(); setTimeout(() => this.onDone(rank), 0); }
  protected place(): void {
    this.hud.x = (this.W - this.hud.width) / 2; this.hud.y = 16;
    this.foot.x = (this.W - this.foot.width) / 2; this.foot.y = this.H - this.foot.height - 14;
  }
  /** A shared intro card. */
  protected intro(title: string, body: string): void {
    this.g.rect(0, 0, this.W, this.H).fill({ color: 0x000000, alpha: 0.62 });
    this.hud.text = `${title}\n\n${body}\n${this.best ? `Your best: ${rankName(this.best)}. ` : ""}Expert: 2 salves. Master: a cap.\n\n${this.press()} to start · ${keyFor("cancel")} to leave`;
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
  private clock = 0; private showAt = 0; private flash = 0; private lastPress: Move | null = null;
  private bubble = new Text({ text: "Hmm.", style: { fontFamily: FONT, fontSize: 18, fill: "#2a2a2a" } });
  protected setup(): void { this.view.addChild(this.bubble); }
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
        if (r === "wrong") { sfx.miss(); this.phase = "over"; break; }
        sfx.bump();
        if (r === "round") { sfx.pickup(); this.phase = "between"; this.clock = 0; break; }
      }
    } else if (this.phase === "between") { this.clock += dt; if (this.clock > 1.1) { p.next(); this.phase = "show"; this.showAt = 0; this.clock = -0.5; } }
    else if (this.ok() || this.inp.wasPressed("cancel")) this.finish(p.rank());
    this.flash = Math.max(0, this.flash - dt);
    this.draw();
  }
  private draw(): void {
    if (this.gone) return;
    const { W, H } = this, g = this.g.clear(), p = this.game2;
    g.rect(0, 0, W, H).fill(0x7aa8c8); g.rect(0, H * 0.62, W, H * 0.38).fill(0x5a8a3a); // sky, lawn
    g.rect(W * 0.2, H * 0.5, W * 0.6, H * 0.12).fill(0xc8b090); // his garden wall
    for (let x = W * 0.2; x < W * 0.8; x += 26) g.rect(x, H * 0.5, 2, H * 0.12).fill({ color: 0x8a7050, alpha: 0.6 });
    g.rect(W * 0.46, H * 0.36, W * 0.08, H * 0.26).fill(0x2a6a3a); // the green gate
    const showing = this.phase === "show" && this.showAt < p.shown.length && this.clock >= 0 && this.clock < this.stepTime() * 0.8 ? p.shown[this.showAt] : null;
    const doing = showing ? showing.move : this.phase === "copy" && this.flash > 0 ? this.lastPress : null;
    this.drawPottle(W * 0.32, H * 0.74, Math.min(W, H * 1.6) * 0.0019, showing ? showing.move : null);
    this.drawLee(W * 0.68, H * 0.74, Math.min(W, H * 1.6) * 0.0019, this.phase === "copy" || this.phase === "over" ? doing : null);
    this.bubble.visible = !!showing?.hmm;
    if (showing?.hmm) { this.bubble.x = W * 0.32 - this.bubble.width / 2; this.bubble.y = H * 0.2 + 18 - this.bubble.height / 2; g.roundRect(W * 0.32 - 40, H * 0.2, 80, 36, 14).fill(0xffffff); g.poly([W * 0.32 - 6, H * 0.2 + 34, W * 0.32 + 6, H * 0.2 + 34, W * 0.32, H * 0.2 + 46]).fill(0xffffff); }
    this.foot.text = `${keyFor("up")} Tip   ${keyFor("left")} Hop   ${keyFor("right")} Spin   ${keyFor("down")} Bow`;
    if (this.phase === "intro") { this.intro("MR POTTLE SAYS", "Copy his moves when he stops, but only the ones with a \"Hmm.\"\nTip: remember them in chunks of two or three."); this.place(); return; }
    this.hud.text = this.phase === "show" ? (showing ? `${showing.hmm ? "\"Hmm.\"" : "..."}   ${MOVE_NAME[showing.move]}` : "Watch Mr Pottle...")
      : this.phase === "copy" ? `Your turn: ${p.at} of ${p.seq.length}`
      : this.phase === "between" ? "\"Hmm!\" (He nods. That's a lot, for him.)"
      : `${p.best ? `You copied ${p.best} moves.` : "Not quite."} The right move was ${MOVE_NAME[p.seq[p.at]]}.\nRank: ${rankName(p.rank())}\n\n${this.press()} to finish`;
    // dots for the string so far
    const n = p.seq.length, dw = 22, x0 = (W - n * dw) / 2;
    for (let i = 0; i < n; i++) g.circle(x0 + i * dw + dw / 2, H * 0.12 + 50, 7).fill(this.phase !== "show" && i < p.at ? 0xf2c440 : 0x3a3020);
    this.place();
    if (this.phase === "over") { this.hud.y = H * 0.2; g.rect(0, 0, W, H).fill({ color: 0x000000, alpha: 0.35 }); }
  }
  private figure(x: number, y: number, s: number, m: Move | null, coat: number, hat: number, cap: boolean): void {
    const g = this.g, t = performance.now() / 1000;
    let lift = 0, lean = 0, flip = 1;
    if (m === "hop") lift = 30 * s; if (m === "bow") lean = 0.6; if (m === "spin") flip = Math.cos(t * 14);
    const by = y - lift, h = 120 * s;
    g.ellipse(x, y + 4, 34 * s, 8).fill({ color: 0x000000, alpha: 0.2 });
    // legs
    g.rect(x - 12 * s, by - h * 0.42, 9 * s, h * 0.42).fill(0x3a3a4a); g.rect(x + 3 * s, by - h * 0.42, 9 * s, h * 0.42).fill(0x3a3a4a);
    // body (leans forward for a bow)
    const bx = x + Math.sin(lean) * h * 0.3 * flip, top = by - h * 0.42 - h * 0.38 * Math.cos(lean);
    g.roundRect(bx - 20 * s * Math.abs(flip) - 2, top, 40 * s * Math.abs(flip) + 4, h * 0.4, 8).fill(coat);
    const hx = bx + Math.sin(lean) * h * 0.12, hy = top - h * 0.12;
    g.circle(hx, hy, h * 0.12).fill(0xf0c8a0);
    if (cap) {
      const raise = m === "tip" ? h * 0.16 : 0;
      g.ellipse(hx, hy - h * 0.09 - raise, h * 0.15, h * 0.05).fill(hat);
      g.roundRect(hx - h * 0.1, hy - h * 0.17 - raise, h * 0.2, h * 0.08, 4).fill(hat);
      if (m === "tip") g.rect(hx + h * 0.1, hy - h * 0.2, 5, h * 0.2).fill(coat); // arm up to the cap
    }
    if (m === "spin") for (let i = 0; i < 3; i++) g.arc(bx, top + h * 0.2, h * (0.3 + i * 0.05), t * 8 + i, t * 8 + i + 1).stroke({ color: 0xffffff, width: 2, alpha: 0.5 });
  }
  private drawPottle(x: number, y: number, s: number, m: Move | null): void { this.figure(x, y, s, m, 0x2a8a4a, 0x5a5a4a, true); }
  private drawLee(x: number, y: number, s: number, m: Move | null): void { this.figure(x, y, s, m, 0x2e2e34, 0x6e4c2c, true); }
}

// =============================================================== Jude's Why Chain
export class WhyScene extends MiniScene {
  readonly id = "why";
  private w: WhyGame;
  private sel = { i: 0 };
  private clock = 0;
  private said = ""; private wasRight = false;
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
        this.said = this.wasRight ? `Lee: "${step.right}"` : `Jude: "Poppycock! You MADE THAT UP, old bean!"\nLee: "...Fine. ${step.right}"`;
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
    g.rect(0, 0, W, H).fill(0x3a2a40); g.rect(0, H * 0.7, W, H * 0.3).fill(0x5a3a2a);
    g.circle(W * 0.12, H * 0.2, 46).fill(0xf08a3a); g.circle(W * 0.12, H * 0.27, 40).fill(0xf6d0b0); // Jude: bright ginger hair, face
    g.circle(W * 0.105, H * 0.26, 4).fill(0x2a5aa8); g.circle(W * 0.135, H * 0.26, 4).fill(0x2a5aa8);
    g.roundRect(W * 0.12 - 34, H * 0.27 + 36, 68, 50, 10).fill(0xc83a2a); // red jumper
    this.hideList();
    if (this.phase === "intro") {
      this.intro("JUDE'S WHY CHAIN", "Jude must know how EVERYTHING works.\nPick the TRUE answer each time.");
      this.place(); return;
    }
    if (this.phase === "over") {
      const r = w.rank();
      this.hud.text = `${w.right} of ${w.total} true answers.${r >= 4 ? "\nJude: \"Splendiferous! You're a jolly good egg.\" You win." : r >= 2 ? "\nJude: \"Jolly good show, old chap.\"" : "\nJude: \"Utter tosh, old bean! Heaps of it!\""}\nRank: ${rankName(r)}\n\n${this.press()} to finish`;
      this.foot.text = ""; this.place(); this.hud.y = H * 0.25; return;
    }
    const step = w.done ? null : w.step;
    const qn = w.ci * 5 + w.si + 1;
    if (this.phase === "ask" && step) {
      this.hud.text = `Jude: "${step.q}"`;
      const x = Math.max(20, W * 0.22), width = Math.min(W - x - 20, 700);
      this.hud.x = x; this.hud.y = H * 0.12;
      this.drawList(w.options, this.sel.i, x, Math.max(this.hud.y + this.hud.height + 16, H * 0.3), width);
      this.foot.text = `Why number ${((qn - 1) % 5) + 1} of 5 · chain ${w.ci + 1} of ${w.chains.length}`;
      this.foot.x = (W - this.foot.width) / 2; this.foot.y = H - this.foot.height - 14;
      return;
    }
    this.hud.text = `${this.said}\n\n${this.press()}`;
    this.foot.text = "";
    this.hud.x = Math.max(20, W * 0.22); this.hud.y = H * 0.18;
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
      if (this.ok() && at) { this.puzzle.turn(at.x, at.y); sfx.bump(); if (this.puzzle.solved()) { this.phase = "lit"; this.clock = 0; sfx.join();
        this.rec.cleared |= 1 << this.li; if (this.puzzle.turns <= this.pars[this.li]) this.rec.par |= 1 << this.li; } }
    } else if (this.phase === "lit") { if (this.inp.wasPressed("cancel")) { this.finish(this.rank()); return; } this.clock += dt; if (this.clock > 1.4 && this.ok()) { if (this.li + 1 >= LEVELS.length) this.phase = "over"; else { this.li++; this.load(); this.phase = "play"; } } }
    else if (this.ok() || this.inp.wasPressed("cancel")) this.finish(this.rank());
    this.draw();
  }
  private draw(): void {
    if (this.gone) return;
    const { W, H } = this, g = this.g.clear(), P = this.puzzle, rows = P.grid.length, cols = P.grid[0].length;
    g.rect(0, 0, W, H).fill(0x14161e);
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
    if (this.phase === "intro") { this.intro("LIGHT BENDER", "Turn the mirrors to light every green target.\nMirrors bounce light at the angle it hits. Blue glass splits it: half through, half bounced."); this.place(); return; }
    this.hud.text = this.phase === "over" ? `Every lamp lit!\nRank: ${rankName(this.rank())}\n\n${this.press()} to finish`
      : this.phase === "lit" ? `Lit! ${P.turns <= this.pars[this.li] ? "In the fewest turns." : `${P.turns} turns (it can be done in ${this.pars[this.li]}).`}${this.clock > 1.4 ? `  ${this.press()}` : ""}`
      : `Puzzle ${this.li + 1} of ${LEVELS.length} · turns ${P.turns}`;
    this.place();
    if (this.phase === "over") { g.rect(0, 0, W, H).fill({ color: 0x000000, alpha: 0.45 }); this.hud.y = H * 0.3; }
  }
}

// =============================================================== Shadow Cave
export class ShadowScene extends MiniScene {
  readonly id = "cave";
  private s: ShadowGame;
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
          const k = s.topLit ? i : i - 1, rd = s.round, ok = s.pick(k);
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
    g.rect(0, 0, W, H).fill(0x1a1410);
    const wallX = W * 0.06, wallW = W * 0.4, wallY = H * 0.14, wallH = H * 0.42;
    g.roundRect(wallX, wallY, wallW, wallH, 18).fill(0x8a6a48); // cave wall, lit from in front
    g.ellipse(wallX + wallW / 2, wallY + wallH + H * 0.16, wallW / 2, H * 0.12).fill(s.topLit ? 0x7a5a3a : 0x2a2018); // the floor patch under the overhead lamp
    this.hideList();
    if (this.phase === "intro") {
      this.intro("SHADOW CAVE", "Name the object from its shadow on the wall.\nIf two answers cast the same shadow, light the overhead lamp. Only then!");
      this.place(); return;
    }
    if (this.phase === "over") {
      this.hud.text = `${s.right} of ${s.rounds.length} right.${s.wasted ? `\nYou lit the overhead lamp ${s.wasted} time${s.wasted > 1 ? "s" : ""} when the wall already told you.` : ""}${s.guesses ? `\nYou guessed ${s.guesses} time${s.guesses > 1 ? "s" : ""} when one shadow couldn't tell you.` : ""}\nRank: ${rankName(s.rank())}\n\n${this.press()} to finish`;
      this.foot.text = ""; this.place(); this.hud.y = H * 0.25; return;
    }
    const rd = s.done ? s.rounds[s.rounds.length - 1] : s.round, size = Math.min(wallW, wallH) * 0.5;
    this.outline(rd.answer.front, wallX + wallW / 2, wallY + wallH / 2, size, 0x1a1008, 0.9);
    if (s.topLit || this.phase === "said") this.outline(rd.answer.top, wallX + wallW / 2, wallY + wallH + H * 0.16, size * 0.6, 0x1a1008, 0.85, true);
    if (this.phase === "said") {
      this.icon(rd.answer, wallX + wallW / 2, wallY - 4 + wallH * 0.12, 22);
      this.hud.text = `${this.said}\n\n${this.press()}`; this.hud.x = W * 0.5; this.hud.y = H * 0.3; this.foot.text = ""; return;
    }
    const items = [...(s.topLit ? [] : ["Light the overhead lamp"]), ...rd.options.map((o) => o.name[0].toUpperCase() + o.name.slice(1))];
    const lx = W * 0.5, lw = Math.min(W * 0.46, 420);
    this.hud.text = `What casts this shadow?  (${s.at + 1} of ${s.rounds.length})`; this.hud.x = lx; this.hud.y = H * 0.1;
    const top = this.hud.y + this.hud.height + 14, end = this.drawList(items, this.sel.i, lx, top, lw);
    // icons beside the object choices
    let yy = top; const per = (end - top) / items.length;
    items.forEach((_, i) => { const k = s.topLit ? i : i - 1; if (k >= 0) this.icon(rd.options[k], lx + lw - 30, yy + per / 2 - 4, 13); yy += per; });
    this.foot.text = `${keyFor("move")} choose · ${keyFor("confirm")} pick · ${keyFor("cancel")} leave`;
    this.foot.x = (W - this.foot.width) / 2; this.foot.y = H - this.foot.height - 14;
  }
}

// =============================================================== Leaf Catch (Cloudspire chore)
/** Nan's chore on Cloudspire: catch falling leaves in a basket for 25 seconds. Leaves don't fall straight: they swing
 *  side to side as the air tips them, so the trick is to move to where a leaf WILL be. Ends with the number caught. */
export class LeafScene extends MiniScene {
  readonly id = "mini-leaves";
  private bg = new Sprite();
  private back = new Graphics();
  private t = 0; private left = 25; private caught = 0; private missed = 0;
  private x = 0.5; private spawn = 0;
  private leaves: { x0: number; y: number; amp: number; freq: number; ph: number; vy: number; col: number; rot: number }[] = [];
  constructor(private rng: Rng, onDone: (caught: number) => void) { super(0, onDone); }
  protected setup(): void {
    this.view.addChildAt(this.back, 0); this.view.addChildAt(this.bg, 0);
    const c = document.createElement("canvas"); c.width = 2; c.height = 256; const x = c.getContext("2d")!; const gr = x.createLinearGradient(0, 0, 0, 256);
    gr.addColorStop(0, "#5a8ec8"); gr.addColorStop(0.7, "#bcd8ec"); gr.addColorStop(1, "#f4e8c8"); x.fillStyle = gr; x.fillRect(0, 0, 2, 256);
    this.bg.texture = Texture.from(c); this.fit();
  }
  resize(w: number, h: number): void { super.resize(w, h); this.fit(); }
  private fit(): void {
    const { W, H } = this; this.bg.width = W; this.bg.height = H;
    this.back.clear();
    // clouds below the mountain's edge, a tree on each side, the terrace grass
    for (let i = 0; i < 9; i++) this.back.ellipse(((i * 0.137 + 0.05) % 1) * W, H * (0.55 + (i % 3) * 0.05), W * 0.12, H * 0.05).fill({ color: 0xffffff, alpha: 0.7 });
    this.back.rect(0, H * 0.9, W, H * 0.1).fill(0x6a9a4a);
    for (const tx of [W * 0.04, W * 0.96]) { this.back.rect(tx - W * 0.012, H * 0.25, W * 0.024, H * 0.66).fill(0x6a4a2a); this.back.circle(tx, H * 0.2, W * 0.09).fill(0x4a7a3a); this.back.circle(tx + W * 0.04, H * 0.27, W * 0.06).fill(0x5a8a40); }
  }
  update(dt: number): void {
    if (this.gone) return;
    const { W, H } = this; this.g.clear();
    if (this.phase === "intro") {
      this.intro("Leaf Catch", "Catch the falling leaves in the basket before they touch the ground.\nLeaves don't fall straight: they swing from side to side. Move to where a leaf is GOING to be.");
      this.hud.text = this.hud.text.replace("Expert: 2 salves. Master: a cap.\n\n", "");
      this.place();
      if (this.ok()) { this.phase = "play"; sfx.choose(); }
      if (this.inp.wasPressed("cancel")) { this.phase = "play"; this.left = 0; }
      return;
    }
    if (this.phase === "play") {
      this.t += dt; this.left -= dt;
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
    // basket
    const bx = this.x * W, byy = 0.86 * H, bw = W * 0.075;
    this.g.poly([bx - bw, byy, bx + bw, byy, bx + bw * 0.75, byy + H * 0.07, bx - bw * 0.75, byy + H * 0.07]).fill(0xa8783a).stroke({ color: 0x5a3a14, width: 3 });
    for (let k = 1; k < 4; k++) this.g.moveTo(bx - bw + (k * bw) / 2, byy).lineTo(bx - bw * 0.75 + (k * bw * 0.75) / 2, byy + H * 0.07).stroke({ color: 0x6a4618, width: 2 });
    this.g.ellipse(bx, byy, bw, H * 0.012).fill(0x6a4618);
    if (this.phase === "play") {
      this.hud.text = `Leaves caught: ${this.caught}     Time: ${Math.ceil(Math.max(0, this.left))}`;
      this.foot.text = `${keyFor("left")} / ${keyFor("right")}: move the basket`;
    } else {
      this.g.rect(0, 0, W, H).fill({ color: 0, alpha: 0.5 });
      this.hud.text = `Time's up!\n\nLee caught ${this.caught} leaves.${this.caught >= 20 ? " Nan's twenty, and more!" : this.caught >= 12 ? " Not bad at all." : " The rest blew off the mountain."}\n\n${this.press()} to carry on`;
      this.foot.text = "";
      if (this.ok() || this.inp.wasPressed("cancel")) { this.finish(this.caught); return; }
    }
    this.place();
  }
}
