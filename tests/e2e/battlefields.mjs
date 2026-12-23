// Every battlefield in God Lee, seen in the game: all 28 regions, two defences and the three story army battles
// (Mathew 2026-12-21: "each regions battlefield should look different"; "the battle field should also match the surrounding
// terrain type"). Screens to test-results/field-<id>-<a|d>.png. IDS=red-dunes,cloudspire:d plays only those.
import { onlyInTheLight } from "./lib/lit.mjs";
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url));
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
let failed = false; const fail = (m) => { console.error("FAIL:", m); failed = true; process.exitCode = 1; }, ok = (m) => console.log("ok:", m);
mkdirSync("test-results", { recursive: true });
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { width: 1920, height: 1080 } }); onlyInTheLight(page); const errs = []; page.on("pageerror", (e) => errs.push(e.message));
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);
  await page.evaluate(() => { const l = window.__lull, g = l.game; Object.assign(g.flags, { stage: "g66", "chair.nan": true, "chair.brakk": true, "chair.marisol": true, "chair.snooze": true, "tut.ledger": true, tutLedger: true, "guide.army": 1 }); l.goto("gl-lighthouse", 14, 12); g.scenes.top.changed?.(); }); await page.waitForTimeout(3000);
  for (let i = 0; i < 60; i++) { const d = await page.evaluate(() => window.__lull.explore()); if (!d.dialog && !d.busy && !d.joining && !d.fading) break; await page.keyboard.press("Enter"); await page.waitForTimeout(300); }
  await page.keyboard.press("KeyL"); for (let i = 0; i < 40 && !(await page.evaluate(() => !!window.__lull.game.scenes.top.base?.host)); i++) { await page.waitForTimeout(250); if (i % 8 === 7) await page.keyboard.press(i % 16 === 7 ? "Enter" : "KeyL"); }
  await page.evaluate(() => { window.__field = window.__lull.game.scenes.top; if (!window.__field.base?.host) throw new Error("the ledger never opened"); });
  const ids = (process.env.IDS || [...Object.keys(JSON.parse(await readFile(new URL("../../data/godlee/battlefields.json", import.meta.url), "utf8"))), "cloudspire:d", "sunmarch:d"].join(",")).split(",");
  for (const spec of ids) {
    const [id, mode] = spec.split(":");
    await page.evaluate(([id, atk]) => { const b = window.__field.base; b.host.lead(id, atk, () => {}); }, [id, mode !== "d"]);
    for (let i = 0; i < 40 && !(await page.evaluate(() => !!window.__lull.armyState())); i++) await page.waitForTimeout(150);
    if (id === "wreck-reef") { await page.waitForTimeout(600); await page.keyboard.press("Enter"); await page.waitForTimeout(700); await page.screenshot({ path: `test-results/field-council-${id}.png` }); }
    await page.evaluate(() => { window.__lull.game.scenes.top.toField(); }); await page.waitForTimeout(700);
    await page.screenshot({ path: `test-results/field-${id}-${mode ?? "a"}.png` });
    await page.evaluate(() => { window.__lull.game.scenes.pop(); /* the scene itself is too tangled to hand back */ }); await page.waitForTimeout(150);
  }
  for (const id of ["gl-headland", "gl-pass", "gl-spire", "gl-lavafield", "gl-greybridge"]) { await page.evaluate((id) => window.__field.army(id, () => {}), id); await page.waitForTimeout(700); await page.evaluate(() => { window.__lull.game.scenes.top.toField(); }); await page.waitForTimeout(700); await page.screenshot({ path: `test-results/field-${id}-a.png` }); await page.evaluate(() => { window.__lull.game.scenes.pop(); /* the scene itself is too tangled to hand back */ }); }
  if (errs.length) fail(errs.slice(0, 3).join(" | ")); else ok(`no page errors on ${ids.length + 3} fields`);
} finally { await b.close(); server.close(); }
