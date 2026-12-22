// Wind you can see, for an adventure place (tools/godlee/adventures.py: m.wind(...)): streaks that run along a lane while
// something is true, and the knitted blanket Lee hangs from when a wind carries him over a gap.
import { Container, Graphics } from "pixi.js";
import type { Box } from "./adventure";
import type { Cond } from "../story/story";

export interface MapWind { at: Box; dir: [number, number]; when?: Cond; /** Blankets, let go and flying: squares of knitting instead of streaks. */ wool?: boolean }
const T = 16, WOOL = [0xd8503c, 0xf2c24e, 0x3f8f8a, 0xf4ead2, 0x8a5aa8];

export class Winds {
  readonly view = new Container();
  private g = new Graphics(); private sail = new Graphics(); private on: MapWind[] = []; private key = "";
  private streaks: { w: MapWind; across: number; off: number; speed: number; len: number; leaf: boolean }[] = [];
  constructor() { this.view.addChild(this.g, this.sail); }

  /** Shows these winds. True if one has just started or stopped (not when Lee has only just walked in). */
  show(on: MapWind[], fresh: boolean): boolean {
    const key = on.map((w) => w.at.join() + w.dir.join()).join(";"); if (key === this.key) return false;
    this.key = key; this.on = on; this.streaks = [];
    for (const w of this.on) {
      const wide = w.dir[0] ? w.at[3] - w.at[1] + 1 : w.at[2] - w.at[0] + 1, long = w.dir[0] ? w.at[2] - w.at[0] + 1 : w.at[3] - w.at[1] + 1, n = Math.min(60, Math.max(5, Math.round(wide * long * 0.7)));
      for (let i = 0; i < n; i++) this.streaks.push({ w, across: ((i * 0.618) % 1) * wide, off: (i * 0.377) % 1, speed: (7 + (i % 5)) / (long + 2), len: 0.7 + (i % 4) * 0.35, leaf: i % 9 === 4 });
    }
    return !fresh;
  }

  update(t: number, seen: { x: number; y: number; w: number; h: number }): void {
    const g = this.g; g.clear();
    for (const s of this.streaks) {
      const { at, dir } = s.w, long = dir[0] ? at[2] - at[0] + 1 : at[3] - at[1] + 1, k = (s.off + t * s.speed) % 1, p = k * long, sway = 0.12 * Math.sin(t * 3 + s.off * 20 + p);
      const start = dir[0] > 0 ? at[0] : dir[0] < 0 ? at[2] + 1 : dir[1] > 0 ? at[1] : at[3] + 1, along = start + (dir[0] + dir[1]) * p, a = (dir[0] ? at[1] : at[0]) + s.across + sway;
      const x = (dir[0] ? along : a) * T, y = (dir[0] ? a : along) * T; if (x < seen.x - 20 || y < seen.y - 20 || x > seen.x + seen.w + 20 || y > seen.y + seen.h + 20) continue;
      const fade = Math.min(1, k * 5, (1 - k) * 5), back = Math.min(p, s.len * 1.6) * T, bx = x - dir[0] * back, by = y - dir[1] * back;
      if (s.w.wool) { const r = t * (1.4 + s.off) + s.off * 9, z = 7 + s.len * 3, c = Math.cos(r) * z, d = Math.sin(r) * z, f = 0.55 + 0.45 * Math.sin(t * 5 + s.off * 30); g.poly([x + c, y + d * f, x - d, y + c * f, x - c, y - d * f, x + d, y - c * f]).fill({ color: WOOL[(s.across * 7 + s.off * 50) % 5 | 0], alpha: fade }).stroke({ color: 0xfff4dc, width: 1, alpha: fade }); continue; }
      if (s.leaf) { const r = t * 6 + s.off * 9; g.poly([x + Math.cos(r) * 2.4, y + Math.sin(r) * 2.4, x + Math.cos(r + 2) * 1.3, y + Math.sin(r + 2) * 1.3, x - Math.cos(r) * 2.4, y - Math.sin(r) * 2.4, x + Math.cos(r - 2) * 1.3, y + Math.sin(r - 2) * 1.3]).fill({ color: 0x9cc05a, alpha: fade }); continue; }
      const mx = (x + bx) / 2 + (dir[1] ? sway * 14 : 0), my = (y + by) / 2 + (dir[0] ? sway * 14 : 0);
      g.moveTo(bx, by + 0.7).quadraticCurveTo(mx, my + 0.7, x, y + 0.7).stroke({ color: 0x4a7fb0, width: 1.5, alpha: 0.4 * fade, cap: "round" }); // a blue edge, so it shows on pale ground too
      g.moveTo(bx, by).quadraticCurveTo(mx, my, x, y).stroke({ color: 0xffffff, width: 1.4, alpha: 0.9 * fade, cap: "round" });
    }
  }

  /** The Flapper over Lee's head while the wind has him (x, y: the top of his head); nothing once he's down. */
  carry(at: { x: number; y: number } | null, t: number): void {
    const s = this.sail; s.clear(); if (!at) return;
    const { x, y } = at, w = 17 + Math.sin(t * 9) * 1.2, h = 11 + Math.sin(t * 11 + 1), top = y - 15;
    for (const dx of [-w, -w / 3, w / 3, w]) s.moveTo(x + dx, top + 3).lineTo(x + Math.sign(dx) * 3, y + 6).stroke({ color: 0x4a3222, width: 0.6 });
    for (let i = 0; i < 5; i++) { const a = -1 + (i * 2) / 5, b = a + 0.4, up = (q: number) => top + 3 - h * Math.sqrt(Math.max(0, 1 - q * q)); s.poly([x + a * w, top + 4, x + a * w, up(a), x + ((a + b) / 2) * w, up((a + b) / 2), x + b * w, up(b), x + b * w, top + 4]).fill(WOOL[i]).stroke({ color: 0x3a2618, width: 0.7 }); }
  }
}
