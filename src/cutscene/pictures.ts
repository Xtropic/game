// The paintings a cut scene draws with. Each is loaded once, one at a time (the place paintings are huge, and an Xbox
// has little memory), and only the piece that's drawn is kept, until the scene is over.
import { Image } from "../core/files";
import type { G } from "./kit";

type Made = { cv: HTMLCanvasElement | null; done: boolean };
const made = new Map<string, Made>();
const queue: { src: string; m: Made; cut: (im: HTMLImageElement) => HTMLCanvasElement }[] = [];
let busy = false, asking: Set<string> | null = null, last: HTMLImageElement | null = null;

function work(): void {
  const j = queue.shift(); if (!j) { busy = false; last = null; return; }
  busy = true;
  const finish = (im: HTMLImageElement | null): void => { if (im) { try { j.m.cv = j.cut(im); } catch { /* too big for this machine: the scene goes on without it */ } } j.m.done = true; last = im; work(); };
  if (last && last.getAttribute("src") === j.src) { finish(last); return; } // the same painting again, cut another way
  const im = new Image(); im.onload = () => finish(im); im.onerror = () => finish(null); im.src = j.src;
}
/** The piece of a picture kept under `key`, or null while it's on its way. */
export function keep(key: string, src: string, cut: (im: HTMLImageElement) => HTMLCanvasElement): HTMLCanvasElement | null {
  asking?.add(key);
  let m = made.get(key);
  if (!m) { m = { cv: null, done: false }; made.set(key, m); queue.push({ src, m, cut }); if (!busy) work(); }
  return m.cv;
}
/** Runs `draw` and says which pictures it asked for. */
export function picturesFor(draw: () => void): Set<string> { const was = asking, s = asking = new Set<string>(); try { draw(); } finally { asking = was; } return s; }
/** Are they all here (or known to be missing)? */
export const picturesHere = (keys: Set<string>): boolean => { for (const k of keys) if (made.get(k)?.done === false) return false; return true; };
/** Lets the pictures go, once a scene is over. */
export function dropPictures(): void { made.clear(); queue.length = 0; }
export function canvas(w: number, h: number, filter: string, draw: (c: G) => void): HTMLCanvasElement {
  const cv = document.createElement("canvas"); cv.width = Math.round(w); cv.height = Math.round(h);
  const c = cv.getContext("2d", { willReadFrequently: true })! /* kept in ordinary memory: see core/steady.ts */; c.imageSmoothingQuality = "high"; c.filter = filter; draw(c); return cv;
}
