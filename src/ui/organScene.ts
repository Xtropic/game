// God Lee: Maestro Bombardo's steam organ in Clanghammer's Steam Market. He plays a few notes, Lee plays them back; then Lee may play what he likes.
// Four pipes on the four directions: the longer the pipe, the lower the note, which is true of every organ.
import { FUNNY, sfx } from "../audio/music";
import { keyFor } from "../core/input";
import { MiniScene } from "./miniScenes";

const KEYS = ["left", "down", "up", "right"] as const, NOTES = [261.63, 329.63, 392, 523.25], TALL = [1, 0.8, 0.667, 0.5], COL = [0xc4703e, 0xdaaa4a, 0x5f8a7e, 0xc85a4a];
/** His three tunes, each a note longer than the last. */
export const TUNES = [[0, 2, 1], [0, 1, 2, 3], [3, 2, 0, 1, 3]];

export class OrganScene extends MiniScene {
  readonly id = "mini-organ";
  private n = 0; private at = 0; private clock = 0; private lit = [0, 0, 0, 0]; private wrong = 0; private won = false; private t = 0;
  constructor(onDone: (won: boolean) => void) { super(0, (r) => onDone(r > 0)); }
  private sound(i: number): void { this.lit[i] = 0.42; FUNNY.pipe(NOTES[i]); }
  update(dt: number): void {
    if (this.gone) return;
    this.t += dt; this.clock += dt; this.lit = this.lit.map((v) => Math.max(0, v - dt)); const inp = this.inp, tune = TUNES[this.n];
    if (inp.wasPressed("cancel")) { this.finish(this.won ? 1 : 0); return; }
    const hit = KEYS.findIndex((k) => inp.wasPressed(k));
    if (this.phase === "intro") { if (this.ok()) { this.phase = "listen"; this.at = 0; this.clock = -0.4; } }
    else if (this.phase === "listen") { if (this.clock > 0.62) { this.clock = 0; if (this.at < tune.length) this.sound(tune[this.at++]); else { this.phase = "copy"; this.at = 0; } } }
    else if (this.phase === "copy" && hit >= 0) {
      this.sound(hit);
      if (hit === tune[this.at]) { if (++this.at === tune.length) { this.clock = 0; this.wrong = 0; this.phase = "good"; } }
      else { this.wrong++; this.clock = 0; this.phase = "oops"; }
    } else if ((this.phase === "good" || this.phase === "oops") && this.clock > 1.3) {
      this.at = 0; this.clock = -0.2;
      if (this.phase === "oops") this.phase = "listen"; else if (this.n + 1 < TUNES.length) { this.n++; this.phase = "listen"; } else { this.won = true; this.phase = "free"; sfx.win(); }
    } else if (this.phase === "free" && hit >= 0) this.sound(hit);
    this.draw();
  }
  private draw(): void {
    this.dimAll(0); // the plates behind the words are drawn afresh each frame
    const { W, H } = this, g = this.g.clear(), ink = 0x2a1a12, u = Math.min(W / 16, H / 9), base = H * 0.74;
    g.rect(0, 0, W, H).fill(0x4a3230); for (let y = 0; y < 14; y++) for (let x = -1; x < 16; x++) g.rect((x + (y % 2) / 2) * W / 15 + 2, y * H * 0.055 + 2, W / 15 - 4, H * 0.055 - 4).fill((x * 7 + y * 3) % 5 ? 0x6a443c : 0x74493f);
    g.rect(0, base, W, H).fill(0x7c6c60);
    for (let i = 0; i < 4; i++) {
      const x = W / 2 + (i - 1.5) * u * 1.9, h = TALL[i] * u * 4.1, on = this.lit[i] > 0, w = u * (0.62 + TALL[i] * 0.4), c = COL[i];
      if (on) g.roundRect(x - w / 2 - 14, base - u * 0.7 - h - 14, w + 28, h + 28, 16).fill({ color: 0xffe08a, alpha: 0.45 });
      g.roundRect(x - w / 2, base - u * 0.7 - h, w, h, 8).fill(c).stroke({ color: ink, width: 5 }); g.rect(x - w * 0.3, base - u * 0.7 - h + 8, w * 0.14, h - 16).fill({ color: 0xffffff, alpha: 0.35 });
      g.ellipse(x, base - u * 0.7 - h, w / 2, w * 0.18).fill(0x3a241a).stroke({ color: ink, width: 4 }); g.poly([x - w * 0.24, base - u * 1.35, x + w * 0.24, base - u * 1.35, x, base - u * 1.05]).fill(0x2a1a14);
      if (on) for (let k = 0; k < 3; k++) g.circle(x + Math.sin(this.t * 9 + k * 2) * u * 0.16, base - u * 0.75 - h - k * u * 0.3 - (0.42 - this.lit[i]) * u, u * (0.2 + k * 0.06)).fill({ color: 0xffffff, alpha: 0.65 - k * 0.17 });
      // the key under it, with an arrow to match the pad
      const ky = base + u * 0.42 + (on ? 5 : 0), a = [Math.PI, Math.PI / 2, -Math.PI / 2, 0][i], r = u * 0.24; g.roundRect(x - u * 0.55, ky - u * 0.36, u * 1.1, u * 0.72, 8).fill(on ? 0xfff2c4 : 0xf2ead8).stroke({ color: ink, width: 4 });
      g.poly([x + Math.cos(a) * r, ky + Math.sin(a) * r, x + Math.cos(a + 2.4) * r, ky + Math.sin(a + 2.4) * r, x + Math.cos(a - 2.4) * r, ky + Math.sin(a - 2.4) * r]).fill(c);
    }
    g.roundRect(W / 2 - u * 4.3, base - u * 0.72, u * 8.6, u * 0.72, 8).fill(0x8a3a30).stroke({ color: ink, width: 5 }); for (let i = 0; i < 9; i++) g.circle(W / 2 + (i - 4) * u * 0.9, base - u * 0.36, 5).fill(0xdaaa4a);
    if (this.phase === "copy" || this.phase === "good") TUNES[this.n].forEach((_, i) => g.circle(W / 2 + (i - (TUNES[this.n].length - 1) / 2) * 26, H * 0.17, 8).fill(i < this.at ? 0xf2c440 : 0x2a1a14).stroke({ color: 0xf2c440, width: 2 }));
    const leave = `${keyFor("cancel")}: leave`;
    if (this.phase === "intro") { g.rect(0, 0, W, H).fill({ color: 0, alpha: 0.6 }); this.hud.text = `THE STEAM ORGAN\n\nMaestro Bombardo plays a tune. Play it back to him!\nLong pipes sing low. Short pipes sing high.\n\n${this.press()} to start · ${keyFor("cancel")} to leave`; this.foot.text = ""; this.place(); this.hud.y = H * 0.24; this.dimAll(0); this.plate(this.hud); return; }
    this.foot.text = this.phase === "free" ? leave : `${KEYS.map((k) => keyFor(k)).join("  ")}: the four pipes   ·   ${leave}`;
    this.hud.text = this.phase === "listen" ? `Tune ${this.n + 1} of ${TUNES.length}. Listen...` : this.phase === "copy" ? "Now you!" : this.phase === "good" ? ["Bravo!", "BRAVISSIMO!", "He is weeping into his hat! It puts the hat out!"][this.n] : this.phase === "oops" ? (this.wrong > 1 ? "Watch which pipe lights up. Once more!" : "Ah! A new tune. But not THIS tune. Listen again!") : "The organ is yours! Play whatever you like.";
    this.place();
  }
}
