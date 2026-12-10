// Painted cut scenes: hand-painted background plates (public/cutscene/), split into depth layers, with the
// game's painted figures standing in them and the air moving around them (smoke, mist, steam, motes, birds,
// dew, sun). A plate is painted at 1920 x 1080; scenes place things in those plate pixels, and `onPlate`
// maps them into the 320 x 180 cut scene world (with a little overscan so camera moves never show an edge).
// Listed in public/cutscene/index.json as { "plates": { "wide-bg": "wide-bg.jpg", ... } }.
import { VH, VW, rnd, smooth, type G } from "./kit";

const plates: Record<string, HTMLImageElement> = {};

export async function loadCutArt(base = "cutscene/"): Promise<void> {
  let index: { plates?: Record<string, string> } = {};
  try { const r = await fetch(base + "index.json"); if (r.ok) index = await r.json(); } catch { return; }
  await Promise.all(Object.entries(index.plates ?? {}).map(([id, file]) => new Promise<void>((res) => {
    const img = new Image();
    img.onload = () => { plates[id] = img; res(); };
    img.onerror = () => res();
    img.src = base + file;
  })));
}
/** True when every plate a scene needs has loaded (otherwise the scene falls back to its drawn version). */
export const hasPlates = (ids: string[]): boolean => ids.every((id) => !!plates[id]);

/** Plate pixels to world units: the plate covers the world plus 2.5% on each side. */
export const PW = 1920, PH = 1080;
const OX = VW * 0.025, OY = VH * 0.025, SX = (VW + OX * 2) / PW, SY = (VH + OY * 2) / PH;
export const px = (x: number): number => x * SX - OX;
export const py = (y: number): number => y * SY - OY;
/** World units per plate pixel. */
export const PS = SX;

/** The loaded picture for a plate id (props like a flag are plates too). */
export const plateImg = (id: string): HTMLImageElement | undefined => plates[id];
/** Draws a plate over the whole world. */
export function plate(g: G, id: string): void {
  const im = plates[id]; if (!im) return;
  g.imageSmoothingEnabled = true; g.imageSmoothingQuality = "high";
  g.drawImage(im, -OX, -OY, VW + OX * 2, VH + OY * 2);
}
/** Draws in plate pixels: everything inside `fn` is placed as on the 1920 x 1080 painting. */
export function onPlate(g: G, fn: () => void): void { g.save(); g.translate(-OX, -OY); g.scale(SX, SY); fn(); g.restore(); }

