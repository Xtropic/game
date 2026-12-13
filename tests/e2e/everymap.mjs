// Visits every God Lee map and checks it shows a painting (never the old pixel tiles); screenshots each to
// test-results/maps/<map>.png for review.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http";
import { readFile, mkdir, readdir } from "node:fs/promises";
import { extname, join } from "node:path";

const root = new URL("../../dist-godlee/", import.meta.url).pathname;
const types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg" };
const server = createServer(async (req, res) => {
  try { const p = join(root, decodeURIComponent(new URL(req.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); res.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); res.end(body); }
  catch { res.writeHead(404); res.end(); }
}).listen(0);
const url = `http://127.0.0.1:${server.address().port}/`;
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
await mkdir("test-results/maps", { recursive: true });
const maps = (await readdir(new URL("../../data/maps/", import.meta.url).pathname)).filter((f) => f.startsWith("gl-")).map((f) => f.slice(0, -5)).sort();
const only = process.argv.slice(2); const list = only.length ? only : maps;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const errors = []; page.on("pageerror", (e) => errors.push(e.message));
await page.goto(url); await page.waitForFunction(() => window.__lull?.explore);
await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);
// get past the opening
for (let i = 0; i < 60; i++) { const s = await page.evaluate(() => window.__lull.explore()); if (!s.dialog && !s.busy && !s.fading) break; await page.keyboard.press("Enter"); await page.waitForTimeout(80); }
for (const m of list) {
  const spot = JSON.parse(await readFile(new URL(`../../data/maps/${m}.json`, import.meta.url), "utf8"));
  // a walkable tile near the middle
  const rows = spot.rows, L = spot.legend, walk = new Set(["grass", "path", "cobble", "sand", "plank", "snow", "trail", "cavefloor", "flowers", "bridge", "steps"]);
  let best = null, cy = rows.length / 2, cx = rows[0].length / 2;
  rows.forEach((r, y) => [...r].forEach((c, x) => { if (walk.has(L[c]) && (!best || Math.hypot(x - cx, y - cy) < Math.hypot(best[0] - cx, best[1] - cy))) best = [x, y]; }));
  await page.evaluate(([m, x, y]) => { const sc = window.__lull.scene(); sc.load(m, x * 16 + 2, y * 16 - 2, "down"); }, [m, best[0], best[1]]);
  let ok = false;
  for (let i = 0; i < 60; i++) { ok = await page.evaluate(() => { const sc = window.__lull.scene(); return !!sc.painted?.ready && sc.world.renderable; }); if (ok) break; await page.waitForTimeout(150); }
  await page.waitForTimeout(400);
  await page.screenshot({ path: `test-results/maps/${m}.png` });
  if (!ok) fail(`${m}: no painting showing`); else console.log("ok:", m);
}
if (errors.length) fail("page errors: " + errors.slice(0, 5).join(" | "));
await browser.close(); server.close();
