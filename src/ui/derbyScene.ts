// God Lee minigame: the Isopod Derby. Lee's rubber ducky isopod, Bap, races three others down a plank track in
// the shed. Real woodlouse behaviour (kinesis): they hurry across dry, bright ground and slow right down in damp,
// dark spots, where they're safe from drying out; a pill bug rolls into a ball when something pokes it (an ant).
// Steer Bap (up/down) over the lamp patches, round the moss and the ants. Place decides the rank (minigames.ts).
import { Container, Graphics, Text } from "pixi.js";
import type { Game } from "../core/game";
import type { Scene } from "../core/scene";
import { sfx } from "../audio/music";
import { device } from "../core/device";
import { keyFor } from "../core/input";

export type Patch = "lamp" | "moss" | "ant";
export interface Runner { name: string; lane: number; y: number; x: number; speed: number; roll: number; col: number; you?: boolean; rolls: number; finish?: number; }
type Rng = () => number;

export const TRACK = 100, LANES = 3;
const MULT: Record<Patch, number> = { lamp: 1.7, moss: 0.4, ant: 0 };

/** The race, with no drawing: testable. */
export class DerbyRace {
  patches: { lane: number; x: number; len: number; kind: Patch }[] = [];
  runners: Runner[];
  t = 0;
  constructor(private rng: Rng) {
    for (let x = 12; x < TRACK - 6; x += 7 + rng() * 4) {
      const lane = Math.floor(rng() * LANES), r = rng();
      this.patches.push({ lane, x, len: 4 + rng() * 3, kind: r < 0.45 ? "lamp" : r < 0.8 ? "moss" : "ant" });
      if (rng() < 0.5) { const l2 = (lane + 1 + Math.floor(rng() * 2)) % LANES; this.patches.push({ lane: l2, x: x + 1, len: 4 + rng() * 2, kind: rng() < 0.5 ? "moss" : "lamp" }); }
    }
    this.runners = [
      { name: "Bap", lane: 1, y: 1, x: 0, speed: 7.4, roll: 0, col: 0xf2c42a, you: true, rolls: 0 },
      { name: "Speedy (Mo's)", lane: 0, y: 0, x: 0, speed: 8.2, roll: 0, col: 0x8a8a9a, rolls: 0 },
      { name: "Crumpet (the small girl's)", lane: 2, y: 2, x: 0, speed: 7.9, roll: 0, col: 0xa07a5a, rolls: 0 },
      { name: "Gerald (Mr Pottle's)", lane: 1, y: 1, x: 0, speed: 8.0, roll: 0, col: 0x5a6a5a, rolls: 0 },
    ];
  }
  patchAt(lane: number, x: number) { return this.patches.find((p) => p.lane === lane && x >= p.x && x < p.x + p.len); }
  steer(d: number): void { const b = this.runners[0]; b.lane = Math.max(0, Math.min(LANES - 1, b.lane + d)); }
  done(): boolean { return this.runners[0].finish !== undefined; }
  step(dt: number): void {
    this.t += dt;
    for (const r of this.runners) {
      if (r.finish !== undefined) continue;
      if (!r.you && this.rng() < dt * 0.5) r.lane = Math.max(0, Math.min(LANES - 1, r.lane + (this.rng() < 0.5 ? -1 : 1))); // rivals wander
      r.y += (r.lane - r.y) * Math.min(1, dt * 8);
      if (r.roll > 0) { r.roll -= dt; continue; }
      const p = Math.abs(r.y - r.lane) < 0.3 ? this.patchAt(r.lane, r.x) : undefined;
      if (p?.kind === "ant") { r.roll = 1.3; r.rolls++; r.x = p.x + p.len; continue; } // rolls up into a ball, then trundles past
      r.x += r.speed * (p ? MULT[p.kind] : 1) * dt;
      if (r.x >= TRACK) r.finish = this.t;
    }
  }
  /** Bap's place (1..4) once Bap has finished; rivals still running are projected at their plain speed. */
  place(): number {
    const b = this.runners[0], at = (r: Runner) => r.finish ?? this.t + (TRACK - r.x) / r.speed;
    return 1 + this.runners.slice(1).filter((r) => at(r) < at(b)).length;
  }
  /** Rank 1..5: 4th Rookie, 3rd Pro, 2nd Expert, 1st Master, 1st by a clear margin and never rolled up Legend. */
  rank(): number {
    const p = this.place(); if (p > 1) return 5 - p;
    const b = this.runners[0], next = Math.min(...this.runners.slice(1).map((r) => r.finish ?? this.t + (TRACK - r.x) / r.speed));
    return next - b.finish! >= 1.5 && b.rolls === 0 ? 5 : 4;
  }
}

