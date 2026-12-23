// Photographs places at TV size: SHOTS='[["name","map",x,y,{flags}, "a fight to start there"]]' OUT=<folder> DIST=<build> node tests/e2e/shots.mjs
import { createRequire } from "node:module"; const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url)), out = process.env.OUT ?? "test-results"; mkdirSync(out, { recursive: true });
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { width: 1920, height: 1080 } }); page.on("pageerror", (e) => { console.error("ERROR", e.message); process.exitCode = 1; }); page.setDefaultTimeout(30000);
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.waitForFunction(() => window.__lull?.explore);
  await page.evaluate(() => { const l = window.__lull; Object.assign(l.game.flags, { opened: true, stage: "g23", glKind: true, "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1 }); });
  await page.waitForTimeout(600); // the opening's first line has come up by now, and is put away below
  for (const [n, m, x, y, f, fight] of JSON.parse(process.env.SHOTS)) {
    await page.evaluate(([m, x, y, f]) => { const l = window.__lull; Object.assign(l.game.flags, f ?? {}); const s = l.scene(); s.runner.queue = []; s.runner.waiting = false; s.dialog.close?.(); l.goto(m, x, y); l.game.scenes.top.changed?.(); s.joins.queue = []; if (s.joins.showing) s.joins.close(); /* no welcome cards over the picture */ }, [m, x, y, f]);
    await page.waitForFunction(() => { const s = window.__lull.scene(); return s.painted?.ready && s.world.renderable; }, null, { polling: 100 }).catch(async () => console.error("no painting:", n, await page.evaluate(() => { const s = window.__lull.scene(); return JSON.stringify([s.map.file.id, !!s.painted, s.painted?.ready, s.world.renderable]); })));
    await page.waitForTimeout(700);
    if (fight) { await page.evaluate((id) => { window.__lull.scene().runner.run([{ battle: id, win: [] }]); }, fight); await page.waitForTimeout(3500); await page.keyboard.press("Enter"); await page.waitForTimeout(2500); }
    await page.screenshot({ path: join(out, `${n}.jpg`), type: "jpeg", quality: 85 }); console.log(n);
    if (fight) { await page.reload(); await page.waitForFunction(() => window.__lull?.explore); await page.waitForTimeout(600); } // a fight is left by starting again
  }
} finally { await b.close(); server.close(); }
