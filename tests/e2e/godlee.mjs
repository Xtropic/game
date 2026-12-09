// Plays God Lee's first evening in a real browser (build with npm run build:godlee first): the shed, Puddlebrook,
// the Lantern Night contest, the thornpups on the cliff path, the star in the quarry, and bed.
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
  await page.keyboard.press("KeyT");
  for (let i = 0; i < 900; i++) {
    const b = await page.evaluate(() => window.__lull.battle()?.debug() ?? null);
    if (!b) break;
    if (b.mode === "over") { await tap("Enter"); break; }
    if (b.mode === "menu") { await tap("Enter", 10); await tap("Enter", 10); }
    await page.waitForTimeout(100);
  }
}

await read();
await expect("starts in Lee's shed with Charlee", (s) => s.map === "gl-shed" && s.stage === "g1" && s.followers.includes("ash"));
await page.screenshot({ path: "test-results/godlee-shed.png" });
await put(4, 5, "down"); await walk("ArrowDown", 400);
await expect("out into Puddlebrook", (s) => s.map === "gl-puddlebrook");
await put(7, 6, "left"); await tap("Enter"); await read();
await expect("Mum sends Lee to the Mayor", (s) => s.stage === "g2");
await page.screenshot({ path: "test-results/godlee-town.png" });
await put(14, 9, "up"); await tap("Enter"); await read();
await put(17, 11, "up"); await tap("Enter"); await read();
await expect("entered in the contest", (s) => s.stage === "g3");
await put(17, 11, "up"); await tap("Enter"); await choose(0); await choose(1);
await expect("the Launcher flies off east", (s) => s.stage === "g4");
await page.screenshot({ path: "test-results/godlee-contest.png" });
await put(30, 12, "right"); await walk("ArrowRight", 400);
await expect("onto the cliff path", (s) => s.map === "gl-cliffpath");
await put(11, 5, "right"); await page.keyboard.down("ArrowRight");
await page.waitForFunction(() => window.__lull.explore().dialog || window.__lull.battle(), null, { timeout: 8000 }); await page.keyboard.up("ArrowRight");
await read(); await fight(); await read();
await expect("thornpups beaten", (s) => s.stage === "g5");
await put(32, 4, "right"); await walk("ArrowRight", 400);
await expect("into the quarry", (s) => s.map === "gl-quarry");
await put(2, 7, "right"); await walk("ArrowRight", 200); await read();
await expect("the quarry", (s) => s.stage === "g6");
await put(8, 8, "right"); await walk("ArrowRight", 300); await choose(0); await read();
await expect("home after the star", (s) => s.stage === "g7" && s.map === "gl-puddlebrook");
await page.screenshot({ path: "test-results/godlee-night.png" });
await put(11, 6, "up"); await walk("ArrowUp", 400);
await put(3, 5, "left"); await walk("ArrowLeft", 300); await read();
await expect("the first evening ends", (s) => s.ended || s.stage === "g8");
if (errors.length) fail("page errors: " + errors.slice(0, 5).join(" | "));
await browser.close(); server.close();
