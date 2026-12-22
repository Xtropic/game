// God Lee's Critter League and training trips in a real browser (run `npm run build:godlee` first; DIST=<folder>
// plays another build). Enters the Puddlebrook Pet Show from its signpost with a befriended critter, wins it on auto
// battle, checks the rank and purse, then sends a critter on a training trip from the ledger and lets the days pass
// until it comes back. Screens to test-results/league-*.png.
import { onlyInTheLight } from "./lib/lit.mjs";
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { readFileSync, mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url));
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
const story = JSON.parse(readFileSync(fileURLToPath(new URL("../../data/godlee/story.json", import.meta.url)), "utf8"));
const ring = story.actors.find((a) => a.id === "ring-puddle-show");
let failed = false; const fail = (m) => { console.error("FAIL:", m); failed = true; process.exitCode = 1; }, ok = (m) => console.log("ok:", m);
mkdirSync("test-results", { recursive: true });
// played small (a machine with no graphics card draws a TV picture about once a second, and never got to the final), photographed at TV size
const SMALL = { width: 640, height: 360 }, TV = { width: 1920, height: 1080 };
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { ...SMALL } }); onlyInTheLight(page); const errs = []; page.on("pageerror", (e) => errs.push(e.message));
  await page.addInitScript(() => { Element.prototype.requestFullscreen = () => Promise.resolve(); }); // a full-screen window can't change size for the photographs
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);
  const key = async (k, ms = 400) => { await page.keyboard.press(k); await page.waitForTimeout(ms); };
  const shot = async (n) => { await page.setViewportSize(TV); await page.waitForTimeout(600); await page.screenshot({ path: `test-results/league-${n}.png` }); await page.setViewportSize(SMALL); await page.waitForTimeout(200); };
  const ex = () => page.evaluate(() => window.__lull.explore());
  if (!ring) fail("no Pet Show signpost in the story");
  await page.evaluate(() => { const l = window.__lull, g = l.game, s = g.scenes.top;
    Object.assign(g.flags, { stage: "g31", glKind: "bugs", glLight: 2, "chair.nan": true, "base.lv.kennel": 1 }); g.coin = 100; g.giveXp("rhea", 900);
    for (const k of [{ species: "glass-delver", level: 9, id: "gl-starter", name: "Clicker" }, { species: "reedcat", level: 8, id: "wild-reedcat-1", name: "Thornpup" }]) s.addKith(k);
    s.changed(); });
  for (let i = 0; i < 30; i++) { const d = await ex(); if (!d.dialog && !d.busy && !d.joining) break; await key("Enter", 300); }
  let open = false;
  for (const [dx, dy, face] of [[0, 1, "up"], [0, -1, "down"], [1, 0, "left"], [-1, 0, "right"]]) {
    await page.evaluate(([m, x, y]) => window.__lull.goto(m, x, y), ["gl-puddlebrook", ring.x + dx, ring.y + dy]); await page.waitForTimeout(900);
    for (let i = 0; i < 30; i++) { const d = await ex(); if (!d.dialog && !d.busy && !d.fading && !d.joining) break; await key("Enter", 300); }
    await page.evaluate((f) => { window.__lull.game.scenes.top.player.facing = f; }, face);
    await key("Enter", 700);
    for (let i = 0; i < 8; i++) { if (await page.evaluate(() => window.__lull.game.scenes.top.ring.open)) break; const d = await ex(); if (!d.dialog) break; await key("Enter", 500); }
    if (await page.evaluate(() => window.__lull.game.scenes.top.ring.open)) { open = true; break; }
  }
  if (!open) fail("the Pet Show signpost did not open the ring"); else ok("the signpost opens the ring");
  await shot("1-ring");
  if (open) {
    await key("Enter", 300); await key("ArrowDown", 300); await key("Enter", 300); // pick both critters
    await key("ArrowDown", 300); await shot("2-team"); await key("Enter", 900);    // into the ring
    let rounds = 0; const posy = new Set(); // she speaks for herself, before the final and after Lee wins it
    const listen = async () => { const w = await page.evaluate(() => { const d = window.__lull.game.scenes.top.dialog; return d?.open && d.line?.who === "posy" ? d.line.text : null; }); if (w && !posy.has(w)) { posy.add(w); await page.waitForTimeout(900); await shot(`posy-${posy.size}`); } };
    for (let i = 0, t0 = Date.now(); Date.now() - t0 < 1500000; i++) {
      const d = await page.evaluate(() => { const bt = window.__lull.battle(); return bt ? bt.debug() : null; });
      if (d) { await page.evaluate(() => { const bt = window.__lull.battle(); bt.autoTiming = true; bt.autoBattle = true; }); if (d.mode === "over") { rounds++; await key("Enter", 400); } else await page.waitForTimeout(150); continue; }
      const e = await ex(); if (e.dialog) { await listen(); await key("Enter", 400); continue; }
      if (await page.evaluate(() => (window.__lull.game.flags["krank.gl-starter"] ?? 0) >= 1 || window.__lull.game.flags["won.tourney.puddle-show"])) break;
      await page.waitForTimeout(250);
      if (i > 60 && rounds === 0) break;
    }
    const f = await page.evaluate(() => ({ rank: window.__lull.game.flags["krank.gl-starter"], won: window.__lull.game.flags["won.tourney.puddle-show"], coin: window.__lull.game.coin }));
    console.log("  rounds fought:", rounds, JSON.stringify(f));
    if (!f.won) fail("the Pet Show was not won with two level 8-9 critters"); else ok(`Pet Show won: rank ${f.rank}, coin ${f.coin}`);
    for (let i = 0; i < 20 && (await ex()).dialog; i++) { await listen(); await key("Enter", 400); }
    if (posy.size === 3) ok("Posy says hello, gives her news of the story, and speaks after the final: " + [...posy].join(" / ")); else fail(`Posy spoke ${posy.size} times, not 3 (hello, her news, after): ${[...posy].join(" / ")}`);
    await shot("3-after");
  }
  // a training trip from the ledger
  await page.evaluate(() => window.__lull.goto("gl-lighthouse", 14, 12)); await page.waitForTimeout(800);
  for (let i = 0; i < 20; i++) { const d = await ex(); if (!d.dialog && !d.busy) break; await key("Enter", 300); }
  await key("KeyL", 600); for (let i = 0; i < 9 && (await page.evaluate(() => window.__lull.game.scenes.top.base.tab)) !== 7; i++) await key("ArrowRight", 400); // the Trips page (8th: after the Critter Book)
  await shot("4-trips");
  await key("Enter", 400); await key("Enter", 600); await shot("5-sent");
  const sent = await page.evaluate(() => Object.keys(window.__lull.game.flags).filter((k) => k.startsWith("exp.") && !k.startsWith("exp.done.")));
  if (!sent.length) fail("no critter went on a trip"); else ok(`sent on a trip: ${sent.join(", ")}`);
  await key("Escape", 300);
  for (const st of ["g32", "g33", "g34", "g35"]) { await page.evaluate((st) => { const l = window.__lull; l.game.flags.stage = st; l.game.scenes.top.changed(); }, st); await page.waitForTimeout(500); for (let i = 0; i < 10; i++) { const d = await ex(); if (!d.dialog) break; await key("Enter", 300); } }
  const back = await page.evaluate(() => Object.keys(window.__lull.game.flags).filter((k) => k.startsWith("exp.") && !k.startsWith("exp.done.") && window.__lull.game.flags[k]));
  if (back.length) fail(`still away after 4 days: ${back}`); else ok("the critter came back from its trip");
  if (errs.length) fail(errs.join("\n"));
} finally { await b.close(); server.close(); }
console.log(failed ? "league: FAILED" : "league: passed");
