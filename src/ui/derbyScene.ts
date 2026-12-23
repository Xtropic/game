// God Lee minigame: the Isopod Derby. Lee's rubber ducky isopod, Bap, races three others down a plank track in
// the shed. Real woodlouse behaviour (kinesis): they hurry across dry, bright ground and slow right down in damp,
// dark spots, where they're safe from drying out; a pill bug rolls into a ball when something pokes it (an ant).
// Steer Bap (up/down) over the lamp patches, round the moss and the ants. Place decides the rank (minigames.ts).
import { Assets, Container, Graphics, Sprite, Text, Texture } from "pixi.js";
import type { Game } from "../core/game";
import type { Scene } from "../core/scene";
import { sfx } from "../audio/music";
import { device } from "../core/device";
import { keyFor } from "../core/input";
import { canvas, dropPictures, keep } from "../cutscene/pictures";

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
      { name: "Gerald (Mr Pottle's)", lane: 1, y: 1, x: -2, speed: 8.0, roll: 0, col: 0x5a6a5a, rolls: 0 },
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
  private hud = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 20, fill: "#fff4dc", align: "center", wordWrap: true, wordWrapWidth: 700, dropShadow: { color: 0, distance: 1, blur: 3, alpha: 0.9 } } });
  private race: DerbyRace;
  private game!: Game;
  private phase: "intro" | "count" | "run" | "over" = "intro";
  private clock = 0;
  private W = 800; private H = 450;
  constructor(rng: Rng, private best: number, private onDone: (rank: number) => void) { this.race = new DerbyRace(rng); }
  /** The shed floor behind, everybody who came to watch, the race, its names, a veil for the cards, the words. */
  private back = new Sprite();
  private floor: Texture | null = null;
  private crowd: Sprite[] = [];
  private stand = new Container();
  private veil = new Graphics();
  private tags: Text[] = [];
  private cheer = 0;
  enter(game: Game): void {
    this.game = game;
    for (const id of ["npc3", "mo", "lee", "npc2", "charlee", "hetty"]) { const sp = new Sprite(); sp.anchor.set(0.5, 1); this.crowd.push(sp); this.stand.addChild(sp); Assets.load<Texture>(`painted/people/${id}.webp`).then((t) => { if (!sp.destroyed) sp.texture = t; }).catch(() => undefined); }
    this.tags = this.race.runners.map((rn) => new Text({ text: rn.name.replace(/ \(.*/, ""), style: { fontFamily: "Georgia, serif", fontSize: rn.you ? 20 : 17, fontWeight: "bold", fill: rn.you ? "#ffe04a" : "#fff4dc", stroke: { color: 0x2a1a0a, width: 4 } } }));
    this.view.addChild(this.back, this.stand, this.g, ...this.tags, this.veil, this.hud);
  }
  exit(): void { this.floor?.destroy(true); dropPictures(); }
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
    if (!this.floor) { const cv = keep("mini|shed", "painted/shed/ground.webp", (im) => { const w = im.naturalWidth, h = im.naturalHeight; return canvas(1280, 720, "brightness(0.55)", (c) => c.drawImage(im, w * 0.2, h * 0.18, w * 0.6, h * 0.48, 0, 0, 1280, 720)); }); if (cv) { this.floor = Texture.from(cv); this.back.texture = this.floor; } }
    this.back.width = W; this.back.height = H;
    const laneH = Math.min(130, (H * 0.56) / LANES), top = H * 0.3, unit = Math.max(14, W / 34), camX = Math.max(0, bap.x - 8);
    // the crowd leans over the far edge of the track, and jumps when it gets exciting
    this.cheer = this.phase === "run" ? 0.4 + Math.min(1, bap.x / TRACK) : this.phase === "over" ? 1.6 : 0.2;
    const now = performance.now() / 1000;
    this.crowd.forEach((sp, i) => { const h = H * [0.3, 0.25, 0.3, 0.22, 0.17, 0.23][i], k = sp.texture.height > 1 ? h / sp.texture.height : 0; sp.scale.set(k); sp.x = W * (0.1 + i * 0.16); sp.y = top + h * 0.3 - Math.abs(Math.sin(now * 6 + i * 1.7)) * this.cheer * 9; });
    const sx = (x: number) => W * 0.13 + (x - camX) * unit;
    for (let l = 0; l < LANES; l++) g.rect(0, top + l * laneH, W, laneH - 4).fill(l % 2 ? 0xb08455 : 0xbd925f).rect(0, top + l * laneH, W, 5).fill({ color: 0xffe2b0, alpha: 0.35 }).rect(0, top + (l + 1) * laneH - 12, W, 8).fill({ color: 0x3a2412, alpha: 0.35 }); // planks
    for (let x = Math.floor(camX / 5) * 5; x < camX + W / unit; x += 5) { g.rect(sx(x), top, 2, laneH * LANES - 4).fill({ color: 0x5a4028, alpha: 0.4 }); for (let l = 0; l < LANES; l++) for (let k = 0; k < 2; k++) g.ellipse(sx(x) + unit * (1.2 + k * 2.1), top + l * laneH + laneH * (0.3 + ((x * 7 + l * 3 + k) % 5) * 0.1), unit * 0.9, 2).fill({ color: 0x6a4826, alpha: 0.22 }); }
    for (const p of r.patches) {
      const x = sx(p.x), w = p.len * unit, y = top + p.lane * laneH; if (x > W || x + w < 0) continue;
      if (p.kind === "lamp") { for (let i = 5; i > 0; i--) g.ellipse(x + w / 2, y + laneH / 2 - 2, (w / 2) * (i / 5), (laneH * 0.46) * (i / 5)).fill({ color: 0xfff0a8, alpha: 0.26 }); for (let i = 0; i < 3; i++) { const cx = x + w * (0.3 + i * 0.2) + Math.sin(now * 8) * 3, cy = y + laneH / 2 - 2; g.poly([cx, cy - 13, cx + 11, cy, cx, cy + 13]).fill({ color: 0xe8901a, alpha: 0.75 }); }  }
      else if (p.kind === "moss") { for (let i = 0; i < 16; i++) { const a = (i * 0.618) % 1, b = (Math.sin(i * 12.99) * 437.6) % 1 * 0.5 + 0.5; g.circle(x + w * (0.06 + a * 0.88), y + laneH * (0.16 + b * 0.62), laneH * (0.13 + ((i * 7) % 4) * 0.02)).fill([0x2e5a2a, 0x3f7a38, 0x5a9a48, 0x75b45a][i % 4]); } for (let i = 0; i < 4; i++) g.circle(x + w * (0.2 + i * 0.2), y + laneH * (0.3 + (i % 2) * 0.35), 3).fill({ color: 0xd8f4ff, alpha: 0.9 }); }
      else for (let i = 0; i < 4; i++) { const ax = x + 12 + i * (w - 24) / 3, ay = y + laneH / 2 + Math.sin(r.t * 6 + i * 2) * laneH * 0.2, st = Math.sin(r.t * 40 + i) * 3; for (const k of [-5, 0, 5]) g.moveTo(ax + k + st, ay - 9).lineTo(ax + k - st, ay + 9).stroke({ color: 0x1a0c08, width: 1.6 }); g.ellipse(ax - 8, ay, 6.5, 5).ellipse(ax, ay, 4, 3.4).circle(ax + 7, ay, 4.2).fill(0x3a120c); }
    }
    for (let i = 0; i < 24; i++) for (let j = 0; j < 3; j++) g.rect(sx(TRACK) + j * 12, top + i * (laneH * LANES - 4) / 24, 12, (laneH * LANES - 4) / 24).fill((i + j) % 2 ? 0xffffff : 0x1a1a1a);
    for (const rn of [...r.runners].reverse()) {
      const x = sx(rn.x), y = top + rn.y * laneH + laneH / 2, L = laneH * (rn.you ? 0.52 : 0.46), tag = this.tags[r.runners.indexOf(rn)];
      tag.visible = this.phase !== "intro" && x > -40 && x < W + 40; tag.x = x - tag.width / 2; tag.y = rn.you ? y - L * 0.36 - tag.height - 6 : y + L * 0.4;
      woodlouse(g, x, y, L, rn, r.t, this.phase === "run");
    }
    // progress bar
    const bw = Math.min(560, W - 80), bx = (W - bw) / 2, by = H * 0.93;
    g.roundRect(bx, by, bw, 10, 5).fill(0x14100c);
    for (const rn of r.runners) g.circle(bx + Math.min(1, rn.x / TRACK) * bw, by + 5, rn.you ? 10 : 7).fill(rn.col).stroke({ color: 0xffffff, width: rn.you ? 2.5 : 1 });
    const press = device.taps ? "Tap" : `Press ${keyFor("confirm")}`;
    this.hud.text = this.phase === "intro"
      ? `ISOPOD DERBY\n\nBap is Lee's rubber ducky woodlouse, and he hates losing.\nSteer him with ${keyFor("up")} and ${keyFor("down")}. The warm LAMPS make him hurry. The damp MOSS makes him dawdle.\nAnts tickle him into a ball!\n\nReach Expert to win 2 honey salves. Reach Master to win a cap.${this.best ? `\nYour best so far: ${["", "Rookie", "Pro", "Expert", "Master", "Legend"][this.best]}.` : ""}\n\n${press} to start    ${keyFor("cancel")} to leave`
      : this.phase === "count" ? String(Math.ceil(this.clock))
      : this.phase === "run" ? bap.roll > 0 ? "Bap has rolled up. Ants!" : `Bap is ${["", "1st", "2nd", "3rd", "4th"][this.liveplace()]}`
      : `${["", "1st", "2nd", "3rd", "4th"][r.place()]} place! Rank: ${["", "Rookie", "Pro", "Expert", "Master", "Legend"][r.rank()]}${r.rank() >= 4 && this.best < 4 ? "\nPrize: the Ducky yellow cap!" : ""}\n\n${press} to finish`;
    this.hud.x = (W - this.hud.width) / 2; this.hud.y = this.phase === "intro" || this.phase === "over" ? (H - this.hud.height) / 2 : H * 0.06;
    this.hud.style.fontSize = this.phase === "count" ? 56 : this.phase === "intro" ? 20 : 26;
    this.veil.clear(); if (this.phase === "intro" || this.phase === "over") this.veil.rect(0, 0, W, H).fill({ color: 0x0a0610, alpha: this.phase === "intro" ? 0.68 : 0.55 });
    if (this.phase !== "intro") this.veil.roundRect(this.hud.x - 18, this.hud.y - 8, this.hud.width + 36, this.hud.height + 16, 14).fill({ color: 0x140c18, alpha: 0.76 });
  }
  private liveplace(): number { const b = this.race.runners[0]; return 1 + this.race.runners.slice(1).filter((r) => (r.finish !== undefined) || r.x > b.x).length; }
}

