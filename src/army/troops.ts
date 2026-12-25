// The little people on an army battlefield: soldiers drawn once per kind and side, and the painted figure of whoever
// leads each company (the same paintings as everywhere else in the game).
import { Assets, Graphics, Texture, type Renderer } from "pixi.js";
import { paintedImage, paintedLeft } from "../battle/painted";
import { personFile } from "../world/painted";
import type { Kind } from "./army";
import type { Growth } from "./looks";

export type Troop = "ours" | "armada" | "gloam" | "bandits" | "land" | "straw";
interface Dress { coat: number; trim: number; hat: "cap" | "helm" | "rag" | "hood" | "straw"; hatC: number; skin: number; pony: number; }
const DRESS: Record<Troop, Dress> = {
  ours: { coat: 0x3a78e0, trim: 0xffd766, hat: "cap", hatC: 0x24509c, skin: 0xf0c09a, pony: 0xb87a44 },
  armada: { coat: 0x8c929c, trim: 0xd83a2a, hat: "helm", hatC: 0xb8bec8, skin: 0xd8b090, pony: 0x5a5a62 },
  gloam: { coat: 0x5c5470, trim: 0xd83a2a, hat: "helm", hatC: 0x8a849c, skin: 0xc8b4b0, pony: 0x3c3848 },
  bandits: { coat: 0x9a4a2c, trim: 0xe8c060, hat: "rag", hatC: 0xd83a2a, skin: 0xd8a070, pony: 0x7a5232 },
  land: { coat: 0xb05a9a, trim: 0xf8e0a0, hat: "hood", hatC: 0x7c3a6c, skin: 0xe0b08a, pony: 0xa08050 },
  straw: { coat: 0xb88a4a, trim: 0xd83a2a, hat: "straw", hatC: 0x9aa0a8, skin: 0xf0d880, pony: 0x7a5a3a },
};

/** One soldier, 20 wide and 30 tall with their feet at (0, 0), facing right. `stride` moves the legs. */
function drawSoldier(g: Graphics, k: Kind, d: Dress, stride: boolean): void {
  const dark = 0x241a16, up = k === "horse" ? -9 : 0;
  if (k === "horse") {
    for (const [x, dx] of [[-7, stride ? -3 : 0], [-4, stride ? 2 : 0], [5, stride ? 3 : 0], [8, stride ? -2 : 0]]) g.moveTo(x, -8).lineTo(x + dx, 0).stroke({ color: dark, width: 3.4, cap: "round" }).moveTo(x, -8).lineTo(x + dx, -0.5).stroke({ color: d.pony, width: 2, cap: "round" });
    g.moveTo(-10, -13).quadraticCurveTo(-15, -11, -14, -4).stroke({ color: dark, width: 2.6 });
    g.ellipse(0, -11, 11.5, 5.8).fill({ color: d.pony }).stroke({ color: dark, width: 1.2 });
    g.poly([7, -14, 12, -22, 18, -19, 18, -16, 13, -15, 11, -9]).fill({ color: d.pony }).stroke({ color: dark, width: 1.2 }).circle(14.6, -18.6, 0.8).fill({ color: dark });
  } else for (const [x, dx] of [[-2.6, stride ? -3 : 0], [2.6, stride ? 3 : 0]]) g.moveTo(x, -9).lineTo(x + dx, -1).stroke({ color: dark, width: 4, cap: "round" });
  if (k === "bow") g.moveTo(-6, -20 + up).lineTo(-9, -9 + up).stroke({ color: 0x6a4424, width: 3.4, cap: "round" }); // the quiver
  g.roundRect(-5.2, -19 + up, 10.4, 12, 3.4).fill({ color: d.coat }).stroke({ color: dark, width: 1.2 });
  g.rect(-5, -11.6 + up, 10, 1.8).fill({ color: d.trim });
  g.circle(0.6, -23 + up, 4.7).fill({ color: d.skin }).stroke({ color: dark, width: 1.2 }).circle(3, -23 + up, 0.8).fill({ color: dark });
  if (d.hat === "cap") g.moveTo(-4.6, -24 + up).arc(0.2, -24 + up, 4.9, Math.PI, 0).fill({ color: d.hatC }).rect(3, -25 + up, 4, 1.6).fill({ color: d.trim });
  else if (d.hat === "helm") g.moveTo(-5, -22.4 + up).arc(0.2, -23.4 + up, 5.3, Math.PI, 0).lineTo(5.4, -22.4 + up).fill({ color: d.hatC }).stroke({ color: dark, width: 1 }).moveTo(0, -29 + up).quadraticCurveTo(-5, -32 + up, -7, -26 + up).stroke({ color: d.trim, width: 2.4 });
  else if (d.hat === "rag") g.moveTo(-4.8, -24 + up).arc(0.2, -24 + up, 4.9, Math.PI, 0).fill({ color: d.hatC }).poly([-4.4, -25 + up, -10, -23 + up, -8, -27 + up]).fill({ color: d.hatC });
  else if (d.hat === "hood") g.moveTo(-5.4, -20 + up).arc(-0.2, -23.6 + up, 5.6, Math.PI * 0.85, Math.PI * 1.75).fill({ color: d.hatC });
  else g.ellipse(0, -26 + up, 7.5, 1.8).fill({ color: d.hatC }).moveTo(-4, -26 + up).arc(0, -26.4 + up, 4.2, Math.PI, 0).fill({ color: d.hatC });
  if (k === "pike") g.moveTo(3, -4 + up).lineTo(11, -34 + up).stroke({ color: 0x7a5530, width: 2, cap: "round" }).poly([9.4, -33 + up, 13.6, -34 + up, 12.4, -41 + up]).fill({ color: 0xe8ecf0 }).stroke({ color: dark, width: 0.8 });
  else if (k === "bow") g.moveTo(7, -24 + up).quadraticCurveTo(15, -15 + up, 7, -6 + up).stroke({ color: 0x7a4a20, width: 2.2 }).moveTo(7, -24 + up).lineTo(7, -6 + up).stroke({ color: 0xf8f0e0, width: 0.8 });
  else {
    g.moveTo(6, -13 + up).lineTo(13, -24 + up).stroke({ color: dark, width: 3.4, cap: "round" }).moveTo(6, -13 + up).lineTo(13, -24 + up).stroke({ color: 0xe8ecf0, width: 2, cap: "round" });
    if (k === "foot") g.circle(-5, -13 + up, 4.6).fill({ color: d.trim }).stroke({ color: dark, width: 1.2 }).circle(-5, -13 + up, 1.6).fill({ color: d.coat });
  }
}

