// Paints an army battlefield once, pixel by pixel: every kind of ground is a soft-edged patch with a wandering outline,
// so shores and hills curve like a painting instead of stepping like tiles. The edge of the field runs on to the edge
// of the screen, so there is never a black border.
import type { ArmyDef, Terrain } from "./army";
import type { Look } from "./looks";

const rgb = (c: number): [number, number, number] => [(c >> 16) & 255, (c >> 8) & 255, c & 255];

/** Smooth noise, 0 to 1. */
function noise(seed: number): (x: number, y: number) => number {
  const r = new Float32Array(4096); let h = seed * 7919 + 13; for (let i = 0; i < 4096; i++) { h = (h * 1103515245 + 12345) & 0x7fffffff; r[i] = h / 0x7fffffff; }
  return (x, y) => {
    const x0 = Math.floor(x), y0 = Math.floor(y), u = x - x0, v = y - y0, a = u * u * (3 - 2 * u), b = v * v * (3 - 2 * v), at = (i: number, j: number) => r[((i & 63) + (j & 63) * 64)];
    return (at(x0, y0) * (1 - a) + at(x0 + 1, y0) * a) * (1 - b) + (at(x0, y0 + 1) * (1 - a) + at(x0 + 1, y0 + 1) * a) * b;
  };
}

/** The ground as a picture `w` x `h`, with the field's top left cell at (ox, oy) and cells `cell` wide. */
export function paintGround(def: ArmyDef, L: Look, w: number, h: number, ox: number, oy: number, cell: number): HTMLCanvasElement {
  const cv = document.createElement("canvas"); cv.width = w; cv.height = h;
  const g = cv.getContext("2d")!, img = g.createImageData(w, h), D = img.data, rows = def.terrain, W = rows[0].length, H = rows.length;
  const kind = (x: number, y: number): Terrain => def.legend[rows[Math.max(0, Math.min(H - 1, y))][Math.max(0, Math.min(W - 1, x))]] ?? "open";
  const layer = (kinds: Terrain[]): Float32Array => { const m = new Float32Array((W + 2) * (H + 2)); for (let y = -1; y <= H; y++) for (let x = -1; x <= W; x++) if (kinds.includes(kind(x, y))) m[(y + 1) * (W + 2) + x + 1] = 1; return m; };
  // past the field's edge a wall or a yard doesn't run on for ever, but water, hills and woods do
  const hill = layer(["hill"]), road = layer(["road", "gate"]), wet = layer(["water", "ford"]), ford = layer(["ford"]), wood = layer(["woods"]), yard = layer(["yard"]);
  const at = (m: Float32Array, x: number, y: number): number => { // how far inside a patch: 1 in the middle, 0.5 on its edge
    x = Math.max(-0.5, Math.min(W + 0.5, x)) + 0.5; y = Math.max(-0.5, Math.min(H + 0.5, y)) + 0.5;
    const x0 = Math.min(W, Math.floor(x)), y0 = Math.min(H, Math.floor(y)), u = x - x0, v = y - y0, i = y0 * (W + 2) + x0;
    return (m[i] * (1 - u) + m[i + 1] * u) * (1 - v) + (m[i + W + 2] * (1 - u) + m[i + W + 3] * u) * v;
  };
  const n1 = noise(W * H + rows.join("").length + L.speck % 97), G = L.ground, open = rgb(G.open), speck = rgb(L.speck), C = { hill: rgb(G.hill), hillE: rgb(L.edge.hill), road: rgb(G.road), water: rgb(G.water), waterE: rgb(L.edge.water), ford: rgb(G.ford), yard: rgb(G.yard), leaf: rgb(L.leaf) };
  const px = [0, 0, 0];
  const mix = (c: [number, number, number], a: number): void => { px[0] += (c[0] - px[0]) * a; px[1] += (c[1] - px[1]) * a; px[2] += (c[2] - px[2]) * a; };
  const step = (a: number, b: number, v: number): number => { const t = Math.max(0, Math.min(1, (v - a) / (b - a))); return t * t * (3 - 2 * t); };
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const cx = (i + 0.5 - ox) / cell, cy = (j + 0.5 - oy) / cell;
    const big = n1(cx * 0.45 + 9, cy * 0.45 + 3), mid = n1(cx * 1.7 + 31, cy * 1.7 + 5), fine = n1(cx * 9, cy * 9);
    const x = cx + (mid - 0.5) * 0.42, y = cy + (n1(cx * 1.6 + 77, cy * 1.6 + 41) - 0.5) * 0.42;
    px[0] = open[0]; px[1] = open[1]; px[2] = open[2];
    mix(speck, step(0.62, 0.95, big) * 0.35 + (fine > 0.88 ? 0.35 : 0));
    const yd = at(yard, x, y); if (yd > 0.4) mix(C.yard, step(0.44, 0.56, yd) * 0.85);
    const wd = at(wood, x, y); if (wd > 0.3) mix(C.leaf, step(0.3, 0.7, wd) * 0.38);
    const rd = at(road, x, y); if (rd > 0.35) mix(C.road, step(0.38, 0.55, rd) * 0.9);
    const hl = at(hill, x, y);
    if (hl > 0.3) { // a rise: lit on its upper left, shaded on its lower right, with a few contour lines
      const slope = at(hill, x - 0.35, y - 0.35) - at(hill, x + 0.35, y + 0.35);
      mix(C.hill, step(0.4, 0.55, hl)); mix(slope < 0 ? C.hillE : [30, 26, 24], step(0.34, 0.5, hl) * Math.min(0.55, Math.abs(slope) * 0.75));
      if (Math.abs(((hl * 3 + mid * 0.6) % 1) - 0.5) < 0.05) mix(C.hillE, 0.3 * step(0.5, 0.6, hl));
    }
    const wt = at(wet, x, y);
    if (wt > 0.34) {
      mix([255, 255, 255], step(0.34, 0.46, wt) * 0.12); // damp edge
      if (wt > 0.45) { mix(C.waterE, step(0.45, 0.5, wt)); mix(C.water, step(0.52, 0.66, wt)); if (Math.abs(n1(cx * 1.1, cy * 3.4) - 0.5) < 0.035) mix(C.waterE, 0.32); const fd = at(ford, x, y); if (fd > 0.3) mix(C.ford, step(0.35, 0.6, fd) * 0.85); }
    }
    const shade = 0.93 + fine * 0.07 + (mid - 0.5) * 0.09, k = (j * w + i) * 4;
    D[k] = px[0] * shade; D[k + 1] = px[1] * shade; D[k + 2] = px[2] * shade; D[k + 3] = 255;
  }
  g.putImageData(img, 0, 0);
  return cv;
}
