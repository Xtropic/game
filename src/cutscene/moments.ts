// God Lee's big moments, painted live from the game's own pictures: the opening, the first friend, the grey ships,
// each time Lee's light grows, the last battle and the egg. Where each one plays is in hooks.ts (GODLEE_HOOKS).
// A scene with `hold` stays behind the lines that follow it, so a big moment is never read over a small map.
import { bertramsHat } from "../edition/hats";
import { sfx } from "../audio/music";
import { COMPANY } from "../edition/company";
import type { Flags } from "../story/story";
import type { CutDef, Frame, Layer } from "./cutsceneScene";
import { canvas, keep } from "./pictures";
import { VH, VW, clamp01, cloudSea, embers, fire, focusLines, glow, orb, rays, ridge, rnd, sky, smoke, smooth, stars, type G } from "./kit";

export const L = (pf: number, draw: Layer["draw"]): Layer => ({ pf, draw });
export const C = (x: number, y: number, z = 1, r = 0) => ({ x, y, z, r });

// ------------------------------------------------------------------ pictures
/** A place painting filling the frame (with a margin for the camera), cropped around fx, fy (0..1). */
export function place(g: G, id: string, fx: number, fy: number, zoom = 1, filter = "none", x = -40, w = VW + 80, well = true): void {
  const H = VH + 80;
  const cv = keep(`${id}|${fx}|${fy}|${zoom}|${filter}|${w}`, `painted/${id}/ground.webp`, (im) => {
    const iw = im.naturalWidth, ih = im.naturalHeight;
    let cw = iw / zoom, ch = (cw * H) / w; if (ch > ih) { ch = ih; cw = (ch * w) / H; }
    const sx = Math.max(0, Math.min(iw - cw, fx * iw - cw / 2)), sy = Math.max(0, Math.min(ih - ch, fy * ih - ch / 2));
    const pw = Math.min(1600, cw), ph = (pw * H) / w;
    return canvas(pw, ph, filter, (c) => c.drawImage(im, sx, sy, cw, ch, 0, 0, pw, ph));
  });
  if (cv) g.drawImage(cv, x, -40, w, H); else { g.fillStyle = "#1a1a28"; g.fillRect(x, -40, w, H); }
  if (id !== "puddlebrook" || !well) return;
  // the old well is a painting of its own, stood in the square just where the town has it (painted/index.json: at 596, 428 of 1152 x 768, 76 wide)
  let cw = 1152 / zoom, ch = (cw * H) / w; if (ch > 768) { ch = 768; cw = (ch * w) / H; }
  const wl = keep(`well|${filter}`, "painted/puddlebrook/well.webp", (im) => canvas(im.naturalWidth, im.naturalHeight, filter, (c) => c.drawImage(im, 0, 0))), k = w / cw;
  if (cv && wl) { const l = Math.max(0, Math.min(1152 - cw, fx * 1152 - cw / 2)), t = Math.max(0, Math.min(768 - ch, fy * 768 - ch / 2)), h = (76 * wl.height) / wl.width; g.drawImage(wl, x + (596 - 38 - l) * k, -40 + (428 - h - t) * k, 76 * k, h * k); }
}
export const GREY = "grayscale(1) brightness(0.72)";
export interface FigOpts { flip?: boolean; alpha?: number; filter?: string; rot?: number; shadow?: boolean; }
/** A painted figure, feet at (x, y), h tall. "nan" is painted/people/nan.webp; "b/glgod" is battle/glgod.webp. */
export function fig(g: G, id: string, x: number, y: number, h: number, o: FigOpts = {}): void {
  const f = o.filter ?? "none", src = id.startsWith("b/") ? `battle/${id.slice(2)}.webp` : id.includes("/") ? `${id}.webp` : `painted/people/${id}.webp`;
  const cv = keep(`${id}|${f}`, src, (im) => canvas(im.naturalWidth, im.naturalHeight, f, (c) => c.drawImage(im, 0, 0)));
  if (!cv) return;
  const w = (cv.width * h) / cv.height;
  if (o.shadow !== false) { g.fillStyle = `rgba(0,0,0,${0.3 * (o.alpha ?? 1)})`; g.beginPath(); g.ellipse(x, y, w * 0.36, h * 0.03, 0, 0, 7); g.fill(); }
  g.save(); g.globalAlpha *= o.alpha ?? 1; g.translate(x, y); if (o.rot) g.rotate(o.rot); if (o.flip) g.scale(-1, 1);
  g.imageSmoothingQuality = "high"; g.drawImage(cv, -w / 2, -h, w, h); g.restore();
}
/** Draws only what is above y: people sitting in a boat, or on the edge of a dock. */
const above = (g: G, y: number, draw: () => void): void => { g.save(); g.beginPath(); g.rect(-120, -120, VW + 240, y + 120); g.clip(); draw(); g.restore(); };
export const wash = (g: G, col: string): void => { g.fillStyle = col; g.fillRect(-80, -80, VW + 160, VH + 160); };
export const night = (g: G, a: number): void => wash(g, `rgba(14,18,48,${a})`);
/** Drains the colour out of everything drawn so far, by `a` (0..1). */
const drain = (g: G, a: number): void => { g.save(); g.globalCompositeOperation = "saturation"; g.globalAlpha = clamp01(a); wash(g, "#808080"); g.restore(); };
const FONT = "Georgia, serif";
/** Words in the picture: a big gold line that lands with a thump, and a smaller one under it a beat later. */
export function words(g: G, t: number, big: string, small: string, x: number, y: number, size = 26, o: { align?: CanvasTextAlign; col?: string; at?: number; smallSize?: number; gap?: number } = {}): void {
  const at = o.at ?? 0.15, a = clamp01((t - at) / 0.14), b = clamp01((t - at - 0.45) / 0.3); if (a <= 0) return;
  const seen = g.globalAlpha; g.save(); g.textAlign = o.align ?? "center"; g.lineJoin = "round"; g.textBaseline = "alphabetic";
  g.save(); g.translate(x, y); const k = 1 + (1 - a) * 0.7; g.scale(k, k); g.globalAlpha = a * seen;
  g.font = `bold ${size}px ${FONT}`; g.strokeStyle = "#4a2200"; g.lineWidth = size * 0.16; g.fillStyle = o.col ?? "#ffd451"; const bs = big.split("\n"); bs.forEach((l, i) => { const yy = (i - bs.length + 1) * size * 1.02; g.strokeText(l, 0, yy); g.fillText(l, 0, yy); }); g.restore();
  if (small) { const s = o.smallSize ?? 9; g.globalAlpha = b * seen; g.font = `italic ${s}px ${FONT}`; g.strokeStyle = "rgba(10,6,16,0.9)"; g.lineWidth = s * 0.28; g.fillStyle = "#fff4dc"; small.split("\n").forEach((l, i) => { const yy = y + (o.gap ?? s * 1.7) + i * s * 1.3; g.strokeText(l, x, yy); g.fillText(l, x, yy); }); }
  g.restore();
}