const TEX = new Map<string, Texture>();
/** The painted soldiers (a row for each side, a column for each kind) and what grows on a field, cut from their sheets once they arrive. Until then the drawn ones do. */
const KINDS: Kind[] = ["foot", "pike", "bow", "horse"], SIDES: Troop[] = ["ours", "armada", "gloam", "bandits", "land", "straw"], GROWS: Growth[] = ["round", "pine", "palm", "mangrove", "bramble", "dead", "scrap", "spike"];
const GROWN = new Map<Growth, Texture>();
export const grown = (t: Growth): Texture | undefined => GROWN.get(t);
export async function paintArmy(): Promise<void> {
  if (GROWN.size) return;
  const cut = async (file: string, w: number, h: number, put: (cv: HTMLCanvasElement, col: number, row: number) => void): Promise<void> => {
    const url = `painted/army/${file}.webp`, img = (await Assets.load<Texture>(url)).source.resource as CanvasImageSource & { width: number; height: number };
    for (let y = 0; (y + 1) * h <= img.height; y++) for (let x = 0; (x + 1) * w <= img.width; x++) { const cv = document.createElement("canvas"); cv.width = w; cv.height = h; cv.getContext("2d")!.drawImage(img, x * w, y * h, w, h, 0, 0, w, h); put(cv, x, y); }
  };
  await cut("soldiers", 160, 184, (cv, x, y) => { const t = Texture.from({ resource: cv, resolution: 4, autoGenerateMipmaps: true }); for (const stride of [true, false]) TEX.set(`${KINDS[x]}${SIDES[y]}${stride}`, t); });
  await cut("growth", 160, 160, (cv, x, y) => { GROWN.set(GROWS[y * 4 + x], Texture.from({ resource: cv, autoGenerateMipmaps: true })); });
}
/** A soldier's picture (feet at the anchor FOOT). */
export function soldier(r: Renderer, k: Kind, t: Troop, stride: boolean): Texture {
  const key = `${k}${t}${stride}`, hit = TEX.get(key); if (hit) return hit;
  const g = new Graphics().rect(-20, -44, 40, 46).fill({ color: 0, alpha: 0.001 }); drawSoldier(g, k, DRESS[t], stride);
  const tex = r.generateTexture({ target: g, resolution: 4 }); g.destroy(); TEX.set(key, tex); return tex;
}
export const FOOT = { x: 0.5, y: 44 / 46 };
/** How tall the picture is, in the units drawSoldier uses. */
export const TALL = 46;

