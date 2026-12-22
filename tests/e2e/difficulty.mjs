// The Difficulty setting changes the foes in every God Lee fight, through the game's own path (critter audit 12: it did
// nothing before Lee had any Light). DIST=<build> node tests/e2e/difficulty.mjs
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { mkdirSync } from "node:fs"; import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { extname, join, resolve } from "node:path";
const root = resolve(process.env.DIST ?? "dist-godlee"), types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
mkdirSync("test-results", { recursive: true });
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { width: 1920, height: 1080 } }); await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.waitForFunction(() => window.__lull?.explore, null, { timeout: 120000 });
  // the opening screen offers all three, and Hard can be chosen there (Mathew 22 Dec: "there should be an option to put the game difficulty on hard as well")
  { const t = await b.newPage({ viewport: { width: 1920, height: 1080 } }); await t.goto(`http://127.0.0.1:${server.address().port}/?tv&title`); await t.waitForFunction(() => window.__lull?.game?.scenes.top?.items, null, { timeout: 120000 });
    await t.waitForTimeout(1500); await t.keyboard.press("Enter"); await t.waitForTimeout(500); await t.keyboard.press("ArrowDown"); await t.waitForTimeout(400); await t.screenshot({ path: "test-results/difficulty-title.png" });
    const seen = await t.evaluate(() => { const s = window.__lull.game.scenes.top, W = s.W, H = s.H, box = (o) => { const r = o.getBounds(); return { s: o.text, x: r.x, y: r.y, r: r.x + r.width, b: r.y + r.height }; }; return { W, H, hint: box(s.hint), items: s.items.filter((o) => o.visible).map(box) }; });
    const off = [...seen.items, seen.hint].filter((o) => o.b > seen.H * 0.95 || o.r > seen.W * 0.95 || o.x < seen.W * 0.05), over = seen.items.filter((o, i) => i && o.y < seen.items[i - 1].b - 4);
    if (seen.items.length !== 3 || !/HARD/.test(seen.items[2].s) || !/▶/.test(seen.items[2].s)) { console.error("FAIL: the opening screen doesn't offer Hard", JSON.stringify(seen)); process.exitCode = 1; }
    else if (off.length || over.length) { console.error("FAIL: the opening screen's words don't fit", JSON.stringify(seen)); process.exitCode = 1; }
    await t.keyboard.press("Enter"); await t.waitForTimeout(800); const d = await t.evaluate(() => window.__lull.settings.get("difficulty"));
    if (d === 2) console.log("ok: Hard can be chosen when a new game starts"); else { console.error(`FAIL: chose Hard, got ${d}`); process.exitCode = 1; } await t.close(); }
  for (const id of ["gl-gulls", "gl-thornpups", "gl-scouts", "gl-greyford", "gl-road8c", "gl-wallc"]) {
    const hp = [];
    for (const d of [0, 1, 2]) { await page.evaluate(([id, d]) => { window.__lull.settings.set("difficulty", d); window.__lull.startBattle(id); }, [id, d]); await page.waitForFunction(() => window.__lull.battle(), null, { timeout: 60000 }); hp.push(await page.evaluate(() => { const n = window.__lull.battle().s.units.filter((u) => u.side === "foe").reduce((a, u) => a + u.maxHp, 0); window.__lull.game.scenes.pop(); return n; })); await page.waitForTimeout(200); }
    if (hp[0] < hp[1] && hp[1] < hp[2]) console.log(`ok: ${id} foes' health Story ${hp[0]}, Normal ${hp[1]}, Hard ${hp[2]}`); else { console.error(`FAIL: ${id} ${hp}`); process.exitCode = 1; }
  }
} finally { await b.close(); server.close(); }
