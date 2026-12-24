import { Application, Container } from "pixi.js";
import { Input } from "./input";
import { Gamepads } from "./gamepad";
import type { TouchControls } from "./touch";
import { SceneStack } from "./scene";
import { device } from "./device";
import { SaveStore, type KV } from "./save";
import { Voices } from "../audio/voice";
import { addXp, gains, person, type Attr, type Progress } from "../cast/attributes";
import type { Loadout } from "../gear/weapons";
import { PEOPLE, attrsAt } from "../cast/attributes";
import { addKithXp, kithAttrs, kithBaseline, type Kith } from "../kith/kith";
import { xpBy } from "../kith/lore";
import { learnFromBattle, readKith, starterAsh } from "../kith/upbringing";
import { GODLEE, PARTNER } from "../edition/edition";
import { EVEN, buildOf, type Build } from "../art/build";

export const STEP = 1 / 60; // fixed logic step in seconds

export class Game {
  readonly app = new Application();
  readonly input = new Input();
  /** On-screen controls and tilt walking on phones and tablets (set at boot on touch screens). */
  touch?: TouchControls;
  readonly pads = new Gamepads(this.input, () => this.app.canvas as HTMLCanvasElement | undefined);
  readonly saves: SaveStore;
  readonly scenes = new SceneStack(this);
  readonly stage = new Container();
  readonly voices = new Voices();
  constructor(kv: KV) { this.saves = new SaveStore(kv); }
  /** The page is about to start again on another save (New Game, Load): this game must not be saved over it on the way out. */
  leaving = false;
  /** The title screen is up (or about to be) and there is no saved game: nothing is saved until New Game is chosen. */
  atTitle = false;
  playSeconds = 0;
  /** Story and world state that goes into save files. */
  flags: Record<string, boolean | number | string> = {};
  /** Levels and experience by character id; characters not listed are at their starting level. */
  party: Record<string, Progress> = {};
  /** Keepsake weapons by character id; characters not listed carry theirs at the Worn tier. */
  gear: Record<string, Loadout> = {};
  coin = 0;
  /** Owned kith by id. Ash is with Rhea from the start. */
  kith: Record<string, Kith> = { ash: GODLEE ? { ...starterAsh(), name: PARTNER } : starterAsh() };

  /** Attribute mods in force for a character, from the story flags ("mods.corran" = "lull" or "raw,weaning"). */
  modsOf(id: string): string[] { const m = this.flags[`mods.${id}`]; return typeof m === "string" && m ? m.split(",") : []; }

  /** How someone looks now: their build from their current attributes, mods and lull rings. */
  buildFor(id: string): Build {
    const k = this.kith[id];
    if (k) return buildOf(kithAttrs(k), { level: k.level, rings: k.lull ? 1 : 0, baseline: kithBaseline(k) });
    if (!PEOPLE[id]) return EVEN;
    const level = this.progress(id).level, mods = this.modsOf(id), rings = this.flags[`rings.${id}`];
    return buildOf(attrsAt(id, level, mods), { level, mods, rings: typeof rings === "number" ? rings : undefined, baseline: attrsAt(id, PEOPLE[id].level) });
  }

  /** A kith learns from a battle it fought in and gains experience. Returns lines for its level ups. */
  kithFought(id: string, deeds: Record<string, number> | undefined, xp: number): string[] {
    const k = this.kith[id]; if (!k) return [];
    learnFromBattle(k, deeds);
    const levels = addKithXp(k, xp * (GODLEE ? xpBy(k.temperament) : 1)); // a curious critter learns more from every fight
    return levels.length ? [`${k.name} reaches level ${k.level}. ${readKith(k)[0]}`] : [];
  }

  progress(id: string): Progress { return this.party[id] ?? { level: person(id)?.level ?? 1, xp: 0 }; }
  levels(): Record<string, number> { return Object.fromEntries(Object.entries(this.party).map(([k, p]) => [k, p.level])); }

