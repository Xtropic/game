// God Lee's wild critters in a real browser (run `npm run build:godlee` first; DIST=<folder> plays another build).
// Walks up to the rustling spot in Puddlebrook, starts the fight, calms a critter with the Soft whistle, wins,
// offers treats until one is taken, and checks the critter is in the company and shows in the ledger's pens.
import { onlyInTheLight } from "./lib/lit.mjs";
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { readFileSync, mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url));
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
const story = JSON.parse(readFileSync(fileURLToPath(new URL("../../data/godlee/story.json", import.meta.url)), "utf8"));
const spot = story.actors.find((a) => a.id === "wild-puddlebrook");
let failed = false; const fail = (m) => { console.error("FAIL:", m); failed = true; process.exitCode = 1; }, ok = (m) => console.log("ok:", m);
mkdirSync("test-results", { recursive: true });
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { width: 1920, height: 1080 } }); onlyInTheLight(page); const errs = []; page.on("pageerror", (e) => errs.push(e.message));
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);
  const key = async (k, ms = 400) => { await page.keyboard.press(k); await page.waitForTimeout(ms); };
  const shot = (n) => page.screenshot({ path: `test-results/critters-${n}.png` });
  const ex = () => page.evaluate(() => window.__lull.explore());
  const kith = () => page.evaluate(() => Object.keys(window.__lull.game.kith));
  await page.evaluate(() => { const l = window.__lull, g = l.game; Object.assign(g.flags, { stage: "g31", glKind: "bugs", glLight: 2, "chair.nan": true, "base.lv.kennel": 1 }); g.giveXp("rhea", 900); l.game.scenes.top.changed(); });
  // Charlee's sniff: the key makes him say where, and paw prints lead off that way
  await page.evaluate(([x, y]) => { window.__lull.goto("gl-puddlebrook", x, y); }, [spot.x - 5, spot.y + 1]); await page.waitForTimeout(1200);
  for (let i = 0; i < 30; i++) { const d = await ex(); if (!d.dialog && !d.busy && !d.fading && !d.joining) break; await key("Enter", 300); }
  await page.evaluate(() => { const t = window.__lull.game.scenes.top; if (!t.followers.some((f) => f.id === "ash")) t.follow(["ash"]); });
  await key("q", 900);
  (await page.evaluate(() => !!window.__lull.game.scenes.top.pawLine)) ? ok("Charlee's sniff leaves a trail of paw prints") : fail("no paw prints after Charlee sniffed");
  await shot("0-sniff");
  let joined = false;
  for (let attempt = 1; attempt <= 6 && !joined; attempt++) {
    let talked = false;
    for (const [dx, dy, face] of [[0, 1, "up"], [0, -1, "down"], [1, 0, "left"], [-1, 0, "right"]]) {
      await page.evaluate(([m, x, y]) => window.__lull.goto(m, x, y), ["gl-puddlebrook", spot.x + dx, spot.y + dy]); await page.waitForTimeout(900);
      for (let i = 0; i < 30; i++) { const d = await ex(); if (!d.dialog && !d.busy && !d.fading && !d.joining) break; await key("Enter", 300); }
      await page.evaluate((f) => { window.__lull.game.scenes.top.player.facing = f; }, face);
      await key("Enter", 700);
      const d = await ex(); if (d.dialog && /rustles/.test(d.dialog)) { talked = true; break; }
      for (let i = 0; i < 30; i++) { const d2 = await ex(); if (!d2.dialog && !d2.busy) break; await key(d2.choosing ? "Escape" : "Enter", 300); }
    }
    if (!talked) { fail("could not reach the rustling spot from any side"); break; }
    if (attempt === 1) { ok("the rustling spot can be walked up to"); await shot("1-spot"); }
    for (let i = 0; i < 8; i++) { const d = await ex(); if (d.choosing) break; await key("Enter", 400); }
    await key("Enter", 800); // Creep closer
    for (let i = 0; i < 60 && !(await page.evaluate(() => !!window.__lull.battle())); i++) await key("Enter", 300);
    await page.waitForFunction(() => window.__lull.battle()?.debug().mode === "menu", null, { timeout: 30000 });
    await page.evaluate(() => { window.__lull.battle().autoTiming = true; });
    // whistle until one critter is calm, then let auto battle finish the rest
    let calm = false;
    for (let i = 0; i < 400; i++) {
      const d = await page.evaluate(() => { const bt = window.__lull.battle(); return bt ? { ...bt.debug(), calmed: bt.s.units.some((u) => u.calmed) } : null; });
      if (!d) break;
      if (d.mode === "over") { await key("Enter", 300); break; }
      if (d.calmed && !calm) { calm = true; ok("Soft whistle calmed a critter"); await shot("2-calmed"); await page.evaluate(() => { window.__lull.battle().autoBattle = true; }); }
      if (d.mode === "menu" && !calm && d.acting === "rhea") { if (!d.skills.includes("gl.whistle")) { await key("ArrowRight", 250); continue; } await key("Enter", 250); await key("Enter", 250); continue; }
      if (d.mode === "menu") { await key("Enter", 120); await key("Enter", 120); }
      await page.waitForTimeout(120);
    }
    if (!calm) { fail("the whistle never calmed a critter"); break; }
    for (let i = 0; i < 40; i++) { const d = await ex(); if (d.choosing) break; if (!(await page.evaluate(() => !!window.__lull.battle()))) await key("Enter", 300); else await key("Enter", 200); }
    if (attempt === 1) await shot("3-treat");
    const d = await ex(); if (!d.choosing) { fail(`no treat choice after the fight: ${JSON.stringify(d).slice(0, 160)}`); break; }
    // hold out the treat its family likes best, as the Book says (thornpups: dried fish; pond hoppers: pond weed), both times
    const treat = async () => { const i = await page.evaluate(() => window.__lull.game.scenes.top.dialog.optTexts.findIndex((t) => /dried fish|pond weed/.test(t.text) && !/Let it go/.test(t.text))); for (let k = 0; k < i; k++) await key("ArrowDown", 150); await key("Enter", 500); };
    for (let i = 0; i < 30; i++) { const d2 = await ex(); if (!d2.dialog && !d2.busy && !d2.joining) break; if (d2.choosing) await treat(); else await key("Enter", 400); }
    joined = (await kith()).some((id) => id.startsWith("wild-"));
    console.log(`  try ${attempt}: ${joined ? "a critter joined" : "it turned away"}`);
  }
  if (joined) ok("a wild critter joined"); else if (!failed) fail("no critter joined in 6 tries");
  await shot("4-joined");
  await page.evaluate(() => window.__lull.goto("gl-lighthouse", 14, 12)); await page.waitForTimeout(700);
  await key("KeyL", 600); await key("ArrowRight", 500); await key("ArrowRight", 500); await shot("5-pens");
  if (errs.length) fail(errs.join("\n"));
} finally { await b.close(); server.close(); }
console.log(failed ? "critters: FAILED" : "critters: passed");