// ------------------------------------------------------------------ things
/** A paper lantern, lit from inside. */
export function lantern(g: G, x: number, y: number, s: number, col = "255,190,90"): void {
  glow(g, x, y, 11 * s, `rgba(${col},0.5)`);
  g.fillStyle = `rgb(${col})`; g.beginPath(); g.ellipse(x, y, 2.6 * s, 3.4 * s, 0, 0, 7); g.fill();
  g.fillStyle = "rgba(255,250,225,0.85)"; g.beginPath(); g.ellipse(x, y + 0.4 * s, 1.3 * s, 2 * s, 0, 0, 7); g.fill();
  g.fillStyle = "#5a3a1a"; g.fillRect(x - 1.2 * s, y - 3.8 * s, 2.4 * s, 0.8 * s); g.fillRect(x - 1.2 * s, y + 3 * s, 2.4 * s, 0.8 * s);
}
export const LANTERN_COLS = ["255,190,90", "255,120,110", "120,210,255", "160,235,130", "255,150,220", "200,160,255", "255,235,120"];
/** Lanterns drifting up the whole sky. */
export function lanterns(g: G, n: number, t: number, colours = true, y0 = VH, rise = 9): void {
  for (let i = 0; i < n; i++) { const s = 0.5 + rnd(i, 4) * 0.9, span = VH + 40, y = y0 - ((t * rise * (0.5 + s * 0.6) + rnd(i, 2) * span) % span), x = rnd(i, 1) * (VW + 40) - 20 + Math.sin(t * 0.7 + i) * 3; lantern(g, x, y, s, colours ? LANTERN_COLS[i % LANTERN_COLS.length] : undefined); }
}
/** An Armada ship: a long grey hull hung in the sky, a row of cold lamps, and the great needle under its nose. */
function ship(g: G, x: number, y: number, s: number, t: number, needle = 0, beam = 0): void {
  g.save(); g.translate(x, y + Math.sin(t * 0.8 + x) * 1.2 * s); g.scale(s, s);
  const h = g.createLinearGradient(0, -16, 0, 14); h.addColorStop(0, "#9a9ca8"); h.addColorStop(0.45, "#6a6c78"); h.addColorStop(1, "#33343e");
  g.fillStyle = "#4a4b56"; g.fillRect(-22, -21, 30, 10); g.fillRect(-12, -27, 12, 7);
  g.fillStyle = h; g.beginPath(); g.moveTo(-70, -8); g.quadraticCurveTo(-66, -15, -50, -14); g.lineTo(44, -13); g.quadraticCurveTo(74, -8, 82, 0); g.quadraticCurveTo(60, 12, 20, 13); g.lineTo(-46, 12); g.quadraticCurveTo(-66, 8, -70, -8); g.fill();
  g.strokeStyle = "rgba(20,20,28,0.55)"; g.lineWidth = 0.7; for (let i = 0; i < 7; i++) { g.beginPath(); g.moveTo(-52 + i * 17, -13); g.lineTo(-54 + i * 17, 12); g.stroke(); } g.beginPath(); g.moveTo(-68, 0); g.lineTo(78, 1); g.stroke();
  g.strokeStyle = "rgba(235,235,250,0.5)"; g.beginPath(); g.moveTo(-50, -14); g.lineTo(44, -13); g.stroke();
  for (let i = 0; i < 8; i++) { const lx = -50 + i * 14; glow(g, lx, 5, 5, "rgba(190,150,255,0.45)"); g.fillStyle = "#e2d2ff"; g.beginPath(); g.arc(lx, 5, 1.1, 0, 7); g.fill(); }
  g.fillStyle = "#44454f"; g.beginPath(); g.moveTo(-70, -8); g.lineTo(-88, -20); g.lineTo(-84, 0); g.lineTo(-88, 10); g.lineTo(-64, 6); g.fill();
  g.save(); g.translate(52, 14); g.fillStyle = "#2c2d36"; g.beginPath(); g.arc(0, 0, 4, 0, 7); g.fill(); g.rotate(needle);
  if (beam > 0) { const b = g.createLinearGradient(0, 0, 0, 150); b.addColorStop(0, `rgba(225,215,255,${0.75 * beam})`); b.addColorStop(1, "rgba(200,190,230,0)"); g.fillStyle = b; g.beginPath(); g.moveTo(-2, 14); g.lineTo(2, 14); g.lineTo(24, 160); g.lineTo(-24, 160); g.fill(); }
  g.fillStyle = "#c8cad6"; g.beginPath(); g.moveTo(-3, 0); g.lineTo(3, 0); g.lineTo(0, 24); g.fill(); g.fillStyle = "#5a5c68"; g.beginPath(); g.moveTo(-3, 0); g.lineTo(3, 0); g.lineTo(0, -10); g.fill();
  if (beam > 0) glow(g, 0, 22, 12, `rgba(220,200,255,${0.8 * beam})`);
  g.restore(); g.restore();
}
/** Roofs and chimneys along the bottom of the frame. */
function rooftops(g: G, col: string, lit: string | null, t: number, y0 = 0): void {
  const R = [[-60, 46, 130, 24], [-30, 40, 138, 22], [8, 36, 130, 18], [42, 46, 144, 24], [86, 34, 126, 16], [118, 50, 140, 26], [166, 40, 130, 20], [204, 44, 142, 24], [246, 38, 128, 18], [282, 48, 138, 22], [326, 40, 134, 20]];
  for (const [x, w, y, peak] of R) {
    g.fillStyle = col; g.beginPath(); g.moveTo(x, VH + 40); g.lineTo(x, y + y0); g.lineTo(x + w / 2, y + y0 - peak); g.lineTo(x + w, y + y0); g.lineTo(x + w, VH + 40); g.fill(); g.fillRect(x + w * 0.7, y + y0 - peak * 0.9, 4, peak * 0.6);
    if (lit) { g.fillStyle = lit; g.globalAlpha = 0.75 + 0.25 * Math.sin(t * 3 + x); g.fillRect(x + w * 0.25, y + y0 + 8, 4, 5); g.fillRect(x + w * 0.6, y + y0 + 12, 4, 5); g.globalAlpha = 1; }
  }
}
/** A two-seat sky-boat: people first, then this in front of them. */
function skyboat(g: G, x: number, y: number, s: number, col: string, sail: string, t: number): void {
  g.save(); g.translate(x, y); g.scale(s, s);
  g.strokeStyle = "#5a3a1e"; g.lineWidth = 1.6; g.beginPath(); g.moveTo(-15, 0); g.lineTo(-17, -46); g.stroke();
  g.fillStyle = sail; g.beginPath(); g.moveTo(-17, -45); g.quadraticCurveTo(-48 + Math.sin(t * 6) * 2, -34, -44, -8); g.quadraticCurveTo(-28, -12, -15.5, -8); g.fill();
  g.fillStyle = col; g.beginPath(); g.moveTo(-32, -6); g.quadraticCurveTo(0, 0, 38, -10); g.quadraticCurveTo(26, 12, 0, 13); g.quadraticCurveTo(-24, 13, -32, -6); g.fill();
  g.strokeStyle = "rgba(255,240,200,0.6)"; g.lineWidth = 1.2; g.beginPath(); g.moveTo(-31, -5); g.quadraticCurveTo(0, 1, 37, -9); g.stroke();
  g.restore();
}
/** The lighthouse on its cliff at night, with its beam (0 = dark). */
export function lighthouse(g: G, t: number, beam: number, x = 214, base = 128): void {
  if (beam > 0) for (const d of [0, Math.PI]) {
    const a = Math.sin(t * 0.55) * 0.35 + d - 0.12, len = 300; g.save(); g.globalCompositeOperation = "lighter"; g.translate(x, base - 74); g.rotate(a);
    const b = g.createLinearGradient(0, 0, len, 0); b.addColorStop(0, `rgba(255,232,160,${0.8 * beam})`); b.addColorStop(1, "rgba(255,220,130,0)"); g.fillStyle = b; g.beginPath(); g.moveTo(0, -2); g.lineTo(len, -30); g.lineTo(len, 30); g.lineTo(0, 2); g.fill(); g.restore();
  }
  g.fillStyle = "#141626"; g.beginPath(); g.moveTo(x - 92, VH + 60); g.lineTo(x - 70, base + 16); g.quadraticCurveTo(x - 30, base - 4, x + 14, base); g.quadraticCurveTo(x + 70, base + 2, x + 130, base + 14); g.lineTo(x + 140, VH + 60); g.fill();
  const w = g.createLinearGradient(x - 10, 0, x + 10, 0); w.addColorStop(0, "#d8d0c4"); w.addColorStop(1, "#6a6678"); g.fillStyle = w; g.beginPath(); g.moveTo(x - 10, base + 2); g.lineTo(x - 6.5, base - 66); g.lineTo(x + 6.5, base - 66); g.lineTo(x + 10, base + 2); g.fill();
  g.fillStyle = "#a83a34"; for (const k of [0.18, 0.52]) { const y1 = base - 66 * k, y2 = y1 - 11, hw = (y: number) => 10 - ((base - y) / 68) * 3.5; g.beginPath(); g.moveTo(x - hw(y1), y1); g.lineTo(x - hw(y2), y2); g.lineTo(x + hw(y2), y2); g.lineTo(x + hw(y1), y1); g.fill(); }
  g.fillStyle = "#2a2834"; g.fillRect(x - 9, base - 69, 18, 3); g.fillRect(x - 6, base - 80, 12, 11); g.beginPath(); g.moveTo(x - 8, base - 80); g.lineTo(x, base - 88); g.lineTo(x + 8, base - 80); g.fill();
  g.fillStyle = beam > 0 ? `rgba(255,240,190,${beam})` : "#4a4854"; g.fillRect(x - 4.4, base - 78.5, 8.8, 8); if (beam > 0) orb(g, x, base - 74, 2.6, "#fffbe6", `rgba(255,220,120,${0.8 * beam})`, 34);
}
/** Lee's cap over his head, ringed with light. */
function halo(g: G, x: number, y: number, s: number, t: number, n = 14): void {
  g.save(); g.globalCompositeOperation = "lighter"; glow(g, x, y, 24 * s, "rgba(255,215,100,0.6)"); g.strokeStyle = "rgba(255,225,130,0.9)"; g.lineWidth = 0.9 * s;
  for (let i = 0; i < n; i++) { const a = (i / n) * Math.PI * 2 + t * 0.7, r = 13 * s + Math.sin(t * 5 + i) * 1.2; g.beginPath(); g.moveTo(x + Math.cos(a) * r, y + Math.sin(a) * r * 0.5); g.lineTo(x + Math.cos(a) * (r + 5 * s), y + Math.sin(a) * (r + 5 * s) * 0.5); g.stroke(); }
  g.restore();
  g.fillStyle = "#8a6438"; g.beginPath(); g.ellipse(x, y, 9 * s, 4 * s, 0, 0, 7); g.fill(); g.fillStyle = "#c89a54"; g.beginPath(); g.ellipse(x, y - 1.6 * s, 7.4 * s, 3 * s, 0, 0, 7); g.fill(); g.fillStyle = "#5e4020"; g.beginPath(); g.ellipse(x + 6 * s, y + 1.6 * s, 5 * s, 1.6 * s, 0.2, 0, 7); g.fill();
}
const RAINBOW = ["255,70,70", "255,150,50", "255,226,80", "110,230,110", "90,170,255", "120,100,255", "210,110,255"];
function rainbow(g: G, x: number, y: number, t: number, a: number, len = 260): void {
  g.save(); g.globalCompositeOperation = "lighter";
  for (let i = 0; i < 28; i++) { const an = (i / 28) * Math.PI * 2 + t * 0.12, w = 0.1, gr = g.createRadialGradient(x, y, 8, x, y, len); gr.addColorStop(0, `rgba(${RAINBOW[i % 7]},${0.5 * a})`); gr.addColorStop(1, `rgba(${RAINBOW[i % 7]},0)`); g.fillStyle = gr; g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(an - w) * len, y + Math.sin(an - w) * len); g.lineTo(x + Math.cos(an + w) * len, y + Math.sin(an + w) * len); g.fill(); }
  g.restore();
}
/** A name card: the picture stops, a slab of colour, somebody big, and their name. */
function card(who: string, h: number, x: number, col: [string, string], big: string, small: string, size: number, dir: 1 | -1, dur: number, extra?: (g: G, f: Frame) => void) {
  const tx = dir > 0 ? 222 : 94;
  return { dur, from: C(160, 90, 1.02), to: C(160 + 5 * dir, 90, 1.07), ease: "linear" as const, into: "white" as const, vignette: 0.3, cues: [[0.02, () => sfx.hit()]] as [number, () => void][], layers: [
    L(0.2, (g, f) => { const gr = g.createLinearGradient(0, 0, VW, VH); gr.addColorStop(0, col[0]); gr.addColorStop(1, col[1]); g.fillStyle = gr; g.fillRect(-80, -80, VW + 160, VH + 160); g.save(); g.globalAlpha = 0.5; focusLines(g, tx, 80, f.t * 0.4, "rgba(255,255,255,0.5)", 44, 60); g.restore(); }),
    L(1, (g, f) => { const inn = 1 - (1 - clamp01(f.t / 0.22)) ** 3; if (extra) extra(g, f); fig(g, who, x - (1 - inn) * 160 * dir, h > 130 ? 22 + h : 90 + h * 0.52, h, { shadow: false }); }),
    L(0, (g, f) => words(g, f.t, big, small, tx, 82, size, { smallSize: 9.5, gap: 18 })),
  ] };
}

