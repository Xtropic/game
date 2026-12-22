// Losing a Critter League round ends the contest and says what to do next (critter audit 13: it used to offer endless
// free retries). A lone level 1 critter enters the Pet Show and no press is timed. DIST=<build> node tests/e2e/league-loss.mjs
import { onlyInTheLight } from "./lib/lit.mjs";
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path";
const root = resolve(process.env.DIST ?? "dist-godlee"), types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; }, ok = (m) => console.log("ok:", m);
mkdirSync("test-results", { recursive: true });
// played small (a machine with no graphics card draws a TV picture about once a second), photographed at TV size
const SMALL = { width: 640, height: 360 }, TV = { width: 1920, height: 1080 };
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { ...SMALL } }); onlyInTheLight(page); const errs = []; page.on("pageerror", (e) => errs.push(e.message));
  await page.addInitScript(() => { Element.prototype.requestFullscreen = () => Promise.resolve(); }); // a full-screen window can't change size for the photographs
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.waitForFunction(() => window.__lull?.explore, null, { timeout: 120000 });
  const key = async (k, ms = 400) => { await page.keyboard.press(k); await page.waitForTimeout(ms); }, shot = async (n) => { await page.setViewportSize(TV); await page.waitForTimeout(600); await page.screenshot({ path: `test-results/league-loss-${n}.png` }); await page.setViewportSize(SMALL); await page.waitForTimeout(200); };
  const words = () => page.evaluate(() => { const out = [], walk = (c) => { if (!c.visible) return; if (typeof c.text === "string" && c.text) out.push(c.text); c.children?.forEach(walk); }; walk(window.__lull.game.scenes.top.view); return out.join(" | "); });
  await page.evaluate(() => { const l = window.__lull, g = l.game, s = g.scenes.top;
    Object.assign(g.flags, { stage: "g31", glKind: "bugs", glLight: 2, "chair.nan": true, "base.lv.kennel": 1 }); g.coin = 100; l.settings.set("difficulty", 1);
    s.addKith({ species: "reedcat", level: 1, id: "wild-reedcat-1", name: "Pip" }); s.changed(); });
  for (let i = 0; i < 30; i++) { const d = await page.evaluate(() => window.__lull.explore()); if (!d.dialog && !d.busy && !d.joining) break; await key("Enter", 300); }
  await page.evaluate(() => { const s = window.__lull.game.scenes.top; s.ring.show(s.game, "puddle-show", s.screen.w, s.screen.h, () => false, (t, team) => s.runTourney(t, team)); });
  await key("Enter", 400); await shot("1-alone");
  if (/much harder alone/.test(await words())) ok("the entry page warns about sending one critter"); else fail("no warning about sending one critter");
  await key("ArrowDown", 300); await key("Enter", 900);
  let over = false, fought = false;
  for (let i = 0, t0 = Date.now(); Date.now() - t0 < 1500000 && !over; i++) {
    const d = await page.evaluate(() => { const bt = window.__lull.battle(); if (!bt) return null; bt.autoTiming = false; bt.autoBattle = false; for (const u of bt.s.units) if (u.side === "ally" && u.hp > 1) u.hp = 1; /* one knock from losing: a lucky level 1 can win this round fairly, and this test is about the loss screen */ return { mode: bt.debug().mode, phase: bt.s.phase }; });
    if (!d) { if (fought && (await page.evaluate(() => window.__lull.explore().dialog))) break; await page.waitForTimeout(200); continue; } fought = true;
    if (d.mode === "over") { if (d.phase !== "lost") { fail(`a lone critter one knock from losing did not lose: ${d.phase}`); break; } over = true; break; }
    // Enter only when the game asks for a move: pressed blindly, it could land on the loss screen the moment that came up, and close it unread
    if (d.mode === "menu" || d.mode === "target") await key("Enter", 150); else await page.waitForTimeout(100);
  }
  if (over) {
    await page.waitForTimeout(500); await shot("2-lost"); const w = await words();
    if (/leave the ring/.test(w) && !/try again/.test(w)) ok("a lost round offers no retry"); else fail("the loss screen says: " + w.slice(-300));
    await key("Enter", 900); let said = "";
    for (let i = 0; i < 12; i++) { said += (await words()) + "\n"; if (/drills first/.test(said)) { await shot("3-advice"); break; } await key("Enter", 400); }
    if (await page.evaluate(() => !!window.__lull.battle())) fail("still in a battle after losing"); else ok("the contest is over");
    if (/drills first will help/.test(said)) ok("Lee is told what to do next"); else fail("no advice after the loss");
  } else if (!process.exitCode) { await shot("9-stuck"); fail("the round never ended: " + await page.evaluate(() => { const bt = window.__lull.battle(); return bt ? JSON.stringify({ ...bt.debug(), log: bt.s.log.slice(-8), units: bt.s.units.map((u) => [u.id, u.hp, u.maxHp, !!u.gone]) }) : "no battle on screen: " + JSON.stringify(window.__lull.explore()); })); }
  if (errs.length) fail(errs.join("\n"));
} finally { await b.close(); server.close(); }
