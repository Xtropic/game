// Plays the bell tower and the midnight tide in Tidewhistle with real key presses, once for each choice, and photographs
// every line (test-results/tide). Fails if Lieutenant Grisle is still by the bell once he is beaten, if a "new friend"
// card covers the midnight scene, or if the grey ship goes from the water before the words say it slides under.
import { createRequire } from "node:module"; const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { extname, join } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? process.env.DIST + "/" : fileURLToPath(new URL("../../dist-godlee/", import.meta.url)), out = "test-results/tide"; mkdirSync(out, { recursive: true });
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const b = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(b); } catch { r.writeHead(404); r.end(); } }).listen(0);
const b = await chromium.launch(); let n = 0; const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
try {
  const page = await b.newPage({ viewport: { width: 1920, height: 1080 } }); page.on("pageerror", (e) => fail(e.message)); page.setDefaultTimeout(40000);
  const shot = (name) => page.screenshot({ path: join(out, `${String(n++).padStart(3, "0")}-${name}.jpg`), type: "jpeg", quality: 82 });
  const state = () => page.evaluate(() => { const l = window.__lull, s = l.scene(), g = l.game, F = g.flags; return { map: s.map.file.id, text: s.dialog.open ? s.dialog.text ?? "" : "", asks: s.dialog.choosing, top: g.scenes.top.id, stage: F.stage, light: F.light, card: !!s.joins.showing, gone: !!(F.glSavedCrew || F.glLeftCrew), grisle: s.shown.some((q) => q.a.id === "grisle"), friend: !!F["recruited.doldrum"] }; });
  for (const choice of [0, 1]) {
    const tag = choice ? "town" : "crew", seen = new Set(); let slid = false, last = "";
    await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.waitForFunction(() => window.__lull?.explore);
    await page.evaluate(() => { const l = window.__lull, s = l.scene(); Object.assign(l.game.flags, { opened: true, glKind: true, stage: "g43", light: "day", "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1 }); s.runner.queue = []; s.runner.waiting = false; s.dialog.close?.(); l.goto("gl-bellhall", 6, 8); l.game.scenes.top.changed?.(); });
    await page.waitForFunction(() => { const s = window.__lull.scene(); return s.painted?.ready && s.world.renderable; }); await page.waitForTimeout(900);
    if (!(await state()).grisle) fail("Grisle isn't in the bell hall to begin with");
    await page.keyboard.down("ArrowUp"); await page.waitForFunction(() => window.__lull.scene().dialog.open); await page.keyboard.up("ArrowUp");
    for (let i = 0; i < 260; i++) {
      await page.waitForTimeout(500); const q = await state();
      if (q.top === "battle") { await page.evaluate(() => { const s = window.__lull.game.scenes.top; s.autoBattle = s.autoTiming = true; for (const u of s.s.units) if (u.side === "foe" && u.hp > 1) u.hp = 1; }); await page.keyboard.press("Enter"); continue; }
      const key = q.text + q.card + q.map + q.light; if (key !== last) { last = key; await page.waitForTimeout(500); await shot(tag); console.log(n - 1, tag, q.map, q.light, q.card ? "CARD" : "", q.gone ? "ship gone" : "", q.text.slice(0, 110)); }
      seen.add(q.text);
      if (/grips the needle|comes out with a shriek|BONNNNG/.test(q.text) && q.grisle) fail("Grisle is still by the bell: " + q.text);
      if (q.card && q.light === "night") fail("a new friend's card covers the midnight scene");
      if (q.map === "gl-tidewhistle" && q.gone && !slid) fail("the ship has gone before it slides under: " + q.text);
      if (/slides under/.test(q.text)) slid = true;
      if (/^""/.test(q.text)) fail("doubled speech marks: " + q.text);
      if (q.stage === "g49" && !q.text && !q.card || q.stage === "g50") { if (!q.friend) fail("Doldrum never became a friend"); break; }
      if (q.asks && /What does Lee do/.test(q.text) && choice) { await page.keyboard.press("ArrowDown"); await page.waitForTimeout(200); }
      await page.keyboard.press("Enter");
    }
    if (![...seen].some((t) => /He has my eyes/.test(t)) || !slid) fail(`${tag}: the scene never got to its end`);
  }
} finally { await b.close(); server.close(); }
