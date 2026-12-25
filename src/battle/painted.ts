// Painted battle figures: a full-body painting (background cut away) brought to life in code. The picture is
// cut into a grid of small cells and each cell is nudged by a smooth "rig" field before it is drawn, so the
// figure breathes, sways with its feet planted, leans into a strike, squashes on a brace, swings its hair or
// tail and scissors its legs when it runs. Listed in public/battle/index.json as
//   { "rhea": { "file": "rhea.png", "rig": "person", "h": 51 } }
// where h is the height in stage units. A look with no painting falls back to the drawn figure.
import { Image, fetch } from "../core/files";
import { GODLEE } from "../edition/edition";
import type { Pose } from "./art";
import { drawPuppet, puppetGait, puppetOf } from "./puppet";

export type Rig = "person" | "beast";
interface Painted { img: HTMLImageElement; rig: Rig; h: number; /** painted facing left (most face right) */ left?: boolean; /** no legs to scissor (Scarecrow Sid on his pole) */ still?: boolean; }
const painted: Record<string, Painted> = {};

export async function loadBattleArt(base = "battle/"): Promise<void> {
  let index: Record<string, { file: string; rig: Rig; h: number }> = {};
  try { const r = await fetch(base + "index.json"); if (r.ok) index = await r.json(); } catch (e) { if (GODLEE) throw e; return; } // no list at all: the start screen offers another go, rather than a game of old drawings
  await Promise.all(Object.entries(index).map(([id, e]) => new Promise<void>((res) => {
    const go = (again: number): void => { const img = new Image();
    img.onload = () => { painted[id] = { img, rig: e.rig, h: e.h, left: !!(e as { left?: boolean }).left, still: !!(e as { still?: boolean }).still }; res(); };
    img.onerror = () => { if (again >= 2) res(); if (GODLEE && again < 60) setTimeout(() => go(again + 1), 3000); else res(); }; // the start waits for a few goes, then it keeps asking behind the game
    img.src = base + e.file; };
    go(0);
  })));
}

export const hasPaintedFig = (look: string): boolean => look in painted;
/** The loaded painting itself (join cards use it as a portrait). */
export const paintedImage = (look: string): HTMLImageElement | undefined => painted[look]?.img;
/** Whether a painting was painted facing left (index.json "left"). */
export const paintedLeft = (look: string): boolean => !!painted[look]?.left;
export const paintedRig = (look: string): Rig | undefined => painted[look]?.rig;

/** A painting recoloured towards a coat colour (for kith with no painting of their own), made once and kept. */
const tinted: Record<string, HTMLCanvasElement> = {};
function tintedImage(key: string, coat: string): CanvasImageSource {
  const id = key + coat;
  if (tinted[id]) return tinted[id];
  const img = painted[key].img, cv = document.createElement("canvas"); cv.width = img.width; cv.height = img.height;
  const g = cv.getContext("2d", { willReadFrequently: true })!;
  g.drawImage(img, 0, 0);
  g.globalCompositeOperation = "color"; g.globalAlpha = 0.75; g.fillStyle = coat; g.fillRect(0, 0, cv.width, cv.height);
  g.globalCompositeOperation = "destination-in"; g.globalAlpha = 1; g.drawImage(img, 0, 0);
  return (tinted[id] = cv);
}

/**
 * What to paint a battle unit as: its own look when that has a painting, else its species' painting, else its
 * family's painting recoloured to its coat ("reedcat:#d8d6d0"); undefined when there is none.
 */
export function paintedLook(look: string, species?: string): string | undefined {
  const [kind, coat] = look.split(":");
  if (!coat && kind in painted) return kind;
  if (species && species in painted) return species;
  if (kind in painted) return look;
  return undefined;
}
/** The flip that makes `look` face left (or right): everything faces right unflipped, but for the drawn cat and gull. */
export const flipToFace = (look: string, left: boolean): boolean => {
  const kind = look.split(":")[0];
  return (kind === "reedcat" || kind === "gull") && !(kind in painted) ? !left : left;
};
export const paintedHeight = (look: string): number | undefined => painted[look.split(":")[0]]?.h;
/** The picture for a painted look (as paintedLook returns it), recoloured when it carries a coat. */
export function paintedSource(look: string): CanvasImageSource & { width: number; height: number } | undefined {
  const [kind, coat] = look.split(":");
  if (!painted[kind]) return undefined;
  return (coat ? tintedImage(kind, coat) : painted[kind].img) as CanvasImageSource & { width: number; height: number };
}

