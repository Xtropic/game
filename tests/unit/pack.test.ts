// The packed build: tools/pack.mjs puts the small files in packs, src/core/files.ts reads them back.
// @ts-nocheck: this project has no types for node, and tools/pack.mjs is plain JavaScript
import { cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { check, lands, pack } from "../../tools/pack.mjs";

const PUBLIC = new URL("../../public-godlee", import.meta.url).pathname;
const count = (d: string): number => readdirSync(d, { recursive: true, withFileTypes: true }).filter((e) => e.isFile()).length;
let tmp: string, dist: string, src: string;
const put = (f: string, data: string | Buffer): void => { for (const root of [dist, src]) { mkdirSync(join(root, f, ".."), { recursive: true }); writeFileSync(join(root, f), data); } };
beforeEach(() => {
  tmp = mkdtempSync(join(tmpdir(), "pack-")); dist = join(tmp, "dist"); src = join(tmp, "src"); mkdirSync(dist); mkdirSync(src);
  writeFileSync(join(dist, "index.html"), "<html><head><title>God Lee</title></head></html>");
});
afterEach(() => { rmSync(tmp, { recursive: true, force: true }); vi.unstubAllGlobals(); vi.useRealTimers(); });

describe("packing a build", () => {
  it("keeps the real build, with 400 more small files, under 350 files and every byte of it", () => {
    for (const root of [dist, src]) cpSync(PUBLIC, root, { recursive: true, filter: (f) => !f.endsWith(".mp3") }); // the voices are on the Mac only, and have their own packer (tools/voice/pack.mjs)
    for (let i = 0; i < 400; i++) put(`painted/new-place-${i >> 2}/${i}.${i % 4 ? "webp" : "json"}`, Buffer.alloc(20_000 + i, i));
    const before = count(dist); pack(dist, false);
    expect(before).toBeGreaterThan(800);
    expect(count(dist)).toBeLessThan(350);
    expect(check(dist, src)).toEqual([]);
  }, 60_000);

  it("fails a build with a file in no pack, a changed file, or too many files", () => {
    put("map/a.webp", "aaa"); put("map/b.webp", "bbb"); pack(dist, false);
    expect(check(dist, src)).toEqual([]);
    writeFileSync(join(src, "map/c.webp"), "ccc"); writeFileSync(join(src, "map/a.webp"), "xxx");
    for (let i = 0; i < 400; i++) writeFileSync(join(dist, `${i}.txt`), "");
    expect(check(dist, src).join("\n")).toMatch(/at most 400[^]*a\.webp is not the same[^]*c\.webp is in no pack/);
  });

  it("leaves voices, sound effects and code alone", () => {
    for (const f of ["vo/index.json", "sfx/nothing-left.mp3", "assets/index.js"]) put(f, "{}");
    put("map/a.webp", "a"); pack(dist, false);
    for (const f of ["vo/index.json", "sfx/nothing-left.mp3", "assets/index.js"]) expect(existsSync(join(dist, f))).toBe(true);
    expect(existsSync(join(dist, "map"))).toBe(false);
  });

  it("puts a town's rooms in its land's pack, and a land the story shuts off in another", () => {
    const go = (map: string, to: string, when?: object) => ({ map, when, do: [{ goto: { map: to } }] });
    const l = lands({ steps: [go("gl-town", "gl-in-shop"), go("gl-in-shop", "gl-town"), go("gl-town", "gl-far", { stage: "g9" })] }, ["gl-town", "gl-in-shop", "gl-far"]);
    expect(l["gl-in-shop"]).toBe(l["gl-town"]); expect(l["gl-far"]).not.toBe(l["gl-town"]);
  });
});

describe("loading from packs", () => {
  /** A page showing the build in dist; returns the loader and what it asked for. */
  async function page(packed: boolean) {
    const asked: string[] = [];
    const meta = readFileSync(join(dist, "index.html"), "utf8").match(/name="packs" content="([^"]+)"/)?.[1];
    expect(!!meta).toBe(packed);
    vi.stubGlobal("document", { querySelector: () => (meta ? { getAttribute: () => meta } : null) });
    vi.stubGlobal("fetch", async (u: string) => { asked.push(u); return existsSync(join(dist, u)) ? new Response(readFileSync(join(dist, u))) : new Response("", { status: 404 }); });
    vi.resetModules();
    return { asked, files: await import("../../src/core/files"), Assets: (await import("pixi.js")).Assets };
  }

  for (const text of [false, true]) it(`reads each file back from ${text ? "text" : "binary"} packs, asking for a pack once and letting it go after`, async () => {
    put("map/list.json", '{"a":1}'); put("map/a.webp", Buffer.from([0, 255, 128, 7])); pack(dist, text);
    const { asked, files } = await page(true);
    vi.useFakeTimers();
    expect(await (await files.fetch("./map/list.json")).json()).toEqual({ a: 1 });
    expect([...new Uint8Array(await (await files.fetch("map/a.webp")).arrayBuffer())]).toEqual([0, 255, 128, 7]);
    const packs = () => asked.filter((u) => /map-0/.test(u)).length;
    expect(packs()).toBe(1);
    vi.advanceTimersByTime(181_000); await files.fetch("map/a.webp"); // kept three minutes since 24 December: a slow line should not fetch a town twice
    expect(packs()).toBe(2);
  });

  it("loads a file as before when it is in no pack, or the build isn't packed", async () => {
    put("map/a.webp", "a");
    const loose = await page(false); expect(await (await loose.files.fetch("map/a.webp")).text()).toBe("a"); expect(loose.asked).toEqual(["map/a.webp"]);
    pack(dist, false); writeFileSync(join(dist, "late.json"), "5");
    const { files } = await page(true); expect(await (await files.fetch("late.json")).json()).toBe(5); expect((await files.fetch("none.json")).ok).toBe(false);
  });

  it("tries a pack again after it failed to load", async () => {
    put("map/a.webp", "a"); pack(dist, false);
    const { files } = await page(true), good = globalThis.fetch; let fails = 2;
    vi.stubGlobal("fetch", (u: string) => (/map-0/.test(u) && fails-- > 0 ? Promise.reject(new Error("offline")) : good(u)));
    vi.useFakeTimers({ toFake: ["setTimeout", "clearTimeout"] }); // it waits a little longer before each go
    try {
      const got = files.fetch("map/a.webp"); await vi.advanceTimersByTimeAsync(4000); expect(await (await got).text()).toBe("a"); // two dropped goes go unnoticed
      vi.stubGlobal("fetch", (u: string) => (/map-0/.test(u) ? Promise.reject(new Error("offline")) : good(u))); await vi.advanceTimersByTimeAsync(200_000);
      const lost = expect(files.fetch("map/a.webp")).rejects.toThrow("offline"); await vi.advanceTimersByTimeAsync(60_000); await lost; // gone for good: whoever asked is told
      vi.stubGlobal("fetch", good); expect(await (await files.fetch("map/a.webp")).text()).toBe("a");
    } finally { vi.useRealTimers(); }
  });

  it("shares a texture until it is unloaded, and lets go of places left long ago but not what a recent one shares", async () => {
    for (const f of ["a", "b", "c", "both"]) put(`map/${f}.webp`, f); pack(dist, false);
    const close = vi.fn(); vi.stubGlobal("createImageBitmap", async () => ({ width: 2, height: 2, close }));
    const { files, Assets } = await page(true), load = (f: string) => Assets.load(`map/${f}.webp`);
    const a = await load("a"), both = await load("both");
    expect(await load("a")).toBe(a);
    files.cameTo(["map/a.webp", "map/both.webp"], 2); files.cameTo(["map/b.webp"], 2); files.cameTo(["map/c.webp", "map/both.webp"], 2);
    await vi.waitFor(() => expect(a.destroyed).toBe(true));
    await vi.waitFor(() => expect(close).toHaveBeenCalledTimes(1)); expect(both.destroyed).toBe(false);
    expect(await load("a")).not.toBe(a);
  });

  it("gives a picture that isn't complete until its bytes are in", async () => {
    put("map/a.webp", "a"); pack(dist, false);
    class Img extends EventTarget { real = ""; get complete() { return true; } get src() { return this.real; } set src(v: string) { this.real = v; } }
    vi.stubGlobal("Image", Img);
    const { files } = await page(true), im = Object.assign(new files.Image(), { src: "map/a.webp" }), lost = new files.Image(); lost.src = "map/none.webp";
    expect(im.complete).toBe(false);
    await vi.waitFor(() => { expect(im.src).toMatch(/^blob:/); expect(im.complete).toBe(true); expect(lost.src).toBe("map/none.webp"); });
  });
});

