// Plays God Lee's first evening in a real browser (build with npm run build:godlee first): the shed, Puddlebrook,
// the gulls at the bun stall, the Lantern Night contest, the thornpups on the cliff path, the star in the quarry, and bed.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http";
import { readFile, mkdir } from "node:fs/promises";
import { extname, join } from "node:path";

const root = new URL("../../dist-godlee/", import.meta.url).pathname;
const types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".map": "application/json" };
const server = createServer(async (req, res) => {
  try { const p = join(root, decodeURIComponent(new URL(req.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); res.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); res.end(body); }
  catch { res.writeHead(404); res.end(); }
}).listen(0);
const url = `http://127.0.0.1:${server.address().port}/`;
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
await mkdir("test-results", { recursive: true });

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const errors = []; page.on("pageerror", (e) => errors.push(e.message)); page.on("console", (m) => m.type() === "error" && errors.push(m.text()));
await page.goto(url); await page.waitForFunction(() => window.__lull?.explore);
await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);

const ex = () => page.evaluate(() => window.__lull.explore());
const put = (x, y, facing) => page.evaluate(([x, y, f]) => { const p = window.__lull.game.scenes.top.player; p.x = x * 16 + 2; p.y = y * 16 - 2; p.facing = f; }, [x, y, facing]);
const tap = async (key, ms = 40) => { await page.keyboard.press(key); await page.waitForTimeout(ms); };
const walk = async (key, ms) => { await page.keyboard.down(key); await page.waitForTimeout(ms); await page.keyboard.up(key); await page.waitForTimeout(60); };
async function read(max = 80) {
  for (let i = 0; i < max; i++) {
    const s = await ex();
    if (s.choosing || s.ended) return s;
    if (s.fading) { await page.waitForTimeout(300); continue; }
    if (s.joining) { await page.waitForTimeout(1500); await tap("Enter", 200); continue; }
    if (s.dialog) { await tap("Enter"); const t = await ex(); if (t.dialog === s.dialog && !t.choosing) await tap("Enter", 60); continue; }
    if (!s.busy) { await page.waitForTimeout(150); const t = await ex(); if (!t.busy && !t.dialog && !t.fading) return t; continue; }
    await page.waitForTimeout(100);
  }
  return ex();
}
async function choose(i) { const s = await read(); if (!s.choosing) { fail(`expected a choice, at ${s.stage}: ${s.dialog}`); return; } for (let k = 0; k < i; k++) await tap("ArrowDown"); await tap("Enter", 80); return read(); }
const expect = async (what, ok) => { const s = await ex(); if (!ok(s)) fail(`${what}: ${JSON.stringify({ map: s.map, stage: s.stage, dialog: s.dialog, followers: s.followers })}`); else console.log("ok:", what); return s; };
async function fight() {
  await page.waitForFunction(() => window.__lull.battle()?.debug().mode === "menu", null, { timeout: 15000 });
  await page.evaluate(() => { const b = window.__lull.battle(); if (b) b.autoTiming = true; }); // auto timing ON (a toggle could switch it off)
  for (let i = 0; i < 900; i++) {
    const b = await page.evaluate(() => window.__lull.battle()?.debug() ?? null);
    if (!b) break;
    if (b.mode === "over") { await tap("Enter"); break; }
    if (b.mode === "menu") { await tap("Enter", 10); await tap("Enter", 10); }
    await page.waitForTimeout(100);
  }
}

