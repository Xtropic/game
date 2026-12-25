// God Lee: painted places. A map listed in public-godlee/painted/index.json is drawn from one big painting
// (laid exactly over the tile map, which still decides where you can walk) instead of baked tiles, with:
//   - "fronts": crops of the same painting (roofs, trees) drawn over anyone standing behind them (walk-behind),
//   - props as sprites (the well, waving flags), swaying foliage, a shimmering sea with sparkles and surf,
//     chimney smoke, cloud shadows, butterflies,
//   - painted cut-out figures for whoever has one (Lee, Charlee, some townsfolk): a puppet whose legs walk.
// Positions in the index are in "painting space" (the painting's own layout size, e.g. 1152 x 768); fronts and
// foliage use the living demo's world units (painting space x S). Everything is scaled onto the map's tiles.
import { steady } from "../core/steady";
import type { Cond } from "../story/story";
import { Assets, Container, Graphics, Rectangle, Sprite, Texture, MeshPlane, DisplacementFilter } from "pixi.js";

interface SheetFront { r: [number, number, number, number]; x: number; y: number; base: number; k: number; /** only there while this holds (a gate, a lit lamp) */ when?: Cond | string; /** only until this flag is set (the lighthouse grows as its council does) */ until?: string; /** Lies on the ground, under everybody. */ flat?: boolean; /** Shines through the dark (a starry sky). */ lit?: boolean; /** turns about its middle, this many degrees a second (a water wheel) */ spin?: number; /** comes and goes by sliding this far (tiles), not by popping in and out: cargo on a ship */ slide?: [number, number, number?]; /* a third number: it goes at once, and only its coming is a slide (a crowd that moves over) */ /** heels over with a level flag (0, 1, 2; 1 is upright): [flag, degrees, where it turns: 0 its top, 1 its foot] */ leans?: [string, number, number] }
export interface PaintedDef {
  dir: string; space: [number, number]; S: number; ground: string;
  fronts?: string | SheetFront[]; foliage?: string;
  /** Cities: every front is a piece (r: x, y, w, h) of this one picture, listed right here in fronts. */
  sheet?: string;
  /** A city's rooms share pictures: ground is the shared one, r this room's piece of it (x, y, w, h), at where that sits
   *  in the room's whole picture, and size how big that is (the rest is the dark of the house). */
  piece?: { r: [number, number, number, number]; at: [number, number]; size: [number, number] };
  /** Tiles of surrounding land the ground painting shows past the map on every side (it spans -apron .. size + apron);
   *  the camera may roam into it, so a place's edges show the land round it, never the void. Collision stays on the map. */
  apron?: number;
  /** A city: the middle of an open bit of ground (tiles) to show behind critter fights, so nobody fights on a roof. */
  fight?: [number, number];
  /** false: under the ground, where no cloud can throw a shadow. */
  sky?: boolean;
  /** Under the ground: no cloud shadows drift over it. */ cave?: boolean;
  /** false: no cloud shadows drift over it (deserts; rooms never have any). */
  clouds?: boolean;
  sea?: number; foamY?: number; well?: [number, number]; flags?: [number, number][];
  chimneys?: [number, number][]; flowers?: [number, number][];
  /** Festival dressing (Lantern Night): strings of paper lanterns between these points, and a crowd. */
  lanterns?: [number, number, number, number][];
  crowd?: { file: string; x: number; y: number; h: number; flip?: boolean; tint?: string }[];
  /** God Lee's lighthouse works: a painted building (in this place's folder) shown once its flag is set; x is its
   *  middle and y its front edge, in tiles; h its height in tiles. */
  builds?: { flag: string; file: string; x: number; y: number; h: number }[];
}
interface RigInfo { w: number; h: number; crotch: number; knee: number; split: number; bot: number; stance?: { hipL?: number; hipR?: number; L?: number; R?: number; flip?: number;
  /** A leg the painting has shorter (its sole above the other's): its thigh is drawn this many px longer. */ extendL?: number; extendR?: number;
  /** A foot the painting has pointing backwards (a 3/4 pose): below y it is mirrored about the ankle's x, so both toes lead. */ turnFoot?: { leg: "L" | "R"; y: number; ankle: number } } }

/** The painted cast, shared by every place: look id -> painting (in people/), height in tiles; a dog walks on
 *  leg pairs, a still figure (the pram) doesn't walk. */
interface PeopleDef { dir: string; rig: string; figs: Record<string, { file: string; /** a piece of a sheet of people (x, y, w, h); its legs are in the rig under its own name */ r?: [number, number, number, number]; h: number; dog?: boolean; still?: boolean }>; }
let PEOPLE: PeopleDef = { dir: "people/", rig: "rig.json", figs: {} };
let RIGS: Record<string, RigInfo> = {};
let INDEX: Record<string, PaintedDef> = {};
let BASE = "painted/";
// (down here so branches that add imports at the top merge without a conflict)
import { cameTo, fetch, warm } from "../core/files";
import { GODLEE } from "../edition/edition";
/** The painted figure file for a look (in painted/people/), if there is one. */
export const personFile = (look: string): string | undefined => (PEOPLE.figs[look] ? BASE + PEOPLE.dir + PEOPLE.figs[look].file : undefined);
export async function loadPaintedIndex(base = "painted/"): Promise<void> {
  BASE = base;
  try {
    const r = await fetch(base + "index.json"); if (!r.ok) return;
    const all = await r.json() as Record<string, unknown>;
    if (all._people) PEOPLE = all._people as PeopleDef; delete all._people; INDEX = all as Record<string, PaintedDef>;
    const rr = await fetch(base + PEOPLE.dir + PEOPLE.rig); if (rr.ok) RIGS = await rr.json();
    if (PEOPLE.figs.bertram) { PEOPLE.figs["bertram-hat"] = { ...PEOPLE.figs.bertram, file: HATTED }; RIGS[HATTED] = RIGS["bertram.webp"]; } // before the hatching he is never seen without his hat
  } catch (e) { if (GODLEE) throw e; /* no paintings: tiles it is */ }
}
const peopleTex: Record<string, Promise<Texture>> = {};
/** How many places on show, or on their way, want each big picture. */
const inUse = new Map<string, number>();
/** Townsfolk with no name in Puddlebrook, one each for the Lantern Night crowd. */
const STRANGERS = ["hg-clerk", "hg-cheese", "hg-twin1", "hg-mayor", "hg-marrable", "hg-gent", "hg-bargekid", "hg-miller", "hg-gran", "hg-painter", "hg-porter", "hg-angler", "hg-candle", "hg-goatherd", "hg-twin2"]; // all off one sheet
const HATTED = "bertram-hat.webp"; // his painting with the hat on. A real file: drawn on a canvas as he loaded, he never showed on Lee's Xbox (24 December)
const personTex = (file: string): Promise<Texture> => (peopleTex[file] ??= Assets.load<Texture>(BASE + PEOPLE.dir + file).catch((e) => { delete peopleTex[file]; throw e; }));
/** Whether this look has a painting: if so its old pixel sprite is never shown, even while the painting is on its way. */
export const hasFigure = (look: string): boolean => look in PEOPLE.figs;
export const paintedMap = (id: string): PaintedDef | undefined => INDEX[id];

