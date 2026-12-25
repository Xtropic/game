// The one way in for pictures and JSON. A published page may only hold so many files, so tools/pack.mjs packs the build's
// small files into a few packs and names their index in index.html (<meta name="packs">). In a packed build PixiJS's own
// Assets.load looks in the packs first, so it is used as ever; for fetch and Image, import the ones here, which stand in for
// the browser's (tests/unit/pack.test.ts fails if a file doesn't). A file in no pack, or in an unpacked build, loads as usual.
import { Assets, ImageSource, Texture } from "pixi.js";

/** path -> [pack, offset, length] */
interface Index { packs: string[]; files: Record<string, [number, number, number]> }
/** A pack is let go this long after its last use: by then a place has taken its pictures out, and a next visit asks again. */
const KEEP_MS = 180_000; // long enough to walk about a town and out again without downloading it twice

let index: Promise<Index> | null | undefined;
/** The pack index, or null when this build isn't packed (known at once, so nothing waits). */
function packs(): Promise<Index> | null {
  if (index !== undefined) return index;
  const at = typeof document === "undefined" ? null : document.querySelector?.('meta[name="packs"]')?.getAttribute("content");
  if (!at) return (index = null);
  const get = (): Promise<Index> => download(at).then((r) => r.json() as Promise<Index>);
  return (index = patient(get).catch((e) => { index = undefined; throw e; }));
}

const open = new Map<string, { data: Promise<Blob>; timer?: ReturnType<typeof setTimeout> }>();
/** A whole file, given up on once nothing has arrived for a while. However slow the line, a download that is still coming in carries on. */
export async function download(name: string, quiet = 20_000): Promise<Response> {
  const stop = new AbortController(), chunks: Uint8Array<ArrayBuffer>[] = []; let timer: ReturnType<typeof setTimeout> | undefined;
  const beat = (): void => { clearTimeout(timer); timer = setTimeout(() => stop.abort(new Error(`${name}: nothing for ${quiet / 1000} s`)), quiet); };
  try {
    beat(); const r = await globalThis.fetch(name, { signal: stop.signal }); if (!r.ok) throw new Error(`${name}: ${r.status}`);
    if (!r.body) return r;
    for (const from = r.body.getReader(); ;) { beat(); const { done, value } = await from.read(); if (done) return new Response(new Blob(chunks)); chunks.push(value); }
  } finally { clearTimeout(timer); }
}
async function readPack(name: string): Promise<Blob> {
  const r = await download(name);
  if (!name.endsWith(".json")) return r.blob();
  const b64 = await r.json() as string, quick = (Uint8Array as unknown as { fromBase64?: (s: string) => Uint8Array<ArrayBuffer> }).fromBase64;
  if (quick) return new Blob([quick.call(Uint8Array, b64)]);
  const text = atob(b64), bytes = new Uint8Array(text.length); // PACK_TEXT=1 packs: base64 in JSON
  for (let i = 0; i < text.length; i++) bytes[i] = text.charCodeAt(i);
  return new Blob([bytes]);
}
/** A dropped connection comes back: asks again after 1, 2, 4 and then 5 seconds (about 40 in all) before giving up. */
async function patient<T>(get: () => Promise<T>, tries = 10): Promise<T> {
  for (let i = 0; ; i++) try { return await get(); } catch (e) { if (i >= tries - 1) throw e; await new Promise((r) => setTimeout(r, Math.min(5000, 1000 * 2 ** i))); }
}
function packData(name: string): Promise<Blob> {
  let p = open.get(name);
  if (!p) { p = { data: patient(() => readPack(name)) }; open.set(name, p); p.data.catch(() => open.delete(name)); }
  const mine = p, letGo = (): void => { if (open.get(name) === mine) open.delete(name); };
  clearTimeout(p.timer); p.timer = setTimeout(letGo, KEEP_MS);
  return p.data;
}

