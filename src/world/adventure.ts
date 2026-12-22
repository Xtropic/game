// What an adventure place can do that an ordinary map can't (tools/godlee/adventures.py writes it into the map files):
//   states   tiles that change while something is true: water that rises over the floor, a gate that opens, a bridge
//            that floats, floor that falls away. The first story condition of its kind that holds wins the tile.
//   lights   lamps that light up the dark, some only once lit;  dark: how dark it is, and how far Lee's own lamp reaches
//   aims     what Lee is trying to do here, shown instead of the story's goal: the hint that is always on screen
//   push     an actor Lee can shove along (its place is kept in flag at.<id>, until he leaves the map or it is set)
//   ice      a kind of ground: Lee can't stop or turn on it, and slides on till something solid or rough stops him
//   floods   (story hazards) water that chases him down a passage
// Everything here is worked out from the flags, so a saved game always comes back the same.
import { Container, Graphics, Sprite, Texture } from "pixi.js";
import { holds, type Actor, type Cond, type Flags, type Where } from "../story/story";
import type { MapFile, TileKind, WorldMap } from "./map";

export type Box = [number, number, number, number];
/** look: how the changed ground is drawn over the painting ("water", "dark", "lava", "sand"); without one it isn't (a picture on the sheet shows it instead). */
export interface MapState { when: Cond; kind: TileKind; at: Box[]; look?: string }
export interface MapLight { x: number; y: number; r: number; color?: number; when?: Cond }
/** A sunbeam along the floor from tile to tile (halves are the edges between tiles), there while its mirrors are turned that way. */
export interface MapBeam { when?: Cond; pts: [number, number][]; color?: number }
export interface Aim { when?: Cond; text: string; at?: [number, number] }

export const statesOn = (f: MapFile, w: Where): MapState[] => (f.states ?? []).filter((s) => holds(s.when, w));
export const aimNow = (f: MapFile, w: Where): Aim | undefined => f.aims?.find((a) => holds(a.when, w));

/** Where an actor is: a pushed or ridden one has moved. */
export function placed(a: Actor, f: Flags): Actor {
  const at = f[`at.${a.id}`]; if (typeof at !== "string") return a;
  const [x, y] = at.split(",").map(Number); return { ...a, x, y };
}
/** Coming (back) to a place puts it right again: pushed things are where they started, unless they have done their job (flag
 *  set.<id>), and whatever the map lists in resets (planks that fell) is mended. So nothing Lee does can spoil a puzzle. */
export function resetPlace(file: MapFile, actors: Actor[], f: Flags): void {
  for (const a of actors) if (a.push && a.map === file.id && !f[`set.${a.id}`]) delete f[`at.${a.id}`];
  for (const k of file.resets ?? []) delete f[k];
}

type Full = (x: number, y: number) => boolean;
/** Where somebody setting off from x, y in a straight line comes to rest: on the first tile that isn't ice, or on the last
 *  one before something solid. The same tile back if he can't go that way at all. */
export function slideTo(map: WorldMap, full: Full, x: number, y: number, dx: number, dy: number): [number, number] {
  while (!map.solidAt(x + dx, y + dy) && !full(x + dx, y + dy)) { x += dx; y += dy; if (map.kindAt(x, y) !== "ice") break; }
  return [x, y];
}

/** The tile a pushed thing would slide to, or null if something is in the way (or it would block a way out). On ice it keeps going. */
export function pushTo(map: WorldMap, full: Full, x: number, y: number, dx: number, dy: number): [number, number] | null {
  const can = (nx: number, ny: number): boolean => { const k = map.kindAt(nx, ny); return !(map.solidAt(nx, ny) || full(nx, ny) || k === "exit" || k === "door" || k === "steps"); };
  if (!can(x + dx, y + dy)) return null;
  do { x += dx; y += dy; } while (map.kindAt(x, y) === "ice" && can(x + dx, y + dy));
  return [x, y];
}