const canvasTex = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void): Texture => { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d", { willReadFrequently: true })!); return Texture.from(c); }; // kept in ordinary memory (core/steady.ts)
let TEX: Record<string, Texture> | null = null;
function fxTextures(): Record<string, Texture> {
  if (TEX) return TEX;
  const radial = (r: number, stops: [number, string][]) => canvasTex(r * 2, r * 2, (x) => { const g = x.createRadialGradient(r, r, 0, r, r, r); stops.forEach(([o, c]) => g.addColorStop(o, c)); x.fillStyle = g; x.fillRect(0, 0, r * 2, r * 2); });
  const noise = canvasTex(256, 256, (nx) => { for (let i = 0; i < 900; i++) { const r = 6 + Math.random() * 26; const g = nx.createRadialGradient(0, 0, 0, 0, 0, r); const v = (Math.random() * 255) | 0; g.addColorStop(0, `rgba(${v},${255 - v},128,.55)`); g.addColorStop(1, "rgba(128,128,128,0)"); nx.save(); nx.translate(Math.random() * 256, Math.random() * 256); nx.fillStyle = g; nx.fillRect(-r, -r, 2 * r, 2 * r); nx.restore(); } });
  noise.source.addressMode = "repeat";
  TEX = {
    shadow: canvasTex(64, 32, (x) => { x.scale(1, 0.5); const g = x.createRadialGradient(32, 32, 0, 32, 32, 31); g.addColorStop(0, "rgba(20,25,10,.55)"); g.addColorStop(1, "rgba(20,25,10,0)"); x.fillStyle = g; x.fillRect(0, 0, 64, 64); /* squashed to an oval that fits: a round one was cut off flat, top and bottom */ }),
    smoke: radial(32, [[0, "rgba(235,235,240,.75)"], [1, "rgba(235,235,240,0)"]]),
    spark: canvasTex(32, 32, (x) => { const g = x.createRadialGradient(16, 16, 0, 16, 16, 16); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(0.25, "rgba(255,250,220,.6)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 32, 32); x.fillStyle = "rgba(255,255,255,.9)"; x.fillRect(15, 2, 2, 28); x.fillRect(2, 15, 28, 2); }),
    cloud: canvasTex(512, 320, (x) => { for (let i = 0; i < 14; i++) { const cx = 120 + Math.random() * 272, cy = 100 + Math.random() * 120, r = 60 + Math.random() * 70; const g = x.createRadialGradient(cx, cy, 0, cx, cy, r); g.addColorStop(0, "rgba(10,30,60,.5)"); g.addColorStop(1, "rgba(10,30,60,0)"); x.fillStyle = g; x.fillRect(0, 0, 512, 320); } }),
    fly0: canvasTex(16, 12, (x) => { x.fillStyle = "#ffe066"; x.beginPath(); x.ellipse(4, 6, 4, 5, -0.3, 0, 7); x.ellipse(12, 6, 4, 5, 0.3, 0, 7); x.fill(); x.fillStyle = "#333"; x.fillRect(7, 3, 2, 7); }),
    fly1: canvasTex(16, 12, (x) => { x.fillStyle = "#ff9ecb"; x.beginPath(); x.ellipse(4, 6, 4, 5, -0.3, 0, 7); x.ellipse(12, 6, 4, 5, 0.3, 0, 7); x.fill(); x.fillStyle = "#333"; x.fillRect(7, 3, 2, 7); }),
    noise,
  };
  return TEX;
}

/** The same picture with its colour drained, `k` times the size. Drawn once and kept: nothing to pay each frame. */
function drainedCopy(tex: Texture, k = 1): Texture | null {
  const src = (tex.source as unknown as { resource?: CanvasImageSource }).resource; if (!src) return null;
  const { x, y, width: fw, height: fh } = tex.frame, w = Math.max(1, Math.round(fw * k)), h = Math.max(1, Math.round(fh * k));
  return canvasTex(w, h, (g) => {
    g.drawImage(src, x, y, fw, fh, 0, 0, w, h);
    g.globalCompositeOperation = "saturation"; g.fillStyle = "#808080"; g.fillRect(0, 0, w, h);
    g.globalCompositeOperation = "destination-in"; g.drawImage(src, x, y, fw, fh, 0, 0, w, h); // the fill greyed the see-through parts too
  });
}
const drainedPeople: Record<string, Texture> = {};

/** A walking cut-out: torso + two legs (thigh and shin), knees bend, hips shift over the planted foot. */
export interface Puppet extends Container { /** side 0..1: how much of the movement is sideways (feet sweep only for that part) */ pose(ph: number, amt: number, side?: number): void; /** how far a planted foot reaches forward of (and back behind) its hip, in texture px */ reach: number; }
/** Where one foot is in its step at walk phase ph: half the cycle planted, sliding back from +1 to -1 at an even
 *  speed (so a body moving at an even speed never drags it), half the cycle swinging forward again, lifted. */
function stepAt(ph: number): { x: number; lift: number } {
  const q = ((ph % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI);
  if (q < Math.PI) return { x: 1 - (2 * q) / Math.PI, lift: 0 };
  const u = (q - Math.PI) / Math.PI; return { x: -Math.cos(Math.PI * u), lift: Math.sin(Math.PI * u) };
}
export function makePuppet(tex: Texture, rig?: RigInfo): Puppet {
  const c = new Container() as Puppet; const W = tex.width, H = tex.height;
  if (!rig) { c.addChild(new Sprite(tex)); c.pivot.set(W / 2, H * 0.97); c.pose = () => {}; c.reach = 0; return c; }
  const fr = (x: number, y: number, w: number, h: number) => new Texture({ source: tex.source, frame: new Rectangle(tex.frame.x + x, tex.frame.y + y, w, h) });
  const top = Math.max(0, rig.crotch - 8), sp = Math.round(rig.split);
  type Leg = Container & { shin: Container; hipX: number };
  const st = rig.stance ?? {};
  const leg = (x0: number, x1: number, hx?: number, which?: "L" | "R"): Leg => {
    const hipX = hx ?? (x0 + x1) / 2;
    const thigh = new Container() as Leg; thigh.position.set(hipX, top);
    const ext = (which === "L" ? st.extendL : which === "R" ? st.extendR : 0) ?? 0;
    const UP = Math.min(12, top); // the thigh's top runs up under the torso, so a turned leg never opens a gap at the hip
    const ts = new Sprite(fr(x0, top - UP, x1 - x0, rig.knee + 3 - top + UP)); ts.x = x0 - hipX; ts.y = -UP; ts.scale.y = (rig.knee + 3 - top + ext) / (rig.knee + 3 - top); thigh.addChild(ts);
    const shin = new Container(); shin.position.set(0, rig.knee - top + ext);
    const tf = st.turnFoot && st.turnFoot.leg === which && st.turnFoot.y > rig.knee && st.turnFoot.y < H ? st.turnFoot : undefined;
    const cut = tf ? tf.y : H;
    const ss = new Sprite(fr(x0, rig.knee, x1 - x0, Math.min(H, cut + 2) - rig.knee)); ss.x = x0 - hipX; shin.addChild(ss);
    if (tf) { // the turned foot: mirrored about the ankle, so its toe points the way he walks
      const fs = new Sprite(fr(x0, cut, x1 - x0, H - cut)); fs.scale.x = -1; fs.x = 2 * tf.ankle - hipX - x0; fs.y = cut - rig.knee; shin.addChild(fs);
    }
    thigh.addChild(shin); thigh.shin = shin; thigh.hipX = hipX; return thigh;
  };
  const L = leg(0, sp, st.hipL, "L"), R = leg(sp, W, st.hipR, "R"); const L0 = st.L ?? 0, R0 = st.R ?? 0;
  const torso = new Container(); torso.addChild(new Sprite(fr(0, 0, W, rig.crotch + 2)));
  torso.pivot.set(W / 2, rig.crotch); torso.position.set(W / 2, rig.crotch);
  c.addChild(R, L, torso); c.pivot.set(W / 2, rig.bot);
  const legLen = rig.bot - rig.crotch, longLeg = legLen > H * 0.25, fwd = st.flip ?? 1; // fwd: which way is forward in the painting
  const r = rig.bot - top; // hip pivot to sole
  const dxL = sp / 2 - (st.hipL ?? sp / 2), dxR = (sp + W) / 2 - (st.hipR ?? (sp + W) / 2); // sole (leg's middle) off its hip
  // a planted foot sweeps back exactly as far as the ground goes by: poseFig's cadence floor is 0.3 x height per step,
  // so a foot reaching further than 0.15 x height would slide (and a front-facing figure's legs would cross)
  const A = longLeg ? 0.55 : 0.35; c.reach = Math.min(r * Math.sin(A), H * 0.15);
  const dx2y = (dx: number, t: number) => dx * Math.sin(t) + r * Math.cos(t); // sole's depth below the hip at turn t
  c.pose = (ph, amt, side = 1) => {
    const l = stepAt(ph), rr = stepAt(ph + Math.PI), a = l.lift * amt, b = rr.lift * amt;
    // each leg turns about its hip so its sole sits x * reach ahead of where the painting has it (a clockwise turn
    // swings the sole back: its offset is -r sin(rotation))
    // the sole sits off the hip's line by dx (the painting's wide stance): solve dx cos t - r sin t = target exactly
    const turn = (rest: number, dx: number, x: number) => {
      const R2 = Math.hypot(dx, r), phi = Math.atan2(dx, r), target = dx * Math.cos(rest) - r * Math.sin(rest) + fwd * x * c.reach * amt * side;
      return phi - Math.asin(Math.max(-0.95, Math.min(0.95, target / R2)));
    };
    L.rotation = turn(L0, dxL, l.x); R.rotation = turn(R0, dxR, rr.x);
    // walking across the screen the hips draw together (seen side-on, the legs pass one behind the other instead
    // of crossing into an X); walking up or down they stay apart
    const mid = (L.hipX + R.hipX) / 2; L.x = L.hipX + (mid - L.hipX) * side * amt; R.x = R.hipX + (mid - R.hipX) * side * amt;
    // walking across the screen the lifted heel swings back (knee bends); walking up or down it lifts straight up
    const up = 1 - side, kb = 0.2 * (longLeg ? 1 : 0.4) * fwd * side;
    L.y = top - a * legLen * (0.1 + 0.08 * up); R.y = top - b * legLen * (0.1 + 0.08 * up);
    L.shin.rotation = a * kb; R.shin.rotation = b * kb;
    L.shin.scale.y = 1 - a * (0.12 + 0.18 * up); R.shin.scale.y = 1 - b * (0.12 + 0.18 * up);
    // the planted foot stays on the ground: a leg turned out from straight down is shorter, so the body dips with it
    const [pr, p0] = l.lift === 0 ? [L.rotation, L0] : [R.rotation, R0];
    const [pdx] = l.lift === 0 ? [dxL] : [dxR], soleY = (t: number) => dx2y(pdx, t);
    c.pivot.y = rig.bot - (soleY(p0) - soleY(pr));
    torso.rotation = Math.sin(ph) * 0.02 * amt; torso.x = W / 2 + Math.sin(ph) * W * 0.015 * amt;
    torso.y = rig.crotch - Math.abs(Math.cos(ph)) * legLen * 0.035 * amt;
  };
  return c;
}
/** Charlee: a side-on dog; front and back leg pairs swing in opposition. */
export function makeDog(tex: Texture): Puppet {
  const c = new Container() as Puppet; const W = tex.width, H = tex.height, top = Math.round(H * 0.7);
  const fr = (x: number, y: number, w: number, h: number) => new Texture({ source: tex.source, frame: new Rectangle(tex.frame.x + x, tex.frame.y + y, w, h) });
  const pair = (x0: number, x1: number) => { const k = new Container(); k.position.set((x0 + x1) / 2, top); const s = new Sprite(fr(x0, top - 20, x1 - x0, H - top + 20)); s.x = x0 - (x0 + x1) / 2; s.y = -20; k.addChild(s); return k; };
  const back = pair(0, Math.round(W * 0.5)), front = pair(Math.round(W * 0.5), W), body = new Sprite(fr(0, 0, W, top + 12));
  // the tops of the legs, still, behind the swinging legs: no background shows between belly and legs as they turn
  const belly = new Sprite(fr(0, top, W, Math.round((H - top) * 0.3))); belly.y = top;
  c.addChild(belly, back, front, body); c.pivot.set(W / 2, H);
  const legH = H - top; c.reach = legH * Math.sin(0.45);
  const turn = (x: number, amt: number) => -Math.asin(Math.max(-0.9, Math.min(0.9, (x * c.reach * amt) / legH)));
  // walking up or down the screen a side-on dog can't sweep its legs across the ground, so it trots on the spot:
  // each pair lifts in turn (and still swings a little), as Lee's feet do
  c.pose = (ph, amt, side = 1) => {
    const bk = stepAt(ph), ft = stepAt(ph + Math.PI), sw = amt * side, up = 1 - side * 0.6;
    back.rotation = turn(bk.x, sw); front.rotation = turn(ft.x, sw);
    back.y = top - bk.lift * amt * up * legH * 0.45; front.y = top - ft.lift * amt * up * legH * 0.45;
    back.scale.y = 1 - bk.lift * amt * up * 0.3; front.scale.y = 1 - ft.lift * amt * up * 0.3; // paws tuck up as they lift
    c.pivot.y = H - legH * (1 - Math.cos(bk.lift === 0 ? back.rotation : front.rotation));
    body.y = -Math.abs(Math.sin(ph)) * H * 0.025 * amt; body.rotation = Math.sin(ph * 2) * 0.01 * amt;
  };
  return c;
}

/** A painted figure standing in the world: container whose origin is the feet. */
export interface Fig { view: Container; body: Puppet; flip: number; base: number; face: number; walk: number; amt: number; side?: number; /** height in world px */ hpx?: number; dog?: boolean; }

/** Something that sorts by depth with the people: its feet (or base line) in world y. */
export interface Depth { view: Container; feet: number; }

/** God Lee battles are fought on the painting of the place they start in: the last ground loaded, and where on it the hero stood. */
export const battleBg = { src: null as CanvasImageSource | null, w: 0, h: 0, fx: 0.5, fy: 0.5 };

// A city's pictures are big: they are let go once Lee has left, or walking round it would fill an Xbox's memory. But the same
// place can be shown again at once (loading a save there, trying a fight again), so each picture counts who is using it and
// goes only when nobody is: letting one go while it is being loaded again would leave the place without its painting.
const users = new Map<string, number>();
const keep = (url: string): void => { users.set(url, (users.get(url) ?? 0) + 1); };
const letGo = (url: string): void => {
  users.set(url, (users.get(url) ?? 1) - 1);
  setTimeout(() => { if (users.get(url) === 0) { users.delete(url); for (const f of Object.keys(peopleTex)) if (BASE + PEOPLE.dir + f === url) delete peopleTex[f]; void Assets.unload(url); } }, 1500);
};

export class PaintedPlace {
  readonly under = new Container(); // ground, sea, sway: drawn below people
  apronFrac = { ax: 0, ay: 0, mw: 1, mh: 1 };
  /** Where a map point (px) sits on the ground painting, 0..1 each way. */
  fracOf(x: number, y: number): [number, number] { const a = this.apronFrac; return [(x + a.ax) / (a.mw + 2 * a.ax), (y + a.ay) / (a.mh + 2 * a.ay)]; }
  readonly over = new Container();  // smoke, clouds, butterflies: above people
  readonly lit = new Container();   // skies: over the dark
  readonly depth: Depth[] = [];      // fronts and props: sorted with people
  private anim: ((dt: number, t: number) => void)[] = [];
  private figTex: Record<string, Texture> = {};
  /** Everybody who may stand here, so their pictures are ready with the place. */
  looks: string[] = [];
  private asked = new Set<string>();
  private folk(file: string): void { const url = BASE + PEOPLE.dir + file; this.big.push(url); keep(url); }
  private own?: Texture; // a room's picture, cut from the one its city's rooms share
  private rig: Record<string, RigInfo> = {};
  ready = false;
  /** How big people are drawn here (1 = as painted). */
  people = 1;
  /** The whole ground painting, for the picture behind a fight. */
  photo: { src: CanvasImageSource; w: number; h: number } | null = null;
  private festive = new Container();
  private crowd: Container[] = [];
  private sx = 1; private sy = 1;
  constructor(readonly def: PaintedDef, private mw: number, private mh: number, private sky = true) { this.sx = mw / def.space[0]; this.sy = mh / def.space[1]; }
  /** How far (map px) the painting reaches past the map on each side, once it is showing. */
  get apronPx(): { x: number; y: number } { const a = this.ready ? this.def.apron ?? 0 : 0; return { x: a * this.sx, y: a * this.sy }; }

  /** Lets go of the places left behind, in case a painting failed for want of memory. */
  static makeRoom(): void { cameTo(["(room)"], 1); }
  /** Fetches a place's art ahead of time, before anybody walks in. */
  static ahead(id: string): void { const d = INDEX[id]; if (d) warm([d.ground, ...(d.sheet ? [d.sheet] : []), ...(typeof d.fronts === "string" ? [d.fronts] : [])].map((f) => BASE + d.dir + f)); }
  /** Loads every picture; until then the scene keeps its tiles. */
  private loading: Promise<void> | null = null;
  private get heavy(): string[] { return this.def.sheet && this.def.ground ? [this.def.ground, this.def.sheet].map((f) => BASE + this.def.dir + f) : []; }
  load(): Promise<void> { for (const f of this.heavy) inUse.set(f, (inUse.get(f) ?? 0) + 1); return (this.loading ??= this.fetchAll()); }
  private async fetchAll(): Promise<void> {
    const d = this.def, base = BASE + d.dir, T = fxTextures();
    if (d.sheet || d.piece) { this.big = [base + d.ground, ...(d.sheet ? [base + d.sheet] : [])]; for (const url of this.big) keep(url); }
    const [picture, fronts, foliage, sheet] = await Promise.all([
      Assets.load<Texture>(base + d.ground),
      typeof d.fronts === "string" ? fetch(base + d.fronts).then((r) => r.json() as Promise<{ f: string; x: number; y: number; base: number; k: number }[]>) : Promise.resolve([]),
      d.foliage ? fetch(base + d.foliage).then((r) => r.json() as Promise<{ f: string; x: number; y: number; k: number }[]>) : Promise.resolve([]),
      d.sheet ? Assets.load<Texture>(base + d.sheet) : Promise.resolve(null),
    ]);
    const pc = d.piece, whole = pc && (picture.source as unknown as { resource?: CanvasImageSource }).resource;
    const ground = pc && whole ? this.own = Texture.from(steady(document.createElement("canvas"), ...pc.size, (x) => { x.fillStyle = "#16110e"; x.fillRect(0, 0, ...pc.size); x.drawImage(whole, ...pc.r, ...pc.at, pc.r[2], pc.r[3]); })) : picture;
    this.rig = RIGS;
    if (this.gone) return; // left again before it had loaded
    // a city's townsfolk (up to 15 MB a sheet, 130 MB in all) only where one of them stands, and let go on leaving: an Xbox ran out of room (24 December)
    const here = new Set([...this.looks, ...(d.crowd ? STRANGERS : [])].map((k) => PEOPLE.figs[k]?.file));
    const files = [...new Set([...Object.values(PEOPLE.figs).map((f) => f.file), ...(d.crowd ?? []).map((c) => c.file)])].filter((f) => !f.endsWith("-folk.webp") || here.has(f));
    for (const f of files) if (f.endsWith("-folk.webp")) this.folk(f);
    const loaded = await Promise.all([...fronts.map((f) => Assets.load<Texture>(base + f.f)), ...foliage.map((f) => Assets.load<Texture>(base + f.f)), ...files.map((f) => personTex(f).catch(() => null)), // one missing person must not take the whole place back to its old tiles: figure() asks for them again
     
      d.well ? Assets.load<Texture>(base + "well.webp") : Promise.resolve(null), d.flags?.length ? Assets.load<Texture>(base + "flag.webp") : Promise.resolve(null)]);
    const frontTex = loaded.slice(0, fronts.length) as Texture[], folTex = loaded.slice(fronts.length, fronts.length + foliage.length) as Texture[];
    files.forEach((f, i) => { const t = loaded[fronts.length + foliage.length + i]; if (t) this.figTex[f] = t as Texture; });
    const wellTex = loaded[loaded.length - 2] as Texture | null, flagTex = loaded[loaded.length - 1] as Texture | null;
    const { sx, sy, mw, mh } = this, wx = sx / d.S, wy = sy / d.S; // demo world units -> map px

    const ax = (d.apron ?? 0) * sx, ay = (d.apron ?? 0) * sy;
    const res = (ground.source as unknown as { resource?: CanvasImageSource }).resource;
    if (res) { this.photo = { src: res, w: ground.source.width, h: ground.source.height }; battleBg.src = res; battleBg.w = ground.source.width; battleBg.h = ground.source.height; }
    cameTo([d.ground, ...fronts.map((f) => f.f), ...foliage.map((f) => f.f), ...(d.builds ?? []).map((b) => b.file), ...(d.well ? ["well.webp"] : []), ...(d.flags?.length ? ["flag.webp"] : [])].map((f) => base + f));
    this.apronFrac = { ax, ay, mw, mh };
    this.groundTex = ground;
    const g = new Sprite(ground); g.position.set(-ax, -ay); g.scale.set((mw + 2 * ax) / ground.width, (mh + 2 * ay) / ground.height); this.under.addChild(g);
    // swaying foliage (a slow displacement wobble)
    if (folTex.length) {
      const sway = new Container(); const disp = new Sprite(T.noise); disp.renderable = false; disp.scale.set(0.6); this.under.addChild(disp);
      sway.filters = [new DisplacementFilter({ sprite: disp, scale: 1.2 })];
      foliage.forEach((o, i) => { const f = new Sprite(folTex[i]); f.x = o.x * wx; f.y = o.y * wy; f.scale.set(o.k * wx, o.k * wy); sway.addChild(f); });
      this.under.addChild(sway); this.anim.push((dt) => { disp.x += dt * 4; disp.y += dt * 2; });
    }
    if (sheet) for (const f of d.fronts as SheetFront[]) {
      const s = new Sprite(new Texture({ source: sheet.source, frame: new Rectangle(...f.r) })); s.position.set(f.x * wx, f.y * wy); s.scale.set(f.k * wx, f.k * wy);
      const when: Cond | undefined = typeof f.when === "string" || f.until ? { ...(f.when ? { flag: f.when as string } : {}), ...(f.until ? { not: f.until } : {}) } : (f.when as Cond | undefined);
      if (when) { s.visible = false; this.some.push({ view: s, when, slide: f.slide ? [f.slide[0] * wx, f.slide[1] * wy, f.slide[2]] : undefined, x: s.x, y: s.y }); }
      if (f.lit) this.lit.addChild(s); else if (f.flat) { s.label = "flat"; this.under.addChild(s); } else this.depth.push({ view: s, feet: f.base * wy });
      if (f.leans) this.heel(s, f.leans, f.r[2] * f.k * wx, f.r[3] * f.k * wy);
      if (f.spin) { const v = (f.spin * Math.PI) / 180; s.anchor.set(0.5); s.x += (f.r[2] * f.k * wx) / 2; s.y += (f.r[3] * f.k * wy) / 2; this.anim.push((dt) => { if (s.visible) s.rotation += v * dt; }); }
    }
    // the sea: the painting's own water, wobbling, with sparkles and surf along the cliff foot
    if (d.sea) {
      const top = d.sea * sy, cut = (d.sea / d.space[1]) * ground.height;
      const sea = new Sprite(new Texture({ source: ground.source, frame: new Rectangle(0, cut, ground.width, ground.height - cut) }));
      sea.scale.set(mw / ground.width, mh / ground.height); sea.y = top;
      const disp = new Sprite(T.noise); disp.renderable = false; disp.scale.set(0.5); this.under.addChild(disp);
      sea.filters = [new DisplacementFilter({ sprite: disp, scale: 2.2 })];
      const m = new Graphics().rect(0, top, mw, mh - top).fill(0xffffff); this.under.addChild(sea, m); sea.mask = m;
      this.anim.push((dt) => { disp.x += dt * 6; disp.y += dt * 3; });
      for (let i = 0; i < 30; i++) {
        const s = new Sprite(T.spark); s.anchor.set(0.5); s.blendMode = "add"; this.under.addChild(s);
        const o = { t: Math.random() * 3, d: 1, x: 0, y: 0 }; const place = () => { o.x = Math.random() * mw; o.y = top + 5 + Math.random() * (mh - top - 7); o.t = 0; o.d = 1 + Math.random() * 1.5; }; place();
        this.anim.push((dt) => { o.t += dt; const k = o.t / o.d; s.position.set(o.x, o.y); s.alpha = Math.sin(Math.min(1, k) * Math.PI) * 0.9; s.scale.set((0.3 + 0.4 * Math.sin(Math.min(1, k) * Math.PI)) * 0.25); if (k >= 1) place(); });
      }
      for (let i = 0; i < 26; i++) {
        const s = new Sprite(T.smoke); s.anchor.set(0.5); s.scale.set(1.6, 0.16); s.x = ((i + 0.5) * mw) / 26; const ph = Math.random() * 7; this.under.addChild(s);
        this.anim.push((_dt, t) => { const k = (Math.sin(t * 0.9 + ph) + 1) / 2; s.y = (d.foamY ?? d.sea!) * sy + 1.5 + k * 3; s.alpha = 0.18 + k * 0.3; });
      }
    }
    // fronts: the painting again, over whoever stands behind
    fronts.forEach((f, i) => { const s = new Sprite(frontTex[i]); s.x = f.x * wx; s.y = f.y * wy; s.scale.set(f.k * wx, f.k * wy); this.depth.push({ view: s, feet: f.base * wy }); });
    if (d.well && wellTex) { const w = new Sprite(wellTex); this.wellSprite = w; w.anchor.set(0.5, 1); w.scale.set((76 / wellTex.width) * sx); w.position.set(d.well[0] * sx, d.well[1] * sy); this.depth.push({ view: w, feet: w.y }); }
    if (flagTex) (d.flags ?? []).forEach(([fx, fy], i) => {
      const plane = new MeshPlane({ texture: flagTex, verticesX: 12, verticesY: 8 }); const sc = (46 / flagTex.width) * sx;
      plane.scale.set(sc); plane.x = fx * sx - 23 * sx; plane.y = fy * sy - flagTex.height * sc; this.depth.push({ view: plane, feet: fy * sy });
      const buf = plane.geometry.getBuffer("aPosition"), orig = Float32Array.from(buf.data as Float32Array), W = flagTex.width, H = flagTex.height;
      this.anim.push((_dt, t) => { const dd = buf.data as Float32Array; for (let k = 0; k < dd.length; k += 2) { const u = orig[k] / W, v = orig[k + 1] / H, wg = Math.max(0, Math.min(1, (u - 0.33) / 0.6)) * (v < 0.5 ? 1 : 0); dd[k + 1] = orig[k + 1] + Math.sin(t * 5 + u * 7 + i) * 6 * wg; dd[k] = orig[k] - wg * (1 - Math.cos(t * 5 + u * 7 + i)) * 2.5; } buf.update(); });
    });
    // chimney smoke, cloud shadows, butterflies
    (d.chimneys ?? []).forEach(([cx, cy]) => { const puffs: { s: Sprite; t: number }[] = []; for (let i = 0; i < 9; i++) { const s = new Sprite(T.smoke); s.anchor.set(0.5); this.over.addChild(s); puffs.push({ s, t: (i / 9) * 4 }); }
      this.anim.push((dt) => puffs.forEach((p) => { p.t = (p.t + dt) % 4; const k = p.t / 4; p.s.x = cx * sx + Math.sin(k * 5 + cx) * 2 + k * 10; p.s.y = cy * sy - k * 26; p.s.scale.set((0.5 + k * 2.2) * 0.22); p.s.alpha = (1 - k) * 0.55 * Math.min(1, k * 8); })); });
    if (this.sky && d.clouds !== false) for (let i = 0; i < 3; i++) { const s = new Sprite(T.cloud); s.blendMode = "multiply"; s.alpha = /^(frost|fm-)/.test(d.dir) ? 0.22 : 0.32; s.scale.set(0.7 + Math.random() * 0.4); s.x = Math.random() * mw - 150; s.y = Math.random() * mh - 100; this.over.addChild(s);
      this.anim.push((dt) => { s.x += dt * 3.2; s.y += dt * 0.8; if (s.x > mw) { s.x = -s.width; s.y = Math.random() * mh - 100; } }); }
    (d.flowers ?? []).forEach(([bx, by], i) => { const s = new Sprite(i % 2 ? T.fly1 : T.fly0); s.anchor.set(0.5); this.over.addChild(s);
      this.anim.push((_dt, t) => { s.x = bx * sx + Math.sin(t * 0.7 + i) * 14 + Math.sin(t * 2.3 + i) * 3; s.y = by * sy + Math.cos(t * 0.9 + i * 2) * 7 - 7; s.scale.x = (1.4 * Math.abs(Math.sin(t * 14 + i)) + 0.2) * 0.3; s.scale.y = 0.42; }); });
    // Lantern Night: paper lanterns on strings (glowing), and the town crowded into the square
    const glow = canvasTex(64, 64, (x) => { const gr = x.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, "rgba(255,200,110,.9)"); gr.addColorStop(0.35, "rgba(255,170,70,.4)"); gr.addColorStop(1, "rgba(255,150,50,0)"); x.fillStyle = gr; x.fillRect(0, 0, 64, 64); });
    const cols = [0xe8442a, 0xf2a020, 0xf2d040, 0xd83a7a, 0x3aa0d8];
    let n = 0;
    for (const [x1, y1, x2, y2] of d.lanterns ?? []) {
      const ax = x1 * sx, ay = y1 * sy, bx = x2 * sx, by = y2 * sy, sag = Math.hypot(bx - ax, by - ay) * 0.12;
      const at = (k: number): [number, number] => [ax + (bx - ax) * k, ay + (by - ay) * k + Math.sin(k * Math.PI) * sag];
      const line = new Graphics(); line.moveTo(ax, ay); for (let k = 0.05; k <= 1.001; k += 0.05) line.lineTo(...at(k)); line.stroke({ color: 0x2a1e14, width: 0.35, alpha: 0.8 });
      this.festive.addChild(line);
      const count = Math.max(3, Math.round(Math.hypot(bx - ax, by - ay) / 9));
      for (let i = 1; i < count; i++) {
        const [lx, ly] = at(i / count), col = cols[n++ % cols.length], ph = n * 1.7;
        const g2 = new Sprite(glow); g2.anchor.set(0.5); g2.blendMode = "add"; g2.scale.set(0.28); g2.position.set(lx, ly + 2.2);
        const lan = new Graphics().roundRect(-1.3, 0, 2.6, 3.2, 1.1).fill(col).rect(-0.8, -0.4, 1.6, 0.5).fill(0x2a1e14); lan.position.set(lx, ly);
        this.festive.addChild(g2, lan);
        this.anim.push((_dt, t) => { lan.rotation = Math.sin(t * 1.6 + ph) * 0.12; g2.alpha = 0.75 + Math.sin(t * 7 + ph) * 0.15; });
      }
    }
    this.festive.visible = false; this.over.addChild(this.festive);
    for (const [i, c] of (d.crowd ?? []).entries()) {
      // the crowd's own paintings are Mrs Crumb, Salt, the bun girl and Mr Pottle over and over, who stand about by name: strangers instead
      const f = this.figure(STRANGERS[i % STRANGERS.length]);
      if (f) {
        f.view.position.set(c.x * sx, c.y * sy); f.view.visible = false; const ph = Math.random() * 7; if (c.flip) f.body.scale.x *= -1;
        this.anim.push((_dt, t) => { f.body.y = -Math.max(0, Math.sin(t * 3 + ph)) * 0.6; });
        this.crowd.push(f.view); this.depth.push({ view: f.view, feet: f.view.y }); continue;
      }
      const tex = this.figTex[c.file];
      const body = makePuppet(tex, this.rig[c.file]), hh = this.rig[c.file]?.bot ?? tex.height, k = (c.h * sy * this.people) / hh;
      body.scale.set(c.flip ? -k : k, k); if (c.tint) for (const ch of body.children) (ch as Container).tint = Number.parseInt(c.tint.slice(1), 16);
      const v = new Container(), sh = new Sprite(T.shadow); sh.anchor.set(0.5); sh.scale.set((c.h * sy * this.people) / 90, (c.h * sy * this.people) / 180); sh.alpha = 0.7; v.addChild(sh, body);
      v.position.set(c.x * sx, c.y * sy); v.visible = false; const ph = Math.random() * 7;
      this.anim.push((_dt, t) => { body.y = -Math.max(0, Math.sin(t * 3 + ph)) * 0.6; }); // bobbing, cheering
      this.crowd.push(v); this.depth.push({ view: v, feet: v.y });
    }
    // the lighthouse works: each building stands once it is built (setBuilt)
    const bt = await Promise.all((d.builds ?? []).map((b) => Assets.load<Texture>(base + b.file)));
    (d.builds ?? []).forEach((b, i) => {
      const sp = new Sprite(bt[i]); sp.anchor.set(0.5, 1); const k = (b.h * sy) / bt[i].height; sp.scale.set(k);
      sp.position.set(b.x * sx, b.y * sy); sp.visible = false; this.builds.push({ flag: b.flag, view: sp }); this.depth.push({ view: sp, feet: sp.y });
    });
    this.ready = true;
  }

  private groundTex: Texture | null = null;
  /** A room narrower than the screen: its walls carry on to either side, fading into the shadow of the rest of the house (never black bars).
   *  b: the room with its walls, map px; the top two tiles are its back wall. */
  carryWalls(b: { x: number; y: number; w: number; h: number }): void {
    const g = this.groundTex; if (!g) return; const T = this.sx, { ax, ay, mw } = this.apronFrac, k = g.width / (mw + 2 * ax), top = 2 * this.sy, dark = new Graphics();
    const cut = (x: number, y: number, w: number, h: number): Texture => new Texture({ source: g.source, frame: new Rectangle(Math.round((x + ax) * k), Math.round((y + ay) * k), Math.floor(w * k), Math.floor(h * k)) });
    for (const side of [-1, 1]) {
      const wall = side < 0 ? b.x : b.x + b.w - T, back = cut(b.x, b.y, T, top), front = cut(side < 0 ? wall : wall + T * 0.25, b.y + top, T * 0.75, b.h - top);
      for (let i = 0; i < 12; i++) {
        const x = side < 0 ? b.x - (i + 1) * T : b.x + b.w + i * T;
        for (const [t, y, h] of [[back, b.y, top], [front, b.y + top, b.h - top]] as const) { const s = new Sprite(t); s.position.set(x, y); s.width = T + 0.4; s.height = h; this.under.addChild(s); }
        dark.rect(x, b.y + top, 0.7, b.h - top).fill({ color: 0x000000, alpha: 0.3 }).rect(x, b.y, T + 0.4, b.h).fill({ color: 0x120c08, alpha: Math.min(0.62, 0.06 + i * 0.08) });
      }
    }
    this.under.addChild(dark);
  }
  private builds: { flag?: string; until?: string; view: Sprite }[] = [];
  /** Shows the buildings whose flags are set. */
  setBuilt(has: (flag: string) => boolean): void { for (const b of this.builds) b.view.visible = (!b.flag || has(b.flag)) && !(b.until && has(b.until)); }

  private some: { view: Sprite; when: Cond; slide?: [number, number, number?]; x: number; y: number; on?: boolean }[] = [];
  /** Shows the things that are only there some of the time. */
  setSome(ok: (c: Cond) => boolean, level?: (flag: string) => number): void {
    if (level) this.level = level;
    for (const s of this.some) {
      const on = ok(s.when), first = s.on === undefined; s.on = on; if (!s.slide) { s.view.visible = on; continue; } if (!first) continue;
      let k = on ? 1 : 0; s.view.visible = on; const [dx, dy, quick] = s.slide;
      this.anim.push((dt) => { const to = s.on ? 1 : 0; if (k === to) return; k = to ? Math.min(1, k + dt / 0.55) : quick ? 0 : Math.max(0, k - dt / 0.55); const e = (1 - k) ** 2; s.view.position.set(s.x + dx * e, s.y + dy * e); s.view.alpha = quick ? 1 : Math.min(1, k * 2); s.view.visible = k > 0; });
    }
  }
  private level: (flag: string) => number = () => 1;
  /** Something that leans with the ship: over it goes, a little too far, and settles. */
  private heel(s: Sprite, [flag, deg, at]: [string, number, number], w: number, h: number): void {
    s.anchor.set(0.5, at); s.x += w / 2; s.y += h * at; let r: number | null = null, v = 0;
    this.anim.push((dt) => { const to = ((this.level(flag) - 1) * deg * Math.PI) / 180; if (r === null) r = to; for (let left = Math.min(dt, 0.25); left > 0; left -= 1 / 60) { v += ((to - r) * 34 - v * 5) / 60; r += v / 60; } s.rotation = r; });
  }

  private wellSprite: Sprite | null = null;
  /** God Lee: after Lee's Burst the old well lies broken (a prop takes its place) until it is rebuilt. */
  setWellBroken(b: boolean): void { if (this.wellSprite) this.wellSprite.visible = !b; }

  /** Lantern Night: lanterns lit (from sundown that night), and the crowd while the contest is on. */
  setFestival(lanterns: boolean, crowd: boolean): void { this.festive.visible = lanterns; for (const c of this.crowd) c.visible = crowd; }

  // The grey (Greyford, the Gloam): a drained copy of the ground and of everything standing on it is laid over the
  // painting, and fades away over a few seconds when the colour comes back.
  private greyWant = 0; private greyK = 0; private greyed = false; private greys: { s: Sprite; of: Sprite }[] | null = null;
  setGrey(on: boolean): void { this.greyWant = on ? 1 : 0; if (!this.greyed) { this.greyK = this.greyWant; this.greyed = this.ready; } }
  private fadeGrey(dt: number): void {
    this.greyK = Math.max(this.greyWant, this.greyK - dt / 4);
    if (this.greyK && !this.greys) {
      this.greys = [];
      const flat = this.under.children.filter((v) => v instanceof Sprite && (v.label === "flat" || v.texture.source === this.groundTex?.source));
      for (const v of [...flat, ...this.depth.map((d) => d.view)]) {
        const t = v instanceof Sprite && v.parent ? drainedCopy(v.texture, 0.5) : null; if (!t) continue;
        const of = v as Sprite, s = new Sprite(t); s.anchor.copyFrom(of.anchor); this.greys.push({ s, of });
        of.parent!.addChildAt(s, of.parent!.getChildIndex(of) + 1);
        const d = this.depth.find((q) => q.view === of); if (d) this.depth.push({ view: s, feet: d.feet + 0.001 });
        if (of.texture === this.groundTex) { battleBg.src = (t.source as unknown as { resource: CanvasImageSource }).resource; battleBg.w = t.width; battleBg.h = t.height; } // a fight here is grey as well
      }
    }
    if (!this.greys) return;
    for (const { s, of } of this.greys) { s.position.copyFrom(of.position); s.scale.set((of.scale.x * of.texture.width) / s.texture.width, (of.scale.y * of.texture.height) / s.texture.height); s.rotation = of.rotation; s.visible = of.visible; s.alpha = this.greyK * of.alpha; }
    if (!this.greyK) { this.dropGreys(); if (this.photo) { battleBg.src = this.photo.src; battleBg.w = this.photo.w; battleBg.h = this.photo.h; } }
  }
  private dropGreys(): void {
    for (const { s } of this.greys ?? []) { const i = this.depth.findIndex((d) => d.view === s); if (i >= 0) this.depth.splice(i, 1); s.destroy({ texture: true, textureSource: true }); }
    this.greys = null;
  }

  /** A painted figure for this look, or null (then the pixel sprite stays). `grey`: somebody whose colour has been drained. */
  figure(look: string, grey = false): Fig | null {
    const f = PEOPLE.figs[look], sheet = f && this.figTex[f.file];
    if (f && !sheet && this.ready && !this.asked.has(f.file)) { this.asked.add(f.file); this.folk(f.file); void personTex(f.file).then((t) => { this.figTex[f.file] = t; }, () => setTimeout(() => this.asked.delete(f.file), 3000)); } // somebody from another land, come along: here in a moment
    if (!f || !sheet) return null;
    const own = f.r ? new Texture({ source: sheet.source, frame: new Rectangle(...f.r) }) : sheet;
    const tex = grey ? drainedPeople[look] ??= drainedCopy(own) ?? own : own;
    const rig = f.still ? undefined : this.rig[f.r ? look : f.file], body = f.dog ? makeDog(tex) : makePuppet(tex, rig);
    const px = f.h * 16 * this.people, hh = rig ? rig.bot : tex.height * 0.97, scale = px / hh;
    const view = new Container(), sh = new Sprite(fxTextures().shadow); sh.anchor.set(0.5); sh.scale.set(px / (f.dog ? 40 : 90), px / (f.dog ? 90 : 180)); sh.alpha = 0.8;
    body.scale.set(scale); view.addChild(sh, body);
    return { view, body, flip: rig?.stance?.flip ?? 1, base: scale, face: 1, walk: 0, amt: 0, hpx: px, dog: !!f.dog };
  }

  update(dt: number, t: number): void { for (const a of this.anim) a(dt, t); this.fadeGrey(dt); }

  private gone = false;
  destroy(): void { this.gone = true; this.dropGreys();
    this.under.destroy({ children: true }); this.over.destroy({ children: true }); this.lit.destroy({ children: true }); for (const d of this.depth) d.view.destroy({ children: true });
    this.own?.destroy(true); this.own = undefined;
    for (const url of this.big.splice(0)) letGo(url);
  }
  /** A city's big pictures, kept while it is showing or loading. */
  private big: string[] = [];
}

/** Moves a figure: feet at x, y; facing -1 left / 1 right; moving (0..1). Legs cycle with distance (no sliding). */
export function poseFig(f: Fig, x: number, y: number, dist: number, moving: boolean, face: number, dt: number): void {
  // sideways share of this move: walking up or down the screen the feet step in place instead of sweeping
  if (dist > 0.01) f.side = (f.side ?? 1) + (Math.abs(x - f.view.x) / dist - (f.side ?? 1)) * Math.min(1, dt * 12);
  f.view.position.set(x, y);
  if (face) f.face = face;
  f.amt += ((moving ? 1 : 0) - f.amt) * Math.min(1, dt * 10);
  // legs turn exactly as fast as the ground goes by: a planted foot sweeps 2 x reach (scaled) per half cycle
  // (short or hidden legs, a robe or a long coat, can't sweep far: keep their steps from turning into a blur)
  const sweep = Math.max((2 * f.body.reach * f.base) / Math.PI, ((f.hpx ?? 24) * (f.dog ? 0.15 : 0.3)) / Math.PI);
  f.walk += sweep > 0.05 ? dist / sweep : 0;
  f.body.scale.x = Math.abs(f.body.scale.x) * f.face * f.flip;
  f.body.pose(f.walk, f.amt, f.side ?? 1);
}

