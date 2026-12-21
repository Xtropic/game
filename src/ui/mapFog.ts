// Lee's map of Haloria in sections (Mathew 2026-12-21: "the world map should be cut up into sections and you can only
// see those sections when you have access to them"). Each land is a section: every point of the map belongs to the
// nearest land's centre, and a land Lee can't reach yet is drawn over with fog. Used by the notebook's Map page and the
// ledger's Kingdom page.
import { Texture } from "pixi.js";
import type { Flags } from "../story/story";

/** Each land's centre on public-godlee/map/haloria.webp (share of width, height) and the story stage it opens at. */
export const SECTIONS: { id: string; at: [number, number]; from: number }[] = [
  { id: "puddlebrook", at: [0.26, 0.66], from: 0 }, // Greyford is in this land too
  { id: "cloudspire", at: [0.3, 0.42], from: 20 },
  { id: "lighthouse", at: [0.17, 0.25], from: 30 },
  { id: "clanghammer", at: [0.48, 0.42], from: 34 },
  { id: "tidewhistle", at: [0.45, 0.82], from: 40 },
  { id: "emberglen", at: [0.76, 0.6], from: 50 },
  { id: "sunmarch", at: [0.64, 0.8], from: 60 },
  { id: "frostmoor", at: [0.52, 0.2], from: 64 },
  { id: "gloam", at: [0.86, 0.3], from: 90 },
];
const stageNum = (f: Flags): number => Number(String(f.stage ?? "").slice(1)) || 0;

/** The section a point of the map (shares of width and height) belongs to. */
export function sectionAt(x: number, y: number): string {
  let best = SECTIONS[0], d = Infinity;
  for (const s of SECTIONS) { const dx = (x - s.at[0]) * 1.41, dy = y - s.at[1], e = dx * dx + dy * dy; if (e < d) { d = e; best = s; } } // the map is 1.41 times wider than tall
  return best.id;
}
export const sectionOpen = (f: Flags, id: string): boolean => stageNum(f) >= (SECTIONS.find((s) => s.id === id)?.from ?? 0);
/** Whether Lee can see this point of the map yet. */
export const mapSeen = (f: Flags, x: number, y: number): boolean => sectionOpen(f, sectionAt(x, y));

let cache: { key: string; tex: Texture } | undefined;
/** Fog over the sections Lee can't reach yet, sized to lie over the whole map (undefined once all is open). */
export function fogTexture(f: Flags): Texture | undefined {
  const open = SECTIONS.filter((s) => sectionOpen(f, s.id)).map((s) => s.id), key = open.join();
  if (open.length === SECTIONS.length) return undefined;
  if (cache?.key === key) return cache.tex;
  const W = 360, H = 255, mask = document.createElement("canvas"); mask.width = W; mask.height = H;
  const m = mask.getContext("2d")!, img = m.createImageData(W, H);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const u = x / W, v = y / H, title = u > 0.06 && u < 0.32 && v > 0.08 && v < 0.23, frame = u < 0.03 || u > 0.97 || v < 0.04 || v > 0.96;
    // the edge wanders like a cloud bank instead of running dead straight between two lands
    const wu = u + 0.022 * Math.sin(v * 31 + 1.3) + 0.012 * Math.sin(v * 73 + u * 19), wv = v + 0.028 * Math.sin(u * 27 + 0.4) + 0.014 * Math.sin(u * 61 + v * 23);
    if (title || frame || open.includes(sectionAt(wu, wv))) continue;
    const i = (y * W + x) * 4; const n = Math.round(7 * Math.sin(u * 17 + 2 * Math.sin(v * 11)) + 5 * Math.sin(v * 23 + 3 * Math.sin(u * 9))); img.data[i] = 60 + n; img.data[i + 1] = 50 + n; img.data[i + 2] = 38 + n; img.data[i + 3] = 255; // solid, so no name shows through (round 6 audit)
  }
  m.putImageData(img, 0, 0);
  const out = document.createElement("canvas"); out.width = W * 2; out.height = H * 2; const o = out.getContext("2d")!;
  o.filter = "blur(9px)"; o.drawImage(mask, 0, 0, out.width, out.height); o.filter = "none"; o.drawImage(mask, 0, 0, out.width, out.height); // soft cloudy edges, with a solid middle so nothing reads through
  cache?.tex.destroy(true); cache = { key, tex: Texture.from(out) };
  return cache.tex;
}
