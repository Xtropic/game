// God Lee: the Island Maker, the god-sim in the stone basin at the top of the lighthouse (outline: Lee's god-sim
// sandbox, "powers grow per form"). A tiny island in a bowl of water that Lee shapes with the Old Light. Real
// earth science runs it: rain falls where wind meets rising ground (and leaves a dry rain shadow behind the hills),
// water runs downhill into rivers that wear valleys, bare rock is settled by lichen, then moss, grass and forest
// (primary succession), volcanoes build new land out of the sea, and creatures fit themselves to where they live by
// natural selection until a group drifts far enough to be a new species.
// Spark: raise land, dig, rain, seeds. Blaze adds: volcano, wind. God Lee adds: life.
import { Container, Graphics, Sprite, Text, Texture } from "pixi.js";
import type { Game } from "../core/game";
import type { Scene } from "../core/scene";
import { sfx } from "../audio/music";
import { keyFor } from "../core/input";

export const IW = 32, IH = 20;
const PXC = 12; // terrain canvas pixels per cell
type Rng = () => number;

export type Power = "raise" | "dig" | "rain" | "seeds" | "volcano" | "wind" | "life";
export const POWERS: { id: Power; name: string; form: number; tip: string }[] = [
  { id: "raise", name: "Raise land", form: 2, tip: "Push the ground up. High ground is cold, and catches the rain." },
  { id: "dig", name: "Dig", form: 2, tip: "Scoop the ground away. Dig below the water and it's sea." },
  { id: "rain", name: "Rain", form: 2, tip: "Make it rain. Water runs downhill, mostly to the sea." },
  { id: "seeds", name: "Seeds", form: 2, tip: "Scatter lichen spores. They turn bare rock into soil, and plants follow." },
  { id: "volcano", name: "Volcano", form: 3, tip: "Open a vent. Lava cools into brand-new land, even out in the sea." },
  { id: "wind", name: "Wind", form: 3, tip: "Turn the wind. Rain falls on the windward side of hills, not behind them." },
  { id: "life", name: "Life", form: 4, tip: "Set down a little group of creatures. Watch how they change." },
];
export const powersFor = (form: number): typeof POWERS => POWERS.filter((p) => p.form <= Math.max(2, form));

export interface Group { x: number; y: number; pop: number; fur: number; legs: number; col: number; sp: number; }
export interface Species { name: string; fur: number; legs: number; col: number; }
export type Milestone = "river" | "forest" | "shadow" | "newland" | "species" | "snow";
const WINDS = [[1, 0], [0, 1], [-1, 0], [0, -1]]; // blowing towards east, south, west, north
const ARROW = ["→", "↓", "←", "↑"];
const FIRST = ["Woolly", "Bare", "Lanky", "Stubby", "Leafy", "Sandy", "Snowy", "Speckled"];
const SECOND = ["Bapsnout", "Hopnose", "Wibbler", "Trundlehog", "Snorkpaw", "Fluffkin", "Gloopet", "Nibblesaur", "Puddleback", "Scuttlebun"];

/** The island, with no drawing: testable. */
export class IslandSim {
  h = new Float32Array(IW * IH); soil = new Float32Array(IW * IH); veg = new Float32Array(IW * IH);
  wet = new Float32Array(IW * IH); flow = new Float32Array(IW * IH); boost = new Float32Array(IW * IH); lava = new Float32Array(IW * IH);
  grown = new Uint8Array(IW * IH); // cells whose plants grew up from bare ground on this island
  down = new Int16Array(IW * IH); // where each land cell's water goes (-1: nowhere lower, -2: the sea next door)
  vents: { i: number; left: number }[] = [];
  groups: Group[] = []; species: Species[] = [];
  wind = 0; year = 0; ticks = 0;
  done = new Set<Milestone>();
  events: Milestone[] = [];
  newSpecies: string[] = [];