it("every file of the game that loads a picture or JSON does it through core/files", () => {
  const root = new URL("../../src/", import.meta.url).pathname, bad: string[] = [];
  for (const f of readdirSync(root, { recursive: true }) as string[]) {
    if (!f.endsWith(".ts") || /^(core\/files|audio\/voice|three\/)/.test(f)) continue; // voices have packs of their own; three/ is a test page
    const s = readFileSync(join(root, f), "utf8"), ours = s.match(/import \{([^}]*)\} from "[^"]*core\/files"/)?.[1].split(",").map((n) => n.trim()) ?? [];
    for (const [name, use] of [["Image", /new Image\(/], ["fetch", /(?<![\w.])fetch\(/]] as const) if (use.test(s) && !ours.includes(name)) bad.push(`${f}: import ${name} from core/files`);
  }
  expect(bad).toEqual([]);
});
it("gives up on a download that stops arriving, never on one that is only slow", async () => {
  const { download } = await import("../../src/core/files"); vi.useFakeTimers();
  const drip = (n: number, ends: boolean) => (_: string, o: { signal: AbortSignal }) => Promise.resolve(new Response(new ReadableStream({ start(c) {
    o.signal.addEventListener("abort", () => c.error(o.signal.reason)); for (let i = 1; i <= n; i++) setTimeout(() => { c.enqueue(new Uint8Array([64 + i])); if (i === n && ends) c.close(); }, i * 15_000); } })));
  try {
    vi.stubGlobal("fetch", drip(10, true)); const slow = download("a"); await vi.advanceTimersByTimeAsync(151_000); expect(await (await slow).text()).toBe("ABCDEFGHIJ");
    vi.stubGlobal("fetch", drip(1, false)); const dead = download("b").then(() => "came", () => "gave up"); await vi.advanceTimersByTimeAsync(36_000); expect(await dead).toBe("gave up");
  } finally { vi.useRealTimers(); vi.unstubAllGlobals(); }
});
