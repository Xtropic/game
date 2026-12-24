// Carrying a game from the Xbox to a phone. The save is squeezed small and cut into parts, and each part is one square
// code on the TV. The phone photographs them (in any order) and puts the save back together. Nothing goes over the internet.
// One part: "GL", two bytes that say which save it belongs to, the part's number, how many there are, then the data.
import qrcode from "qrcode-generator";
import jsQR from "jsqr";

/** Bytes of save in one code: small enough for a phone to read off a TV across a room. */
const ROOM = 444, HEAD = 6;

const through = async (bytes: Uint8Array, s: CompressionStream | DecompressionStream): Promise<Uint8Array> =>
  new Uint8Array(await new Response(new Blob([bytes as BlobPart]).stream().pipeThrough(s as unknown as ReadableWritablePair<Uint8Array, Uint8Array>)).arrayBuffer());
const mark = (b: Uint8Array): number => { let h = 0x811c9dc5; for (const x of b) h = Math.imul(h ^ x, 0x01000193) >>> 0; return (h ^ (h >>> 16)) & 0xffff; };

export async function toParts(text: string): Promise<Uint8Array[]> {
  const all = await through(new TextEncoder().encode(text), new CompressionStream("deflate-raw")), id = mark(all), n = Math.max(1, Math.ceil(all.length / ROOM));
  return Array.from({ length: n }, (_, i) => Uint8Array.from([71, 76, id >> 8, id & 255, i, n, ...all.subarray(i * ROOM, (i + 1) * ROOM)]));
}

/** Collects parts until a whole save is there. */
export class Gather {
  private id = -1;
  private got = new Map<number, Uint8Array>();
  total = 0;
  get have(): number { return this.got.size; }
  get done(): boolean { return this.total > 0 && this.have === this.total; }
  /** The first part still to come, counted from 1. */
  get next(): number { let i = 0; while (this.got.has(i)) i++; return i + 1; }
  /** "new", "again" (already had it) or "no" (not one of the game's codes). A part of another save starts afresh. */
  add(p: Uint8Array): "new" | "again" | "no" {
    if (p.length <= HEAD || p[0] !== 71 || p[1] !== 76 || !p[5] || p[4] >= p[5]) return "no";
    const id = (p[2] << 8) | p[3];
    if (id !== this.id || p[5] !== this.total) { this.got.clear(); this.id = id; this.total = p[5]; }
    if (this.got.has(p[4])) return "again";
    this.got.set(p[4], p); return "new";
  }
  /** The save's text, or null if it didn't come through whole. */
  async text(): Promise<string | null> {
    if (!this.done) return null;
    const all = Uint8Array.from([...this.got].sort((a, b) => a[0] - b[0]).flatMap(([, p]) => [...p.subarray(HEAD)]));
    try { return mark(all) === this.id ? new TextDecoder().decode(await through(all, new DecompressionStream("deflate-raw"))) : null; } catch { return null; }
  }
  /** Every part so far, to put away while the phone's camera is open (a phone short of memory loads the page afresh). */
  pack(): number[][] { return [...this.got.values()].map((p) => [...p]); }
}

/** The code's squares, row by row: true is dark. */
export function squares(part: Uint8Array): boolean[][] {
  const q = qrcode(0, "M"); q.addData(String.fromCharCode(...part), "Byte"); q.make();
  const n = q.getModuleCount(); return Array.from({ length: n }, (_, y) => Array.from({ length: n }, (_, x) => q.isDark(y, x)));
}
/** Finds a code in a picture. The picture is first made pure black and white, at a few strengths: the grain in a photo of a
 *  dark room round a TV otherwise hides the code from the reader (tested on imitation photos: none read without it, all with it). */
export function readSquares(d: { data: Uint8ClampedArray; width: number; height: number }): Uint8Array | null {
  const n = d.width * d.height, lum = new Uint8Array(n), count = new Uint32Array(256), bw = new Uint8ClampedArray(n * 4).fill(255);
  for (let i = 0; i < n; i++) count[(lum[i] = (d.data[i * 4] * 3 + d.data[i * 4 + 1] * 6 + d.data[i * 4 + 2]) / 10)]++;
  let bright = 255; for (let k = 0; bright > 0 && (k += count[bright]) < n * 0.02; ) bright--;
  for (const cut of [0.55, 0.4, 0.7, 0]) { // 0: the picture as it is
    if (cut) for (let i = 0; i < n; i++) bw[i * 4] = bw[i * 4 + 1] = bw[i * 4 + 2] = lum[i] > bright * cut ? 255 : 0;
    const r = jsQR(cut ? bw : d.data, d.width, d.height, { inversionAttempts: "dontInvert" });
    if (r?.binaryData.length) return Uint8Array.from(r.binaryData);
  }
  return null;
}