// ------------------------------------------------------------------ the opening
const morning: CutDef = { id: "gl-morning", music: "home", shots: [
  { dur: 3.3, from: C(160, 84, 1.02), to: C(150, 70, 1.3), layers: [
    L(1, (g, f) => { place(g, "puddlebrook", 0.45, 0.42, 1.35); smoke(g, [[62, 40]], f.T, [240, 236, 230], 0.35, 60);
      for (let i = 0; i < 5; i++) { const x = ((f.T * (16 + i * 3) + i * 70) % 380) - 30, y = 38 + i * 19 + Math.sin(f.T * 2 + i) * 4, w = 4 + Math.sin(f.T * 9 + i) * 1.6; g.strokeStyle = "#ffffff"; g.lineWidth = 1.2; g.beginPath(); g.moveTo(x - 5, y - w * 0.6); g.quadraticCurveTo(x - 2, y - w * 0.4, x, y); g.quadraticCurveTo(x + 2, y - w * 0.4, x + 5, y - w * 0.6); g.stroke(); } }),
    L(0, (g, f) => { const a = 0.34 * (1 - f.p * 0.7), gr = g.createLinearGradient(0, 0, VW, VH); gr.addColorStop(0, `rgba(255,196,110,${a})`); gr.addColorStop(1, `rgba(255,120,130,${a * 0.7})`); g.fillStyle = gr; g.fillRect(-60, -60, VW + 120, VH + 120); }),
  ], over: (g, f) => words(g, f.t, "Puddlebrook", "A quiet little town.", 160, 92, 28, { at: 0.7, smallSize: 11, gap: 18 }) },
  { dur: 1.5, from: C(160, 92, 1.15), to: C(160, 90, 1.3), ease: "out", vignette: 0.35, shake: (p) => 9 * (1 - p) ** 2, cues: [[0.02, () => { sfx.hit(); sfx.miss(); }]], layers: [
    L(1, (g, f) => { place(g, "puddlebrook", 0.345, 0.17, 5); const k = f.t;
      glow(g, 160, 84, 90, `rgba(255,170,60,${Math.max(0, 0.95 - k * 0.9)})`);
      for (let i = 0; i < 18; i++) { const a = rnd(i, 1) * 6.28, d = 14 + (1 - Math.exp(-k * 3.4)) * (30 + rnd(i, 2) * 66), r = 8 + k * 16 + rnd(i, 3) * 9; const x = 160 + Math.cos(a) * d, y = 80 + Math.sin(a) * d * 0.7 - k * 14; const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(250,244,232,${0.85 - k * 0.35})`); gr.addColorStop(1, "rgba(220,210,200,0)"); g.fillStyle = gr; g.fillRect(x - r, y - r, r * 2, r * 2); }
      for (let i = 0; i < 9; i++) { const a = -0.3 - rnd(i, 6) * 2.5, d = k * (70 + rnd(i, 7) * 60); g.save(); g.translate(160 + Math.cos(a) * d, 80 + Math.sin(a) * d + k * k * 70); g.rotate(k * 9 + i); g.fillStyle = i % 2 ? "#5a5a66" : "#c8863a"; g.fillRect(-3, -2, 6, 4); g.restore(); } }),
  ], over: (g, f) => words(g, f.t, "BANG!", "", 160, 74, 48, { at: 0.02, col: "#ff8a3a" }) },
  card("lee", 152, 98, ["#f0a030", "#b8481e"], "LEE", "Inventor.\nBrains before biceps.", 46, 1, 2.6),
  card("charlee", 100, 226, ["#4ab8c8", "#1e5a8a"], "CHARLEE", "Best dog in the world.\nEats washing lines.", 27, -1, 2.6),
  card("launcher", 82, 92, ["#8a5ac8", "#3a2470"], "THE LANTERN\nLAUNCHER", "It works.\nProbably.", 20, 1, 2.6, (g, f) => { g.translate(Math.sin(f.t * 60) * 1.4, Math.cos(f.t * 47) * 1.1); for (let i = 0; i < 16; i++) { const k = (f.t * 1.7 + rnd(i, 1)) % 1; g.fillStyle = `rgba(150,255,140,${1 - k})`; g.fillRect(142 + k * 34 * (0.4 + rnd(i, 2)), 58 - k * 30 * rnd(i, 3) + k * k * 30, 1.6, 1.6); } }),
] };

// ------------------------------------------------------------------ Part 1: the grey ship, the burst
const greyship: CutDef = { id: "gl-greyship", hold: 5, shots: [
  { dur: 2.4, from: C(150, 92, 1.1), to: C(168, 88, 1.16), ease: "linear", layers: [
    L(1, (g, f) => { place(g, "puddlebrook", 0.48, 0.48, 1.5); const x = -170 + f.p * 330; const dr = g.createLinearGradient(x - 60, 0, x + 60, 0); dr.addColorStop(0, "rgba(128,128,128,0.8)"); dr.addColorStop(1, "rgba(128,128,128,0)"); g.save(); g.globalCompositeOperation = "saturation"; g.fillStyle = dr; g.fillRect(-80, -80, VW + 160, VH + 160); g.restore(); g.save(); g.translate(x, 84); g.filter = "blur(6px)"; g.fillStyle = "rgba(16,14,30,0.62)"; g.beginPath(); g.ellipse(0, 0, 118, 36, -0.12, 0, 7); g.fill(); g.restore(); }),
  ], cues: [[0.2, () => sfx.miss()]] },
  { dur: 4.4, from: C(160, 96, 1), to: C(166, 80, 1.14), into: "cut", shake: (p) => (p > 0.5 && p < 0.62 ? 2.5 : 0), cues: [[2.25, () => { sfx.hit(); }]], layers: [
    L(0, (g) => sky(g, [[0, "#5a5a70"], [0.55, "#9a94a4"], [1, "#d8c8b8"]])),
    L(0.25, (g, f) => { g.save(); g.globalAlpha = 0.5; cloudSea(g, 112, f.T, "#c4bcc4", "#7a768a", 3, 2); g.restore(); }),
    L(0.8, (g, f) => { const spin = f.t < 2.2 ? f.t * 5.2 : Math.sin((f.t - 2.2) * 9) * Math.exp(-(f.t - 2.2) * 3) * 0.6; ship(g, 142, 54, 1.32, f.T, spin, smooth(2.3, 3, f.t) * 0.7); }),
    L(1, (g, f) => { rooftops(g, "#4a4450", null, f.T, 6); }),
  ] },
] };
const burst: CutDef = { id: "gl-burst", hold: 3, shots: [
  { dur: 2.3, from: C(160, 88, 1.1), to: C(158, 76, 1.5), ease: "in", shake: (p) => p * 3.4, cues: [[0.1, () => sfx.miss()], [1.2, () => sfx.heal()]], layers: [
    L(0.3, (g) => { place(g, "puddlebrook", 0.48, 0.44, 2.2, GREY); wash(g, "rgba(10,8,20,0.55)"); }),
    L(1, (g, f) => { fig(g, "charlee", 218, 152, 44, { flip: true, filter: "saturate(0.4) brightness(0.7)" }); fig(g, "lee", 156, 154, 108, { filter: "saturate(0.5) brightness(0.65)" }); const k = f.p * f.p; g.save(); g.globalCompositeOperation = "lighter"; glow(g, 157, 84, 8 + k * 90, `rgba(255,205,90,${0.3 + k * 0.7})`); orb(g, 157, 84, 1 + k * 7, "#fffbe8", "rgba(255,214,110,0.8)", 12 + k * 60); g.restore(); }),
  ] },
  { dur: 2.2, from: C(160, 82, 1.25), to: C(160, 88, 1), into: "white", ease: "out", bloom: 0.9, shake: (p) => 5 * (1 - p), cues: [[0.02, () => sfx.hit()], [0.1, () => sfx.pickup()]], layers: [
    L(0, (g, f) => { sky(g, [[0, "#ffb63a"], [0.5, "#ffe08a"], [1, "#ff9a3a"]]); rays(g, 160, 84, f.T, "rgba(255,255,220,0.9)", 14); g.save(); focusLines(g, 160, 84, f.t, "rgba(255,255,255,0.9)", 70, 58); g.restore(); }),
    L(1, (g, f) => { const y = 154 - f.p * 8; fig(g, "b/glspark", 160, y, 104, { shadow: false }); halo(g, 156, y - 111, 1.1, f.T); }),
  ] },
] };
const burstShip: CutDef = { id: "gl-burst-ship", hold: 1, shots: [
  { dur: 2.2, from: C(150, 90, 1), to: C(178, 84, 1.06), ease: "linear", cues: [[0.3, () => sfx.swing()]], layers: [
    L(0, (g) => { sky(g, [[0, "#6a4a78"], [0.6, "#e08a6a"], [1, "#ffd08a"]]); }),
    L(0.3, (g, f) => cloudSea(g, 118, f.T, "#ffd8b0", "#b0708a", 4, 5)),
    L(0.8, (g, f) => { const x = 130 + f.p * 120, y = 74 - f.p * 28; smoke(g, [[x - 30, y], [x + 26, y + 4]], f.T * 2, [40, 36, 46], 0.7, 74); g.save(); g.translate(x, y); g.rotate(-0.24 + Math.sin(f.t * 5) * 0.05); ship(g, 0, 0, 0.95 - f.p * 0.45, f.T, 1.2); g.restore(); }),
  ] },
] };
const burstWell: CutDef = { id: "gl-burst-well", hold: 2, shots: [
  { dur: 3, from: C(160, 80, 1.02), to: C(160, 76, 1.12), into: "dissolve", shake: (p) => (p > 0.18 && p < 0.34 ? 4 : 0), cues: [[0.55, () => { sfx.hit(); sfx.miss(); }]], layers: [
    L(1, (g, f) => { place(g, "puddlebrook", 0.48, 0.44, 2.4, "none", -40, VW + 80, false); if (f.t < 0.6) fig(g, "painted/puddlebrook/well", 160, 116, 74); else { fig(g, "wellbroken", 160, 118, 60); for (let i = 0; i < 9; i++) { const k = f.t - 0.6, r = 9 + k * 15 + rnd(i, 1) * 8, x = 160 + (rnd(i, 2) - 0.5) * 90, y = 112 - k * 8 - rnd(i, 3) * 12, a = Math.max(0, 0.6 - k * 0.28); const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(226,210,190,${a})`); gr.addColorStop(1, "rgba(226,210,190,0)"); g.fillStyle = gr; g.fillRect(x - r, y - r, r * 2, r * 2); } } }),
    L(0, (g) => { const gr = g.createLinearGradient(0, 0, VW, VH); gr.addColorStop(0, "rgba(90,50,120,0.42)"); gr.addColorStop(1, "rgba(255,150,70,0.3)"); g.fillStyle = gr; g.fillRect(-60, -60, VW + 120, VH + 120); }),
  ] },
] };

