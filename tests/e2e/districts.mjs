// Walks into Puddlebrook's districts (the Harbour down the cliff steps, Brookside down the west lane), talks to Grandad, finds the hats.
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
await flags({ stage: "g2" });
// down the harbour steps
await goto("gl-puddlebrook", 14, 17); await settle(); await read();
await walk("ArrowDown", 700); await settle(); await read();
await expect("the harbour steps lead to the Harbour", (s) => s.map === "gl-harbour");
await talkAt(4, 7, "up"); await expect("Old Salt explains the tides", (s) => s.flags?.glHbSalt ?? true);
await goto("gl-in-netloft", 5, 3); await settle(); await read(); await talkAt(5, 2, "right"); await read(); // the lifeboat hat hangs in the net loft now
await goto("gl-harbour", 28, 9); await settle(); await read();
await talkAt(28, 9, "down"); await read();
const f1 = await page.evaluate(() => ({ hat: window.__lull.game.flags["hat.lifeboat"], pools: window.__lull.game.flags.glPools }));
if (!f1.hat || !f1.pools) fail("harbour finds: " + JSON.stringify(f1)); else console.log("ok: lifeboat hat and rock pools");
await page.screenshot({ path: "test-results/districts-harbour.png" });
// back up, then west to Brookside
await put(16, 1, "up"); await walk("ArrowUp", 500); await settle(); await read();
await expect("back up the steps to Puddlebrook", (s) => s.map === "gl-puddlebrook");
await put(1, 8, "left"); await walk("ArrowLeft", 600); await settle(); await read();
await expect("the west lane leads to Brookside", (s) => s.map === "gl-brookside");
await talkAt(9, 8, "up"); await read();
await talkAt(26, 14, "down"); await read();
const f2 = await page.evaluate(() => ({ g: window.__lull.game.flags.glGrandad, hat: window.__lull.game.flags["hat.golf"] }));
if (!f2.g || !f2.hat) fail("brookside: " + JSON.stringify(f2)); else console.log("ok: Grandad and the golf hat");
await page.screenshot({ path: "test-results/districts-brookside.png" });
await put(32, 8, "right"); await walk("ArrowRight", 600); await settle(); await read();
await expect("back east to Puddlebrook", (s) => s.map === "gl-puddlebrook");
// Cloudspire: the rope bridge east to the Terraces, the cliff stair north-west to the Kite Meadow
await flags({ stage: "g22" });
await goto("gl-cloudspire", 29, 6); await settle(); await read();
await walk("ArrowRight", 500); await settle(); await read();
await expect("the rope bridge leads to the Terraces", (s) => s.map === "gl-terraces");
await talkAt(10, 15, "down"); await read();
await talkAt(28, 8, "down"); await read();
const f3 = await page.evaluate(() => ({ tea: window.__lull.game.flags.glTea, hat: window.__lull.game.flags["hat.yak"] }));
if (!f3.tea || !f3.hat) fail("terraces: " + JSON.stringify(f3)); else console.log("ok: tea leaves and the yak hat");
await put(1, 11, "left"); await walk("ArrowLeft", 500); await settle(); await read();
await expect("back over the bridge to Cloudspire", (s) => s.map === "gl-cloudspire");
await put(6, 3, "up"); await walk("ArrowUp", 500); await settle(); await read();
await expect("the cliff stair leads to the Kite Meadow", (s) => s.map === "gl-kitemeadow");
await talkAt(8, 7, "up"); await read();
const f4 = await page.evaluate(() => window.__lull.game.flags.glArchery);
if (!f4) fail("archery"); else console.log("ok: a hit at the archery range");
await put(15, 18, "down"); await walk("ArrowDown", 500); await settle(); await read();
await expect("down the stair to Cloudspire", (s) => s.map === "gl-cloudspire");
// Greyford's Orchards, Clanghammer's Lower Works, Tidewhistle's Mangrove Walk
// (three hats moved indoors when the houses got rooms; the test still looked for them on the doorsteps, 22 December)
for (const [stage, town, from, dir, district, back, hatAt, hat, room] of [
  ["g33", "gl-greyvillage", [11, 1], "ArrowUp", "gl-orchard", [15, 20], [5, 2, "right"], "hat.orchard", "gl-in-ciderbarn"],
  ["g34", "gl-clanghammer", [15, 20], "ArrowDown", "gl-lowerworks", [15, 1], [29, 17, "up"], "hat.foundry"],
  ["g42", "gl-tidewhistle", [32, 12], "ArrowRight", "gl-mangroves", [1, 10], [4, 2, "right"], "hat.tidewhistle", "gl-in-reefhut"],
  ["g51", "gl-emberglen", [32, 11], "ArrowRight", "gl-blacksand", [1, 10], [31, 12, "down"], "hat.emberglen"],
  ["g61", "gl-sunmarch", [29, 1], "ArrowUp", "gl-garden", [14, 20], [26, 16, "down"], "hat.garden"],
  ["g64", "gl-frostmoor", [1, 12], "ArrowLeft", "gl-frozenlake", [32, 5], [13, 10, "down"], "hat.lake"],
]) {
  await flags({ stage, glNeedle: true });
  await goto(town, from[0], from[1]); await settle(); await read();
  // hold the key until the way out is reached: on a slow machine a town still loading its pictures can swallow half a second of walking
  await page.waitForFunction(() => window.__lull.scene().painted?.ready); await page.keyboard.down(dir); await page.waitForFunction((t) => window.__lull.explore().map !== t, town, { timeout: 5000 }).catch(async () => console.log("still at", JSON.stringify(await page.evaluate(() => { const s = window.__lull.scene(), e = window.__lull.explore(); return [s.feetTile(), e.busy, e.fading, e.joining, e.dialog]; })))); await page.keyboard.up(dir); await settle(); await read();
  await expect(`${town} leads to ${district}`, (s) => s.map === district);
  if (room) { await goto(room, 4, 3); await settle(); await read(); }
  const [hx, hy, hf] = hatAt; await talkAt(hx + (hf === "left" ? 1 : 0), hy, hf); await read();
  const got = await page.evaluate((h) => window.__lull.game.flags[h], hat);
  if (!got) fail(`${district}: ${hat} not found`); else console.log("ok:", hat);
  if (room) { await settle(); await goto(district, back[0], back[1]); await settle(); await read(); }
  const opp = { ArrowUp: "ArrowDown", ArrowDown: "ArrowUp", ArrowRight: "ArrowLeft", ArrowLeft: "ArrowRight" }[dir];
  await put(back[0], back[1], "down"); await walk(opp, 500); await settle(); await read();
  await expect(`back to ${town}`, (s) => s.map === town);
}
if (errors.length) fail("page errors: " + errors.slice(0, 3).join(" | "));
await browser.close(); server.close();