/** A round badge showing what a company fights with. */
export const KIND_WORD: Record<Kind, string> = { foot: "Swords", pike: "Spears", bow: "Bows", horse: "Riders" };
export function badge(g: Graphics, k: Kind, x: number, y: number, r: number, fill: number): void {
  const u = r / 10, w = { color: 0xffffff, width: 2.2 * u, cap: "round" as const };
  g.circle(x, y, r).fill({ color: fill }).stroke({ color: 0x1a120c, width: 1.8 * u });
  if (k === "foot") g.moveTo(x - 4 * u, y + 4 * u).lineTo(x + 5 * u, y - 5 * u).stroke(w).moveTo(x - 4.5 * u, y - 0.5 * u).lineTo(x + 0.5 * u, y + 4.5 * u).stroke(w);
  else if (k === "pike") g.moveTo(x - 5 * u, y + 5 * u).lineTo(x + 2.5 * u, y - 2.5 * u).stroke(w).poly([x + 0.5 * u, y - 3.5 * u, x + 6 * u, y - 6 * u, x + 3.5 * u, y - 0.5 * u]).fill({ color: 0xffffff });
  else if (k === "bow") g.moveTo(x - 1 * u, y - 6 * u).quadraticCurveTo(x + 6 * u, y, x - 1 * u, y + 6 * u).stroke(w).moveTo(x - 1 * u, y - 6 * u).lineTo(x - 1 * u, y + 6 * u).stroke({ color: 0xffffff, width: u }).moveTo(x - 5 * u, y).lineTo(x + 4 * u, y).stroke({ color: 0xffffff, width: 1.4 * u });
  else g.moveTo(x - 4 * u, y + 5 * u).lineTo(x - 4 * u, y - 1 * u).arc(x, y - 1 * u, 4 * u, Math.PI, 0).lineTo(x + 4 * u, y + 5 * u).stroke({ color: 0xffffff, width: 2.8 * u }); // a horseshoe
}

type Pic = HTMLImageElement | ImageBitmap | HTMLCanvasElement;
const figs = new Map<string, { fig: Texture; head: Texture; left: boolean; w: number; h: number } | "none" | "loading">();
/** The painted figure for a look, and their face for the cards. Undefined until it has loaded, or if there is none; `then` is called when it arrives. */
export function leader(look: string, then: () => void): { fig: Texture; head: Texture; left: boolean; w: number; h: number } | undefined {
  const hit = figs.get(look); if (hit) return typeof hit === "string" ? undefined : hit;
  const make = (img: Pic, left: boolean) => {
    const h = 200, w = Math.max(1, Math.round((img.width / img.height) * h)), fig = document.createElement("canvas"); fig.width = w; fig.height = h;
    const g = fig.getContext("2d")!; g.imageSmoothingQuality = "high"; g.drawImage(img, 0, 0, w, h);
    // the face: a square at the top of the painting, centred on the skin there (so not on a kite or a pole they carry), or on the body if none shows
    const px = g.getImageData(0, 0, w, h).data; let sum = 0, n = 0; for (let i = 3; i < px.length; i += 4) if (px[i] > 90) { sum += ((i - 3) / 4) % w; n++; }
    const body = n ? sum / n : w / 2, near: number[] = [];
    for (let i = 0; i < w * 48 * 4; i += 4) { const r = px[i], gr = px[i + 1], b = px[i + 2], x = (i / 4) % w; if (px[i + 3] > 200 && r > 130 && r - b > 25 && r - b < 125 && r - gr > 8 && r - gr < 75 && gr >= b - 5 && Math.abs(x - body) < 32) near.push(x); }
    near.sort((p, q) => p - q);
    const side = img.height * 0.27, cx = ((near.length > 30 ? near[near.length >> 1] : body) / w) * img.width, head = document.createElement("canvas"); head.width = head.height = 112;
    const q = head.getContext("2d")!; q.imageSmoothingQuality = "high"; q.drawImage(img, cx - side / 2, 0, side, side, 0, 6, 112, 112);
    const out = { fig: Texture.from(fig), head: Texture.from(head), left, w, h }; figs.set(look, out); return out;
  };
  const img = paintedImage(look); if (img?.width) return make(img, paintedLeft(look));
  const file = personFile(look); if (!file) { figs.set(look, "none"); return undefined; }
  figs.set(look, "loading");
  Assets.load<Texture>(file).then((t) => { make(t.source.resource as Pic, false); then(); }).catch(() => figs.set(look, "none"));
  return undefined;
}