  constructor(private rng: Rng) {
    for (let y = 0; y < IH; y++) for (let x = 0; x < IW; x++) {
      const i = y * IW + x, d = Math.hypot(x - IW / 2 + 0.5, (y - IH / 2 + 0.5) * 1.3);
      this.h[i] = d < 2.6 ? 0.12 - d * 0.02 : -0.35 - Math.min(0.3, d * 0.01);
    }
    const c = (IH >> 1) * IW + (IW >> 1); this.veg[c] = 4; this.soil[c] = 1; // the one tiny tree
    this.hydrate();
  }
  idx(x: number, y: number) { return y * IW + x; }
  land(i: number) { return this.h[i] > 0; }
  snow(i: number) { return this.h[i] > 0.75; }
  desert(i: number) { return this.land(i) && !this.snow(i) && this.wet[i] < 0.05 && this.lava[i] <= 0; }
  biome(i: number): "sea" | "lava" | "snow" | "desert" | "rock" | "lichen" | "grass" | "forest" | "beach" | "river" {
    if (!this.land(i)) return "sea";
    if (this.lava[i] > 0) return "lava";
    if (this.snow(i)) return "snow";
    if (this.flow[i] > 0.6) return "river";
    if (this.desert(i)) return "desert";
    if (this.veg[i] >= 3.2) return "forest";
    if (this.veg[i] >= 1.6) return "grass";
    if (this.veg[i] >= 0.6) return "lichen";
    return this.h[i] < 0.04 ? "beach" : "rock";
  }
  private nb(i: number): number[] {
    const x = i % IW, y = (i / IW) | 0, out: number[] = [];
    if (x > 0) out.push(i - 1); if (x < IW - 1) out.push(i + 1); if (y > 0) out.push(i - IW); if (y < IH - 1) out.push(i + IW);
    return out;
  }
  private mark(m: Milestone) { if (!this.done.has(m)) { this.done.add(m); this.events.push(m); } }

  /** Use a power at a cell (held powers are applied every tick by the scene). */
  use(p: Power, x: number, y: number): boolean {
    const c = this.idx(x, y), near = (r: number, f: (i: number, k: number) => void) => {
      for (let yy = Math.max(0, y - r); yy <= Math.min(IH - 1, y + r); yy++) for (let xx = Math.max(0, x - r); xx <= Math.min(IW - 1, x + r); xx++) {
        const d = Math.hypot(xx - x, yy - y); if (d <= r + 0.01) f(this.idx(xx, yy), 1 - d / (r + 1));
      }
    };
    if (p === "raise") near(1, (i, k) => { this.h[i] = Math.min(1.2, this.h[i] + 0.05 * k); });
    else if (p === "dig") near(1, (i, k) => { this.h[i] = Math.max(-0.8, this.h[i] - 0.05 * k); });
    else if (p === "rain") near(2, (i, k) => { this.boost[i] = Math.min(1.5, this.boost[i] + 0.4 * k); });
    else if (p === "seeds") near(1, (i) => { if (this.land(i) && !this.snow(i) && this.lava[i] <= 0) { if (this.veg[i] < 0.6) this.grown[i] = 1; this.veg[i] = Math.max(this.veg[i], 0.7); this.soil[i] = Math.min(1, this.soil[i] + 0.05); } });
    else if (p === "volcano") { if (this.vents.length >= 2 || this.vents.some((v) => v.i === c)) return false; this.vents.push({ i: c, left: 60 }); this.h[c] = Math.max(this.h[c], 0.3); }
    else if (p === "wind") this.wind = (this.wind + 1) % 4;
    else if (p === "life") {
      if (!this.land(c) || this.lava[c] > 0 || this.groups.length >= 24) return false;
      const sp = this.species.length; this.species.push({ name: this.nameFor(0.5, 0.5, 0.3), fur: 0.5, legs: 0.5, col: 0.3 });
      this.groups.push({ x, y, pop: 6, fur: 0.5, legs: 0.5, col: 0.3, sp });
    }
    return true;
  }
  nameFor(fur: number, legs: number, col: number): string {
    const a = col > 0.8 ? "Snowy" : col > 0.42 ? "Sandy" : fur > 0.7 ? "Woolly" : fur < 0.2 ? "Bare" : legs > 0.7 ? "Lanky" : legs < 0.25 ? "Stubby" : col < 0.12 ? "Leafy" : FIRST[Math.floor(this.rng() * FIRST.length)];
    let name = ""; for (let k = 0; k < 6 && (!name || this.species.some((s) => s.name === name)); k++) name = `${a} ${SECOND[Math.floor(this.rng() * SECOND.length)]}`;
    return name;
  }