/** A woodlouse from above, heading right: a domed back of seven plates, busy legs, feelers. Bap has a duck's face. */
function woodlouse(g: Graphics, x: number, y: number, L: number, rn: Runner, t: number, going: boolean): void {
  const you = !!rn.you, back = you ? 0x4a4038 : rn.col, dark = 0x1a1210, rim = you ? 0xf2c42a : 0xffffff;
  g.ellipse(x, y + L * 0.3, L * 0.66, L * 0.16).fill({ color: 0, alpha: 0.28 });
  if (rn.roll > 0) { const a = t * 9; g.circle(x, y, L * 0.4).fill(back).stroke({ color: dark, width: 3 }); for (let i = 0; i < 5; i++) { const q = L * (0.1 + i * 0.065), a0 = a + i * 0.4; g.moveTo(x + Math.cos(a0) * q, y + Math.sin(a0) * q).arc(x, y, q, a0, a0 + 2.4).stroke({ color: rim, width: 2, alpha: you ? 0.8 : 0.3 }); } return; }
  const w = going ? Math.sin(t * 34 + rn.x) * L * 0.07 : 0;
  for (let i = -3; i <= 3; i++) { const lx = x + i * L * 0.15, s = i % 2 ? w : -w; g.moveTo(lx, y).lineTo(lx - L * 0.05 + s, y - L * 0.42).moveTo(lx, y).lineTo(lx - L * 0.05 - s, y + L * 0.42).stroke({ color: 0x5a4030, width: 3, cap: "round" }); }
  g.moveTo(x + L * 0.62, y - L * 0.1).quadraticCurveTo(x + L * 0.86, y - L * 0.34, x + L * 0.98, y - L * 0.22 + w * 0.6).moveTo(x + L * 0.62, y + L * 0.1).quadraticCurveTo(x + L * 0.86, y + L * 0.34, x + L * 0.98, y + L * 0.22 - w * 0.6).stroke({ color: 0x5a4030, width: 2.5, cap: "round" });
  g.circle(x + L * 0.58, y, L * 0.2).fill(you ? 0xf8cf30 : back).stroke({ color: dark, width: 2.5 });
  g.ellipse(x, y, L * 0.62, L * 0.33).fill(back).stroke({ color: dark, width: 3 });
  g.ellipse(x - L * 0.02, y - L * 0.09, L * 0.48, L * 0.13).fill({ color: 0xffffff, alpha: 0.16 }); // light on the dome
  for (let i = -3; i <= 3; i++) { const px = x + i * L * 0.155, hh = L * 0.31 * Math.sqrt(Math.max(0, 1 - (i * 0.155 / 0.62) ** 2)); g.moveTo(px - L * 0.03, y - hh).quadraticCurveTo(px + L * 0.07, y, px - L * 0.03, y + hh).stroke({ color: dark, width: 2, alpha: 0.6 }); if (you) g.circle(px, y - hh * 0.92, L * 0.035).circle(px, y + hh * 0.92, L * 0.035).fill(rim); }
  if (you) { g.ellipse(x + L * 0.8, y, L * 0.12, L * 0.1).fill(0xff8a2a).stroke({ color: dark, width: 2 }); } // the rubber duck's beak
  for (const s of [-1, 1]) { g.circle(x + L * 0.62, y + s * L * 0.1, L * 0.05).fill(0xffffff); g.circle(x + L * 0.635, y + s * L * 0.1, L * 0.028).fill(0x101010); }
}
