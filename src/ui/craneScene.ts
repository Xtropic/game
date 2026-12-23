// God Lee: driving Big Marigold, the crane in Clanghammer's Hammer Yards. A crane is a see-saw: load x distance on the long arm must match
// weight x distance on the short one. Three lifts: learn it, a heavier load, then carry the great wheel out along the arm and keep her level.
import { sfx } from "../audio/music";
import { keyFor } from "../core/input";
import { MiniScene } from "./miniScenes";

interface Lift { load: number; from: number; to: number; say: string; look: "crate" | "wheel" | "pipes" }
/** The iron weight pulls 4 at the very end of the short arm; a load pulls its own number for each unit of distance along the long one. */
export const WEIGHT = 4, LEVEL = 0.34, TIPS = 1.7;
export const LIFTS: Lift[] = [
  { load: 1, from: 1, to: 1, look: "crate", say: "A crate to start with. Slide the iron weight along the short arm until the needle's in the green, and hold it there." },
  { load: 2, from: 1, to: 1, look: "pipes", say: "These pipes are twice as heavy! So where does the weight have to go now?" },
  { load: 2, from: 0.7, to: 1.6, look: "wheel", say: "The great wheel! Send it out along the arm. The further out it goes, the harder it pulls. Keep her level!" },
];
/** Which way she leans: above 0 her nose goes down. */
export const lean = (load: number, out: number, back: number): number => load * out - WEIGHT * back;

export class CraneScene extends MiniScene {
  readonly id = "mini-crane";
  private n = 0; private back = 0.05; private out = 1; private high = 0; private tilt = 0; private over = 0; private oops = 0; private t = 0;
  constructor(onDone: (won: boolean) => void) { super(0, (r) => onDone(r > 0)); }
  update(dt: number): void {
    if (this.gone) return;
    this.t += dt; const L = LIFTS[this.n], inp = this.inp;
    if (inp.wasPressed("cancel")) { this.finish(0); return; }
    if (this.phase === "intro") { if (this.ok()) { this.phase = "play"; this.start(0); sfx.pickup(); } }
    else if (this.phase === "won") { this.over += dt; if (this.over > 0.6 && this.ok()) { if (this.n + 1 < LIFTS.length) { this.start(this.n + 1); this.phase = "play"; } else { this.finish(1); return; } } }
    else {
      if (inp.isHeld("left")) this.back = Math.min(1, this.back + dt * 0.34);
      if (inp.isHeld("right")) this.back = Math.max(0, this.back - dt * 0.34);
      const pull = lean(L.load, this.out, this.back), level = Math.abs(pull) < LEVEL;
      if (L.from !== L.to && this.high >= 1) {
        if (inp.isHeld("up")) this.out = Math.min(L.to, this.out + dt * 0.2);
        if (inp.isHeld("down")) this.out = Math.max(L.from, this.out - dt * 0.2);
        // too far over for too long: down it comes, gently, and Lee has another go
        this.over = Math.abs(pull) > TIPS * 0.6 ? this.over + dt : 0; if (this.over > 1.6) { sfx.miss(); this.start(this.n); this.oops = 3; return; }
        if (level && this.out >= L.to - 0.001) { this.won(); }
      } else {
        this.high = Math.max(0, Math.min(1, this.high + dt * (level ? 0.6 : -0.9)));
        if (this.high >= 1 && L.from === L.to) this.won();
      }
      this.oops = Math.max(0, this.oops - dt);
    }
    const want = Math.max(-1, Math.min(1, lean(L.load, this.out, this.back) / TIPS)); this.tilt += (want - this.tilt) * Math.min(1, dt * 5);
    this.draw();
  }
  private start(n: number): void { this.n = n; this.out = LIFTS[n].from; this.high = 0; this.over = 0; if (n === 0) this.back = 0.05; }
  private won(): void { this.phase = "won"; this.over = 0; sfx.win(); }