  /** Where the rain falls, and where it runs (also after loading a saved island). */
  hydrate(): void {
    const N = IW * IH, [wx, wy] = WINDS[this.wind];
    // rain: air picks up water over the sea and drops it where the ground rises in its path
    this.wet.fill(0);
    const lines = wx !== 0 ? IH : IW, len = wx !== 0 ? IW : IH;
    for (let a = 0; a < lines; a++) {
      let carry = 1, prev = -1;
      for (let s = 0; s < len; s++) {
        const k = (wx > 0 || wy > 0) ? s : len - 1 - s, i = wx !== 0 ? this.idx(k, a) : this.idx(a, k);
        if (!this.land(i)) { carry = Math.min(1, carry + 0.25); prev = 0; continue; }
        const climb = Math.max(0, this.h[i] - Math.max(0, prev));
        const rain = Math.min(carry, carry * (0.07 + climb * 4));
        this.wet[i] = rain + this.boost[i] * 0.5; carry -= rain * 0.85; prev = this.h[i];
      }
    }
    // rivers: every drop runs to the lowest neighbour
    const order = Array.from({ length: N }, (_, i) => i).filter((i) => this.land(i)).sort((a, b) => this.h[b] - this.h[a]);
    this.flow.fill(0);
    for (const i of order) {
      this.flow[i] += this.wet[i];
      let best = -1, bh = this.h[i];
      for (const j of this.nb(i)) if (this.h[j] < bh) { bh = this.h[j]; best = j; }
      this.down[i] = best < 0 ? -1 : this.land(best) ? best : -2;
      if (best >= 0 && this.land(best)) this.flow[best] += this.flow[i];
    }
  }

  /** One step of island time (a few years). */
  tick(): void {
    this.ticks++; this.year += 5;
    const N = IW * IH, [wx, wy] = WINDS[this.wind];
    this.hydrate();
    for (let i = 0; i < N; i++) this.boost[i] *= 0.9;
    // where enough water gathers, it carves a valley; a river counts once it runs at least four cells to the sea
    let riverCells = 0;
    for (let i = 0; i < N; i++) if (this.land(i) && this.flow[i] > 0.6) {
      riverCells++;
      if (this.lava[i] <= 0) this.h[i] = Math.max(0.005, this.h[i] - 0.0006 * Math.min(4, this.flow[i]));
    }
    // ...counting back upstream along the main channel from where it meets the sea
    const up = (m: number) => { let n = 1, cur = m; while (n < 9) { let nx = -1; for (const j of this.nb(cur)) if (this.land(j) && this.down[j] === cur && (nx < 0 || this.flow[j] > this.flow[nx])) nx = j; if (nx < 0 || this.flow[nx] < 0.4) break; cur = nx; n++; } return n; };
    if (riverCells >= 4) for (let i = 0; i < N; i++) if (this.land(i) && this.down[i] === -2 && this.flow[i] > 1 && up(i) >= 4) { this.mark("river"); break; }
    // volcanoes: lava runs downhill from the vent, piles up, and cools into new rock; ash makes rich soil around it
    for (const v of this.vents) {
      v.left--;
      let i = v.i;
      for (let s = 0; s < 5; s++) {
        const opts = this.nb(i).filter((j) => this.h[j] <= this.h[i] + 0.02);
        if (!opts.length) break;
        i = opts[Math.floor(this.rng() * opts.length)];
        const wasSea = !this.land(i);
        this.h[i] = Math.min(1, this.h[i] + (wasSea ? 0.09 : 0.02)); this.lava[i] = 6; this.veg[i] = 0; this.soil[i] = 0;
        if (wasSea && this.land(i)) this.mark("newland");
      }
      this.h[v.i] = Math.min(1.1, this.h[v.i] + 0.01); this.lava[v.i] = 6;
      if (v.left % 15 === 0) this.nb(v.i).forEach((j) => this.nb(j).forEach((k) => { if (this.lava[k] <= 0) this.soil[k] = Math.min(1, this.soil[k] + 0.25); }));
    }
    this.vents = this.vents.filter((v) => v.left > 0);
    // plants: lichen breaks rock into soil; deeper soil and enough water let moss, grass and then forest move in
    for (let i = 0; i < N; i++) {
      if (this.lava[i] > 0) { this.lava[i]--; continue; }
      if (!this.land(i)) { this.veg[i] = 0; continue; }
      if (this.veg[i] < 0.6 && this.rng() < 0.02 && this.nb(i).some((j) => this.veg[j] >= 0.6)) { this.veg[i] = 0.6; this.grown[i] = 1; } // spores blow in
      const water = Math.min(1, (this.wet[i] + Math.min(1, this.flow[i]) * 0.3) / 0.15);
      const cap = this.snow(i) ? 0.3 : Math.min(4, 0.6 + this.soil[i] * 3.4) * water;
      if (this.veg[i] >= 0.6) this.soil[i] = Math.min(1, this.soil[i] + 0.004 * this.veg[i]);
      const before = this.veg[i];
      if (this.veg[i] > 0) this.veg[i] += this.veg[i] < cap ? 0.03 : -0.06;
      if (before < 0.6 && this.veg[i] >= 0.6) this.grown[i] = 1;
      if (this.veg[i] >= 3.2 && this.grown[i]) this.mark("forest");
      if (this.desert(i) && this.ticks > 4) {
        const [ux, uy] = [-wx, -wy]; let x = i % IW, y = (i / IW) | 0;
        for (let s = 0; s < 4; s++) { x += ux; y += uy; if (x < 0 || y < 0 || x >= IW || y >= IH) break; if (this.h[this.idx(x, y)] > 0.45) { this.mark("shadow"); break; } }
      }
    }
    let snowy = 0; for (let i = 0; i < N; i++) if (this.snow(i)) snowy++;
    if (snowy >= 3) this.mark("snow");
    if (this.ticks % 6 === 0) this.generation();
  }