// ------------------------------------------------------------------ Part 2: a friend, the Clash, the choice
const race: CutDef = { id: "gl-race", hold: 1, shots: [
  { dur: 3.4, from: C(150, 88, 1.12), to: C(166, 84, 1), cues: [[0.1, () => sfx.swing()], [1.1, () => sfx.swing()]], layers: [
    L(0, (g) => { sky(g, [[0, "#3a8ad8"], [0.6, "#9ad4f4"], [1, "#eaf6ff"]]); orb(g, 262, 30, 9, "#fffbe0", "rgba(255,240,180,0.8)", 60); }),
    L(0.2, (g) => { ridge(g, 3, 104, 34, "#7aa0c8", "#b8d4ea", "rgba(255,255,255,0.8)"); }),
    L(0.4, (g, f) => { const x = 330 - ((f.T * 52) % 480); g.fillStyle = "#8a8296"; g.beginPath(); g.moveTo(x - 26, 190); g.lineTo(x - 5, 26); g.lineTo(x, 8); g.lineTo(x + 6, 28); g.lineTo(x + 30, 190); g.fill(); g.fillStyle = "rgba(255,255,255,0.35)"; g.beginPath(); g.moveTo(x - 26, 190); g.lineTo(x - 5, 26); g.lineTo(x, 8); g.lineTo(x - 4, 190); g.fill(); }),
    L(0.5, (g, f) => cloudSea(g, 122, f.T, "#ffffff", "#a8c4e4", 4, 26)),
    L(1, (g, f) => { const y1 = 74 + Math.sin(f.T * 3) * 4, y2 = 104 + Math.sin(f.T * 3.4 + 1) * 4, a = 226 + Math.sin(f.T) * 6, b = 116 + f.p * 14; above(g, y1 + 4, () => fig(g, "kade", a - 2, y1 + 22, 50, { shadow: false })); skyboat(g, a, y1, 0.9, "#c8482e", "#f2a83a", f.T); above(g, y2 + 4, () => { fig(g, "charlee", b + 16, y2 + 12, 32, { shadow: false }); fig(g, "lee", b - 6, y2 + 30, 66, { shadow: false }); }); skyboat(g, b, y2, 1.15, "#2e6ab0", "#fff0c8", f.T); }),
    L(1.4, (g, f) => { g.strokeStyle = "rgba(255,255,255,0.75)"; for (let i = 0; i < 26; i++) { const x = VW + 60 - ((f.T * (300 + rnd(i, 2) * 260) + rnd(i, 1) * 460) % 460), y = 14 + rnd(i, 3) * 150; g.lineWidth = 0.4 + rnd(i, 4) * 0.8; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 20 + rnd(i, 5) * 34, y); g.stroke(); } }),
  ] },
] };
const dock: CutDef = { id: "gl-dock", hold: 2, shots: [
  { dur: 3.8, from: C(172, 92, 1.18), to: C(160, 80, 1), into: "black", layers: [
    L(0, (g) => { sky(g, [[0, "#4a3a7a"], [0.45, "#d8688a"], [0.75, "#ffa45e"], [1, "#ffe0a0"]]); orb(g, 214, 84, 15, "#fff2c0", "rgba(255,196,110,0.8)", 110); }),
    L(0.2, (g, f) => { ridge(g, 8, 96, 20, "#8a4a7a", "#e88a7a", "rgba(255,220,170,0.9)"); cloudSea(g, 104, f.T, "#ffdcae", "#a85a86", 5, 3); }),
    L(1, (g, f) => { // sitting on the edge of the dock: the boards hide their legs
      const bob = Math.sin(f.T * 1.4) * 0.7; skyboat(g, 268, 96 + bob, 0.95, "#c8482e", "#f2a83a", f.T * 0.3); skyboat(g, 36, 100 - bob, 1, "#2e6ab0", "#fff0c8", f.T * 0.3);
      above(g, 120, () => { fig(g, "charlee", 104, 122, 44, { shadow: false }); fig(g, "lee", 142, 160, 88, { shadow: false }); fig(g, "kade", 182, 160 + Math.abs(Math.sin(f.T * 2.4)) * -1.6, 90, { shadow: false }); fig(g, "pip", 214, 138, 56, { shadow: false, rot: Math.sin(f.T * 2) * 0.05 }); });
      const w = g.createLinearGradient(0, 116, 0, 134); w.addColorStop(0, "#a86e42"); w.addColorStop(1, "#5e3826"); g.fillStyle = w; g.fillRect(66, 118, 182, 11); g.fillStyle = "#3e2418"; for (const x of [76, 122, 190, 236]) g.fillRect(x, 129, 5, 70); g.strokeStyle = "rgba(255,220,160,0.7)"; g.lineWidth = 0.8; g.beginPath(); g.moveTo(66, 118); g.lineTo(248, 118); g.stroke();
      for (let i = 0; i < 4; i++) { g.fillStyle = "#e0a050"; g.beginPath(); g.ellipse(158 + i * 4, 116.4 - (i % 2) * 1.8, 2.6, 1.8, 0, 0, 7); g.fill(); } }),
    L(0, (g) => wash(g, "rgba(255,140,80,0.08)")),
  ] },
] };
const CROWD = ["npc0", "npc1", "npc2", "hettymum", "riveter", "tidewhistler1", "wren", "fen", "farrokh"];
const dome: CutDef = { id: "gl-dome", hold: 2, shots: [
  { dur: 2.2, from: C(160, 88, 1.18), to: C(160, 90, 1.04), layers: [
    L(0.3, (g) => { place(g, "arena", 0.5, 0.4, 1.3, GREY); wash(g, "rgba(20,16,40,0.35)"); }),
    L(0.8, (g, f) => { ship(g, 108, 42, 1.25, f.T, -0.12, smooth(0.4, 1.8, f.t)); }),
    L(1, (g) => fig(g, "nan", 176, 152, 58, { filter: "brightness(0.85)" })),
  ], cues: [[0.5, () => sfx.miss()]] },
  { dur: 4, from: C(160, 86, 1.12), to: C(160, 82, 1), into: "white", bloom: 0.9, shake: (p) => 2.2 * (1 - p), cues: [[0.02, () => sfx.hit()], [0.2, () => sfx.pickup()]], layers: [
    L(0.3, (g) => { place(g, "arena", 0.5, 0.4, 1.3, GREY); wash(g, "rgba(20,16,40,0.35)"); }),
    L(1, (g, f) => { ship(g, 88, 20, 1.05, f.T, -0.2, 1);
      const R = 92 + Math.sin(f.T * 2.2) * 1.6, d = g.createRadialGradient(160, 146, R * 0.2, 160, 146, R); d.addColorStop(0, "rgba(255,226,140,0.30)"); d.addColorStop(0.82, "rgba(255,226,140,0.20)"); d.addColorStop(0.97, "rgba(255,248,214,0.9)"); d.addColorStop(1, "rgba(255,240,190,0)");
      CROWD.forEach((c, i) => fig(g, c, 92 + i * 17 + (i % 2) * 3, 132 + (i % 3) * 4, 32)); 
      g.fillStyle = d; g.beginPath(); g.arc(160, 146, R, Math.PI, 0); g.fill();
      for (let i = 0; i < 16; i++) { const k = (f.T * 1.4 + rnd(i, 1)) % 1, a = -2.1 + (rnd(i, 2) - 0.5) * 0.8, x = 160 + Math.cos(a) * R, y = 146 + Math.sin(a) * R; g.fillStyle = `rgba(255,255,255,${1 - k})`; g.fillRect(x + (rnd(i, 3) - 0.5) * 60 * k, y - 26 * k * rnd(i, 4), 1.6, 1.6); }
      glow(g, 160, 126, 34, "rgba(255,226,130,0.7)"); fig(g, "nan", 160, 152, 48); }),
  ] },
] };
const ordinary: CutDef = { id: "gl-ordinary", hold: 5, shots: [
  { dur: 3.2, from: C(160, 86, 1.16), to: C(160, 80, 1), into: "fade", layers: [
    L(1, (g, f) => { place(g, "arena", 0.5, 0.5, 1.05); const gr = g.createLinearGradient(0, -40, 0, VH); gr.addColorStop(0, "rgba(60,40,96,0.72)"); gr.addColorStop(1, "rgba(210,110,80,0.34)"); g.fillStyle = gr; g.fillRect(-60, -60, VW + 120, VH + 120);
      ship(g, 246 + f.T * 1.6, 18, 0.32, f.T); ship(g, 292 + f.T * 1.6, 30, 0.22, f.T);
      fig(g, "charlee", 206, 124, 38, { flip: true }); fig(g, "lee", 184, 122, 62, { flip: true });
      fig(g, "nan", 158, 124, 46, { rot: 0.1 }); }), // small, and leaning on Lee
  ] },
] };
const spark: CutDef = { id: "gl-spark", hold: 2, shots: [
  { dur: 4.4, from: C(150, 92, 1.05), to: C(146, 74, 1.34), bloom: 0.9, cues: [[1.4, () => sfx.heal()], [2.8, () => sfx.pickup()]], layers: [
    L(0.2, (g, f) => { sky(g, [[0, "#070a1e"], [0.7, "#1c2148"], [1, "#2e2a50"]]); stars(g, 90, f.T, 1, 130); }),
    L(0.8, (g) => { g.fillStyle = "#15121f"; g.beginPath(); g.moveTo(-60, 240); g.lineTo(-60, 108); for (let x = -60; x <= VW + 60; x += 14) g.lineTo(x, 108 + (Math.floor(x / 14) % 3) * 6 + rnd(x) * 7); g.lineTo(VW + 60, 240); g.fill(); g.fillStyle = "#2a2030"; g.fillRect(-60, 138, VW + 120, 120); }),
    L(1, (g, f) => { fire(g, 226, 250, 146, 26, f.T); embers(g, 14, f.T, 222, 254, 142, 60); fig(g, "nan", 280, 150, 60, { flip: true, filter: "brightness(0.62)" }); fig(g, "charlee", 88, 152, 46, { filter: "brightness(0.6)" });
      const k = smooth(1.2, 3.4, f.t); fig(g, "lee", 146, 154, 104, { filter: "brightness(0.5)", alpha: 1 - smooth(0.35, 0.75, k) }); fig(g, "b/glspark", 150, 154, 108, { alpha: smooth(0.3, 0.7, k), shadow: false });
      g.save(); g.globalCompositeOperation = "lighter"; const hx = 125, hy = 106; glow(g, hx, hy, 10 + k * 62, `rgba(255,205,96,${0.25 + 0.6 * k})`); orb(g, hx, hy, 1 + k * 3.4 + Math.sin(f.T * 6) * 0.3, "#fffbe8", "rgba(255,214,110,0.8)", 12 + k * 18); g.restore(); }),
  ] },
] };