const smooth = (a: number, b: number, x: number) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const bump = (a: number, b: number, x: number) => smooth(a, (a + b) / 2, x) * (1 - smooth((a + b) / 2, b, x));

/**
 * How far the point (u, v) of the picture moves, as fractions of the figure's height. u runs 0..1 from the
 * back (left) to the front (right); v runs 0..1 from the feet up.
 */
function field(rig: Rig, u: number, v: number, o: Pose, lean: number, aspect: number, puppet = false): [number, number] {
  const t = o.t, run = o.run ? Math.sin(o.run) : 0;
  let dx = 0, dy = 0;
  if (rig === "person") {
    const w = smooth(0.04, 0.5, v); // feet stay planted; the body above them moves
    dx += w * (Math.sin(t * 1.3) * 0.006 + lean * v);
    dy -= smooth(0.45, 1, v) * Math.sin(t * 2.2) * 0.008; // breath lifts the chest and shoulders
    dx += smooth(0.8, 1, v) * Math.sin(t * 1.1 + 0.6) * 0.004; // the head settles on its own beat
    // the braid and loose hair trail behind, a beat late
    const hair = (1 - smooth(0.3, 0.48, u)) * bump(0.5, 0.95, v);
    dx += hair * (Math.sin(t * 2.4 - v * 4) * 0.007 - (o.run && o.stride == null ? 0.02 : 0) - lean * 0.15);
    if (o.stride != null) { // out in the world (stride is set there): an easy stance, and a real walk when moving
      const st = o.stride, legs = 1 - smooth(0.04, 0.5, v), side = Math.max(-1, Math.min(1, (u - 0.5) * 7));
      const arms = bump(0.3, 0.8, v) * smooth(0.12, 0.3, Math.abs(u - 0.5)); // the outer columns at arm height
      const narrow = Math.max(0, Math.min(1, (0.52 - v) / 0.48)); // a straight line from hip to foot, so each splayed leg comes in straight, not bowed
      if (puppet) { // the legs are separate pieces (puppet.ts): only the ready arms come in, and swing
        dx -= (u - 0.5) * aspect * 0.22 * arms;
        if (o.run != null) { dx -= arms * Math.sin(o.run) * side * 0.03 * st; dx += smooth(0.5, 1, v) * Math.sin(o.run) * 0.005 * st; }
        return [dx, dy];
      }
      dx -= (u - 0.5) * aspect * (0.62 * narrow + 0.22 * arms);
      dx -= side * bump(0.06, 0.48, v) * 0.032; // the fighting crouch bows each knee outward: bring both knees in over the feet // the battle stance's wide feet and ready arms come in
      if (o.run != null) {
        const ph = o.run, swing = Math.sin(ph) * side, fwd = Math.cos(ph) * side;
        dx += legs * swing * 0.06 * st; // each leg swings in turn
        dx += bump(0.03, 0.5, v) * (0.01 + 0.035 * Math.max(0, fwd)) * st; // both knees bend the same way, forward; the stepping leg bends most
        dy -= legs * legs * Math.max(0, fwd) * 0.07 * st; // the swinging foot lifts clear of the ground
        dx -= arms * swing * 0.03 * st; // arms swing against the legs
        dy -= smooth(0.45, 1, v) * Math.abs(Math.cos(ph)) * 0.014 * st; // the body rides up over each planted foot
        dx += smooth(0.5, 1, v) * Math.sin(ph) * 0.006 * st; // and the shoulders roll with the hips
      }
    } else if (o.run) { // running in battle: the legs scissor; the body bobs
      const legs = 1 - smooth(0.08, 0.45, v); dx += legs * run * 0.05 * (u < 0.5 ? -1 : 1); dy += legs * Math.abs(run) * 0.01 * (u < 0.5 ? 1 : -1); }
    // a brace: knees give, the body sinks and squares up
    if (o.brace) dy += smooth(0.1, 0.6, v) * 0.03 * v;
  } else {
    const w = smooth(0.03, 0.4, v);
    dx += w * (Math.sin(t * 1.1) * 0.004 + lean * v);
    // the barrel swells with each breath
    const barrel = bump(0.12, 0.85, u) * bump(0.35, 0.8, v);
    dy -= barrel * Math.sin(t * 1.8) * 0.012 * (v - 0.55) * 2;
    // the tail swishes
    const tail = (1 - smooth(0.06, 0.24, u)) * bump(0.3, 1.05, v);
    dy += tail * Math.sin(t * 3.1) * 0.022; dx += tail * Math.cos(t * 3.1) * 0.015 - tail * (o.run ? 0.03 : 0);
    // the head and neck nod and look about
    const head = smooth(0.6, 0.95, u) * smooth(0.55, 0.95, v);
    dy += head * (Math.sin(t * 1.4) * 0.018 + (o.lunge ? 0.06 : 0) - (o.brace ? 0.04 : 0)); dx += head * Math.sin(t * 0.7) * 0.01;
    // the mane spines ripple
    const mane = bump(0.5, 0.82, u) * bump(0.6, 0.9, v);
    dx += mane * Math.sin(t * 4 - u * 9) * 0.006;
    if (o.run) { // front and back legs swing in turn
      const legs = 1 - smooth(0.05, 0.42, v), ph = u > 0.5 ? 0 : Math.PI;
      dx += legs * Math.sin(o.run + ph + (u % 0.5 > 0.25 ? Math.PI / 2 : 0)) * 0.05;
    }
  }
  return [dx, dy];
}