  /** Gives experience to a character. Returns a line for each level reached, naming what improved. */
  giveXp(id: string, amount: number, name = id): string[] {
    const before = this.progress(id), { progress, levels } = addXp(before, amount);
    this.party[id] = progress;
    if (!levels.length) return [];
    const up = gains(id, before.level, progress.level);
    const what = (Object.keys(up) as Attr[]).map((k) => `${k[0].toUpperCase()}${k.slice(1)} +${up[k]}`).join(", ");
    return [`${name} reaches level ${progress.level}.${what ? ` ${what}.` : ""}`];
  }
  private acc = 0;

  get width(): number { return this.app.screen.width; }
  get height(): number { return this.app.screen.height; }

  private host?: HTMLElement;
  private baseRes = 1;
  private zoomKey = "";
  /**
   * Draws everything `z` times bigger (a TV across the room): the host is laid out `z` times smaller and scaled
   * back up, so every screen lays out as on a smaller screen, and the renderers draw `z` times finer to stay sharp.
   * `edges` draws it in from every side by that many hundredths of the screen, for a TV that cuts its edges off.
   */
  setZoom(z: number, edges = 0): void {
    const host = this.host; if (!host) return;
    z = Math.max(0.75, z);
    const key = `${z}:${edges}:${innerWidth}x${innerHeight}`; if (key === this.zoomKey) return; this.zoomKey = key; device.zoom = z;
    Object.assign(host.style, z === 1 && !edges ? { width: "", height: "", right: "", bottom: "", transform: "", transformOrigin: "" }
      : { width: `${innerWidth * (1 - edges / 50) / z}px`, height: `${innerHeight * (1 - edges / 50) / z}px`, right: "auto", bottom: "auto", transform: `translate(${innerWidth * edges / 100}px, ${innerHeight * edges / 100}px) scale(${z})`, transformOrigin: "0 0" });
    // never finer than 1080 lines on a TV: an Xbox gives a web page little memory, and a 4K picture takes four times as much
    this.app.renderer.resolution = Math.min(4, this.baseRes * z, device.tv ? 1080 / (innerHeight / z) : 4);
    this.app.resize();
  }

  async init(host: HTMLElement): Promise<void> {
    this.host = host;
    this.baseRes = Math.min(device.touch ? 2 : 3, window.devicePixelRatio || 1);
    await this.app.init({ resizeTo: host, background: "#0c0f12", backgroundAlpha: 0, antialias: true, autoDensity: true, resolution: this.baseRes, roundPixels: true });
    host.appendChild(this.app.canvas);
    Object.assign(this.app.canvas.style, { position: "absolute", inset: "0" }); // over the 3D world's canvas
    this.app.stage.addChild(this.stage);
    this.input.attach(window);
    this.app.renderer.on("resize", (w: number, h: number) => this.scenes.resize(w, h));
    // The console took the graphics back (short of memory, or after a long sleep). PixiJS redraws everything when they return;
    // if they don't, start the page again from the last save.
    let gone = 0;
    this.app.canvas.addEventListener("webglcontextlost", () => { clearTimeout(gone); gone = window.setTimeout(() => location.reload(), 6000); });
    this.app.canvas.addEventListener("webglcontextrestored", () => {
      clearTimeout(gone);
      // PixiJS 8 forgets the old pictures in 16 of its texture places, but a place with more keeps black squares: forget them all
      (this.app.renderer as unknown as { texture: { resetState?: () => void } }).texture.resetState?.();
    });
    this.app.ticker.add((t) => this.frame(t.deltaMS / 1000));
  }

  /** Set by main.ts: the menus' small sounds. */
  beforeStep?: () => void;
  afterStep?: () => void;
  /** Advance by real elapsed seconds: fixed-step updates, then one render pass. */
  frame(elapsed: number): void {
    this.pads.poll(Math.min(elapsed, 0.1));
    if (this.pads.away) { this.scenes.render(0); return; } // no controller: everything waits
    this.touch?.poll();
    this.acc += Math.min(elapsed, 0.25);
    while (this.acc >= STEP) {
      this.input.beginFrame();
      this.beforeStep?.();
      this.scenes.update(STEP);
      this.afterStep?.();
      this.playSeconds += STEP;
      this.acc -= STEP;
    }
    this.scenes.render(this.acc / STEP);
  }
}