// ------------------------------------------------------------------ Part 3: the lamp
const lamp: CutDef = { id: "gl-lamp", shots: [
  { dur: 2.4, from: C(160, 90, 1.3), to: C(160, 90, 1), ease: "out", bloom: 0.95, cues: [[0.1, () => sfx.heal()], [1.1, () => sfx.pickup()]], layers: [
    L(1, (g, f) => { wash(g, "#1a1420"); const k = smooth(0.2, 1.6, f.t); glow(g, 160, 90, 40 + k * 150, `rgba(255,190,80,${0.35 + k * 0.5})`);
      for (let i = 9; i > 0; i--) { const r = i * 10.5, a = g.createLinearGradient(160 - r, 90 - r, 160 + r, 90 + r); a.addColorStop(0, `rgba(210,240,255,${0.16 + k * 0.34})`); a.addColorStop(0.5, `rgba(255,236,170,${0.1 + k * 0.5})`); a.addColorStop(1, `rgba(150,200,235,${0.14 + k * 0.3})`); g.strokeStyle = a; g.lineWidth = 6.6; g.beginPath(); g.ellipse(160, 90, r, r, 0, 0, 7); g.stroke(); }
      orb(g, 160, 90, 3 + k * 5, "#fffdf0", "rgba(255,222,130,0.95)", 30 + k * 40); }),
  ] },
  { dur: 4.4, from: C(204, 84, 1.24), to: C(160, 84, 1), into: "white", bloom: 0.9, cues: [[0.3, () => sfx.pickup()]], layers: [
    L(0.1, (g, f) => { sky(g, [[0, "#0c1030"], [0.6, "#2a3068"], [1, "#6a5a8a"]]); stars(g, 110, f.T, 1, 130); }),
    L(0.4, (g, f) => { g.fillStyle = "#1a2650"; g.fillRect(-80, 124, VW + 160, 140); for (let i = 0; i < 46; i++) { g.fillStyle = `rgba(255,226,150,${0.1 + 0.3 * rnd(i, 1) * (0.6 + 0.4 * Math.sin(f.T * 2 + i))})`; g.fillRect(rnd(i, 2) * (VW + 60) - 30, 126 + rnd(i, 3) * 50, 6 + rnd(i, 4) * 14, 0.7); } }),
    L(1, (g, f) => { lighthouse(g, f.T, smooth(0, 0.6, f.t)); for (let i = 0; i < 7; i++) { const x = 60 + i * 15 + f.t * 5, y = 52 + Math.sin(i * 2) * 9 + Math.sin(f.T * 2 + i) * 2, w = 2 + Math.sin(f.T * 10 + i); g.strokeStyle = "#fff0c8"; g.lineWidth = 0.8; g.beginPath(); g.moveTo(x - 3, y - w); g.lineTo(x, y); g.lineTo(x + 3, y - w); g.stroke(); } }),
  ] },
] };

// ------------------------------------------------------------------ Part 7: Blaze, and the lighthouse goes dark
const blaze: CutDef = { id: "gl-blaze", hold: 1, shots: [
  { dur: 1.6, from: C(150, 90, 1.5), to: C(160, 84, 1.24), ease: "out", shake: () => 1.4, cues: [[0.05, () => sfx.heal()]], layers: [
    L(0.2, (g) => { place(g, "lighthouse", 0.5, 0.45, 2, GREY); wash(g, "rgba(20,14,30,0.5)"); }),
    L(1, (g, f) => { fig(g, "loughlan", 212, 150, 58); fig(g, "lee", 142, 152, 104, { filter: "brightness(0.7)" }); g.save(); g.globalCompositeOperation = "lighter"; const k = f.p; for (let i = 0; i < 22; i++) { const a = rnd(i, 1) * 6.28, r = (1 - ((k * 1.4 + rnd(i, 2)) % 1)) * 120; g.fillStyle = `rgba(255,206,100,${0.9 - r / 150})`; g.fillRect(143 + Math.cos(a) * r, 90 + Math.sin(a) * r, 2, 2); } orb(g, 143, 88, 1 + (1 - k) * 5, "#fff", "rgba(255,190,80,0.9)", 16 + k * 26); g.restore(); }),
  ] },
  { dur: 3.4, from: C(160, 84, 1.3), to: C(160, 80, 1), into: "white", ease: "out", bloom: 0.9, shake: (p) => 6 * (1 - p) ** 2, cues: [[0.02, () => sfx.hit()], [0.08, () => sfx.swing()], [0.3, () => sfx.pickup()]], layers: [
    L(0, (g, f) => { sky(g, [[0, "#3a1020"], [0.5, "#c0401e"], [1, "#ffb040"]]); if (f.t < 0.9) focusLines(g, 160, 84, f.t, "rgba(255,240,200,0.9)", 70, 60); }),
    L(0.7, (g, f) => { fire(g, -40, 190, 176, 64, f.T, 1); }),
    L(1, (g, f) => { fig(g, "loughlan", 246, 150, 58); fig(g, "b/glblaze", 134, 156, 108, { shadow: false }); halo(g, 130, 41, 1.2, f.T * 2); fire(g, 84, 178, 164, 30, f.T + 3, 0.9); embers(g, 46, f.T, 30, 290, 170, 150, 14); }),
  ] },
] };
const greyface: CutDef = { id: "gl-greyface", hold: 2, shots: [
  { dur: 3.8, from: C(160, 80, 1.55), to: C(156, 80, 1), ease: "out", layers: [
    L(1, (g, f) => { const h = g.createLinearGradient(0, -40, 0, VH + 40); h.addColorStop(0, "#8a8c98"); h.addColorStop(0.5, "#666874"); h.addColorStop(1, "#3a3b46"); g.fillStyle = h; g.fillRect(-120, -80, VW + 240, VH + 160);
      g.strokeStyle = "rgba(24,24,32,0.6)"; g.lineWidth = 1.4; for (let i = -1; i < 6; i++) { g.beginPath(); g.moveTo(i * 78 - 12, -80); g.lineTo(i * 78 - 12, 260); g.stroke(); for (let k = 0; k < 9; k++) { g.fillStyle = "rgba(30,30,40,0.7)"; g.beginPath(); g.arc(i * 78 - 6, -10 + k * 25, 1.3, 0, 7); g.fill(); } } for (const y of [18, 146]) { g.beginPath(); g.moveTo(-120, y); g.lineTo(440, y); g.stroke(); }
      g.save(); g.beginPath(); g.arc(160, 78, 42, 0, 7); g.clip(); const w = g.createRadialGradient(160, 70, 4, 160, 78, 46); w.addColorStop(0, "#cfc8dc"); w.addColorStop(1, "#4a4660"); g.fillStyle = w; g.fillRect(100, 20, 120, 120); fig(g, "pip", 160, 156 + Math.sin(f.T * 1.4) * 0.8, 112, { filter: "grayscale(0.92) brightness(0.86)", rot: Math.sin(f.T * 2.6) * 0.035, shadow: false }); g.restore();
      g.strokeStyle = "#2c2d36"; g.lineWidth = 7; g.beginPath(); g.arc(160, 78, 44, 0, 7); g.stroke(); g.strokeStyle = "#b8bac6"; g.lineWidth = 1.4; g.beginPath(); g.arc(160, 78, 47.4, 0, 7); g.stroke(); for (let i = 0; i < 10; i++) { const a = (i / 10) * 6.28; g.fillStyle = "#c8cad4"; g.beginPath(); g.arc(160 + Math.cos(a) * 44, 78 + Math.sin(a) * 44, 1.3, 0, 7); g.fill(); }
      g.strokeStyle = "rgba(255,255,255,0.35)"; g.lineWidth = 2; g.beginPath(); g.arc(160, 78, 34, 3.6, 4.5); g.stroke(); }),
    L(0, (g) => wash(g, "rgba(30,26,50,0.18)")),
  ] },
] };
const lampdies: CutDef = { id: "gl-lampdies", hold: 1, shots: [
  { dur: 4.2, from: C(160, 86, 1), to: C(190, 78, 1.22), cues: [[1, () => sfx.miss()], [2.2, () => sfx.miss()]], layers: [
    L(0.1, (g, f) => { sky(g, [[0, "#4a4458"], [0.6, "#8a7c8c"], [1, "#c8a890"]]); void f; }),
    L(0.4, (g) => { g.fillStyle = "#4a5a7a"; g.fillRect(-80, 124, VW + 160, 140); }),
    L(0.8, (g, f) => ship(g, 74 - f.t * 5, 58, 0.62, f.T, -0.9, smooth(0.6, 1.4, f.t) * 0.9)),
    L(1, (g, f) => { const t = f.t, b = t < 1 ? 1 : t < 2.2 ? (Math.sin(t * 34) > 0 ? 0.75 : 0.2) : Math.max(0, 0.5 - (t - 2.2) * 1.2); lighthouse(g, f.T, b); }),
    L(0, (g, f) => { drain(g, smooth(1.2, 3, f.t)); wash(g, `rgba(12,10,22,${0.45 * smooth(2, 3.6, f.t)})`); }),
  ] },
] };