/** The slippery tiles of a map, as a set of "x,y". */
export function slippery(f: MapFile): Set<string> { const out = new Set<string>(); for (const [a, b, c, d] of f.slippery ?? []) for (let y = b; y <= d; y++) for (let x = a; x <= c; x++) out.add(`${x},${y}`); return out; }
/** Where Lee ends up if he steps onto x, y going that way: straight on over slippery ground, until something is in the way, it ends, or `stop` says so (a way out, a step that does something). */
export function slideFrom(slip: Set<string>, free: (x: number, y: number) => boolean, stop: (x: number, y: number) => boolean, x: number, y: number, dx: number, dy: number): [number, number] {
  while (slip.has(`${x},${y}`) && !stop(x, y) && free(x + dx, y + dy)) { x += dx; y += dy; }
  return [x, y];
}

/** How many steps each walkable tile is from the nearest source: the order in which a flood reaches them. */
export function distances(map: WorldMap, sources: [number, number][]): Map<string, number> {
  const out = new Map<string, number>(sources.map(([x, y]) => [`${x},${y}`, 0])), todo = [...sources];
  for (let i = 0; i < todo.length; i++) {
    const [x, y] = todo[i], d = out.get(`${x},${y}`)!;
    for (const [a, b] of [[x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]] as [number, number][]) if (!map.solidAt(a, b) && !out.has(`${a},${b}`)) { out.set(`${a},${b}`, d + 1); todo.push([a, b]); }
  }
  return out;
}

// ---------------------------------------------------------------- drawing: water, dark, lava over the painted ground
/** near and deep: colour and how solid it looks, at its edge and in the middle; lines: the light that dances on it. */
const LOOKS: Record<string, { near: [number, number, number, number]; deep: [number, number, number, number]; lines: string; edge: [number, number, number] }> = {
  water: { near: [92, 196, 204, 0.62], deep: [16, 92, 128, 0.9], lines: "210,248,255", edge: [232, 252, 255] },
  dark: { near: [6, 7, 16, 0.9], deep: [4, 5, 12, 1], lines: "", edge: [6, 7, 16] },
  lava: { near: [255, 176, 60, 0.95], deep: [214, 60, 16, 1], lines: "255,232,120", edge: [90, 24, 12] },
  sand: { near: [226, 190, 128, 0.95], deep: [204, 164, 104, 1], lines: "", edge: [236, 206, 148] },
};
const ROCK = new Set<TileKind>(["rock", "cliff", "stonewall", "iwall"]), WET = new Set<TileKind>(["water", "canal", "sea"]);
const R = 16; // pixels to a tile: soft, like water

/** Where the wall's edge wanders (tools/godlee/advart.py uses the same sum, so water meets the painted wall exactly). */
export const wobble = (x: number, y: number): number => 0.09 * (Math.sin(x * 2.1 + y * 1.3) + Math.sin(y * 2.7 - x * 0.9 + 1) + 0.6 * Math.sin(x * 5.3 - y * 4.1));

