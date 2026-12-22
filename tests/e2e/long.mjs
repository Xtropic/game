// A long sitting: MINUTES (22) of going from place to place, walking, fighting, and opening every page of the menu, on a
// processor slowed SLOW (4) times. It watches what the game still holds after the browser has cleared up (memory, pictures,
// listeners, page elements) and how long the game's own work takes per frame. Something never let go shows up as a line that
// keeps climbing. (Run `npm run build:godlee` first; DIST=<folder> plays another build.)
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync, writeFileSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url)), MIN = Number(process.env.MINUTES ?? 22), SLOW = Number(process.env.SLOW ?? 4);
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")), body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
mkdirSync("test-results", { recursive: true });
const browser = await chromium.launch(), page = await browser.newPage({ viewport: { width: 1920, height: 1080 } }), errs = []; page.on("pageerror", (e) => errs.push(e.message)); page.on("crash", () => fail("the page crashed"));
const cdp = await page.context().newCDPSession(page); await cdp.send("Performance.enable"); await cdp.send("HeapProfiler.enable");
const t0 = Date.now(); await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.waitForFunction(() => window.__lull?.explore, null, { timeout: 120000 }); console.log(`start: ${Date.now() - t0} ms`);
await cdp.send("Emulation.setCPUThrottlingRate", { rate: SLOW });
const wait = (ms) => page.waitForTimeout(ms), key = async (k, ms = 150) => { await page.keyboard.press(k); await wait(ms); };
const settle = async () => { for (let i = 0; i < 40; i++) { const d = await page.evaluate(() => ({ ...window.__lull.explore(), top: window.__lull.game.scenes.top.id })); if (d.top === "guide") { await key("Escape"); continue; } if (!d.dialog && !d.busy && !d.joining && !d.fading) return; await key("Enter", 100); } };
await page.evaluate(() => { const l = window.__lull, g = l.game; Object.assign(g.flags, { opened: true, stage: "g110", glGodLee: true, glAfter: true, light: "day" }); l.settings.set("tutorials", false); l.settings.set("autoBattle", true); l.settings.set("autoTiming", true);
  // how long the game's own work takes per frame (this machine paints in software, so the painting itself says nothing about an Xbox)
  window.__work = []; const f = g.frame.bind(g); g.frame = (e) => { const t = performance.now(); f(e); window.__work.push(performance.now() - t); }; g.app.ticker.stop(); g.app.ticker.start(); });
await settle();
// Fifteen places from all over the game, round and round: with 250 of them there is no going back to one in the time, every
// picture is a new one, and "warming up" never ends. Only what is met again and still grows is something never let go.
const maps = (await page.evaluate(() => Object.keys(window.__lull.scene().maps).filter((m) => m.startsWith("gl-")))).filter((_, i, all) => i % Math.ceil(all.length / 15) === 0);
const fights = ["gl-gulls", "gl-scouts", "gl-raiders"];
const measure = async () => {
  await cdp.send("HeapProfiler.collectGarbage"); const m = Object.fromEntries((await cdp.send("Performance.getMetrics")).metrics.map((x) => [x.name, x.value]));
  const g = await page.evaluate(() => { const l = window.__lull, r = l.game.app.renderer.texture, ts = [...(r.managedTextures ?? [])].filter(Boolean); // (PixiJS leaves gaps in this list)
 let n = 0; const walk = (o) => { n++; for (const c of o.children ?? []) walk(c); }; walk(l.game.app.stage); const w = window.__work.sort((a, b) => a - b); window.__work = [];
    return { pictures: ts.length, pictureMB: Math.round(ts.reduce((s, t) => s + (t.pixelWidth ?? 0) * (t.pixelHeight ?? 0) * 4, 0) / 1e6), shown: n, frames: w.length, work: +(w[w.length >> 1] ?? 0).toFixed(1), slow: +(w[Math.floor(w.length * 0.99)] ?? 0).toFixed(1) }; });
  return { min: +((Date.now() - t0) / 60000).toFixed(1), heapMB: Math.round(m.JSHeapUsedSize / 1e6), listeners: m.JSEventListeners, elements: m.Nodes, ...g };
};
const rows = []; let k = 0;
try {
  while (Date.now() - t0 < MIN * 60000) {
    for (let n = 0; n < 5; n++, k++) { // five places, walking about in each
      const m = maps[k % maps.length]; await page.evaluate((m) => { const s = window.__lull.scene(); s.load(m); }, m); await wait(900);
      for (const d of ["ArrowLeft", "ArrowDown", "ArrowRight", "ArrowUp"]) { await page.keyboard.down(d); await wait(500); await page.keyboard.up(d); } await settle();
    }
    for (const t of ["KeyM", "KeyJ", "KeyL", "KeyG"]) { await key(t, 250); for (let i = 0; i < 6; i++) await key(t === "KeyM" ? "ArrowRight" : "ArrowDown", 120); await key("Escape", 200); await key("Escape", 200); if (await page.evaluate(() => window.__lull.scene().menu.open)) await key("Escape"); }
    await page.evaluate((f) => { try { window.__lull.startBattle(f); } catch { /* no such fight in this build */ } }, fights[k % 3]); await wait(9000);
    for (let i = 0; i < 40 && (await page.evaluate(() => window.__lull.game.scenes.top.id)) !== "explore"; i++) await key("Enter", 400);
    await page.evaluate(() => { const s = window.__lull.game.scenes; while (s.all.length > 1) s.pop(); }); await settle();
    rows.push(await measure()); console.log(JSON.stringify(rows.at(-1)));
  }
} catch (e) { fail(e.stack); }
writeFileSync("test-results/long.json", JSON.stringify(rows, null, 1)); await page.screenshot({ path: "test-results/long-end.png" });
// the first third warms up (each place's pictures are met for the first time); after that nothing may keep climbing
const mid = rows.slice(Math.floor(rows.length / 3), Math.floor(rows.length * 2 / 3)), end = rows.slice(Math.floor(rows.length * 2 / 3)), avg = (r, f) => r.reduce((s, x) => s + x[f], 0) / Math.max(1, r.length);
for (const [f, most] of [["heapMB", 25], ["listeners", 20], ["elements", 60], ["shown", 400], ["pictureMB", 60]]) { const a = avg(mid, f), b = avg(end, f), line = `${f}: ${Math.round(a)} in the middle third, ${Math.round(b)} in the last`; if (b - a > most) fail(`${line}: still climbing`); else console.log(`ok: ${line}`); }
if (errs.length) fail(`page errors: ${[...new Set(errs)].slice(0, 5).join(" | ")}`);
await browser.close(); server.close(); console.log(process.exitCode ? "long: FAILED" : "long: ok");
