// Typing a name with a controller. The browser's own box (window.prompt) does nothing on a claude.ai page, and Edge on an
// Xbox only brings its keyboard up for a text box, so this is the game's own: letters to pick from. A keyboard types straight in.
import { Container, Graphics, Text } from "pixi.js";
import type { Game } from "./game";
import type { Scene } from "./scene";
import { say } from "./device";
import { sfx } from "../audio/music";

const KEYS = [..."ABCDEFGHIJKLMNOPQRSTUVWXYZ-'", "Space", "Rub out", "Done"], COLS = 7;
const font = "Georgia, serif";

export class NameScene implements Scene {
  readonly id = "name";
  readonly view = new Container();
  private back = new Graphics();
  private title: Text;
  private shown = new Text({ text: "", style: { fontFamily: font, fontWeight: "bold", fontSize: 40, fill: "#ffd451" } });
  private hint = new Text({ text: "", style: { fontFamily: font, fontSize: 17, fill: "#fff4dc", align: "center" } });
  private keys = KEYS.map((k) => { const t = new Text({ text: k, style: { fontFamily: font, fontWeight: "bold", fontSize: 26, fill: "#fff4dc" } }); t.anchor.set(0.5); return t; });
  private at = 0;
  private name = "";
  private game!: Game;
  private w = 0; private h = 0;
  /** `done` gets the name, or "" if it was left alone. */
  constructor(what: string, private done: (name: string) => void, private max = 14) {
    this.title = new Text({ text: what, style: { fontFamily: font, fontSize: 24, fill: "#fff4dc" } });
    for (const t of [this.title, this.shown, this.hint]) t.anchor.set(0.5);
    this.view.addChild(this.back, this.title, this.shown, this.hint, ...this.keys);
    this.view.eventMode = "static";
    this.keys.forEach((t, i) => { t.eventMode = "static"; t.cursor = "pointer"; t.on("pointertap", () => { this.at = i; this.pick(); }); });
  }

  enter(game: Game): void { this.game = game; window.addEventListener("keydown", this.typed, true); }
  exit(): void { window.removeEventListener("keydown", this.typed, true); }
  resize(w: number, h: number): void { this.w = w; this.h = h; this.draw(); }

  /** A real keyboard: letters go into the name instead of being the game's keys. */
  private typed = (e: KeyboardEvent): void => {
    if (/^[A-Za-z0-9' -]$/.test(e.key)) this.add(e.key);
    else if (e.key === "Backspace") this.rub();
    else if (e.key === "Enter") this.finish(this.name);
    else return;
    e.preventDefault(); e.stopImmediatePropagation();
  };
  private add(c: string): void { if (this.name.length < this.max && (c !== " " || (this.name && !this.name.endsWith(" ")))) { this.name += this.name && !/[ -]$/.test(this.name) ? c.toLowerCase() : c.toUpperCase(); sfx.bump(); } this.draw(); }
  private rub(): void { this.name = this.name.slice(0, -1); this.draw(); }
  private pick(): void { const k = KEYS[this.at]; if (k === "Done") this.finish(this.name); else if (k === "Rub out") this.rub(); else this.add(k === "Space" ? " " : k); }
  private finish(name: string): void { if (this.game.scenes.top !== this) return; this.game.scenes.pop(); this.done(name.trim()); }

  update(): void {
    const inp = this.game.input, n = KEYS.length, last = this.at;
    if (inp.wasPressed("right")) this.at = (this.at + 1) % n;
    if (inp.wasPressed("left")) this.at = (this.at + n - 1) % n;
    if (inp.wasPressed("down")) this.at = this.at + COLS < n ? this.at + COLS : this.at >= n - 3 ? this.at % COLS : n - 1; // from the last letters down to Done
    if (inp.wasPressed("up")) this.at = this.at >= COLS ? this.at - COLS : n - 1;
    if (last !== this.at) this.draw();
    if (inp.wasPressed("confirm")) return this.pick();
    if (inp.wasPressed("cancel")) { if (this.name) this.rub(); else this.finish(""); return; }
    if (inp.wasPressed("menu")) this.finish(this.name);
  }

  private draw(): void {
    const { w, h } = this, cw = Math.min(78, (w * 0.86) / COLS), ch = Math.min(56, h * 0.09), x0 = w / 2 - cw * COLS / 2, y0 = h * 0.38;
    this.back.clear().rect(0, 0, w, h).fill({ color: 0x140f0a, alpha: 0.93 });
    this.title.position.set(w / 2, h * 0.14); this.title.scale.set(Math.min(1, w * 0.9 / Math.max(1, this.title.width / this.title.scale.x)));
    this.shown.text = this.name ? `${this.name}_` : "_"; this.shown.position.set(w / 2, h * 0.25);
    this.keys.forEach((t, i) => {
      const wide = i >= 28, on = i === this.at, k = i - 28; // the last row: Space, Rub out, Done
      const kw = wide ? cw * COLS / 3 : cw, x = wide ? x0 + kw * k : x0 + cw * (i % COLS), y = y0 + ch * Math.floor(wide ? 4 : i / COLS);
      this.back.roundRect(x + 3, y + 3, kw - 6, ch - 6, 8).fill(on ? 0xf0c060 : 0x3a2c1c);
      t.style.fill = on ? "#2a1a08" : "#fff4dc"; t.position.set(x + kw / 2, y + ch / 2);
    });
    this.hint.text = say("Type a name, then press Enter.", "Tap the letters, then Done.", "A: pick a letter     B: rub out     Menu, or Done: finish"); this.hint.position.set(w / 2, y0 + ch * 5 + 30);
  }
}
