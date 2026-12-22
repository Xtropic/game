// Naming a critter with a controller, a finger or a keyboard: a pad of letters on the screen. (It used to open the
// browser's own text box, which leaves the game and can't be relied on with an Xbox controller.)
import { Container, Graphics, Text } from "pixi.js";
import { keyFor, type Input } from "../core/input";
import { device } from "../core/device";
import { sfx } from "../audio/music";

export const NAME_MOST = 14;
const COLS = 7, KEYS = [..."ABCDEFGHIJKLMNOPQRSTUVWXYZ'-", "Space", "Delete", "Done"]; // four rows of seven, then the three wide keys
const WIDE = KEYS.length - 3;
/** The next name after a key: capitals at the start of each word, never two gaps in a row. */
export function typeKey(name: string, key: string): string {
  if (key === "Delete") return name.slice(0, -1);
  if (name.length >= NAME_MOST) return name;
  const gap = !name || /[ '-]$/.test(name);
  if (key === "Space" || key === "'" || key === "-") return gap ? name : name + (key === "Space" ? " " : key);
  return name + (!name || /[ -]$/.test(name) ? key.toUpperCase() : key.toLowerCase());
}
/** Where a direction moves the cursor; the three wide keys sit under the letters. */
export function moveKey(i: number, dir: "up" | "down" | "left" | "right"): number {
  if (i >= WIDE) { // Space, Delete, Done
    const w = i - WIDE;
    return dir === "left" ? WIDE + (w + 2) % 3 : dir === "right" ? WIDE + (w + 1) % 3 : (dir === "up" ? WIDE - COLS : 0) + [1, 3, 5][w];
  }
  const row = Math.floor(i / COLS), col = i % COLS;
  if (dir === "left") return row * COLS + (col + COLS - 1) % COLS;
  if (dir === "right") return row * COLS + (col + 1) % COLS;
  const r = row + (dir === "up" ? -1 : 1);
  return r < 0 || r * COLS >= WIDE ? WIDE + (col < 2 ? 0 : col < 5 ? 1 : 2) : r * COLS + col;
}

export class NamePanel {
  readonly view = new Container();
  open = false;
  private name = ""; private who = ""; private i = 0; private w = 800; private h = 600;
  private done: (name: string) => void = () => {};
  constructor() { this.view.visible = false; }

  /** `done` gets the name typed, or "" if Lee backed out. */
  show(who: string, w: number, h: number, done: (name: string) => void): void {
    this.who = who; this.name = ""; this.i = 0; this.w = w; this.h = h; this.done = done; this.open = true; this.view.visible = true;
    window.addEventListener("keydown", this.typed, true); sfx.bump(); this.draw();
  }
  private close(name: string): void {
    this.open = false; this.view.visible = false; this.view.removeChildren().forEach((c) => c.destroy({ children: true }));
    window.removeEventListener("keydown", this.typed, true); this.done(name.trim());
  }
  resize(w: number, h: number): void { this.w = w; this.h = h; if (this.open) this.draw(); }
  /** A real keyboard types straight in (and the letter keys don't set off the game's own shortcuts). */
  private typed = (e: KeyboardEvent): void => {
    const key = e.key === "Backspace" ? "Delete" : e.key === " " ? "Space" : /^[a-z'-]$/i.test(e.key) && !e.ctrlKey && !e.metaKey && !e.altKey ? e.key : "";
    if (!key) return;
    e.preventDefault(); e.stopImmediatePropagation(); this.name = typeKey(this.name, key); this.i = KEYS.length - 1; this.draw(); // Enter then means Done
  };
  private press(i: number): void {
    this.i = i; sfx.bump();
    if (KEYS[i] === "Done") { if (this.name.trim()) this.close(this.name); return; }
    this.name = typeKey(this.name, KEYS[i]); this.draw();
  }
  update(inp: Input): boolean {
    if (!this.open) return false;
    for (const d of ["up", "down", "left", "right"] as const) if (inp.wasPressed(d)) { this.i = moveKey(this.i, d); this.draw(); }
    if (inp.wasPressed("cancel")) { if (this.name) { this.name = typeKey(this.name, "Delete"); this.draw(); } else this.close(""); }
    else if (inp.wasPressed("confirm")) this.press(this.i);
    else if (inp.wasPressed("menu") && this.name.trim()) this.close(this.name);
    return this.open;
  }

  private text(s: string, x: number, y: number, size: number, fill: string, bold = false): Text {
    const t = new Text({ text: s, style: { fontFamily: "Georgia, serif", fontSize: size, fill, fontWeight: bold ? "bold" : "normal", align: "center", wordWrap: true, wordWrapWidth: this.w - 40 } });
    t.anchor.set(0.5, 0.5); t.x = Math.round(x); t.y = Math.round(y); t.eventMode = "none"; this.view.addChild(t); return t;
  }
  private draw(): void {
    this.view.removeChildren().forEach((c) => c.destroy({ children: true }));
    const { w, h } = this, W = Math.min(620, w - 16), key = Math.min(64, (W - 40) / COLS, (h - 180) / 5), H = key * 5 + 170, x0 = (w - W) / 2, y0 = Math.max(4, (h - H) / 2), cx = w / 2;
    const dim = new Graphics().rect(0, 0, w, h).fill({ color: 0, alpha: 0.6 }); dim.eventMode = "static"; this.view.addChild(dim);
    this.view.addChild(new Graphics().roundRect(x0, y0, W, H, 12).fill({ color: 0x14100c, alpha: 0.97 }).stroke({ color: 0xe0c070, width: 2 }));
    this.text(`What will Lee call the new ${this.who}?`, cx, y0 + 26, Math.min(22, W / 24), "#fff4dc", true);
    this.view.addChild(new Graphics().roundRect(cx - W * 0.35, y0 + 48, W * 0.7, 44, 8).fill(0x2a2016).stroke({ color: 0x8a7040, width: 1 }));
    this.text(this.name ? `${this.name}${this.name.length < NAME_MOST ? "_" : ""}` : "_", cx, y0 + 70, 26, "#ffe39a", true);
    const gx = cx - (key * COLS) / 2, gy = y0 + 104;
    KEYS.forEach((k, i) => {
      const wide = i >= WIDE, bw = wide ? (key * COLS) / 3 : key, x = wide ? gx + (i - WIDE) * bw : gx + (i % COLS) * key, y = gy + (wide ? 4 : Math.floor(i / COLS)) * key, on = i === this.i, off = k === "Done" && !this.name.trim();
      const g = new Graphics().roundRect(x + 3, y + 3, bw - 6, key - 6, 7).fill(on ? 0x5a4420 : 0x241c14); if (on) g.stroke({ color: 0xffe39a, width: 3 });
      g.eventMode = "static"; g.cursor = "pointer"; g.on("pointertap", () => this.press(i)); this.view.addChild(g);
      this.text(k, x + bw / 2, y + key / 2, wide ? Math.min(20, key * 0.4) : Math.min(28, key * 0.5), off ? "#7a6e58" : on ? "#fff4dc" : "#e8dcc0", on);
    });
    this.text(device.taps ? "Tap the letters, then Done." : `${keyFor("confirm")}: pick   ·   ${keyFor("cancel")}: ${this.name ? "rub out" : "go back"}   ·   ${keyFor("menu")}: done`, cx, y0 + H - 22, 15, "#a89a80");
  }
}
