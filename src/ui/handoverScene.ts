// Carrying on on a phone. On the Xbox (Menu > Save > Continue on a phone) this shows the save as square codes; on the phone
// (title screen, or Menu > Save) it photographs them and starts that game. src/core/handover.ts does the squeezing and reading.
import { Container } from "pixi.js";
import type { Game } from "../core/game";
import type { Scene } from "../core/scene";
import { Gather, readSquares, squares, toParts } from "../core/handover";
import { keyFor } from "../core/input";
import { settings } from "../core/settings";
import { sfx } from "../audio/music";

const KEEP = "godlee.handover";
const el = <K extends keyof HTMLElementTagNameMap>(tag: K, style: Partial<CSSStyleDeclaration>, text = ""): HTMLElementTagNameMap[K] => { const e = document.createElement(tag); Object.assign(e.style, style); e.textContent = text; return e; };
const sheet = (): HTMLDivElement => el("div", { position: "fixed", inset: "0", zIndex: "95", background: "#140c2c", color: "#fff4dc", fontFamily: "Georgia, serif", display: "flex", alignItems: "center", justifyContent: "center", overflow: "auto", touchAction: "manipulation" });

/** The Xbox's side. */
export class ShowCodes implements Scene {
  readonly id = "handover"; readonly view = new Container();
  private game!: Game; private box = sheet(); private i = 0; private parts: Uint8Array[] = [];
  private canvas = el("canvas", { height: "84vh", width: "84vh", imageRendering: "pixelated", background: "#fff", flex: "none" });
  private words = el("div", { width: "34vw", marginLeft: "4vw", fontSize: "3.1vh", lineHeight: "1.45", whiteSpace: "pre-line" });
  enter(game: Game): void {
    this.game = game; this.box.append(this.canvas, this.words); document.body.appendChild(this.box);
    this.words.textContent = "One moment...";
    const text = game.saves.exportText("auto");
    void (text ? toParts(JSON.stringify({ save: text, difficulty: settings.get("difficulty") })) : Promise.reject()).then((p) => { this.parts = p; this.draw(); }).catch(() => { this.words.textContent = `The code couldn't be made. Your game is safe here.\n\n${keyFor("cancel")}: go back`; });
  }
  exit(): void { this.box.remove(); }
  update(): void {
    const inp = this.game.input;
    if (inp.wasPressed("cancel") || inp.wasPressed("menu")) { this.game.scenes.pop(); return; }
    const n = this.parts.length; if (n < 2) return;
    const d = inp.wasPressed("confirm") || inp.wasPressed("right") ? 1 : inp.wasPressed("left") ? n - 1 : 0;
    if (d) { this.i = (this.i + d) % n; sfx.bump(); this.draw(); }
  }
  private draw(): void {
    const s = squares(this.parts[this.i]), n = s.length + 8, px = Math.max(4, Math.floor((innerHeight * 0.84 * (devicePixelRatio || 1)) / n)), c = this.canvas, x = c.getContext("2d")!;
    c.width = c.height = n * px; x.fillStyle = "#fff"; x.fillRect(0, 0, c.width, c.height); x.fillStyle = "#000";
    s.forEach((row, r) => row.forEach((on, q) => { if (on) x.fillRect((q + 4) * px, (r + 4) * px, px, px); }));
    const many = this.parts.length;
    this.words.textContent = `Continue on a phone${many > 1 ? `\nCode ${this.i + 1} of ${many}` : ""}\n\n1. On the phone, open God Lee. The square on the game's case takes you there.\n2. Tap "Bring my Xbox game".\n3. Take a photo of this code.\n\n${many > 1 ? `${keyFor("confirm")}: next code\n` : ""}${keyFor("cancel")}: go back\n\nYour game stays here too. After this, the two carry on separately.`;
  }
}