  private draw(): void {
    this.dimAll(0); // the plates behind the words are drawn afresh each frame
    const { W, H } = this, g = this.g.clear(), u = Math.min(W / 16, H / 9), L = LIFTS[this.n], ink = 0x2a1a12;
    // evening over the gorge, the far cliffs, the yard
    for (let i = 0; i < 12; i++) g.rect(0, (H * 0.8 * i) / 12, W, H * 0.8 / 12 + 1).fill([0x4a6a8c, 0x54769a, 0x6284a4, 0x7492ac, 0x889fb2, 0x9cacb6, 0xb0b8b6, 0xc6c2b2, 0xd8caaa, 0xe4cea0, 0xead09a, 0xeed298][i]);
    for (const [k, c] of [[0, 0x8a93a0], [1, 0x6c7482]] as const) { const p = [0, H]; for (let i = 0; i <= 14; i++) p.push((W * i) / 14, H * (0.5 + k * 0.1) + Math.sin(i * 2.1 + k * 3) * H * 0.045 + (i % 3) * H * 0.02); p.push(W, H); g.poly(p).fill(c); }
    const floor = H * 0.84, cx = W * 0.42, top = H * 0.36;
    g.rect(0, floor, W, H).fill(0x7c726c); for (let i = 0; i < 22; i++) g.roundRect((i % 11) * W / 11 + (i > 10 ? W / 22 : 0) + 3, floor + 5 + (i > 10 ? H * 0.07 : 0), W / 11 - 6, H * 0.06, 6).fill(i % 3 ? 0x8a807a : 0x928780);
    // the shaft the great wheel goes down
    if (L.look === "wheel") { const hx = cx + L.to * u * 3.4; g.rect(hx - u * 1.3, floor - 5, u * 2.6, H - floor + 5).fill(0x241c20); for (const s of [-1, 1]) g.rect(hx + s * u * 1.3 - 5, floor - u * 0.4, 10, u * 0.5).fill(0xf2c440).stroke({ color: ink, width: 2 }); }
    // the tower
    const leg = (x0: number, x1: number, w: number, c = 0xd69a34) => { g.moveTo(cx + x0 * u, floor).lineTo(cx + x1 * u, top).stroke({ color: ink, width: w + 6 }); g.moveTo(cx + x0 * u, floor).lineTo(cx + x1 * u, top).stroke({ color: c, width: w }); };
    for (let i = 0; i < 6; i++) { const y0 = floor + ((top - floor) * i) / 6, y1 = floor + ((top - floor) * (i + 1)) / 6, a = (0.9 - i * 0.08) * u, b = (0.9 - (i + 1) * 0.08) * u; g.moveTo(cx - a, y0).lineTo(cx + b, y1).moveTo(cx + a, y0).lineTo(cx - b, y1).stroke({ color: 0xa87420, width: 5 }); }
    leg(-0.95, -0.4, 11); leg(0.95, 0.4, 11); g.roundRect(cx - u * 1.3, floor - 8, u * 2.6, 18, 5).fill(0x5a5e68).stroke({ color: ink, width: 3 });
    // the arm, leaning
    const a = this.tilt * 0.16, at = (d: number, h = 0): [number, number] => [cx + d * Math.cos(a) - h * Math.sin(-a), top + d * Math.sin(a) - h * Math.cos(a)];
    const beam = (d0: number, h0: number, d1: number, h1: number, w: number, c: number) => { g.moveTo(...at(d0, h0)).lineTo(...at(d1, h1)).stroke({ color: ink, width: w + 5 }); g.moveTo(...at(d0, h0)).lineTo(...at(d1, h1)).stroke({ color: c, width: w }); };
    beam(-u * 3.5, 0, 0, u * 1.3, 4, 0x6a6e78); beam(u * 5.9, 0, 0, u * 1.3, 4, 0x6a6e78); beam(0, 0, 0, u * 1.35, 9, 0xd69a34); beam(-u * 3.7, 0, u * 6.1, 0, 15, 0xe0a63c);
    for (let i = -7; i < 13; i++) g.circle(...at(i * u * 0.48), 2.5).fill(0x7a5418);
    // the driver's cab: Lee's hat and Hob's hat in the window
    const [kx, ky] = at(0, -u * 0.55); g.roundRect(kx - u * 0.75, ky - u * 0.4, u * 1.5, u * 1.0, 6).fill(0xa8483a).stroke({ color: ink, width: 4 }); g.roundRect(kx - u * 0.55, ky - u * 0.25, u * 1.1, u * 0.5, 4).fill(0xbfe0ea).stroke({ color: ink, width: 3 });
    g.circle(kx - u * 0.22, ky + u * 0.1, u * 0.14).fill(0xf2cda4); g.ellipse(kx - u * 0.22, ky - u * 0.02, u * 0.18, u * 0.08).fill(0x3a3430); g.circle(kx + u * 0.22, ky + u * 0.08, u * 0.16).fill(0xe8bd92); g.ellipse(kx + u * 0.22, ky - u * 0.05, u * 0.2, u * 0.09).fill(0x2a5a8a);
    // the iron weight on the short arm
    const [bx, by] = at(-(0.6 + this.back * 2.7) * u); g.roundRect(bx - u * 0.5, by - 4, u, u * 1.05, 7).fill(0x555b68).stroke({ color: ink, width: 4 }); g.roundRect(bx - u * 0.38, by + 6, u * 0.76, u * 0.16, 3).fill(0x7d8594); for (const [x, y] of [[-0.32, 0.38], [0.32, 0.38], [-0.32, 0.82], [0.32, 0.82]]) g.circle(bx + x * u, by + y * u, 3.5).fill(0xb8c0cc);
    // the rope and the load
    const [tx, ty] = at(this.out * 3.4 * u), rest = floor - u * 0.05, ly = Math.min(rest, rest - this.high * u * 1.35 + this.tilt * u * 0.3), sway = Math.sin(this.t * 1.7) * u * 0.05 * this.high, lx = tx + sway, down = this.phase === "won" && L.look === "wheel" ? Math.min(1, this.over * 0.7) * u * 2.6 : 0, r = u * (L.look === "wheel" ? 1.05 : 0.6);
    g.circle(tx, ty, u * 0.2).fill(0xf2c440).stroke({ color: ink, width: 3 }); g.moveTo(tx, ty).lineTo(lx, ly - r * 1.9 + down).stroke({ color: ink, width: 5 });
    if (L.look === "crate") { g.rect(lx - r, ly - r * 1.9, r * 2, r * 1.9).fill(0xc08a4a).stroke({ color: ink, width: 4 }); g.moveTo(lx - r, ly - r * 1.9).lineTo(lx + r, ly).moveTo(lx + r, ly - r * 1.9).lineTo(lx - r, ly).stroke({ color: 0x7a5024, width: 6 }); }
    else if (L.look === "pipes") for (const [x, y] of [[-0.62, 0.35], [0, 0.35], [0.62, 0.35], [-0.31, 0.95], [0.31, 0.95], [0, 1.55]]) g.circle(lx + x * r, ly - y * r, r * 0.34).fill(0xc4703e).stroke({ color: ink, width: 4 }).circle(lx + x * r, ly - y * r, r * 0.17).fill(0x3a241a);
    else { const wy = ly - r + down; if (wy - r < H) { g.circle(lx, wy, r).stroke({ color: ink, width: 17 }).circle(lx, wy, r).stroke({ color: 0xa8743e, width: 11 }); for (let i = 0; i < 8; i++) { const q = (i * Math.PI) / 4 + 0.2; g.moveTo(lx, wy).lineTo(lx + Math.cos(q) * r, wy + Math.sin(q) * r).stroke({ color: 0x8a5c30, width: 6 }); g.rect(lx + Math.cos(q) * r * 1.12 - 5, wy + Math.sin(q) * r * 1.12 - 5, 10, 10).fill(0xc08a4a).stroke({ color: ink, width: 2 }); } g.circle(lx, wy, r * 0.2).fill(0x555b68).stroke({ color: ink, width: 3 }); } if (down) g.rect(lx - u * 1.3, H - 1, u * 2.6, 1).fill(0x241c20); }
    // the dial
    const dx = W * 0.115, dy = H * 0.6, R = u * 1.2, ang = (v: number) => -Math.PI / 2 + v * 1.15; const green = LEVEL / TIPS;
    g.circle(dx, dy, R + 7).fill(0xcaa048).stroke({ color: ink, width: 4 }).circle(dx, dy, R).fill(0xf6f0de);
    for (const [v0, v1, c] of [[-1, -green, 0xd8604a], [-green, green, 0x5aa84c], [green, 1, 0xd8604a]] as const) g.moveTo(dx + Math.cos(ang(v0)) * R * 0.8, dy + Math.sin(ang(v0)) * R * 0.8).arc(dx, dy, R * 0.8, ang(v0), ang(v1)).stroke({ color: c, width: R * 0.24 });
    g.moveTo(dx, dy).lineTo(dx + Math.cos(ang(this.tilt)) * R * 0.86, dy + Math.sin(ang(this.tilt)) * R * 0.86).stroke({ color: 0x2a2a30, width: 6 }); g.circle(dx, dy, 7).fill(0x2a2a30);
    const lr = `${keyFor("left")} / ${keyFor("right")}: slide the iron weight`;
    if (this.phase === "intro") { g.rect(0, 0, W, H).fill({ color: 0, alpha: 0.62 }); this.hud.text = `BIG MARIGOLD\n\nA crane is a see-saw. The load pulls her nose down. The iron weight pulls her back up. The further along the arm a thing is, the harder it pulls.\n\n${this.press()} to start · ${keyFor("cancel")} to leave`; this.foot.text = ""; this.place(); this.hud.y = H * 0.24; this.dimAll(0); this.plate(this.hud); return; }
    this.foot.text = this.phase === "won" ? "" : L.from !== L.to && this.high >= 1 ? `${lr}   ·   ${keyFor("up")} / ${keyFor("down")}: send the wheel out, or bring it back` : `${lr}   ·   ${keyFor("cancel")}: leave`;
    this.hud.text = this.phase === "won" ? `${["Up she goes! That's the way.", "Twice the load, so twice as far back. You've GOT it!", "Down the shaft, as smooth as butter! The whole Yard is cheering."][this.n]}\n${this.press()}` : this.oops > 0 ? "Whoa! Down we come. No harm done. When the wheel goes out a bit, the weight goes back a bit." : `Hob: ${L.say}`;
    this.place();
  }
}