// ------------------------------------------------------------------ Part 9: together again, Skye, God Lee
const reunion: CutDef = { id: "gl-reunion", hold: 1, shots: [
  { dur: 3.6, from: C(160, 100, 1.3), to: C(160, 84, 1.05), bloom: 0.85, cues: [[0.2, () => sfx.heal()], [1, () => sfx.pickup()]], layers: [
    L(0.3, (g) => { place(g, "doors", 0.6, 0.5, 2.2); wash(g, "rgba(12,10,26,0.55)"); }),
    L(1, (g, f) => { const m = 1 - (1 - clamp01(f.t / 0.7)) ** 3; glow(g, 160, 100, 120, `rgba(255,205,110,${0.6 * m})`); rays(g, 160, -20, f.T, "rgba(255,226,150,0.5)", 9, 240); fig(g, "lee", 128 + m * 12, 140, 92); fig(g, "charlee", 232 - m * 40, 142 - Math.abs(Math.sin(f.T * 7)) * 1.6, 60, { flip: true });
      for (let i = 0; i < 20; i++) { const k = (f.T * 0.25 + rnd(i, 1)) % 1; g.fillStyle = `rgba(255,224,140,${Math.sin(k * 3.14)})`; g.fillRect(60 + rnd(i, 2) * 200, 150 - k * 130, 1.2, 1.2); } }),
  ] },
] };
const skye: CutDef = { id: "gl-skye", hold: 3, shots: [
  { dur: 4.6, from: C(170, 92, 1.32), to: C(160, 82, 1.02), bloom: 0.85, cues: [[1.1, () => sfx.heal()], [2, () => sfx.pickup()]], layers: [
    L(0.2, (g, f) => { sky(g, [[0, "#3c3a48"], [0.7, "#76727e"], [1, "#a8a2a4"]]); const k = smooth(1, 3.6, f.t); glow(g, 160, 96, 190, `rgba(255,190,120,${0.55 * k})`); }),
    L(1, (g, f) => { g.fillStyle = "#4e4c58"; g.fillRect(-60, 142, VW + 120, 14); g.fillStyle = "#35333e"; g.fillRect(-60, 156, VW + 120, 80); for (let i = 0; i < 14; i++) { g.fillStyle = "#3f3d48"; g.fillRect(-40 + i * 30, 142, 1.2, 14); }
      const k = smooth(1, 3, f.t), m = smooth(2.2, 4, f.t); fig(g, "npc3", 110 + m * 20, 144, 104); // Mr Pottle
      fig(g, "skarra", 206, 144, 98, { flip: true, alpha: 1 - k }); fig(g, "skye", 206 - m * 22, 144, 98, { flip: true, alpha: k, shadow: false });
      g.save(); g.globalCompositeOperation = "lighter"; glow(g, 200 - m * 20, 92, 60 * k, `rgba(255,190,130,${0.5 * k * (1 - m * 0.5)})`); for (let i = 0; i < 26; i++) { const p = clamp01(f.t - 0.9 - rnd(i, 1)); g.fillStyle = `rgba(255,${150 + rnd(i, 2) * 90},110,${Math.sin(p * 3.14)})`; g.fillRect(206 + (rnd(i, 3) - 0.5) * 70, 144 - p * 110 * rnd(i, 4), 1.8, 1.8); } g.restore(); }),
  ] },
] };
const godlee: CutDef = { id: "gl-godlee", hold: 5, shots: [
  { dur: 3.6, from: C(160, 88, 1), to: C(160, 80, 1.4), ease: "in", bloom: 0.9, cues: [[0.2, () => sfx.heal()], [1.4, () => sfx.heal()], [2.5, () => sfx.pickup()]], layers: [
    L(0.2, (g) => { place(g, "keep", 0.5, 0.5, 1.3); wash(g, "rgba(12,10,22,0.6)"); }),
    L(1, (g, f) => { fig(g, "charlee", 214, 150, 46, { flip: true, filter: "grayscale(0.5) brightness(0.9)" }); fig(g, "lee", 160, 152, 108, { filter: GREY }); g.save(); g.globalCompositeOperation = "lighter";
      for (let i = 0; i < 90; i++) { const at = rnd(i, 1) * 2.4, k = clamp01((f.t - at) / 1.2); if (k <= 0 || k >= 1) continue; const a = rnd(i, 2) * 6.28, e = 1 - k * k, r = e * 220, x = 160 + Math.cos(a + e * 1.4) * r, y = 96 + Math.sin(a + e * 1.4) * r * 0.7; glow(g, x, y, 7, `rgba(${RAINBOW[i % 7]},0.8)`); g.fillStyle = "#ffffff"; g.fillRect(x - 0.7, y - 0.7, 1.4, 1.4); }
      const k = f.p ** 3; glow(g, 160, 96, 20 + k * 130, `rgba(255,236,190,${k})`); g.restore(); }),
  ] },
  { dur: 4.6, from: C(160, 86, 1.24), to: C(160, 80, 1), into: "white", ease: "out", bloom: 0.95, vignette: 0.35, shake: (p) => 7 * (1 - p) ** 3, cues: [[0.02, () => { sfx.hit(); sfx.join(); }]], layers: [
    L(0, (g, f) => { sky(g, [[0, "#20265e"], [0.5, "#6a4a9a"], [1, "#ffb870"]]); rainbow(g, 218, 84, f.T, 1); }),
    L(0.5, (g, f) => cloudSea(g, 134, f.T, "#fff0cc", "#c890b0", 4, 4)),
    L(1, (g, f) => { const y = 154 - smooth(0, 2.5, f.t) * 8 + Math.sin(f.T * 1.6) * 1.6; glow(g, 218, 84, 92, "rgba(255,226,140,0.75)"); fig(g, "b/glgod", 218, y, 104, { shadow: false }); halo(g, 215, y - 108, 1.3, f.T); fig(g, "charlee", 142, 146, 44); }),
    L(0, (g, f) => words(g, f.t, "GOD LEE", "", 100, 76, 28, { at: 0.5 })),
  ] },
] };