const COLS = 12, ROWS = 18;
/**
 * In a fight each cell is slanted and stretched to meet its neighbours, not only moved, so a figure leaning into a
 * strike stays in one piece (moved cells showed as stair-steps down a long coat). Same number of pictures drawn.
 */
function bent(g: CanvasRenderingContext2D, img: CanvasImageSource, rig: Rig, o: Pose, lean: number, cols: number, rows: number, sw: number, sh: number, cw: number, ch: number, W: number, H: number, mirror = false): void {
  const m = g.getTransform(), at = (u: number, v: number) => field(rig, u, v, o, lean, W / H), px = sw / cw, py = sh / ch, e = 1e-6; // e: the legs part exactly on a line between columns, so a cell only looks inside itself
  for (let c = 0; c < cols; c++) {
    let top = at((c + 0.5) / cols, 1);
    for (let r = 0; r < rows; r++) {
      const v = 1 - (r + 0.5) / rows, low = at((c + 0.5) / cols, 1 - (r + 1) / rows), left = at(c / cols + e, v), right = at((c + 1) / cols - e, v);
      const a = 1 + (right[0] - left[0]) * H / cw, b = (right[1] - left[1]) * H / cw, k = (low[0] - top[0]) * H / ch, d = 1 + (low[1] - top[1]) * H / ch;
      const x = -W / 2 + (c + 0.5) * cw + (top[0] + low[0] + left[0] + right[0]) / 4 * H, y = -H + (r + 0.5) * ch + (top[1] + low[1] + left[1] + right[1]) / 4 * H;
      g.setTransform(m.a * a + m.c * b, m.b * a + m.d * b, m.a * k + m.c * d, m.b * k + m.d * d, m.a * x + m.c * y + m.e, m.b * x + m.d * y + m.f);
      // a pixel more on every side, of the picture as well, so no seam shows
      if (mirror) g.scale(-1, 1);
      g.drawImage(img, (mirror ? cols - 1 - c : c) * sw - px, r * sh - py, sw + 2 * px, sh + 2 * py, -cw / 2 - 1, -ch / 2 - 1, cw + 2, ch + 2);
      top = low;
    }
  }
}
/** A see-through figure is painted solid here first: its cells overlap by a hair, which shows as a grid when each is see-through. */
let ghost: HTMLCanvasElement | null = null;