  /** What suits a creature living here: [fur, legs, colour (0 leafy green, 0.5 sandy, 1 snowy white)]. */
  ideal(i: number): [number, number, number] {
    const b = this.biome(i);
    if (b === "snow") return [1, 0.4, 1];
    if (b === "forest") return [0.3, 0.25, 0];
    if (b === "grass" || b === "river") return [0.2, 0.9, 0.25];
    if (b === "desert" || b === "beach") return [0, 0.6, 0.5];
    return [0.5, 0.4, 0.4]; // rock, lichen
  }
  /** Natural selection: each generation, the ones that suit the place best leave the most young. */
  generation(): void {
    for (const g of this.groups) { // ground dug into sea, or covered in lava: the group moves to the nearest dry land
      const i0 = this.idx(g.x, g.y); if (this.land(i0) && this.lava[i0] <= 0) continue;
      let best = -1, bd = 1e9;
      for (let j = 0; j < IW * IH; j++) if (this.land(j) && this.lava[j] <= 0) { const d = Math.hypot(j % IW - g.x, ((j / IW) | 0) - g.y); if (d < bd) { bd = d; best = j; } }
      if (best >= 0) { g.x = best % IW; g.y = (best / IW) | 0; }
    }
    for (const g of [...this.groups]) {
      const i = this.idx(g.x, g.y), [f, l, c] = this.ideal(i), food = Math.max(0.5, this.veg[i]) * 8;
      const miss = Math.abs(g.fur - f) + Math.abs(g.legs - l) + Math.abs(g.col - c);
      g.fur += (f - g.fur) * 0.12 + (this.rng() - 0.5) * 0.04; g.legs += (l - g.legs) * 0.12 + (this.rng() - 0.5) * 0.04; g.col += (c - g.col) * 0.12 + (this.rng() - 0.5) * 0.04;
      g.fur = Math.max(0, Math.min(1, g.fur)); g.legs = Math.max(0, Math.min(1, g.legs)); g.col = Math.max(0, Math.min(1, g.col));
      g.pop = Math.max(2, g.pop + g.pop * 0.25 * (1 - g.pop / food) - g.pop * 0.08 * miss);
      // a crowded group spreads to new ground nearby (never across the sea)
      if (g.pop > food * 0.8 && this.groups.length < 24) {
        const opts = this.nb(i).flatMap((j) => this.nb(j)).filter((j) => this.land(j) && this.lava[j] <= 0 && !this.groups.some((o) => this.idx(o.x, o.y) === j));
        if (opts.length) { const j = opts[Math.floor(this.rng() * opts.length)]; g.pop /= 2; this.groups.push({ ...g, x: j % IW, y: (j / IW) | 0, pop: g.pop }); }
      }
      // two groups of one kind, living apart in different places, grow so different that they're two species
      const dist = (a: Group, b: Group) => Math.abs(a.fur - b.fur) + Math.abs(a.legs - b.legs) + Math.abs(a.col - b.col);
      const s = this.species[g.sp], kin = this.groups.filter((o) => o !== g && o.sp === g.sp);
      const fromFounders = (o: Group) => Math.abs(o.fur - s.fur) + Math.abs(o.legs - s.legs) + Math.abs(o.col - s.col);
      if (kin.some((o) => dist(o, g) > 0.6 && fromFounders(g) >= fromFounders(o))) {
        const name = this.nameFor(g.fur, g.legs, g.col);
        const sp = this.species.length; this.species.push({ name, fur: g.fur, legs: g.legs, col: g.col });
        for (const o of this.groups) if (o.sp === g.sp && Math.abs(o.fur - g.fur) + Math.abs(o.legs - g.legs) + Math.abs(o.col - g.col) < 0.2) o.sp = sp;
        g.sp = sp; this.newSpecies.push(name); this.mark("species");
      }
    }
  }
  /** Kept in the save (flags.island). */
  save(): string {
    const q = (a: Float32Array, k: number) => Array.from(a, (v) => Math.round(v * k));
    return JSON.stringify({ v: 1, h: q(this.h, 1000), s: q(this.soil, 100), g: q(this.veg, 100), w: this.wind, y: this.year, t: this.ticks, gr: this.groups.map((g) => ({ ...g, pop: Math.round(g.pop) })), sp: this.species, d: [...this.done], gw: Array.from(this.grown), vn: this.vents });
  }
  load(json: string): void {
    try {
      const o = JSON.parse(json); if (o.v !== 1 || o.h?.length !== IW * IH) return;
      o.h.forEach((v: number, i: number) => { this.h[i] = v / 1000; }); o.s.forEach((v: number, i: number) => { this.soil[i] = v / 100; }); o.g.forEach((v: number, i: number) => { this.veg[i] = v / 100; });
      this.wind = o.w ?? 0; this.year = o.y ?? 0; this.ticks = o.t ?? 0; this.groups = o.gr ?? []; this.species = o.sp ?? []; this.done = new Set(o.d ?? []);
      if (o.gw?.length === IW * IH) o.gw.forEach((v: number, i: number) => { this.grown[i] = v; }); else { this.grown.fill(1); this.grown[(IH >> 1) * IW + (IW >> 1)] = 0; }
      this.vents = Array.isArray(o.vn) ? o.vn.slice(0, 2) : [];
      this.hydrate();
    } catch { /* a broken save starts a fresh island */ }
  }
}

