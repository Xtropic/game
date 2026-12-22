// Greyford is really grey until the needle breaks, and its colour can be seen coming back (story audit, round 2, fault 3).
// Plays the story's own steps after the fight. DIST=<build> node tests/e2e/grey.mjs
import { createRequire } from "node:module"; const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync, readFileSync } from "node:fs"; import { extname, join, resolve } from "node:path";
const root = resolve(process.env.DIST ?? "dist-godlee"), types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } });
await new Promise((ok) => server.listen(0, ok)); const out = process.env.OUT ?? "test-results"; mkdirSync(out, { recursive: true });
const check = (good, m) => { if (good) console.log("ok:", m); else { console.error("FAIL:", m); process.exitCode = 1; } };
const { scripts } = JSON.parse(readFileSync(new URL("../../data/godlee/story.json", import.meta.url)));
const win = scripts.greyNeedle.flatMap((s) => (s.if ? s.then : [])).find((s) => s.battle).win;
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { width: 1280, height: 720 } }); page.on("pageerror", (e) => check(false, e.message)); page.setDefaultTimeout(120000);
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.waitForFunction(() => window.__lull?.explore);
  const go = async (map, x, y, flags) => {
    await page.evaluate(([map, x, y, flags]) => { const l = window.__lull, s = l.scene(); Object.assign(l.game.flags, { opened: true, glKind: true }, flags); s.runner.queue = []; s.runner.waiting = false; s.dialog.close?.(); l.goto(map, x, y); l.game.scenes.top.changed?.(); }, [map, x, y, flags]);
    await page.waitForFunction(() => { const s = window.__lull.scene(); return s.painted?.ready && s.world.renderable; }); await page.waitForTimeout(3000);
  };
  /** How colourful the picture is (0 to 100): the middle of the screen, away from the words round its edges. */
  const colour = async (name) => {
    const url = "data:image/png;base64," + (await page.screenshot({ path: join(out, `grey-${name}.png`) })).toString("base64");
    const c = await page.evaluate(async (u) => { const i = new Image(); i.src = u; await i.decode(); const k = document.createElement("canvas"); k.width = 160; k.height = 90; const g = k.getContext("2d"); g.drawImage(i, 0, 0, 160, 90); const d = g.getImageData(10, 15, 140, 40).data; let n = 0; for (let p = 0; p < d.length; p += 4) n += Math.max(d[p], d[p + 1], d[p + 2]) - Math.min(d[p], d[p + 1], d[p + 2]); return n / (d.length / 4) / 2.55; }, url);
    console.log(name, c.toFixed(1)); return c;
  };
  await go("gl-greyvillage", 13, 12, { stage: "g32", light: "ash" }); const grey = await colour("greyford");
  await page.evaluate((w) => window.__lull.scene().runner.run(w), win);
  for (let i = 0; i < 60 && (await page.evaluate(() => window.__lull.game.flags.light)) !== "day"; i++) { await page.keyboard.press("Enter"); await page.waitForTimeout(300); }
  await colour("coming-back"); await page.waitForTimeout(12000); const mended = await colour("mended");
  check(grey < 6, "Greyford is grey"); check(mended > grey * 2.5, "its colour comes back when the needle breaks");
  await page.keyboard.press("Enter"); // the rest is only for the pictures
  await go("gl-greyvillage", 15, 14, { stage: "g33", glNeedle: true }); await colour("hetty-still-grey");
  await go("gl-greyvillage", 15, 14, { glGaveHetty: true }); await colour("hetty-pink");
  await go("gl-in-grey1", 4, 4, { stage: "g32", light: "ash" }); await colour("house");
  await go("gl-gloam", 7, 11, { stage: "g90" }); await colour("gloam");
  await go("gl-lighthouse", 18, 9, { stage: "g80" }); await colour("lighthouse-after-the-raid");
  await go("gl-puddlebrook", 17, 15, { stage: "g108", light: "lantern" }); await colour("second-lantern-night");
} finally { await b.close(); server.close(); }
