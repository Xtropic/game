// The Island Maker: the basin in the lamp room wakes, the god-sim runs, and the island is kept in the save.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http";
import { readFile, mkdir } from "node:fs/promises";
import { extname, join } from "node:path";

const root = process.env.DIST ? process.env.DIST + "/" : new URL("../../dist-godlee/", import.meta.url).pathname; // DIST=<folder> plays another build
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
const flags = (o) => page.evaluate((o) => Object.assign(window.__lull.game.flags, o), o);
const goto = (map, x, y) => page.evaluate(([m, x, y]) => window.__lull.scene().runner.run([{ goto: { map: m, x, y, facing: "down" } }]), [map, x, y]);
const settle = async () => { for (let i = 0; i < 40; i++) { const s = await ex(); if (!s.fading && !s.busy) break; await page.waitForTimeout(150); } };
const talkAt = async (x, y, f) => { await put(x, y, f); await page.waitForTimeout(150); await tap("Enter", 200); return read(); };

await read();
await flags({ stage: "g34", glSpark: true, glLight: 4 });
await goto("gl-lamproom", 10, 3); await settle(); await read();
await put(10, 3, "up"); await page.waitForTimeout(150); await tap("Enter", 200);
for (let i = 0; i < 12; i++) { const s = await ex(); if ((await page.evaluate(() => window.__lull.game.scenes.top.id)) === "island") break; if (s.dialog) await tap("Enter", 120); else await page.waitForTimeout(150); }
const top = () => page.evaluate(() => window.__lull.game.scenes.top.id);
if ((await top()) !== "island") fail("the basin didn't open the Island Maker"); else console.log("ok: the basin opens the Island Maker");
await tap("Enter", 200); // past the intro
// raise a mountain range, then rain on it
await page.keyboard.down("Enter"); await page.waitForTimeout(1500); await page.keyboard.up("Enter");
for (const k of ["ArrowLeft", "ArrowLeft", "ArrowLeft"]) { await tap(k, 120); await page.keyboard.down("Enter"); await page.waitForTimeout(900); await page.keyboard.up("Enter"); }
await tap("KeyL", 120); await tap("KeyL", 120); // to Rain
await page.keyboard.down("Enter"); await page.waitForTimeout(800); await page.keyboard.up("Enter");
await tap("KeyL", 120); await tap("KeyL", 120); // past Seeds to Volcano
for (let i = 0; i < 8; i++) await tap("ArrowUp", 110);
await tap("Enter", 200);
await tap("KeyL", 120); await tap("KeyL", 120); // past Wind to Life
for (let i = 0; i < 8; i++) await tap("ArrowDown", 110);
for (let i = 0; i < 3; i++) await tap("ArrowRight", 110);
await tap("Enter", 200);
await tap("KeyQ", 100); await page.waitForTimeout(6000);
const st = await page.evaluate(() => { const s = window.__lull.game.scenes.top.sim; return { year: s.year, vents: s.vents.length, groups: s.groups.length, land: Array.from(s.h).filter((h) => h > 0).length, done: [...s.done] }; });
console.log("island:", JSON.stringify(st));
if (st.year < 100 || st.groups < 1 || st.land < 30) fail("island didn't run: " + JSON.stringify(st)); else console.log("ok: land, rain, volcano and life all work");
await page.screenshot({ path: "test-results/island.png" });
await tap("Escape", 300); await settle(); await read();
const saved = await page.evaluate(() => ({ island: typeof window.__lull.game.flags.island, len: (window.__lull.game.flags.island || "").length, top: window.__lull.game.scenes.top.id, gl: window.__lull.game.flags.glIsland }));
if (saved.island !== "string" || saved.len < 1000 || !saved.gl) fail("island not saved: " + JSON.stringify(saved)); else console.log("ok: the island is kept in the save");
// open again: same island
await put(10, 3, "up"); await page.waitForTimeout(150); await tap("Enter", 400);
const again = await page.evaluate(() => { const s = window.__lull.game.scenes.top; return s.id === "island" ? s.sim.year : -1; });
if (again < 100) fail("re-opened island lost its years: " + again); else console.log("ok: re-opened island remembers year " + again);
await tap("Enter", 200);
// a showcase island for the record: hills, rain, seeds, a few hundred years
await page.evaluate(() => { const sc = window.__lull.game.scenes.top, s = sc.sim;
  for (let x = 5; x < 27; x++) for (let y = 3; y < 17; y++) { const d = Math.hypot((x - 16) / 11, (y - 10) / 7); if (d < 1) for (let k = 0; k < (1 - d) * 14 + 2; k++) s.use("raise", x, y); }
  for (let k = 0; k < 14; k++) { s.use("raise", 15, 8); s.use("raise", 16, 9); s.use("raise", 15, 10); }
  for (let t = 0; t < 160; t++) { s.use("seeds", 8 + (t % 16), 6 + (t % 9)); s.tick(); } });
await page.waitForTimeout(800);
await page.screenshot({ path: "test-results/island-showcase.png" });
await tap("Escape", 300);
if (errors.length) fail("page errors: " + errors.slice(0, 3).join(" | "));
await browser.close(); server.close();