// ------------------------------------------------------------------ Part 10: everyone marches, Umbrax, the colour comes home
/** People painted for the places rather than for battles. */
const PLACED = new Set(["brakk", "clatter", "tansy", "rootwarden", "doldrum", "grimma", "bolli", "azar", "oyun", "kade", "skye", "tidewhistler1", "wren", "hettymum"]);
/** The painting of everybody who has thrown in with Lee, for a crowd. (The family never marches.) */
export const friendsOf = (f: Flags): string[] => COMPANY.filter((r) => f[`recruited.${r.id}`]).map((r) => (PLACED.has(r.look) ? r.look : r.look === "fisher" ? "npc1" : `b/${r.look}`));
const march = (f: Flags): CutDef => {
  const all = [...new Set([...friendsOf(f), ...(f.glSkyeHome ? ["skye", "greysailor", "scout"] : []), ...(f.glKadeWith ? ["kade"] : [])])], n = all.length;
  return { id: "gl-march", hold: 2, shots: [
    { dur: 2.8, from: C(160, 96, 1.2), to: C(160, 82, 1), cues: [[1.3, () => sfx.miss()]], layers: [
      L(0.1, (g, fr) => { sky(g, [[0, "#15131f"], [0.6, "#3a3648"], [1, "#6a6270"]]); if (Math.sin(fr.T * 2.3) > 0.985 || (fr.t > 1.3 && fr.t < 1.42)) wash(g, "rgba(220,210,255,0.35)"); }),
      L(0.4, (g, fr) => { g.fillStyle = "#24222e"; g.beginPath(); g.moveTo(96, 200); g.lineTo(140, 60); g.lineTo(152, 14); g.lineTo(160, -14); g.lineTo(168, 14); g.lineTo(182, 62); g.lineTo(224, 200); g.fill(); g.fillStyle = "rgba(150,146,170,0.22)"; g.beginPath(); g.moveTo(96, 200); g.lineTo(140, 60); g.lineTo(152, 14); g.lineTo(160, -14); g.lineTo(156, 200); g.fill(); glow(g, 160, -8, 36, `rgba(200,180,255,${0.5 + 0.2 * Math.sin(fr.T * 3)})`); for (const [x, h] of [[40, 70], [84, 44], [246, 52], [292, 76]]) { g.fillStyle = "#1e1c28"; g.beginPath(); g.moveTo(x - 6, 200); g.lineTo(x, 140 - h); g.lineTo(x + 6, 200); g.fill(); } }),
      L(0.8, (g) => ridge(g, 5, 140, 10, "#2e2b38", "#121018")),
    ] },
    { dur: Math.min(9, 4 + n * 0.16), from: C(70 + n * 13, 88, 1.1), to: C(150, 84, 1.02), into: "dissolve", bloom: 0.8, layers: [
      L(0, (g) => sky(g, [[0, "#1a1828"], [0.6, "#4a4458"], [1, "#a87a6a"]])),
      L(0.35, (g) => { for (let i = 0; i < 16; i++) { const x = -40 + i * 46, c = ["#c8482e", "#2e6ab0", "#e0a030", "#4a9a5a", "#8a5ac8", "#d86a9a"][i % 6]; g.fillStyle = c; g.beginPath(); g.moveTo(x - 17, 128); g.lineTo(x, 94 - (i % 3) * 5); g.lineTo(x + 17, 128); g.fill(); g.fillStyle = "rgba(255,220,150,0.8)"; g.beginPath(); g.moveTo(x - 3, 128); g.lineTo(x, 112); g.lineTo(x + 3, 128); g.fill(); } }),
      L(0.6, (g) => { g.fillStyle = "#2a2732"; g.fillRect(-120, 126, 1200, 160); }),
      L(1, (g, fr) => { // two ranks, all the way along; Lee and Charlee out in front
        all.forEach((id, i) => { if (i % 2) fig(g, id, 236 + i * 13.5, 132, 58, { filter: "brightness(0.75)" }); }); all.forEach((id, i) => { if (!(i % 2)) fig(g, id, 230 + i * 13.5, 144, 68); });
        for (let i = 0; i < 7; i++) lantern(g, 24 + i * 26, 46 + Math.sin(fr.T * 1.3 + i) * 3, 1.1); fig(g, "nan", 196, 146, 52); fig(g, "charlee", 82, 150, 48); fig(g, "b/glgod", 142, 150, 96); halo(g, 140, 50, 1.1, fr.T); }),
    ] },
  ] };
};
const spiretop = (f: Flags): CutDef => ({ id: "gl-spire", hold: 5, shots: [
  { dur: 4.6, from: C(176, 98, 1.32), to: C(160, 80, 1.02), bloom: 0.85, cues: [[0.6, () => sfx.miss()]], layers: [
    L(0.1, (g, fr) => { sky(g, [[0, "#121020"], [0.6, "#3a364a"], [1, "#6a6474"]]); smoke(g, [[40, 70], [150, 50], [280, 66]], fr.T, [90, 84, 104], 0.5, 90); if ((fr.t > 0.6 && fr.t < 0.7) || Math.sin(fr.T * 1.9) > 0.992) wash(g, "rgba(230,220,255,0.4)"); }),
    L(1, (g, fr) => { g.fillStyle = "#3a3844"; g.fillRect(-60, 128, VW + 120, 120); for (let i = 0; i < 12; i++) { g.fillStyle = "rgba(20,18,28,0.5)"; g.fillRect(-50 + i * 36, 128, 1, 60); } for (const x of [6, 300]) { g.fillStyle = "#24222c"; g.fillRect(x - 8, 40, 20, 92); }
      glow(g, 224, 138, 60, "rgba(200,195,230,0.6)"); g.fillStyle = "#c8c6d8"; g.beginPath(); g.ellipse(224, 140, 40, 7 + Math.sin(fr.T * 2) * 0.4, 0, 0, 7); g.fill(); fig(g, "umbrax", 226, 138, 100, { flip: true });
      const up = smooth(1.2, 4, fr.t); for (let i = 0; i < 7; i++) lantern(g, 20 + i * 20, 200 - up * (128 + (i % 3) * 12) + Math.sin(fr.T * 1.5 + i) * 3, 1.5);
      fig(g, "charlee", 116, 150, 44); if (f.glKadeWith) fig(g, "kade", 32, 146, 82); fig(g, "b/glgod", 78, 148, 98, { shadow: false }); halo(g, 76, 47, 1.1, fr.T); }),
  ] },
] });
/** Colour sweeping back across the lands, one after another. */
const HOME_LANDS: [string, number, number, number][] = [["gloam", 0.4, 0.4, 1.8], ["frostmoor", 0.4, 0.4, 1.8], ["sunmarch", 0.5, 0.45, 1.6], ["emberglen", 0.45, 0.5, 1.7], ["tidewhistle", 0.5, 0.5, 1.6], ["clanghammer", 0.5, 0.45, 1.5], ["greyvillage", 0.5, 0.45, 1.4], ["puddlebrook", 0.5, 0.45, 1.5]];
const colours: CutDef = { id: "gl-colours", shots: HOME_LANDS.map(([id, fx, fy, z], i) => ({ dur: i === 0 ? 2.6 : i === HOME_LANDS.length - 1 ? 2.4 : 1.4, from: C(150, 92, 1.1), to: C(166, 86, 1.02), ease: "linear" as const, into: i ? ("cut" as const) : ("white" as const), vignette: 0.3, bloom: 0.8, cues: [[0.05, () => (i % 2 ? sfx.heal() : sfx.pickup())]] as [number, () => void][], layers: [
  L(1, (g: G, f: Frame) => { place(g, id, fx, fy, z, GREY); const r = 20 + (f.t / (i === 0 ? 2 : 1.05)) ** 1.6 * 300; g.save(); g.beginPath(); g.arc(-10, 200, r + 60, 0, 7); g.clip(); place(g, id, fx, fy, z, id === "gloam" ? "sepia(0.6) hue-rotate(38deg) saturate(1.5) brightness(1.2)" : "saturate(1.15)"); g.restore(); g.save(); g.globalCompositeOperation = "lighter"; RAINBOW.forEach((c, k) => { g.strokeStyle = `rgba(${c},0.5)`; g.lineWidth = 5; g.beginPath(); g.arc(-10, 200, r + 60 - k * 5, 0, 7); g.stroke(); }); g.restore(); }),
] })) };
const lanterns2: CutDef = { id: "gl-lanterns", hold: 3, shots: [
  { dur: 4.4, from: C(160, 112, 1.3), to: C(160, 80, 1), bloom: 0.95, cues: [[0.4, () => sfx.heal()], [1.2, () => sfx.pickup()], [2.2, () => sfx.heal()]], layers: [
    L(0.1, (g, f) => { sky(g, [[0, "#0c0e30"], [0.5, "#33306e"], [1, "#a8607a"]]); stars(g, 90, f.T, 0.9, 110); }),
    L(0.4, (g, f) => { g.save(); g.globalAlpha = smooth(0.5, 1.8, f.t); lanterns(g, 46, f.T + 9); g.restore(); }),
    L(0.8, (g, f) => rooftops(g, "#1c1426", "#ffd27a", f.T, 10)),
    L(1, (g, f) => { const k = smooth(0.1, 0.7, f.t); fig(g, "bertram", 134, 156, 90);
      bertramsHat(g); // his woolly hat: what's under it is a surprise for later
      fig(g, "b/glgod", 194, 156, 86, { flip: true }); lantern(g, 164, 100, 1 + k * 1.6, "255,205,100"); }),
  ] },
] };
/** The star-stone, cracked right round; k is how wide the crack has opened (0..1). */
function egg(g: G, x: number, y: number, s: number, k: number, t: number): void {
  glow(g, x, y, 34 * s + k * 50, `rgba(255,214,110,${0.5 + k * 0.4})`);
  const gr = g.createRadialGradient(x - 5 * s, y - 8 * s, 2, x, y, 20 * s); gr.addColorStop(0, "#fff6cc"); gr.addColorStop(0.55, "#f0b040"); gr.addColorStop(1, "#8a4a14"); g.fillStyle = gr; g.beginPath(); g.ellipse(x, y, 13 * s, 17 * s, Math.sin(t * 22) * 0.05 * (0.3 + k), 0, 7); g.fill();
  g.strokeStyle = `rgba(255,255,235,${0.6 + 0.4 * k})`; g.lineWidth = (0.8 + k * 2.6) * s; g.beginPath(); for (let i = 0; i <= 8; i++) { const px = x - 13 * s + i * 3.25 * s, py = y + (i % 2 ? -3 : 3) * s; if (i) g.lineTo(px, py); else g.moveTo(px, py); } g.stroke();
}
const hatch: CutDef = { id: "gl-hatch", hold: 2, shots: [
  { dur: 2.6, from: C(160, 96, 1.1), to: C(160, 90, 1.6), ease: "in", bloom: 0.9, shake: (p) => p * 3, cues: [[0.4, () => sfx.bump()], [1.1, () => sfx.bump()], [1.7, () => sfx.hit()]], layers: [
    L(1, (g, f) => { place(g, "quarry", 0.5, 0.6, 1.5, "brightness(0.6)"); night(g, 0.35); g.fillStyle = "rgba(30,18,10,0.55)"; g.beginPath(); g.ellipse(160, 112, 34, 9, 0, 0, 7); g.fill(); egg(g, 160, 97, 1, f.p, f.T); if (f.p > 0.4) rays(g, 160, 97, f.T, "rgba(255,240,180,0.9)", 12, 40 + f.p * 130); }),
  ] },
  { dur: 4.8, from: C(160, 104, 1.3), to: C(160, 76, 1), into: "white", ease: "out", bloom: 0.95, cues: [[0.02, () => { sfx.hit(); }], [0.4, () => sfx.pickup()], [1.4, () => sfx.sing()]], layers: [
    L(0.1, (g, f) => { sky(g, [[0, "#141440"], [0.6, "#4a3a80"], [1, "#d8806a"]]); stars(g, 100, f.T, 1, 120); }),
    L(0.4, (g, f) => { lanterns(g, 26, f.T + 4); g.fillStyle = "#17121e"; g.beginPath(); g.moveTo(-60, 240); for (let x = -60; x <= VW + 60; x += 10) g.lineTo(x, 146 + Math.sin(x * 0.08) * 6 + rnd(x) * 4); g.lineTo(VW + 60, 240); g.fill(); }),
    L(1, (g, f) => { const up = smooth(0, 1.6, f.t), y = 150 - up * 34 + Math.sin(f.T * 3.2) * 4, k = 1 + Math.sin(f.T * 7) * 0.03; rays(g, 160, y - 40, f.T, "rgba(255,236,170,0.7)", 10, 170); glow(g, 160, y - 42, 90, "rgba(255,220,130,0.6)"); g.save(); g.translate(160, y); g.scale(1, k); fig(g, "b/starwing", 0, 0, 84, { shadow: false }); g.restore();
      for (let i = 0; i < 34; i++) { const a = rnd(i, 1) * 6.28, d = clamp01(f.t / 1.4) ** 0.5 * (40 + rnd(i, 2) * 90), fall = f.t * f.t * 3; g.fillStyle = `rgba(${LANTERN_COLS[i % 7]},${Math.max(0, 0.95 - f.t * 0.22)})`; g.save(); g.translate(160 + Math.cos(a) * d, 104 + Math.sin(a) * d * 0.7 + fall); g.rotate(f.T * 3 + i); g.fillRect(-1.6, -1, 3.2, 2); g.restore(); } }),
  ] },
] };