const TYPES: Record<string, string> = { webp: "image/webp", jpg: "image/jpeg", png: "image/png", json: "application/json" };
const clean = (path: string): string => path.replace(/^(\.?\/)+/, "");
/** The file out of its pack, or null if it isn't in one. */
async function packed(path: string): Promise<Blob | null> {
  const ix = await packs(), at = ix?.files[clean(path)]; if (!ix || !at) return null;
  return (await packData(ix.packs[at[0]])).slice(at[1], at[1] + at[2], TYPES[path.split(".").pop()!] ?? "");
}

/** Downloads the packs these files are in, one after another, so they are here when they are wanted. */
export function warm(paths: string[]): void {
  const ix = packs(); if (!ix) return;
  void ix.then(async (x) => { for (const n of new Set(paths.map((p) => x.files[clean(p)]?.[0]).filter((v) => v !== undefined))) await packData(x.packs[n]); }).catch(() => {});
}

export async function fetch(path: string): Promise<Response> {
  const b = packs() && await packed(path);
  return b ? new Response(b) : globalThis.fetch(path);
}

const textures = new Map<string, Promise<Texture>>();
/** Made straight from the bytes, the way PixiJS makes its own: no blob: address, which a page's rules may refuse to fetch. */
async function texture(path: string): Promise<Texture> {
  const b = await packed(path); if (!b) throw new Error(`${path} is in no pack`);
  return new Texture({ source: new ImageSource({ resource: await createImageBitmap(b), alphaMode: "premultiply-alpha-on-upload", label: path }), label: path });
}
if (packs()) {
  const load = Assets.load.bind(Assets) as (...a: unknown[]) => Promise<unknown>, unload = Assets.unload.bind(Assets);
  Assets.load = (async (what: unknown, ...rest: unknown[]) => {
    const path = typeof what === "string" ? clean(what) : ""; if (!(await packs())!.files[path]) return load(what, ...rest);
    let t = textures.get(path);
    if (!t) { t = texture(path); textures.set(path, t); t.catch(() => textures.delete(path)); }
    return t;
  }) as typeof Assets.load;
  Assets.unload = async (what) => {
    const path = typeof what === "string" ? clean(what) : "", t = textures.get(path); if (!t) return unload(what);
    textures.delete(path); (await t).destroy(true);
  };
}

/** An <img> whose src may name a packed file. Until its bytes arrive it is not complete, like any picture still loading. */
export const Image = function (): HTMLImageElement {
  const im = new globalThis.Image(); if (!packs()) return im;
  Object.defineProperty(im, "complete", { configurable: true, get: () => false });
  Object.defineProperty(im, "src", { configurable: true, get: () => "", set: (path: string) => {
    const set = (src: string): void => { for (const k of ["complete", "src"]) Reflect.deleteProperty(im, k); im.src = src; };
    void packed(path).catch(() => null).then((b) => {
      if (!b) return set(path); // not packed (or its pack won't load): the browser tries, and calls onload or onerror as usual
      const url = URL.createObjectURL(b), done = (): void => URL.revokeObjectURL(url);
      im.addEventListener("load", done, { once: true }); im.addEventListener("error", done, { once: true });
      set(url);
    });
  } });
  return im;
} as unknown as new () => HTMLImageElement;

const recent: string[][] = [];
/** Lets a picture go at once. Closing the bitmap frees it now rather than whenever the browser gets round to it, which is
 *  safe only here: a battle is painted on the last place's ground (world/painted.ts battleBg), never on an older one's. */
async function letGo(path: string): Promise<void> {
  const t = await textures.get(clean(path))?.catch(() => undefined), bitmap = t?.source?.resource as Partial<ImageBitmap> | undefined;
  await Assets.unload(path); bitmap?.close?.();
}
/** Lee has come to a place that uses these pictures (its ground first): the last few places keep theirs, so a house and
 *  back is instant, and older ones let go. A big painting is about 45 MB once unpacked, and an Xbox can't hold them all. */
export function cameTo(paths: string[], keep = 4): void {
  const at = recent.findIndex((p) => p[0] === paths[0]); if (at >= 0) recent.splice(at, 1);
  recent.push(paths);
  while (recent.length > keep) { const old = recent.shift()!; for (const p of old) if (!recent.some((r) => r.includes(p))) void letGo(p); }
}