// ------------------------------------------------------------------ the air (all in plate pixels, inside onPlate)
function blob(g: G, x: number, y: number, r: number, col: string, a: number): void {
  if (a <= 0.002 || r <= 0) return;
  const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`);
  g.fillStyle = gr; g.fillRect(x - r, y - r, r * 2, r * 2);
}
/** A low sun: a soft bright core, a wide warm halo, and slow turning rays. */
export function sun(g: G, x: number, y: number, t: number, size = 300): void {
  g.save(); g.globalCompositeOperation = "screen";
  const k = 1 + Math.sin(t * 0.6) * 0.04, a = 0.8 + Math.sin(t * 0.9) * 0.12;
  const gr = g.createRadialGradient(x, y, 0, x, y, size * k);
  gr.addColorStop(0, `rgba(255,246,214,${0.95 * a})`); gr.addColorStop(0.3, `rgba(255,214,150,${0.45 * a})`); gr.addColorStop(0.65, `rgba(255,180,120,${0.12 * a})`); gr.addColorStop(1, "rgba(255,160,100,0)");
  g.fillStyle = gr; g.fillRect(x - size * 1.1, y - size * 1.1, size * 2.2, size * 2.2);
  g.translate(x, y); g.rotate(t * 0.028);
  for (let i = 0; i < 16; i++) {
    const ang = (i / 16) * Math.PI * 2, w = 0.05 + rnd(i, 3) * 0.05, len = size * (1.4 + rnd(i, 4) * 0.8), al = (0.07 + rnd(i, 5) * 0.08) * (0.7 + 0.3 * Math.sin(t * 0.5 + i));
    const rg = g.createRadialGradient(0, 0, size * 0.1, 0, 0, len); rg.addColorStop(0, `rgba(255,230,180,${al})`); rg.addColorStop(1, "rgba(255,230,180,0)");
    g.fillStyle = rg; g.beginPath(); g.moveTo(0, 0); g.arc(0, 0, len, ang - w, ang + w); g.closePath(); g.fill();
  }
  g.restore();
}
/** Chimney smoke: puffs rising and leaning with the breeze. */
export function chimney(g: G, x: number, y: number, t: number, a = 0.32, scale = 1, lean = 1): void {
  for (let i = 0; i < 14; i++) {
    const age = (t * 0.16 + i / 14) % 1;
    blob(g, x + (age * 70 + Math.sin(age * 5 + i) * 8) * lean * scale, y - age * 170 * scale, (10 + age * 46) * scale, "240,232,228", a * Math.sin(age * Math.PI) * (1 - age * 0.5));
  }
}
/** Low mist drifting over cloud or water, between heights y0 and y1. */
export function mist(g: G, t: number, y0: number, y1: number, x0: number, x1: number, a: number, col = "255,226,210"): void {
  for (let i = 0; i < 12; i++) {
    const span = x1 - x0 + 600, x = x0 - 300 + ((rnd(i, 1) * span + t * (14 + rnd(i, 2) * 16)) % span), y = y0 + rnd(i, 3) * (y1 - y0);
    g.save(); g.translate(x, y); g.scale(2.6, 0.55); blob(g, 0, 0, 110 + rnd(i, 4) * 90, col, a * (0.6 + 0.4 * Math.sin(t * 0.7 + i))); g.restore();
  }
}
/** Specks of light drifting in the sun, inside the box [x, y, w, h]. */
export function motes(g: G, t: number, n: number, a: number, box: [number, number, number, number]): void {
  g.save(); g.globalCompositeOperation = "screen";
  for (let i = 0; i < n; i++) {
    const x = box[0] + ((rnd(i, 1) * box[2] + t * (6 + rnd(i, 5) * 10)) % box[2]), y = box[1] + rnd(i, 2) * box[3] + Math.sin(t * (0.6 + rnd(i, 3)) + i) * 14;
    blob(g, x, y, 2.2 + rnd(i, 6) * 3, "255,236,190", a * (0.5 + 0.5 * Math.sin(t * (1.5 + rnd(i, 4) * 2) + i * 3)));
  }
  g.restore();
}
/** Birds crossing the sky, wings beating. */
export function birds(g: G, t: number, x0: number, y0: number, n: number, size: number, speed: number): void {
  g.save(); g.strokeStyle = "rgba(48,36,46,.85)"; g.lineCap = "round";
  for (let i = 0; i < n; i++) {
    const x = x0 + t * speed + i * 46 * size + rnd(i, 1) * 20, y = y0 - i * 10 * size + Math.sin(t * 1.5 + i) * 6, s = size * 8, f = Math.sin(t * 10 + i * 1.7) * 0.8;
    g.lineWidth = 1.6 * size; g.beginPath(); g.moveTo(x - s, y - s * f * 0.6); g.quadraticCurveTo(x - s * 0.4, y - s * 0.25, x, y); g.quadraticCurveTo(x + s * 0.4, y - s * 0.25, x + s, y - s * f * 0.6); g.stroke();
  }
  g.restore();
}
/** Dew catching the sun: a few glints, each somewhere new every time it shows, inside [x, y, w, h]. */
export function dew(g: G, t: number, n: number, box: [number, number, number, number]): void {
  g.save(); g.globalCompositeOperation = "screen";
  for (let i = 0; i < n; i++) {
    const ph = t * (0.35 + rnd(i, 1) * 0.3) + rnd(i, 9), k = Math.floor(ph), u = ph - k, tw = Math.max(0, Math.sin(u * Math.PI)) ** 6;
    if (tw < 0.02) continue;
    blob(g, box[0] + rnd(i * 31 + k, 7) * box[2], box[1] + rnd(i * 31 + k, 8) * box[3], (8 + rnd(i, 2) * 9) * tw, "255,250,220", 0.8 * tw);
  }
  g.restore();
}
/** Steam lifting off warm water between x0 and x1 at height y. */
export function steam(g: G, t: number, x0: number, x1: number, y: number, a = 0.42): void {
  for (let i = 0; i < 26; i++) {
    const age = (t * 0.13 + rnd(i, 1)) % 1;
    blob(g, x0 + rnd(i, 2) * (x1 - x0) + Math.sin(age * 4 + i) * 22 + age * 40, y - age * 260, 26 + age * 80, "255,248,240", a * Math.sin(age * Math.PI));
  }
}
/** Rings spreading on still water inside [x, y, w, h]. */
export function ripples(g: G, t: number, box: [number, number, number, number]): void {
  g.save(); g.lineWidth = 1.4;
  for (let i = 0; i < 5; i++) {
    const ph = t * 0.45 + i / 5, k = Math.floor(ph), u = ph - k, x = box[0] + rnd(i * 7 + k, 1) * box[2], y = box[1] + rnd(i * 7 + k, 2) * box[3];
    g.strokeStyle = `rgba(255,240,225,${0.35 * (1 - u)})`; g.beginPath(); g.ellipse(x, y, 8 + u * 60, 2 + u * 12, 0, 0, 7); g.stroke();
  }
  g.restore();
}
/** A colour grade over the whole frame (world units, no camera): warm at the top, cool in the shadows. */
export function dawnGrade(g: G, top = "rgba(255,190,140,.35)", bottom = "rgba(60,40,80,.3)"): void {
  g.save(); g.globalCompositeOperation = "soft-light";
  const gr = g.createLinearGradient(0, 0, 0, VH); gr.addColorStop(0, top); gr.addColorStop(0.5, "rgba(255,220,180,.1)"); gr.addColorStop(1, bottom);
  g.fillStyle = gr; g.fillRect(-40, -40, VW + 80, VH + 80); g.restore();
}
export { smooth };

/** A big fire in plate pixels, painted from soft rising puffs rather than hard tongues: along x0..x1 at ground y,
 *  flames up to h tall. Each puff is born at the base, rises, shrinks and cools from white-gold to deep red, all
 *  added light; a warm wash lights whatever is behind. Keep inside onPlate. */
export function blaze(g: G, x0: number, x1: number, y: number, h: number, t: number, heat = 1, density = 1): void {
  if (x1 <= x0 || h <= 0) return;
  g.save(); g.globalCompositeOperation = "lighter";
  const w = x1 - x0, mid = (x0 + x1) / 2;
  // the light it throws
  const R = Math.max(w * 0.75, h * 1.6), cy = y - h * 0.5;
  const wash = g.createRadialGradient(mid, cy, 0, mid, cy, R);
  wash.addColorStop(0, `rgba(255,120,40,${0.32 * heat})`); wash.addColorStop(1, "rgba(255,90,20,0)");
  g.fillStyle = wash; g.fillRect(mid - R, cy - R, R * 2, R * 2);
  const n = Math.round((w / Math.max(18, h * 0.16)) * 12 * density);
  for (let i = 0; i < n; i++) {
    const life = 0.9 + rnd(i, 1) * 0.9, age = (t * (0.8 + rnd(i, 2) * 0.5) + rnd(i, 3) * life) % life, a = age / life;
    const bx = x0 + rnd(i, 4) * w, edge = Math.min(1, (bx - x0) / (w * 0.08 + 1), (x1 - bx) / (w * 0.12 + 1)), rise = h * (0.25 + rnd(i, 5) * 0.85) * heat * (0.35 + 0.65 * edge);
    const x = bx + Math.sin(t * 3 + i) * h * 0.05 * a + a * a * h * 0.12, yy = y - a * rise;
    const r = h * (0.13 + rnd(i, 6) * 0.1) * (1 - a * 0.7) * (0.5 + 0.5 * edge);
    const al = Math.sin(Math.min(1, a * 3) * Math.PI * 0.5) * (1 - a) * 0.42 * heat;
    const c = a < 0.25 ? "255,236,170" : a < 0.55 ? "255,170,70" : "230,80,30";
    // each puff is a tall, leaning tongue of soft light, not a ball
    g.save(); g.translate(x, yy); g.rotate(Math.sin(t * 2 + i) * 0.12); g.scale(0.48, 1.7);
    const gr = g.createRadialGradient(0, 0, 0, 0, 0, r); gr.addColorStop(0, `rgba(${c},${al})`); gr.addColorStop(0.5, `rgba(${c},${al * 0.45})`); gr.addColorStop(1, `rgba(${c},0)`);
    g.fillStyle = gr; g.fillRect(-r, -r, r * 2, r * 2); g.restore();
  }
  // the hot base, uneven, flickering
  for (let i = 0; i < Math.max(3, w / 40); i++) {
    const x = x0 + ((i + 0.5) / Math.max(3, w / 40)) * w, k = 0.7 + 0.3 * Math.sin(t * 9 + i * 2.3), r = h * 0.2 * k;
    const gr = g.createRadialGradient(x, y - r * 0.3, 0, x, y - r * 0.3, r); gr.addColorStop(0, `rgba(255,220,140,${0.35 * heat})`); gr.addColorStop(1, "rgba(255,140,50,0)");
    g.fillStyle = gr; g.fillRect(x - r, y - r * 1.3, r * 2, r * 2);
  }
  g.restore();
}
/** Sparks lifting off a fire, in plate pixels: small bright streaks with a little wind. */
export function sparks(g: G, t: number, n: number, x0: number, x1: number, y: number, rise: number, wind = 60): void {
  g.save(); g.globalCompositeOperation = "lighter";
  for (let i = 0; i < n; i++) {
    const life = 1.6 + rnd(i, 3) * 2, age = (t + rnd(i, 4) * life) % life, a = age / life;
    const x = x0 + rnd(i, 1) * (x1 - x0) + Math.sin(age * 3 + i) * 14 + wind * a, yy = y - a * rise * (0.6 + rnd(i, 2) * 0.6);
    g.fillStyle = `rgba(255,${170 + (i % 4) * 20},80,${(1 - a) * 0.9})`; g.beginPath(); g.ellipse(x, yy, 2.2, 3.4, 0.3, 0, 7); g.fill();
  }
  g.restore();
}