/** Draws painted figure `look` with its feet at (x, y) in stage units, facing right unless flipped. */
export function drawPainted(g: CanvasRenderingContext2D, look: string, x: number, y: number, o: Pose, K: number, coat?: string, fallen?: number): void {
  const p = painted[look]; if (!p) return;
  const see = g.globalAlpha * (1 - (o.fall ?? 0) * 0.25);
  if (see < 0.999) {
    const half = Math.ceil(p.h * K * Math.max(1, p.img.width / p.img.height) * 1.3), c = (ghost ??= document.createElement("canvas")), gg = c.getContext("2d")!;
    c.width = c.height = half * 2; // also wipes it
    gg.translate(half, half); drawPainted(gg, look, 0, 0, { ...o, fall: undefined }, K, coat, o.fall);
    g.save(); g.globalAlpha = see; g.drawImage(c, x * K - half, y * K - half); g.restore();
    return;
  }
  // a painting that faces left: in a fight its picture is mirrored cell by cell, so a strike still leans at the enemy; in the world the whole figure turns
  const mirror = !!p.left && o.stride == null;
  if (p.left && !mirror) o = { ...o, flip: !o.flip };
  if (p.still) o = { ...o, run: 0, walked: undefined };
  const { rig } = p, img = coat ? tintedImage(look, coat) : p.img, iw = p.img.width, ih = p.img.height, H = p.h * K, W = H * iw / ih;
  // out in the world a person walks as a cut-out puppet: legs apart from the body, swinging from the hips
  const pp = o.stride != null && rig === "person" && !fallen ? puppetOf(img as HTMLImageElement) : null;
  // a walker given the distance it has covered: turn the legs to match it, so the planted foot stays put
  if (pp && o.walked != null) o = { ...o, run: o.walked / puppetGait(pp, o.stride ?? 0.5) };
  if (pp) {
    g.save();
    g.translate(x * K, y * K);
    if (o.flip) g.scale(-1, 1);
    g.scale(H / ih, H / ih);
    g.translate(-iw / 2, -ih);
    const lean = o.run != null ? 0.02 * (o.stride ?? 0.5) : 0;
    drawPuppet(g, pp, o.run, o.stride ?? 0.5, o.t, (breathe) => {
      const cols = 16, rows = 28, sw = iw / cols, sh = ih / rows, crow = Math.ceil(pp.crotch / sh) + 1;
      for (let r = 0; r < Math.min(rows, crow + 1); r++) {
        const v = 1 - (r + 0.5) / rows;
        for (let c = 0; c < cols; c++) {
          const u = (c + 0.5) / cols, [dx, dy] = field(rig, u, v, o, lean, iw / ih, true);
          g.drawImage(pp.body, c * sw, r * sh, sw, sh, c * sw + dx * ih - 0.6, r * sh + dy * ih - 0.6 + breathe * smooth(0.45, 1, v), sw + 1.2, sh + 1.2);
        }
      }
      // whatever hangs below the crotch with the body (a sling, a spear's foot) is drawn as it is
      g.drawImage(pp.body, 0, (crow + 1) * sh, iw, ih - (crow + 1) * sh, 0, (crow + 1) * sh, iw, ih - (crow + 1) * sh);
    });
    g.restore();
    return;
  }
  const flash = o.flash ?? 0;
  const lean = (o.lunge ? 0.16 : 0) + (o.run ? (o.stride != null ? 0.025 * o.stride : 0.07) : 0) - (o.brace ? 0.05 : 0) - flash * 0.08;
  const squash = o.brace ? 0.95 : 1;
  g.save();
  g.translate(x * K, y * K);
  if (o.flip) g.scale(-1, 1);
  // ground shadow
  if (o.stride == null) { g.fillStyle = "rgba(5,5,15,.45)"; g.beginPath(); g.ellipse(0, 0, W * (rig === "beast" ? 0.42 : 0.3), H * 0.03, 0, 0, 7); g.fill(); }
  if (fallen) g.rotate(-fallen * 1.45);
  const bob = o.run && o.stride == null ? -Math.abs(Math.cos(o.run)) * 0.02 : 0;
  g.translate((o.lunge ? 0.06 : 0) * H - flash * 0.03 * H, bob * H);
  g.scale(1, squash);
  // the world's walk squeezes the legs together, which a coarse grid shows as steps: it gets a finer one
  const cols = o.stride != null ? 24 : COLS, rows = o.stride != null ? 48 : ROWS;
  const sw = iw / cols, sh = ih / rows, cw = W / cols, ch = H / rows;
  if (o.stride == null) { bent(g, img, rig, o, lean, cols, rows, sw, sh, cw, ch, W, H, mirror); g.restore(); return; }
  for (let r = 0; r < rows; r++) {
    const v = 1 - (r + 0.5) / rows;
    for (let c = 0; c < cols; c++) {
      const u = (c + 0.5) / cols, [dx, dy] = field(rig, u, v, o, lean, W / H);
      // cells overlap by a hair so no seams show between neighbours that moved apart
      g.drawImage(img, c * sw, r * sh, sw, sh, -W / 2 + c * cw + dx * H - 1, -H + r * ch + dy * H - 1, cw + 2, ch + 2);
    }
  }
  g.restore();
}