/** The grey hall at the heart of the Gloam: Lord Umbrax by his pool, before the last great choice. */
const greyhall = (g: G, f: Frame): void => {
  place(g, "keep", 0.5, 0.5, 1.3, "brightness(0.45)"); for (const x of [8, 82, 158, 236, 312]) { g.fillStyle = "#24222c"; g.fillRect(x - 8, -60, 20, 192); }
  g.fillStyle = "#1a1922"; g.fillRect(-80, -80, VW + 160, 100); // the roof, lost in the dark
  g.fillStyle = "#3a3844"; g.fillRect(-60, 128, VW + 120, 120); for (let i = 0; i < 12; i++) { g.fillStyle = "rgba(20,18,28,0.5)"; g.fillRect(-50 + i * 36, 128, 1, 60); }
  glow(g, 222, 138, 60, "rgba(200,195,230,0.6)"); g.fillStyle = "#c8c6d8"; g.beginPath(); g.ellipse(222, 140, 44, 7 + Math.sin(f.T * 2) * 0.4, 0, 0, 7); g.fill();
};
const greykeep: CutDef = { id: "gl-keep", hold: 5, shots: [
  { dur: 4.4, from: C(196, 92, 1.34), to: C(160, 82, 1.02), into: "black", cues: [[0.6, () => sfx.miss()]], layers: [
    L(1, (g, f) => { greyhall(g, f); fig(g, "umbrax", 224, 138, 104, { flip: true }); fig(g, "charlee", 122, 150, 46); fig(g, "lee", 72, 150, 96); }),
  ] },
] };
/** His cold hand on Charlee's paw, and the gold draining out. */
const drained: CutDef = { id: "gl-drained", hold: 9, shots: [
  { dur: 4.2, from: C(164, 90, 1), to: C(162, 90, 1.06), into: "cut", ease: "linear", cues: [[0.4, () => sfx.miss()]], layers: [
    L(1, (g, f) => { greyhall(g, f); const k = smooth(0.8, 3.6, f.t); fig(g, "umbrax", 214, 146, 104, { flip: true, rot: -0.1 }); fig(g, "lee", 86, 152, 96, { rot: 0.05 });
      fig(g, "charlee", 158, 154, 54); fig(g, "charlee", 158, 154, 54, { filter: GREY, alpha: k, shadow: false }); glow(g, 184, 138, 26 + k * 18, `rgba(210,205,240,${0.3 + k * 0.4})`);
      for (let i = 0; i < 18; i++) { const p = (f.T * 0.5 + rnd(i, 1)) % 1; g.fillStyle = `rgba(255,214,120,${(1 - p) * 0.9 * (1 - k * 0.8)})`; g.fillRect(150 + (rnd(i, 2) - 0.5) * 40 + p * 60, 134 - p * 34, 1.8, 1.8); } }),
  ] },
] };
/** The grey bridge, over a drop with no bottom. */
const greybridge = (g: G, f: Frame): void => {
  sky(g, [[0, "#3c3a48"], [0.7, "#76727e"], [1, "#a8a2a4"]]); smoke(g, [[60, 176], [170, 184], [270, 176]], f.T, [70, 66, 80], 0.5, 60);
  g.fillStyle = "#4e4c58"; g.fillRect(-60, 142, VW + 120, 14); for (let i = 0; i < 14; i++) { g.fillStyle = "#3f3d48"; g.fillRect(-40 + i * 30, 142, 1.2, 14); }
};
const bridge: CutDef = { id: "gl-bridge", hold: 6, shots: [
  { dur: 4, from: C(214, 92, 1.4), to: C(160, 84, 1.02), cues: [[0.5, () => sfx.miss()]], layers: [
    L(1, (g, f) => { greybridge(g, f); fig(g, "skarra", 250, 144, 100, { flip: true }); fig(g, "charlee", 114, 145, 44); fig(g, "lee", 68, 144, 94); }),
  ] },
] };
const bridgeDad: CutDef = { id: "gl-bridge-dad", hold: 10, shots: [
  { dur: 3.6, from: C(152, 90, 1), to: C(160, 90, 1.04), into: "cut", layers: [
    L(1, (g, f) => { greybridge(g, f); const m = smooth(0.2, 2.6, f.t); fig(g, "charlee", 54, 145, 40); fig(g, "npc3", 96 + m * 34, 144, 104); fig(g, "skarra", 226, 144, 100, { flip: true }); }),
  ] },
] };
/** Down on his knees, or hers: the legs are below the floor's edge. */
const kneel = (g: G, id: string, x: number, y: number, h: number, o: FigOpts = {}): void => above(g, y, () => fig(g, id, x, y + h * 0.27, h, { ...o, shadow: false }));
/** Beaten, and fast asleep: her father looks down at her, and she is below the picture's edge. */
const asleep: CutDef = { id: "gl-asleep", hold: 3, shots: [
  { dur: 3.8, from: C(160, 78, 1.36), to: C(160, 70, 1.44), into: "fade", cues: [[0.6, () => sfx.heal()]], layers: [
    L(1, (g, f) => { greybridge(g, f); glow(g, 172, 112, 80, `rgba(255,190,130,${0.5 * smooth(0.6, 3, f.t)})`); fig(g, "npc3", 160, 146, 104, { rot: 0.05 }); }),
  ] },
] };
/** Nan Tilly and the boy she lost: beside him if Lee told her the truth, in the doorway if he didn't. */
const mother = (told: boolean): CutDef => ({ id: told ? "gl-mother" : "gl-doorway", hold: told ? 5 : 3, shots: [
  { dur: 4, from: C(160, 86, 1), to: C(told ? 166 : 160, 83, 1.04), into: "fade", cues: [[0.5, () => sfx.heal()]], layers: [
    L(1, (g, fr) => { greyhall(g, fr); const k = told ? smooth(1, 3.4, fr.t) : 0;
      if (!told) { g.fillStyle = "#17161e"; g.fillRect(17, 43, 58, 85); const d = g.createLinearGradient(0, 48, 0, 128); d.addColorStop(0, "#7a6650"); d.addColorStop(1, "#e0bc84"); g.fillStyle = d; g.fillRect(22, 48, 48, 80); glow(g, 44, 104, 60, "rgba(255,214,150,0.4)"); }
      glow(g, 206, 84, 50, `rgba(255,190,120,${0.45 * k})`); fig(g, "umbrax", 222, 138, 104, { flip: true }); fig(g, "nan", told ? 192 : 46, told ? 142 : 134, 80);
      fig(g, "b/glgod", 112, 152, 96, { shadow: false }); halo(g, 110, 51, 1.1, fr.T); fig(g, "charlee", told ? 58 : 152, 152, 46); }),
  ] },
] });
/** No fight left in him: what happens to Lord Umbrax is up to Lee. */
const beaten: CutDef = { id: "gl-beaten", hold: 8, shots: [
  { dur: 3.8, from: C(190, 92, 1.24), to: C(160, 84, 1.03), into: "fade", cues: [[0.5, () => sfx.miss()]], layers: [
    L(0.1, (g, f) => { sky(g, [[0, "#1c1a2c"], [0.6, "#4a4458"], [1, "#8a7a7c"]]); smoke(g, [[40, 70], [280, 66]], f.T, [90, 84, 104], 0.35, 90); }),
    L(1, (g, f) => { g.fillStyle = "#3a3844"; g.fillRect(-60, 128, VW + 120, 120); for (let i = 0; i < 12; i++) { g.fillStyle = "rgba(20,18,28,0.5)"; g.fillRect(-50 + i * 36, 128, 1, 60); } for (const x of [6, 300]) { g.fillStyle = "#24222c"; g.fillRect(x - 8, 40, 20, 92); }
      g.fillStyle = "rgba(0,0,0,0.3)"; g.beginPath(); g.ellipse(222, 144, 24, 4, 0, 0, 7); g.fill(); kneel(g, "umbrax", 222, 144, 100, { flip: true, rot: -0.1 }); fig(g, "charlee", 60, 150, 44); fig(g, "b/glgod", 128, 150, 98, { shadow: false }); halo(g, 126, 47, 1.1, f.T); }),
  ] },
] };
/** Her own light, given back. */
const nanlight: CutDef = { id: "gl-nanlight", hold: 4, shots: [
  { dur: 3.6, from: C(160, 96, 1.4), to: C(160, 84, 1.04), bloom: 0.85, cues: [[0.5, () => sfx.heal()], [1.3, () => sfx.pickup()]], layers: [
    L(0.1, (g) => sky(g, [[0, "#5a4a78"], [0.55, "#e0987a"], [1, "#ffe0a8"]])),
    L(0.4, (g, f) => cloudSea(g, 126, f.T, "#ffe8c4", "#c890a0", 4, 3)),
    L(1, (g, f) => { g.fillStyle = "#4a4450"; g.fillRect(-60, 146, VW + 120, 100); const k = smooth(0.4, 1.8, f.t); fig(g, "b/glgod", 104, 152, 98, { shadow: false }); halo(g, 102, 49, 1.1, f.T); glow(g, 190, 101, 14 + k * 34, `rgba(255,170,80,${0.45 + k * 0.4})`); fig(g, "nan", 196, 152, 80, { flip: true });
      orb(g, 193, 98, 1.2 + k * 0.6, "#fff0c8", "rgba(255,150,60,0.9)", 7); }), // the spark is in her palm, the colour of tea and toast
  ] },
] };

/** The dream comes true: one slap, with permission, on the baldest head in Haloria. Holds until Bertram has said thank you. */
const slap: CutDef = { id: "gl-slap", hold: 2, shots: [
  { dur: 2.6, from: C(160, 84, 1.2), to: C(160, 88, 1.06), into: "cut", ease: "out", shake: (p) => (p < 0.35 ? 3.5 * (1 - p / 0.35) : 0), cues: [[0.02, () => sfx.hit()], [0.35, () => sfx.pickup()]], layers: [
    L(1, (g, f) => { place(g, "quarry", 0.5, 0.6, 1.5, "brightness(0.75)"); night(g, 0.2); lanterns(g, 14, f.T);
      fig(g, "jude", 44, 150, 46); fig(g, "bertram", 160, 158, 104, { rot: 0.05 * Math.sin(f.t * 22) * Math.exp(-f.t * 2.5) }); fig(g, "dad", 110, 158, 104, { rot: 0.1 });
      const r = 1 - Math.exp(-f.t * 9), fade = Math.max(0.35, 1 - f.t * 0.35); g.strokeStyle = `rgba(255,236,150,${fade})`; g.lineWidth = 1.8; g.lineCap = "round"; // the dinner gong
      for (let i = 0; i < 9; i++) { const a = Math.PI * (1.02 + i / 8.35), q = i % 2 ? 0.8 : 1; g.beginPath(); g.moveTo(162 + Math.cos(a) * 11, 60 + Math.sin(a) * 11); g.lineTo(162 + Math.cos(a) * (11 + 15 * r * q), 60 + Math.sin(a) * (11 + 15 * r * q)); g.stroke(); } }),
  ], over: (g, f) => words(g, f.t, "SLAP!", "", 244, 66, 30, { at: 0.02, col: "#ffd451" }) },
] };

export const MOMENTS: CutDef[] = [morning, greyship, burst, race, dock, dome, ordinary, spark, lamp, blaze, greyface, lampdies, reunion, skye, godlee, colours, lanterns2, hatch, slap, burstShip, burstWell, greykeep, drained, bridge, bridgeDad, asleep, mother(true), mother(false), beaten, nanlight];
/** Scenes painted afresh from the save each time, because who is in them depends on what Lee has done. */
export const MADE: Record<string, (f: Flags) => CutDef> = { "gl-march": march, "gl-spire": spiretop };