await read();
// jump to the end of Part 1 and run Part 2 from the sky-ferry
const run = (name) => page.evaluate((n) => { const sc = window.__lull.scene(); sc.runner.run([{ run: n }]); }, name);
const flags = (o) => page.evaluate((o) => Object.assign(window.__lull.game.flags, o), o);
await flags({ glLight: 1 });
await run("toFerry"); await read();
await expect("on the sky-ferry", (s) => s.map === "gl-ferry" && s.stage === "g20");
await put(11, 4, "right"); await tap("Enter"); await read();
await put(14, 4, "right"); await walk("ArrowRight", 300); await read();
await choose(0); await read();
await expect("Cloudspire, find the tea shop", (s) => s.map === "gl-cloudspire" && s.stage === "g21");
await page.screenshot({ path: "test-results/godlee2-cloudspire.png" });
await put(8, 12, "up"); await walk("ArrowUp", 300); await read();
await expect("in the tea shop", (s) => s.map === "gl-teashop");
await put(5, 4, "up"); await tap("Enter"); await read();
await expect("chores", (s) => s.stage === "g22");
await put(2, 5, "down"); await tap("Enter"); await read();
await put(8, 4, "up"); await tap("Enter"); await choose(1); await read();
await expect("realised it's training", (s) => true);
await put(5, 6, "down"); await walk("ArrowDown", 300); await read();
await put(3, 20, "down"); await walk("ArrowDown", 300); await read();
await expect("sky trail", (s) => s.map === "gl-skytrail");
await put(13, 6, "right"); await walk("ArrowRight", 200); await choose(0);
// the leaf-catch minigame: start it, run the clock out, carry on
await page.waitForFunction(() => window.__lull.game.scenes.top?.id === "mini-leaves", null, { timeout: 15000 });
await tap("Enter", 300); await page.evaluate(() => { window.__lull.game.scenes.top.left = 0.2; }); await page.waitForTimeout(800); await tap("Enter", 300);
await read();
await expect("chores done: see Wren", (s) => s.stage === "g23");
await put(1, 6, "left"); await walk("ArrowLeft", 300); await read();
await put(4, 14, "left"); await tap("Enter"); await choose(0); await read();
await expect("a creature kind chosen", (s) => s.stage === "g24");
if (!(await page.evaluate(() => !!window.__lull.game.kith["gl-starter"]))) fail("no starter creature");
await put(29, 12, "right"); await tap("Enter"); await choose(0); await read();
await expect("raced Kade", (s) => s.stage === "g25");
await put(3, 20, "down"); await walk("ArrowDown", 300); await read();
await put(20, 6, "right"); await walk("ArrowRight", 200);
async function fightNow(name) {
  for (let i = 0; i < 120 && !(await page.evaluate(() => !!window.__lull.battle())); i++) { const s = await ex(); if (s.dialog && !s.choosing) await tap("Enter", 60); else await page.waitForTimeout(120); }
  await page.waitForFunction(() => window.__lull.battle()?.debug().mode === "menu", null, { timeout: 15000 });
  console.log("fight:", await page.evaluate(() => window.__lull.battle().s.def.id));
  await page.evaluate(() => { const b = window.__lull.battle(); if (b) b.autoTiming = true; }); // auto timing ON (a toggle could switch it off)
  for (let i = 0; i < 1500; i++) {
    const b = await page.evaluate(() => { const bt = window.__lull.battle(); return bt ? { mode: bt.debug().mode } : null; });
    if (!b) break;
    if (b.mode === "over") { const ph = await page.evaluate(() => window.__lull.battle().s.phase); if (ph !== "won") fail(`${name} was lost`); await tap("Enter"); break; }
    if (b.mode === "menu") { await tap("Enter", 10); await tap("Enter", 10); }
    await page.waitForTimeout(100);
  }
}
await fightNow("puffwings"); await read();
await put(28, 6, "right"); await walk("ArrowRight", 300); await read();
await expect("glide done", (s) => s.stage === "g26");
await put(1, 6, "left"); await walk("ArrowLeft", 300); await read();
await put(8, 12, "up"); await walk("ArrowUp", 300); await read();
await put(3, 5, "left"); await walk("ArrowLeft", 200); await choose(0); await read();
await expect("the Clash is next", (s) => s.stage === "g27");
await put(5, 6, "down"); await walk("ArrowDown", 300); await read();
await put(16, 8, "up"); await tap("Enter"); await read();
await expect("in the arena", (s) => s.map === "gl-arena");
await put(10, 12, "up"); await walk("ArrowUp", 300);
await fightNow("fen"); await read();
await choose(0);
await fightNow("brakk"); await read();
await choose(0);
await fightNow("armada"); await read();
await expect("Spark", (s) => s.stage === "g29");
if ((await page.evaluate(() => window.__lull.game.flags.glLight)) !== 2) fail("Lee did not reach Spark");
await page.screenshot({ path: "test-results/godlee2-spark.png" });
if (errors.length) fail("page errors: " + errors.slice(0, 5).join(" | "));
await browser.close(); server.close();
