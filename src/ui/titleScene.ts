// God Lee's title screen: the painted village behind, Lee and Charlee, the name in gold, and Continue / New Game.
// New Game over an old save asks first. Automated tests skip it (navigator.webdriver) unless the URL has ?title.
import { Assets, Container, Graphics, Rectangle, Sprite, Text, Texture } from "pixi.js";
import type { Game } from "../core/game";
import type { Scene } from "../core/scene";
import { sfx } from "../audio/music";
import { device } from "../core/device";
import { keyFor, markPad, padState } from "../core/input";
import { settings } from "../core/settings";
import { ReadCodes } from "./handoverScene";

export const titleWanted = (): boolean => !navigator.webdriver || location.search.includes("title");

export class TitleScene implements Scene {
  readonly id = "title";
  readonly music = "home";
  readonly view = new Container();
  private bg = new Sprite();
  private shade = new Graphics();
  /** Covers whatever is underneath (the town's HUD) until the painting arrives. */
  private back = new Graphics();
  /** One smooth dark gradient behind the words (left), fading to nothing by 65% across. */
  private grad = new Sprite(TitleScene.gradTex());
  private static gradTex(): Texture { const c = document.createElement("canvas"); c.width = 256; c.height = 2; const x = c.getContext("2d")!; const g = x.createLinearGradient(0, 0, 256, 0); g.addColorStop(0, "rgba(10,6,20,0.62)"); g.addColorStop(0.55, "rgba(10,6,20,0.3)"); g.addColorStop(1, "rgba(10,6,20,0)"); x.fillStyle = g; x.fillRect(0, 0, 256, 2); return Texture.from(c); }
  private lee = new Sprite();
  private dog = new Sprite();
  private title = new Text({ text: "GOD LEE", style: { fontFamily: "Georgia, serif", fontWeight: "bold", fontSize: 120, fill: "#ffd451", stroke: { color: "#5a2a00", width: 10 }, dropShadow: { color: "#000000", distance: 6, blur: 10, alpha: 0.7 }, letterSpacing: 8 } });
  /** The drawn title (tools/godlee/title.mjs); the plain words above stand in only if it can't be loaded. */
  private logo = new Sprite();
  private sub = new Text({ text: "The darker it gets, the brighter he shines.", style: { fontFamily: "Georgia, serif", fontStyle: "italic", fontSize: 28, fill: "#fff4dc", dropShadow: { color: "#000000", distance: 2, blur: 4, alpha: 0.9 } } });
  private items: Text[] = [];
  private hint = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontSize: 22, fill: "#fff4dc", dropShadow: { color: "#000000", distance: 1, blur: 3, alpha: 0.9 } } });
  private game!: Game;
  private i = 0;
  private confirming = false;
  /** New games ask Lee how hard he wants the fights (Mathew 2026-12-20): Story or Normal. */
  private picking: (() => void) | null = null;
  private pick = 1;
  private t = 0;
  private well = new Sprite();
  private W = 1280; private H = 720;
  private options: { label: string; act: () => void }[];

  constructor(hasSave: boolean, private onContinue: () => void, private onNew: () => void) {
    this.options = hasSave
      ? [{ label: "Continue", act: () => this.go(this.onContinue) }, { label: "New Game", act: () => { this.confirming = true; this.draw(); } }]
      : [{ label: "New Game", act: () => this.askLevel(this.onContinue) }];
    if (device.touch && !device.tv) this.options.push({ label: "Bring my Xbox game", act: () => { sfx.bump(); this.game.scenes.push(new ReadCodes(hasSave)); } });
  }

  enter(game: Game): void {
    this.game = game;
    this.view.addChild(this.back, this.bg, this.well, this.shade, this.grad, this.lee, this.dog, this.title, this.logo, this.sub, this.hint);
    for (let k = 0; k < 3; k++) { const t = new Text({ text: "", style: { fontFamily: "Georgia, serif", fontWeight: "bold", fontSize: 40, fill: "#fff4dc", stroke: { color: "#2a1400", width: 6 } } }); t.eventMode = "static"; t.cursor = "pointer"; t.on("pointertap", () => this.tap(k)); this.items.push(t); this.view.addChild(t); }
    this.hint.eventMode = "static"; this.hint.on("pointertap", () => { if (this.picking && !this.gone) { this.picking = null; sfx.bump(); this.draw(); } });
    const load = (url: string, s: Sprite) => Assets.load<Texture>(url).then((tx) => { s.texture = tx; this.layout(); }).catch(() => { /* art is optional */ });
    this.title.visible = false;
    void load("painted/title.webp", this.logo).then(() => { this.title.visible = this.logo.texture.width <= 1; });
    void load("painted/puddlebrook/ground.webp", this.bg); void load("painted/puddlebrook/well.webp", this.well);
    void load("battle/godlee.webp", this.lee);
    void load("battle/ash.webp", this.dog);
    this.layout();
  }
  exit(): void { this.game.atTitle = false;}
  resize(w: number, h: number): void { this.W = w; this.H = h; this.layout(); }

  private gone = false;
  private go(fn: () => void): void { if (this.gone) return; this.gone = true; sfx.quest(); if (this.game.scenes.top === this) this.game.scenes.pop(); setTimeout(fn, 0); }

  private askLevel(fn: () => void): void { this.confirming = false; this.picking = fn; this.pick = settings.get("difficulty"); sfx.bump(); this.draw(); }

  /** A finger (or the mouse) on a line chooses that line. */
  private tap(k: number): void {
    if (this.gone || this.game.scenes.top !== this) return;
    if (this.picking) { this.pick = k; settings.set("difficulty", k); this.go(this.picking); return; }
    if (this.confirming) { if (k === 0) this.askLevel(this.onNew); else { this.confirming = false; sfx.bump(); this.draw(); } return; }
    if (!this.options[k]) return;
    this.i = k; this.options[k].act(); if (!this.gone) this.draw();
  }

  update(dt: number): void {
    if (!padState.used && typeof navigator !== "undefined" && [...(navigator.getGamepads?.() ?? [])].some((g) => !!g)) markPad();
    this.t += dt;
    const inp = this.game.input;
    if (this.picking) {
      if (inp.wasPressed("up") || inp.wasPressed("left")) { this.pick = (this.pick + 2) % 3; sfx.bump(); }
      if (inp.wasPressed("down") || inp.wasPressed("right")) { this.pick = (this.pick + 1) % 3; sfx.bump(); }
      if (inp.wasPressed("confirm")) { settings.set("difficulty", this.pick); this.go(this.picking); return; }
      if (inp.wasPressed("cancel")) { this.picking = null; sfx.bump(); }
    } else if (this.confirming) {
      if (inp.wasPressed("confirm")) { this.askLevel(this.onNew); return; }
      if (inp.wasPressed("cancel")) { this.confirming = false; sfx.bump(); }
    } else {
      if (inp.wasPressed("up") || inp.wasPressed("left")) { this.i = (this.i + this.options.length - 1) % this.options.length; sfx.bump(); }
      if (inp.wasPressed("down") || inp.wasPressed("right")) { this.i = (this.i + 1) % this.options.length; sfx.bump(); }
      if (inp.wasPressed("confirm")) { this.options[this.i].act(); if (this.gone) return; }
    }
    this.draw();
  }

  private layout(): void {
    const { W, H } = this;
    const bt = this.bg.texture;
    if (bt && bt.width > 1) { const s = Math.max(W / bt.width, H / bt.height) * 1.08; this.bg.scale.set(s); this.bg.x = (W - bt.width * s) / 2; this.bg.y = (H - bt.height * s) / 2;
      // the old well is a painting of its own, in the middle of the square (painted/index.json: at 596, 428 of 1152 x 768, 76 wide)
      const wt = this.well.texture, u = (bt.width * s) / 1152; this.well.visible = wt.width > 1;
      if (this.well.visible) { this.well.scale.set((76 * u) / wt.width); this.well.position.set(this.bg.x + (596 - 38) * u, this.bg.y + 428 * u - this.well.height); } }
    const fit = (sp: Sprite, h: number, x: number) => { const tx = sp.texture; if (!tx || tx.width <= 1) return; const s = h / tx.height; sp.scale.set(s); sp.x = x - (tx.width * s) / 2; sp.y = H - tx.height * s - H * 0.02; };
    fit(this.lee, H * 0.8, W * 0.76);
    fit(this.dog, H * 0.36, W * 0.56);
    // the drawn title is 1370 x 530: across the left of a wide screen, clear of Lee's hair; nearly the full width of a phone held upright
    const lw = W > H ? Math.min(W * 0.6, H * 1.07) : W * 0.94, x0 = W > H ? W * 0.02 : W * 0.03;
    this.logo.width = lw; this.logo.height = (lw * 530) / 1370; this.logo.x = x0; this.logo.y = 0;
    this.title.scale.set(1); this.title.scale.set((lw * 0.85) / this.title.width); this.title.x = x0 + lw * 0.07; this.title.y = H * 0.1;
    this.sub.scale.set(1); this.sub.scale.set((lw * 0.72) / this.sub.width); this.sub.x = x0 + lw * 0.14; this.sub.y = this.logo.height + 2;
    this.draw();
  }

  /** What becomes of the games already here. */
  private lose?: string;
  private losing(): string { return (this.lose ??= this.losingNow()); }
  private losingNow(): string { const l = this.game?.saves.wouldLose; return l ? `There's no room for them all: the ${Math.max(1, Math.round(l.playSeconds / 60))}-minute game will go.` : "Your old game is kept: find it in Menu > Save."; }
  private draw(): void {
    if (this.gone || !this.game) return;
    const { W, H } = this;
    this.back.clear().rect(0, 0, W, H).fill({ color: 0x0a0614 });
    this.shade.clear().rect(0, 0, W, H).fill({ color: 0x0a0614, alpha: 0.22 });
    this.grad.x = 0; this.grad.y = 0; this.grad.width = W * 0.65; this.grad.height = H;
    if (device.tv && !padState.used) markPad(); // an Xbox is played with a controller: say A and B from the first screen
    const small = device.taps ? Math.max(0.62, W / 1100) : W / 1100; // big enough for a thumb on a phone
    const s = this.picking ? Math.min(1, small, H / 700) : Math.min(1, small), top = this.picking ? H * 0.4 : H * 0.52; // three levels need the room
    this.sub.visible = !this.picking;
    const LV = [["STORY", "Gentle fights. Never get stuck."], ["NORMAL", "A real challenge!"], ["HARD", "Tougher foes, with shields!"]];
    for (let k = 0; k < this.items.length; k++) {
      const it = this.items[k], o = this.options[k];
      if (this.picking) {
        const lv = LV[k]; it.visible = !!lv; if (!lv) continue;
        const on = k === this.pick;
        it.text = `${on ? "▶ " : "   "}${lv[0]}\n     ${lv[1]}`; it.style.fill = on ? "#ffd451" : "#fff4dc";
        it.scale.set(s * 0.8); it.x = W * 0.07; it.y = top + 34 * s + k * 86 * s; it.hitArea = new Rectangle(-10, -4, 620, 104);
        continue;
      }
      if (this.confirming && device.taps) { // no buttons to name on a phone: the two answers are lines to tap
        it.visible = k < 2; it.text = k ? "No, go back" : "Yes, start again"; it.style.fill = "#ffd451"; it.scale.set(s); it.x = W * 0.07; it.y = top + 100 * s + k * 74 * s; it.hitArea = new Rectangle(-10, -8, 500, 66);
        continue;
      }
      it.visible = !!o && !this.confirming;
      if (!o) continue;
      const on = k === this.i;
      it.text = (on ? "▶ " : "   ") + o.label;
      it.style.fill = on ? "#ffd451" : "#fff4dc";
      it.scale.set(s * (on ? 1 + Math.sin(this.t * 4) * 0.02 : 1));
      it.x = W * 0.07; it.y = H * 0.52 + k * 64 * s; it.hitArea = new Rectangle(-10, -8, 520, 62);
    }
    const ok = device.taps ? "Tap" : keyFor("confirm"), back = keyFor("cancel");
    this.hint.text = this.picking
      ? `How hard should the fights be?${"\n".repeat(12)}You can change this any time:\nMenu > Settings > Difficulty.\n${device.taps ? "Tap here to go back." : `${ok}: choose     ${back}: go back`}`
      : this.confirming
      ? `Start a brand new game?\n${this.losing()}${device.taps ? "" : `\n\n${ok}: yes, start again     ${back}: no, go back`}`
      : `${device.tv && this.options.length > 1 ? "" : `${ok} to choose`}${this.game.saves.kept ? "" : "\n\nWarning: this browser won't keep saved games. Progress will be lost when it closes."}`;
    this.hint.style.wordWrap = true; this.hint.style.wordWrapWidth = (W * 0.88) / s;
    this.hint.scale.set(s);
    if (this.picking) { const b = this.hint.getLocalBounds(); this.hint.hitArea = new Rectangle(b.x, b.y + b.height - 90, 520, 100); } // only the words under the levels go back
    this.hint.x = W * 0.07; this.hint.y = this.confirming || this.picking ? top : H * 0.52 + this.options.length * 64 * s + 16;
  }
}