function paint(map: WorldMap, wet: Set<number>, look: string, lines: number): { tex: Texture; x: number; y: number } {
  const L = LOOKS[look] ?? LOOKS.water, W = map.width, H = map.height;
  let x0 = W, y0 = H, x1 = 0, y1 = 0; for (const i of wet) { const x = i % W, y = (i / W) | 0; x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
  x0--; y0--; x1++; y1++;
  const at = (f: (x: number, y: number) => number) => { const g = new Float32Array((W + 6) * (H + 6)); for (let y = -3; y < H + 3; y++) for (let x = -3; x < W + 3; x++) g[(y + 3) * (W + 6) + x + 3] = f(x, y); return g; };
  const rock = at((x, y) => { const k = map.baseAt(x, y); return k === null || ROCK.has(k) ? 1 : 0; });
  const full = at((x, y) => { const k = map.baseAt(x, y); return k === null || ROCK.has(k) || (WET.has(k) && look === "water") || wet.has(y * W + x) ? 1 : 0; }); // lava stops at the edge of a pool, water runs into it
  const far = at((x, y) => { let n = 0; for (let b = -2; b <= 2; b++) for (let a = -2; a <= 2; a++) { const X = x + a, Y = y + b; n += X < 0 || Y < 0 || X >= W || Y >= H || full[(Y + 3) * (W + 6) + X + 3] ? 1 : 0; } return n / 25; });
  const still = at((x, y) => { const k = map.baseAt(x, y); return k !== null && WET.has(k) && !wet.has(y * W + x) ? 1 : 0; }); // water in the painting already: this only runs up to it
  const get = (g: Float32Array, u: number, v: number) => { const x = Math.floor(u), y = Math.floor(v), a = u - x, b = v - y, i = (y + 3) * (W + 6) + x + 3; return (g[i] * (1 - a) + g[i + 1] * a) * (1 - b) + (g[i + W + 6] * (1 - a) + g[i + W + 7] * a) * b; };
  const c = document.createElement("canvas"); c.width = (x1 - x0 + 1) * R; c.height = (y1 - y0 + 1) * R; const g = c.getContext("2d")!, im = g.createImageData(c.width, c.height), rgb = L.lines.split(",").map(Number);
  for (let py = 0; py < c.height; py++) for (let px = 0; px < c.width; px++) {
    const x = x0 + (px + 0.5) / R, y = y0 + (py + 0.5) / R, u = x - 0.5, v = y - 0.5; // tile centres sit on whole numbers
    if (u < -2 || v < -2 || u > W || v > H) continue;
    const wob = wobble(x, y), wall = get(rock, u, v) + wob - 0.5, w = get(full, u, v) + wob - 0.5; // inside the walls, and inside the water
    const pool = get(still, u, v); if (w <= 0 || wall > 0.06 || pool > 0.6) continue;
    const i = (py * c.width + px) * 4, soft = look === "dark" ? Math.min(1, w * 3) : Math.min(1, w * 16) * Math.min(1, (0.06 - wall) * 14) * Math.min(1, (0.6 - pool) * 5);
    const q = Math.sin(x * 2.3 + 1.7 * Math.sin(y * 1.9 + lines * 2)) + Math.sin(y * 2.9 + 1.5 * Math.sin(x * 1.7 - lines * 2.6) + lines), line = L.lines ? Math.max(0, 1 - Math.abs(q) * 5.5) : 0;
    if (lines) { im.data[i] = rgb[0]; im.data[i + 1] = rgb[1]; im.data[i + 2] = rgb[2]; im.data[i + 3] = 255 * line * 0.5 * soft; continue; } // the second set of lines, on its own, fades in and out over the first
    const d = Math.max(0, Math.min(1, (get(far, u, v) - 0.55) / 0.45)), foam = L.lines ? Math.max(0, 1 - w / 0.07) : 0, m = (k: 0 | 1 | 2) => { const base = L.near[k] + (L.deep[k] - L.near[k]) * d; const lit = base + (rgb[k] - base) * line * 0.34 || base; return lit + (L.edge[k] - lit) * foam * 0.85; };
    im.data[i] = m(0); im.data[i + 1] = m(1); im.data[i + 2] = m(2); im.data[i + 3] = 255 * soft * Math.max(foam * 0.9, L.near[3] + (L.deep[3] - L.near[3]) * d);
  }
  g.putImageData(im, 0, 0); return { tex: Texture.from(c), x: x0, y: y0 };
}

/** The changing ground of one map: what is flooded now, fading in and out as it changes. */
export class Floods {
  /** Under the people (water, lava, sand), and over them (the dark). */
  readonly under = new Container(); readonly over = new Container();
  private made = new Map<string, { view: Container; shimmer: Sprite | null; want: number }>();
  private map: WorldMap | null = null;
  /** Where lava is now, and the steam that roars up where water has just put it out. */
  private hot = new Set<number>(); private puffs: { x: number; y: number; t: number; r: number }[] = []; private steam = new Graphics();

  /** Shows what is on now. A map just walked into shows it at once; after that it changes slowly enough to watch. */
  show(map: WorldMap, on: MapState[]): boolean {
    const hot = new Set<number>(); for (const s of on) if (s.look === "lava") for (const [a, b, c, d] of s.at) for (let y = b; y <= d; y++) for (let x = a; x <= c; x++) hot.add(y * map.width + x);
    if (map === this.map) for (const i of this.hot) if (!hot.has(i)) for (let k = 0; k < 3; k++) this.puffs.push({ x: (i % map.width) * 16 + 3 + Math.random() * 10, y: ((i / map.width) | 0) * 16 + 4 + Math.random() * 9, t: -Math.random() * 0.7, r: 7 + Math.random() * 8 });
    this.hot = hot;
    const fresh = map !== this.map; if (fresh) { this.clear(); this.map = map; }
    let news = false; const now = new Set<string>();
    for (const look of new Set(on.map((s) => s.look).filter((l): l is string => !!l))) {
      const wet = new Set<number>(); for (const s of on) for (const [a, b, c, d] of s.look === look ? s.at : []) for (let y = b; y <= d; y++) for (let x = a; x <= c; x++) wet.add(y * map.width + x);
      if (!wet.size) continue;
      const key = look + ":" + [...wet].sort((p, q) => p - q).join(); now.add(key);
      let m = this.made.get(key);
      if (!m) {
        const view = new Container(), a = paint(map, wet, look, 0), s = new Sprite(a.tex); s.position.set(a.x * 16, a.y * 16); s.scale.set(16 / R); view.addChild(s);
        let shimmer: Sprite | null = null; if (LOOKS[look]?.lines) { const b = paint(map, wet, look, 1); shimmer = new Sprite(b.tex); shimmer.position.copyFrom(s.position); shimmer.scale.copyFrom(s.scale); view.addChild(shimmer); }
        view.alpha = 0; (look === "dark" ? this.over : this.under).addChild(view); m = { view, shimmer, want: 0 }; this.made.set(key, m);
      }
      if (m.want !== 1) { m.want = 1; news = true; if (fresh) m.view.alpha = 1; }
    }
    for (const [k, m] of this.made) if (!now.has(k) && m.want) { m.want = 0; news = true; }
    return news && !fresh;
  }
  update(dt: number, t: number): void {
    if (this.puffs.length) {
      if (!this.steam.parent) this.over.addChild(this.steam); this.steam.clear();
      for (const p of this.puffs) { p.t += dt; const k = p.t / 2.4; if (k > 0 && k < 1) for (const q of [1, 0.78, 0.56, 0.34]) this.steam.circle(p.x + Math.sin(p.t * 3 + p.x) * 3, p.y - 26 * k, p.r * (0.6 + k) * q).fill({ color: 0xffffff, alpha: 0.075 * Math.min(1, k * 6) * (1 - k) }); }
      this.puffs = this.puffs.filter((p) => p.t < 2.4); if (!this.puffs.length) this.steam.clear();
    }
    for (const m of this.made.values()) { m.view.alpha += Math.max(-dt / 1.3, Math.min(dt / 1.3, m.want - m.view.alpha)); m.view.visible = m.view.alpha > 0.01; if (m.shimmer) m.shimmer.alpha = 0.5 + 0.5 * Math.sin(t * 1.4); }
  }
  clear(): void { for (const m of this.made.values()) m.view.destroy({ children: true, texture: true, textureSource: true }); this.made.clear(); this.map = null; this.puffs = []; this.steam.clear(); }
}

/** Sunbeams, as thick as a rope, with dust dancing in them (tools/godlee/advbeams.py works out where they run). */
export class Beams {
  readonly view = new Graphics();
  private on: MapBeam[] = []; private key = ""; private since = 9;
  /** Shows these; true if something changed on a map he was already on. */
  show(on: MapBeam[], map: string): boolean { const key = map + "|" + JSON.stringify(on), news = key !== this.key && this.key.startsWith(map + "|"); if (key !== this.key) { this.since = news ? 0 : 9; this.on = on; this.key = key; } return news; }
  update(dt: number, t: number): void {
    const g = this.view; g.clear(); if (!this.on.length) return; this.since += dt; const k = Math.min(1, 0.35 + this.since * 1.6), breath = 0.92 + 0.08 * Math.sin(t * 1.7);
    for (const b of this.on) {
      const p = b.pts.map(([x, y]) => [x * 16 + 8, y * 16 + 6]), c = b.color ?? 0xffcf3c;
      for (const [w, a] of [[14, 0.16], [9.5, 0.3], [6, 0.62], [2.2, 0.95]] as const) { g.moveTo(p[0][0], p[0][1]); for (const q of p.slice(1)) g.lineTo(q[0], q[1]); g.stroke({ width: w, color: w < 2 ? 0xffffff : c, alpha: a * k * breath, cap: "round", join: "round" }); }
      for (let i = 1; i < p.length; i++) { const [x0, y0] = p[i - 1], [x1, y1] = p[i], far = Math.hypot(x1 - x0, y1 - y0), n = Math.ceil(far / 11); for (let j = 0; j < n; j++) { const u = (j / n + t * 0.02 * (1 + (j % 3))) % 1, s = Math.sin(t * 1.3 + j * 2.4) * 4; g.circle(x0 + (x1 - x0) * u + (y1 === y0 ? 0 : s), y0 + (y1 - y0) * u + (y1 === y0 ? s : 0), 0.7 + 0.3 * Math.sin(t * 3 + j)).fill({ color: 0xffffff, alpha: 0.5 * k }); } }
    }
  }
}

/** The northern lights: evening falls over the map, and ribbons of green, blue and pink light move slowly across the sky and the ice. */
export class Aurora {
  readonly view = new Container();
  private night = new Graphics(); private strips: Sprite[] = []; private glow = 0; private size = "";
  private static ribbon(): Texture {
    const c = document.createElement("canvas"); c.width = 32; c.height = 128; const g = c.getContext("2d")!, k = g.createLinearGradient(0, 0, 0, 128), e = g.createLinearGradient(0, 0, 32, 0); // soft at both sides, so the rays melt into one curtain
    k.addColorStop(0, "rgba(255,255,255,0)"); k.addColorStop(0.55, "rgba(255,255,255,0.35)"); k.addColorStop(0.9, "rgba(255,255,255,0.95)"); k.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = k; g.fillRect(0, 0, 32, 128); e.addColorStop(0, "rgba(0,0,0,0)"); e.addColorStop(0.5, "rgba(0,0,0,1)"); e.addColorStop(1, "rgba(0,0,0,0)"); g.globalCompositeOperation = "destination-in"; g.fillStyle = e; g.fillRect(0, 0, 32, 128); return Texture.from(c);
  }
  /** on: whether it is showing; w, h: the screen; ox: how far the view has moved, so the sky drifts more slowly than the ground. */
  update(on: boolean, dt: number, t: number, w: number, h: number, ox: number): void {
    this.glow = Math.max(0, Math.min(1, this.glow + (on ? dt : -dt) / 4)); this.view.visible = this.glow > 0; if (!this.view.visible) return;
    if (!this.strips.length) { const tex = Aurora.ribbon(); this.view.eventMode = "none"; this.view.addChild(this.night); for (let i = 0; i < 4 * STRIPS; i++) { const s = new Sprite(tex); s.anchor.set(0.5, 1); s.blendMode = "add"; this.strips.push(s); this.view.addChild(s); } }
    if (this.size !== `${w},${h}`) { this.size = `${w},${h}`; this.night.clear().rect(0, 0, w, h).fill({ color: 0x0a1650, alpha: 0.5 }); }
    this.view.alpha = this.glow;
    for (let r = 0; r < 4; r++) for (let i = 0; i < STRIPS; i++) {
      const s = this.strips[r * STRIPS + i], u = i / (STRIPS - 1), wave = Math.sin(u * 5 + t * 0.23 + r * 1.9) + 0.5 * Math.sin(u * 11 - t * 0.31 + r), ray = 0.55 + 0.45 * Math.sin(u * 37 + t * (0.6 + r * 0.13) + r * 5);
      s.x = u * w * 1.1 - w * 0.05 + wave * w * 0.02 - (ox * 0.04) % 9; s.y = h * (0.34 + r * 0.2 + 0.075 * wave); s.width = (w / STRIPS) * 2.9; s.height = h * (0.3 + 0.12 * ray);
      s.tint = [0x4dffa0, 0x38e8c8, 0x6a9cff, 0xff7ad0][(r + (ray > 0.93 ? 3 : 0)) % 4]; s.alpha = (0.13 + 0.21 * ray) * Math.sin(Math.PI * Math.min(1, Math.max(0, u * 0.96 + 0.02)));
    }
  }
}
const STRIPS = 26; // few and wide: every one is drawn over the whole width of a TV