/** The phone's side. */
export class ReadCodes implements Scene {
  readonly id = "handover"; readonly view = new Container();
  private game!: Game; private box = sheet(); private got = new Gather(); private busy = false;
  private say = el("p", { fontSize: "18px", lineHeight: "1.45", margin: "14px 0", whiteSpace: "pre-line" });
  /** `playing`: a game is already going on this phone, and it steps aside. */
  constructor(private playing: boolean) {}
  enter(game: Game): void {
    this.game = game;
    try { for (const p of JSON.parse(sessionStorage.getItem(KEEP) ?? "[]") as number[][]) this.got.add(Uint8Array.from(p)); } catch { /* none */ }
    const big: Partial<CSSStyleDeclaration> = { display: "block", width: "100%", boxSizing: "border-box", padding: "16px", margin: "10px 0", borderRadius: "12px", border: "2px solid #ffd451", font: "bold 20px Georgia, serif", textAlign: "center", position: "relative", overflow: "hidden" };
    const inner = el("div", { maxWidth: "440px", width: "100%", padding: "20px", boxSizing: "border-box", margin: "auto" }), photo = el("label", { ...big, background: "#ffd451", color: "#2a1400" }, "Take a photo"), back = el("button", { ...big, background: "transparent", color: "#fff4dc" }, "Go back");
    const file = el("input", { position: "absolute", inset: "0", opacity: "0", width: "100%", height: "100%" }); file.type = "file"; file.accept = "image/*"; file.setAttribute("capture", "environment"); photo.appendChild(file);
    file.onchange = () => { const f = file.files?.[0]; file.value = ""; if (f) void this.read(f); };
    back.onclick = () => { if (!this.busy && this.game.scenes.top === this) this.game.scenes.pop(); };
    inner.append(el("h2", { color: "#ffd451", font: "bold 26px Georgia, serif", margin: "0" }, "Bring my Xbox game"), this.say, photo, back); this.box.appendChild(inner); document.body.appendChild(this.box);
    const lose = this.playing ? game.saves.wouldLose : undefined;
    this.say.textContent = this.got.have && !this.got.done ? this.left() : `On the Xbox: open the menu, go to Save, and choose "Continue on a phone". Then take a photo of the code on the TV, with the whole square in the picture.${this.playing ? lose ? `\n\nThere's no room for every game on this phone: the ${Math.max(1, Math.round(lose.playSeconds / 60))}-minute one will go.` : "\n\nThe game on this phone is kept: find it in Menu > Save." : ""}`;
    if (this.got.done) void this.finish();
  }
  exit(): void { this.box.remove(); }
  update(): void { if (this.game.input.wasPressed("cancel") && !this.busy) this.game.scenes.pop(); }

  private left(): string { return `Got ${this.got.have} of ${this.got.total}. Now show code ${this.got.next} on the Xbox (press A there), and take a photo of it.`; }
  private async read(f: File): Promise<void> {
    if (this.busy) return; this.busy = true; this.say.textContent = "Reading the code...";
    let part: Uint8Array | null = null;
    try {
      const pic = await createImageBitmap(f), c = document.createElement("canvas"), x = c.getContext("2d", { willReadFrequently: true })!;
      for (const size of [1200, 1800, 800]) { // a photo of a TV has fine stripes: one size often reads where another doesn't
        const k = Math.min(1, size / Math.max(pic.width, pic.height)); c.width = Math.round(pic.width * k); c.height = Math.round(pic.height * k); x.imageSmoothingQuality = "high"; // (a new size puts it back)
        x.drawImage(pic, 0, 0, c.width, c.height); await new Promise((r) => setTimeout(r, 0));
        part = readSquares(x.getImageData(0, 0, c.width, c.height)); if (part) break;
      }
      pic.close();
    } catch { /* not a picture */ }
    this.busy = false;
    const r = part ? this.got.add(part) : null;
    if (r === null) this.say.textContent = "Couldn't read that one. Hold the phone level and a bit further back, keep still, and get the whole square in the picture.";
    else if (r === "no") this.say.textContent = 'That\'s a different code. Use the one on the Xbox: Menu > Save > "Continue on a phone".';
    else { try { sessionStorage.setItem(KEEP, JSON.stringify(this.got.pack())); } catch { /* fine */ } if (this.got.done) return void this.finish(); this.say.textContent = (r === "again" ? "You already have that one. " : "") + this.left(); sfx.pickup(); return; }
    sfx.bump();
  }
  private async finish(): Promise<void> {
    this.busy = true;
    const text = await this.got.text(), g = this.game;
    this.got = new Gather(); try { sessionStorage.removeItem(KEEP); } catch { /* fine */ }
    let d: { save?: string; difficulty?: number } = {}; try { d = JSON.parse(text ?? "{}") as typeof d; } catch { /* not whole */ }
    if (!d.save || !g.saves.readable(d.save)) { this.busy = false; this.say.textContent = "That game didn't come through whole. Please start again from code 1."; sfx.bump(); return; }
    g.leaving = true; // the page is about to start again: nothing here may save over the game that has just come
    if (this.playing) g.saves.shelve();
    g.saves.importText("auto", d.save);
    if (typeof d.difficulty === "number") settings.set("difficulty", Math.max(0, Math.min(2, Math.round(d.difficulty))));
    this.say.textContent = "Got it! Starting your game..."; sfx.quest();
    await g.saves.settled(); try { sessionStorage.setItem("godlee.skipTitle", "1"); } catch { /* the title says Continue */ } location.reload();
  }
}