export class DerbyScene implements Scene {
  readonly id = "derby";
  readonly music = "town";
  readonly view = new Container();
  private g = new Graphics();
  private hud = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 18, fill: "#fff4dc", align: "center", wordWrap: true, wordWrapWidth: 700, dropShadow: { color: 0, distance: 1, blur: 3, alpha: 0.9 } } });
  private race: DerbyRace;
  private game!: Game;
  private phase: "intro" | "count" | "run" | "over" = "intro";
  private clock = 0;
  private W = 800; private H = 450;
  constructor(rng: Rng, private best: number, private onDone: (rank: number) => void) { this.race = new DerbyRace(rng); }
  enter(game: Game): void { this.game = game; this.view.addChild(this.g, this.hud); }
  exit(): void {}
  resize(w: number, h: number): void { this.W = w; this.H = h; this.hud.style.wordWrapWidth = Math.min(720, w - 40); }

  update(dt: number): void {
    const inp = this.game.input, ok = inp.wasPressed("confirm") || inp.wasPressed("timing");
    if (this.phase === "intro") { if (ok) { this.phase = "count"; this.clock = 3; sfx.pickup(); } else if (inp.wasPressed("cancel")) this.finish(0); }
    else if (this.phase === "count") { if (inp.wasPressed("cancel")) { this.finish(0); return; } const was = Math.ceil(this.clock); this.clock -= dt; if (Math.ceil(this.clock) !== was) sfx.bump(); if (this.clock <= 0) this.phase = "run"; }
    else if (this.phase === "run") {
      if (inp.wasPressed("up")) this.race.steer(-1); if (inp.wasPressed("down")) this.race.steer(1);
      if (inp.wasPressed("cancel")) { this.finish(0); return; }
      const rolls = this.race.runners[0].rolls;
      this.race.step(dt);
      if (this.race.runners[0].rolls > rolls) sfx.bump();
      if (this.race.done()) { this.phase = "over"; sfx.join(); }
    } else if (ok || inp.wasPressed("cancel")) this.finish(this.race.rank());
    if (!this.gone) this.draw();
  }

  private gone = false;
  private finish(rank: number): void { if (this.gone) return; this.gone = true; if (this.game.scenes.top === this) this.game.scenes.pop(); setTimeout(() => this.onDone(rank), 0); }

  private draw(): void {
    if (this.gone) return;
    const { W, H } = this, g = this.g.clear(), r = this.race, bap = r.runners[0];
    g.rect(0, 0, W, H).fill(0x2a1e14);
    const laneH = Math.min(150, (H * 0.66) / LANES), top = Math.max(60, (H - laneH * LANES) / 2), unit = Math.max(14, W / 34), camX = Math.max(0, bap.x - 8);
    const sx = (x: number) => 40 + (x - camX) * unit;
    for (let l = 0; l < LANES; l++) g.rect(0, top + l * laneH, W, laneH - 4).fill(l % 2 ? 0x9a7650 : 0xa8825a); // planks
    for (let x = Math.floor(camX / 5) * 5; x < camX + W / unit; x += 5) g.rect(sx(x), top, 2, laneH * LANES - 4).fill({ color: 0x5a4028, alpha: 0.5 });
    for (const p of r.patches) {
      const x = sx(p.x), w = p.len * unit, y = top + p.lane * laneH; if (x > W || x + w < 0) continue;
      if (p.kind === "lamp") { g.roundRect(x, y + 4, w, laneH - 12, 10).fill({ color: 0xffe9a0, alpha: 0.85 }); g.circle(x + w / 2, y + laneH / 2 - 2, laneH * 0.18).fill(0xfff6d0); }
      else if (p.kind === "moss") { g.roundRect(x, y + 4, w, laneH - 12, 14).fill(0x3c6a34); for (let i = 0; i < 5; i++) g.circle(x + (i + 0.5) * w / 5, y + laneH / 2 + Math.sin(i * 2.3) * laneH * 0.2, laneH * 0.12).fill(0x5a8a40); }
      else for (let i = 0; i < 4; i++) { const ax = x + 8 + i * (w - 16) / 3, ay = y + laneH / 2 + Math.sin(this.race.t * 6 + i) * 6; g.circle(ax, ay, 3).fill(0x1a1010); g.circle(ax + 4, ay, 2.4).fill(0x1a1010); }
    }
    g.rect(sx(TRACK), top, 6, laneH * LANES - 4).fill(0xffffff); g.rect(sx(TRACK) + 6, top, 6, laneH * LANES - 4).fill(0x1a1a1a);
    for (const rn of [...r.runners].reverse()) {
      const x = sx(rn.x), y = top + rn.y * laneH + laneH / 2, L = laneH * 0.42;
      if (rn.you) g.poly([x - 7, y - L * 0.6 - 14, x + 7, y - L * 0.6 - 14, x, y - L * 0.6 - 4]).fill(0xffffff);
      if (rn.roll > 0) { g.circle(x, y, L * 0.38).fill(rn.col).stroke({ color: 0x000000, width: 2, alpha: 0.4 }); continue; }
      g.ellipse(x, y, L * 0.6, L * 0.32).fill(rn.col).stroke({ color: 0x000000, width: 2, alpha: 0.35 });
      for (let i = -2; i <= 2; i++) g.rect(x + i * L * 0.2, y - L * 0.3, 2, L * 0.6).fill({ color: 0x000000, alpha: 0.18 });
      const legs = Math.sin(r.t * 30 + rn.x) * 3; for (let i = -2; i <= 2; i++) { g.rect(x + i * L * 0.2 + legs, y - L * 0.42, 2, 5).fill(0x3a2a1a); g.rect(x + i * L * 0.2 - legs, y + L * 0.32, 2, 5).fill(0x3a2a1a); }
      g.circle(x + L * 0.6, y, L * 0.16).fill(rn.col);
      if (rn.you) { g.circle(x + L * 0.66, y - L * 0.05, 3).fill(0xff8a2a); }
    }
    // progress bar
    const bw = Math.min(500, W - 80), bx = (W - bw) / 2, by = H - 34;
    g.roundRect(bx, by, bw, 10, 5).fill(0x14100c);
    for (const rn of r.runners) g.circle(bx + Math.min(1, rn.x / TRACK) * bw, by + 5, rn.you ? 8 : 5).fill(rn.col);
    const press = device.taps ? "Tap" : `Press ${keyFor("confirm")}`;
    this.hud.text = this.phase === "intro"
      ? `ISOPOD DERBY\n\nWoodlice hurry across dry, bright ground, and slow right down on damp, dark moss where they feel safe. Poke one (or let an ant do it) and it rolls into a ball.\nSteer Bap up and down onto the LAMP patches. Dodge the MOSS and the ANTS.\n${this.best ? `Your best: ${["", "Rookie", "Pro", "Expert", "Master", "Legend"][this.best]}. ` : ""}Master rank wins a prize.\n\n${press} to start · ${keyFor("cancel")} to leave`
      : this.phase === "count" ? String(Math.ceil(this.clock))
      : this.phase === "run" ? `Bap is ${["", "1st", "2nd", "3rd", "4th"][this.liveplace()]}`
      : `${["", "1st", "2nd", "3rd", "4th"][r.place()]} place! Rank: ${["", "Rookie", "Pro", "Expert", "Master", "Legend"][r.rank()]}${r.rank() >= 4 && this.best < 4 ? "\nPrize: the Ducky yellow cap!" : ""}\n\n${press} to finish`;
    this.hud.x = (W - this.hud.width) / 2; this.hud.y = this.phase === "intro" ? 20 : 12;
    if (this.phase === "intro") g.rect(0, 0, W, H).fill({ color: 0x000000, alpha: 0.6 });
  }
  private liveplace(): number { const b = this.race.runners[0]; return 1 + this.race.runners.slice(1).filter((r) => (r.finish !== undefined) || r.x > b.x).length; }
}