/** What each milestone teaches (field note id) and says, once. */
export const MILESTONES: Record<Milestone, { note: string; say: string }> = {
  river: { note: "rivers", say: "Your first river has reached the sea!" },
  forest: { note: "succession", say: "Lichen, then moss, then grass, now forest!" },
  shadow: { note: "rainshadow", say: "A desert behind the hills: a rain shadow!" },
  newland: { note: "volcanicisland", say: "Brand-new land, made by a volcano!" },
  species: { note: "speciation", say: "A new species has evolved!" },
  snow: { note: "snowline", say: "Snow on your mountain tops!" },
};

export class IslandScene implements Scene {
  readonly id = "island";
  readonly music = "wonder";
  readonly view = new Container();
  private g = new Graphics();
  private fx = new Graphics();
  // the terrain is painted smoothly, 12 px per cell, then drawn scaled up with linear filtering: no blocky tiles
  private canvas = document.createElement("canvas");
  private tex!: Texture;
  private land = new Sprite();
  private paintedAt = -1;
  private img?: ImageData;
  private top = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 17, fill: "#fff4dc", dropShadow: { color: 0, distance: 1, blur: 3, alpha: 0.9 } } });
  private bottom = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 17, fill: "#f2e3c4", align: "center", wordWrap: true, wordWrapWidth: 1000, dropShadow: { color: 0, distance: 1, blur: 3, alpha: 0.9 } } });
  private banner = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 22, fill: "#ffe9a0", align: "center", wordWrap: true, wordWrapWidth: 700, dropShadow: { color: 0, distance: 2, blur: 4, alpha: 1 } } });
  readonly sim: IslandSim;
  private game!: Game;
  private W = 800; private H = 450;
  private cx = IW >> 1; private cy = IH >> 1;
  private power = 0; private clock = 0; private useT = 0; private fast = false; private moveT = 0;
  private bannerT = 0; private queue: string[] = [];
  private look = ""; private intro = true;
  private powers: typeof POWERS;
  constructor(rng: Rng, form: number, saved: string | undefined, private onDone: (save: string, reached: Milestone[], species: string[]) => void) {
    this.sim = new IslandSim(rng); if (saved) this.sim.load(saved);
    this.powers = powersFor(form);
  }
  enter(game: Game): void {
    this.game = game;
    this.canvas.width = IW * PXC; this.canvas.height = IH * PXC;
    this.tex = Texture.from(this.canvas); this.tex.source.scaleMode = "linear"; this.land.texture = this.tex;
    this.view.addChild(this.g, this.land, this.fx, this.top, this.bottom, this.banner);
  }
  exit(): void {}
  resize(w: number, h: number): void { this.W = w; this.H = h; this.bottom.style.wordWrapWidth = Math.min(1000, w * 0.9); }

  update(dt: number): void {
    const inp = this.game.input;
    if (this.intro) { if (inp.wasPressed("cancel")) { this.finish(); return; } if (inp.wasPressed("confirm")) { this.intro = false; sfx.pickup(); } this.draw(); return; }
    if (inp.wasPressed("cancel")) { this.finish(); return; }
    const ax = inp.axis();
    this.moveT -= dt;
    if ((ax.x || ax.y) && this.moveT <= 0) { this.cx = Math.max(0, Math.min(IW - 1, this.cx + ax.x)); this.cy = Math.max(0, Math.min(IH - 1, this.cy + ax.y)); this.moveT = 0.09; this.look = ""; }
    if (!ax.x && !ax.y) this.moveT = 0;
    if (inp.wasPressed("notes")) { this.power = (this.power + this.powers.length - 1) % this.powers.length; sfx.bump(); }
    if (inp.wasPressed("ledger")) { this.power = (this.power + 1) % this.powers.length; sfx.bump(); }
    if (inp.wasPressed("sing")) { this.fast = !this.fast; sfx.bump(); }
    if (inp.wasPressed("company")) this.look = this.describe();
    const p = this.powers[this.power].id, held = p === "raise" || p === "dig" || p === "rain" || p === "seeds";
    this.useT -= dt;
    if (held ? inp.isHeld("confirm") && this.useT <= 0 : inp.wasPressed("confirm")) {
      if (held) this.useT = 0.12; // a steady brush: about eight dabs a second, however fast the screen runs
      if (this.sim.use(p, this.cx, this.cy) && !held) sfx.pickup();
      else if (!held) sfx.bump();
    }
    this.clock += dt * (this.fast ? 4 : 1);
    while (this.clock >= 0.3) { this.clock -= 0.3; this.sim.tick(); }
    for (const m of this.sim.events.splice(0)) this.queue.push(MILESTONES[m].say);
    for (const s of this.sim.newSpecies.splice(0)) this.queue.push(`New species: the ${s}!`);
    this.bannerT -= dt;
    if (this.bannerT <= 0 && this.queue.length) { this.banner.text = this.queue.shift()!; this.bannerT = 3; sfx.quest(); }
    if (this.bannerT <= 0) this.banner.text = "";
    this.draw();
  }

  private describe(): string {
    const s = this.sim, i = s.idx(this.cx, this.cy), g = s.groups.find((o) => o.x === this.cx && o.y === this.cy);
    if (g) {
      const sp = s.species[g.sp], bits = [g.fur > 0.65 ? "thick fur" : g.fur < 0.25 ? "almost no fur" : "", g.legs > 0.7 ? "long legs" : g.legs < 0.3 ? "short legs" : "", g.col > 0.8 ? "white coat" : g.col > 0.4 ? "sandy coat" : g.col < 0.15 ? "green coat" : ""].filter(Boolean);
      return `The ${sp.name}: about ${Math.round(g.pop)} of them${bits.length ? `, with ${bits.join(", ")}` : ""}.`;
    }
    const b = s.biome(i), wet = s.wet[i] > 0.25 ? "very wet" : s.wet[i] > 0.08 ? "damp" : "dry";
    const name: Record<string, string> = { sea: "Sea", lava: "Hot lava, cooling into rock", snow: "Snow: high and cold", desert: "Desert: no rain reaches here", rock: "Bare rock", lichen: "Lichen and moss, making soil", grass: "Grassland", forest: "Forest", beach: "Beach", river: "A river" };
    return b === "sea" ? (s.h[i] > -0.15 ? "Shallow sea." : "Deep sea.") : `${name[b]}. ${wet[0].toUpperCase() + wet.slice(1)}, soil ${s.soil[i] > 0.6 ? "rich" : s.soil[i] > 0.2 ? "thin" : "none yet"}.`;
  }

  private finish(): void {
    if (this.game.scenes.top === this) this.game.scenes.pop();
    const save = this.sim.save(), reached = [...this.sim.done], names = this.sim.species.map((s) => s.name);
    setTimeout(() => this.onDone(save, reached, names), 0);
  }

  /** Paints the terrain: heights, plants, water and lava sampled smoothly between cells, lit from the north-west.
   *  (Plain numbers only, no arrays per pixel: it runs every island tick, on an Xbox too.) */
  private paint(): void {
    const s = this.sim, c = this.canvas.getContext("2d")!, w = IW * PXC, hh = IH * PXC;
    if (!this.img) this.img = c.createImageData(w, hh);
    const d = this.img.data;
    const at = (a: Float32Array, fx: number, fy: number) => {
      const x = fx < 0 ? 0 : fx > IW - 1.001 ? IW - 1.001 : fx, y = fy < 0 ? 0 : fy > IH - 1.001 ? IH - 1.001 : fy;
      const x0 = x | 0, y0 = y | 0, ux = x - x0, uy = y - y0, tx = ux * ux * (3 - 2 * ux), ty = uy * uy * (3 - 2 * uy), i = y0 * IW + x0;
      return (a[i] * (1 - tx) + a[i + 1] * tx) * (1 - ty) + (a[i + IW] * (1 - tx) + a[i + IW + 1] * tx) * ty;
    };
    let r = 0, g = 0, b = 0;
    const set = (r0: number, g0: number, b0: number, r1: number, g1: number, b1: number, t: number) => { t = t < 0 ? 0 : t > 1 ? 1 : t; r = r0 + (r1 - r0) * t; g = g0 + (g1 - g0) * t; b = b0 + (b1 - b0) * t; };
    const toward = (r1: number, g1: number, b1: number, t: number) => { r += (r1 - r) * t; g += (g1 - g) * t; b += (b1 - b) * t; };
    for (let py = 0; py < hh; py++) for (let px = 0; px < w; px++) {
      const fx = (px + 0.5) / PXC - 0.5, fy = (py + 0.5) / PXC - 0.5, h = at(s.h, fx, fy);
      const nn = Math.sin(px * 12.9898 + py * 78.233) * 43758.5453, n = nn - Math.floor(nn), noise = 1 + (n - 0.5) * 0.08;
      if (h <= 0) {
        set(14, 46, 92, 58, 150, 190, (h + 0.55) / 0.55);
        if (h > -0.05) toward(120, 200, 210, ((h + 0.05) / 0.05) * 0.6); // shallows by the shore
      } else {
        const veg = at(s.veg, fx, fy), wet = at(s.wet, fx, fy), lava = at(s.lava, fx, fy), flow = at(s.flow, fx, fy);
        if (lava > 1.5) set(255, 90, 20, 255, 200, 70, Math.sin(s.ticks * 0.7 + px * 0.3 + py * 0.2) * 0.5 + 0.5);
        else if (h > 0.75) set(226, 232, 240, 250, 252, 255, (h - 0.75) * 3);
        else if (flow > 0.6) set(70, 150, 215, 70, 150, 215, 0);
        else if (h < 0.035) set(222, 196, 140, 222, 196, 140, 0);
        else if (wet < 0.05 && veg < 2.5) set(226, 190, 120, 196, 150, 90, h * 1.5);
        else if (veg < 0.6) set(140, 134, 122, 104, 98, 88, h);
        else if (veg < 1.6) set(170, 168, 112, 138, 154, 90, veg - 0.6);
        else if (veg < 3.2) set(122, 176, 74, 74, 138, 58, (veg - 1.6) / 1.6);
        else set(46, 106, 42, 28, 70, 28, veg - 3.2);
        if (veg >= 3.2 && h <= 0.75 && lava <= 1.5 && flow <= 0.6 && h >= 0.035 && n > 0.93) set(20, 52, 20, 20, 52, 20, 0); // tree tops
        if (lava > 0.2 && lava <= 1.5) toward(60, 50, 46, 0.6); // fresh black rock
        let shade = 1 + (at(s.h, fx - 0.6, fy - 0.6) - at(s.h, fx + 0.6, fy + 0.6)) * 2.2;
        shade = shade < 0.6 ? 0.6 : shade > 1.35 ? 1.35 : shade; r *= shade; g *= shade; b *= shade;
        if (h < 0.012) toward(240, 236, 220, 0.5); // surf line
      }
      const k = (py * w + px) * 4;
      d[k] = r * noise; d[k + 1] = g * noise; d[k + 2] = b * noise; d[k + 3] = 255; // (the array clamps to 0..255)
    }
    c.putImageData(this.img, 0, 0); this.tex.source.update();
  }

  private draw(): void {
    const { W, H } = this, s = this.sim, g = this.g.clear();
    g.rect(0, 0, W, H).fill(0x3a3026); // the stone basin
    const cs = Math.floor(Math.min((W * 0.9 - 24) / IW, (H * 0.9 - 112) / IH)), ox = Math.floor((W - cs * IW) / 2), oy = Math.floor(H * 0.05 + 42);
    g.roundRect(ox - 12, oy - 12, cs * IW + 24, cs * IH + 24, 18).fill(0x6e6252).stroke({ color: 0x2a2018, width: 3 });
    const mix = (a: number, b: number, t: number) => { t = Math.max(0, Math.min(1, t)); const ar = a >> 16, ag = (a >> 8) & 255, ab = a & 255, br = b >> 16, bg = (b >> 8) & 255, bb = b & 255; return (Math.round(ar + (br - ar) * t) << 16) | (Math.round(ag + (bg - ag) * t) << 8) | Math.round(ab + (bb - ab) * t); };
    if (this.paintedAt !== s.ticks) { this.paint(); this.paintedAt = s.ticks; }
    this.land.position.set(ox, oy); this.land.width = cs * IW; this.land.height = cs * IH;
    const f = this.fx.clear();
    for (let i = 0; i < IW * IH; i++) if (s.boost[i] > 0.25) { const x = ox + (i % IW + 0.5) * cs, y = oy + (((i / IW) | 0) + 0.5) * cs; f.ellipse(x, y - cs * 0.3, cs * 0.9, cs * 0.45).fill({ color: 0xffffff, alpha: Math.min(0.45, s.boost[i] * 0.35) }); }
    const g2 = f;
    for (const v of s.vents) { const x = v.i % IW, y = (v.i / IW) | 0; g2.poly([ox + x * cs, oy + (y + 1) * cs, ox + (x + 0.5) * cs, oy + y * cs, ox + (x + 1) * cs, oy + (y + 1) * cs]).fill(0x3a2a24); g2.circle(ox + (x + 0.5) * cs, oy + y * cs + 2, cs * 0.2).fill(0xff6a20); }
    for (const gr of s.groups) {
      const x = ox + (gr.x + 0.5) * cs, y = oy + (gr.y + 0.5) * cs, r = cs * (0.18 + Math.min(0.2, gr.pop / 120)), col = mix(mix(0x5aa040, 0xd8b070, gr.col * 2), 0xffffff, (gr.col - 0.5) * 2);
      if (gr.fur > 0.5) g2.circle(x, y, r * (1 + gr.fur * 0.35)).fill({ color: col, alpha: 0.5 });
      g2.ellipse(x, y, r * 1.2, r).fill(col).stroke({ color: 0x1a1410, width: 1.5 });
      g2.rect(x - r * 0.7, y + r * 0.6, 2, 2 + gr.legs * cs * 0.25).fill(0x1a1410); g2.rect(x + r * 0.6, y + r * 0.6, 2, 2 + gr.legs * cs * 0.25).fill(0x1a1410);
      g2.circle(x + r * 0.7, y - r * 0.2, 1.6).fill(0x000000);
    }
    g2.rect(ox + this.cx * cs, oy + this.cy * cs, cs, cs).stroke({ color: 0xffffff, width: 2 });
    const pw = this.powers[this.power];
    this.top.text = `ISLAND MAKER   ·   Year ${s.year}   ·   Wind ${ARROW[s.wind]}${this.fast ? "   ·   Fast" : ""}`;
    this.top.x = (W - this.top.width) / 2; this.top.y = H * 0.05;
    this.bottom.text = `${this.look || `${pw.name}: ${pw.tip}`}\n${["raise", "dig", "rain", "seeds"].includes(pw.id) ? `Hold ${keyFor("confirm")}: keep using` : `${keyFor("confirm")}: use`} · ${keyFor("notes")} / ${keyFor("ledger")}: change power · ${keyFor("company")}: look · ${keyFor("sing")}: speed · ${keyFor("cancel")}: leave`;
    this.bottom.x = (W - this.bottom.width) / 2; this.bottom.y = H * 0.95 - this.bottom.height;
    this.banner.x = (W - this.banner.width) / 2; this.banner.y = oy + 10;
    if (this.intro) {
      g2.rect(0, 0, W, H).fill({ color: 0x000000, alpha: 0.65 });
      this.banner.text = `The Island Maker\n\nShape a tiny island with the Old Light. Rain, rivers, plants${this.powers.some((q) => q.id === "life") ? " and life" : ""} follow the real rules of nature.\n\nCan you turn bare rock into a forest? Raise some land, add rain, then sow seeds.\n\n${keyFor("confirm")} to begin    ${keyFor("cancel")} to leave`;
      this.banner.x = (W - this.banner.width) / 2; this.banner.y = (H - this.banner.height) / 2;
    }
  }
}
