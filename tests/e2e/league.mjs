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
    // two levels to spare: their stars are random, and an unlucky pair at 8 and 9 can lose fairly (leaguePace.test.ts checks how hard the rings are)
    for (const k of [{ species: "glass-delver", level: 11, id: "gl-starter", name: "Clicker" }, { species: "reedcat", level: 10, id: "wild-reedcat-1", name: "Thornpup" }]) s.addKith(k);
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
    if (!f.won) fail("the Pet Show was not won with two level 10-11 critters"); else ok(`Pet Show won: rank ${f.rank}, coin ${f.coin}`);
    for (let i = 0; i < 20 && (await ex()).dialog; i++) { await listen(); await key("Enter", 400); }
    if (posy.size === 2) ok("Posy says hello and speaks after the final, with no story news before she has said who she is: " + [...posy].join(" / ")); else fail(`Posy spoke ${posy.size} times, not 2 (hello, after): ${[...posy].join(" / ")}`);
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
  await page.setViewportSize(TV); await page.waitForTimeout(800); // what fits is judged at the size Lee sees
  // many critters: the lit row is always on the page, and the row into the ring never leaves the panel
  await page.evaluate(() => { const l = window.__lull, s = l.game.scenes.top; for (let i = 0; i < 9; i++) s.addKith({ species: "reedcat", level: 9, id: `many-${i}`, name: `Many${i}` }); s.checkJoins(true); s.changed(); }); // quietly: no welcome card and naming for each
  await page.waitForTimeout(600); for (let i = 0; i < 40; i++) { const d = await ex(); if (!d.dialog && !d.busy && !d.joining) break; await key("Enter", 300); }
  const lit = (name) => page.evaluate((n) => { const b = window.__lull.game.scenes.top.base, a = b.scroller.area, p = b.view.toGlobal({ x: 0, y: a.y }).y, q = b.view.toGlobal({ x: 0, y: a.y + a.h }).y; let hit = null;
    const walk = (o) => { if (typeof o.text === "string" && o.text.startsWith(`${n} · level`)) { const r = o.getBounds(); hit = r.y >= p && r.y + r.height <= q; } for (const c of o.children ?? []) walk(c); }; walk(b.view); return hit; }, name);
  await key("KeyL", 600); for (let i = 0; i < 9 && (await page.evaluate(() => window.__lull.game.scenes.top.base.tab)) !== 7; i++) await key("ArrowRight", 400);
  if (!(await page.evaluate(() => window.__lull.game.scenes.top.base.open))) { await shot("6-no-ledger"); throw new Error("the ledger did not open: " + JSON.stringify(await ex()).slice(0, 600)); }
  await key("Enter", 400);
  const names = await page.evaluate(() => { const s = window.__lull.game.scenes.top; return s.base.host.kithHere().map((id) => window.__lull.game.kith[id].name); }), lost = [];
  for (let i = 0; i < names.length; i++) { if (!(await lit(names[i]))) lost.push(names[i]); if (i < names.length - 1) await key("ArrowDown", 120); }
  await shot("6-trips-many");
  if (names.length < 9 || lost.length) fail(`Trips: the chosen critter is off the page (${names.length} at the kennel): ${lost}`); else ok(`Trips: all ${names.length} critters come into view when chosen`);
  await key("Escape", 300); await key("Escape", 300); await key("Escape", 300);
  for (const lesson of [true, false]) {
    await page.setViewportSize(TV); await page.waitForTimeout(800); // a photograph puts the window back to small
    const r = await page.evaluate((lesson) => { const g = window.__lull.game, s = g.scenes.top, p = s.ring; if (lesson) delete g.flags["coach.League"]; else g.flags["coach.League"] = true;
      const many = Object.fromEntries(Array.from({ length: 14 }, (_, i) => [`m${i}`, { ...g.kith["many-0"], id: `m${i}`, name: `Ringer${i}` }]));
      p.show({ flags: { ...g.flags }, kith: many, coin: 100 }, "puddle-show", p.w, p.h, () => false, () => {});
      const bad = [], seen = new Set();
      for (let i = 0; i <= 14; i++) { p.i = i; p.msg = "2 critters at most in this ring."; p.draw();
        const t = p.view.children.filter((c) => typeof c.text === "string" && c.text).map((c) => ({ s: c.text, x: c.x, y: c.y, r: c.x + c.width, b: c.y + c.height }));
        const box = p.view.children[1].getLocalBounds(), start = t.find((c) => c.s.startsWith("Into the ring"));
        for (const c of t) { const m = /Ringer\d+$/.exec(c.s); if (m) seen.add(m[0]); if (c.b > box.y + box.height || c.r > box.x + box.width) bad.push(`off the panel: ${c.s}`); }
        for (const c of t) for (const d of t) if (c !== d && c.y < d.y && c.b > d.y + 4 && c.x < d.r && d.x < c.r) bad.push(`"${c.s.slice(0, 30)}" over "${d.s.slice(0, 30)}"`);
        if (!start) bad.push("no row into the ring"); if (i < 14 && !t.some((c) => c.s.endsWith(`Ringer${i}`))) bad.push(`Ringer${i} is chosen but not shown`); }
      p.i = 9; p.msg = ""; p.draw(); return { bad: [...new Set(bad)], seen: seen.size }; }, lesson);
    await page.waitForTimeout(200); await shot(`7-ring-many-${lesson ? "lesson" : "after"}`);
    if (r.bad.length || r.seen !== 14) fail(`ring with 14 critters, ${lesson ? "lesson on" : "lesson done"} (${r.seen} seen): ${r.bad.slice(0, 5).join("; ")}`); else ok(`ring with 14 critters, ${lesson ? "lesson on" : "lesson done"}: every one can be chosen, and the row into the ring stays`);
    await page.evaluate(() => window.__lull.game.scenes.top.ring.close());
  }
  if (errs.length) fail(errs.join("\n"));
} finally { await b.close(); server.close(); }
console.log(failed ? "league: FAILED" : "league: passed");
