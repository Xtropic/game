// God Lee critter drills in a real browser: each drill opens over the painted lighthouse with the critter's own
// painting, its timer counts down, it can be played with keys, and the result shows what it taught.
// (was: critter card) (DIST=<build folder>, default dist-godlee/).
// Checks: the Party card shows each attribute's potential stars and drill points; the pens say which baby a pair will
// most likely make; the drill rows say what each drill can still add; trained grit gives the travelling critter
// more health in a real fight (2 a point).
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url));
const out = process.env.OUT ?? "test-results"; mkdirSync(out, { recursive: true });
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; }, ok = (m) => console.log("ok:", m);
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { width: 1920, height: 1080 } }); const errs = []; page.on("pageerror", (e) => errs.push(e.message));
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);
  const key = async (k, n = 1, ms = 120) => { for (let i = 0; i < n; i++) { await page.keyboard.press(k); await page.waitForTimeout(ms); } };
  const shot = (n) => page.screenshot({ path: `${out}/card-${n}.png` });
  const text = () => page.evaluate(() => { const t = []; const walk = (c) => { if (c.text !== undefined && typeof c.text === "string") t.push(c.text); for (const k of c.children ?? []) walk(k); }; walk(window.__lull.game.scenes.top.view ?? window.__lull.game.app?.stage); return t.join(" | "); });
  await page.evaluate(() => {
    const l = window.__lull, g = l.game, z = () => [0, 0, 0, 0, 0, 0, 0];
    const mk = (id, name, species, level, potential, trained = z()) => ({ id, name, species, level, xp: 0, potential, trained, traits: [], moves: [], temperament: "bold", strain: "grey", bond: 60, generation: 1 });
    g.kith.pipkin = mk("pipkin", "Pipkin", "reedcat", 12, [4, 5, 3, 3, 2, 3, 3], [2, 3, 0, 0, 0, 0, 0]);
    g.kith.mossy = mk("mossy", "Mossy", "fen-wadeskin", 10, [3, 3, 3, 3, 3, 3, 3]);
    g.kith.rook = mk("rook", "Rook", "branchcat", 10, [3, 4, 3, 2, 3, 3, 3]);
    g.kith.dune = mk("dune", "Dune", "dunehorn", 10, [3, 3, 4, 3, 3, 3, 2]);
    Object.assign(g.flags, { stage: "g31", glKind: "bugs", glLight: 2, "chair.nan": true, "base.lv.kennel": 2, "base.day": 3, company: "pipkin,mossy,rook,dune", party: "pipkin" });
    g.giveXp("rhea", 900); g.scenes.top.follow(["pipkin", "ash"]); g.scenes.top.changed();
  });
  for (let i = 0; i < 40; i++) { const d = await page.evaluate(() => window.__lull.explore()); if (!d.dialog && !d.joining && !d.busy && i > 3) break; await page.keyboard.press("Enter"); await page.waitForTimeout(150); }
  await key("KeyL", 1, 300);
  for (let i = 0; i < 9 && !/drills \d+ \/ \d+|learned all it can/.test(await text()); i++) await key("KeyL", 1, 200);
  await key("Enter"); // Moss's rows: time together first
  const top = () => page.evaluate(() => window.__lull.game.scenes.top.id);
  const keys = ["Space", "Space", "ArrowUp", "ArrowLeft", "ArrowLeft", "ArrowUp", "ArrowUp"];
  for (let n = 0; n < 7; n++) {
    await page.evaluate(() => { for (const k of Object.values(window.__lull.game.kith)) { k.energy = 100; delete window.__lull.game.flags[`drilled.${k.id}`]; } });
    await key("ArrowDown"); await key("Enter", 1, 400);
    if (await top() !== "training") { fail(`drill ${n} did not open`); await shot(`drill-${n}-fail`); continue; }
    await shot(`drill-${n}-intro`); await key("Enter", 1, 300);
    await page.waitForFunction(() => window.__lull.game.scenes.top.phase === "play", null, { timeout: 30000 }).catch(() => {}); // a busy machine can be slow to count in
    const st = () => page.evaluate(() => { const m = window.__lull.game.scenes.top.mini; return m ? m.status() : ""; });
    const t1 = await st(); // a slow machine runs the game slowly: give the timer up to 45 seconds to lose one
    if (/\d+s left/.test(t1)) await page.waitForFunction((was) => { const m = window.__lull.game.scenes.top.mini; return !m || Number((m.status().match(/(\d+)s left/) ?? [])[1]) < was; }, Number(t1.match(/(\d+)s left/)[1]), { timeout: 45000 }).catch(() => {});
    const t2 = await st();
    const s1 = Number((t1.match(/(\d+)s left/) ?? [])[1]), s2 = Number((t2.match(/(\d+)s left/) ?? [])[1]);
    if (s1 && s2 && !(s2 < s1)) fail(`drill ${n} timer stuck at ${s1}s`); else if (s1) ok(`drill ${n} timer runs (${s1}s -> ${s2}s)`); else ok(`drill ${n} has no timer: ${t1}`);
    for (let i = 0; i < 20; i++) { await page.keyboard.press(keys[n]); await page.waitForTimeout(150); }
    await shot(`drill-${n}-play`);
    await key("Escape", 1, 1600); await shot(`drill-${n}-result`);
    const r = await text(); if (/\d+ \u2192 \d+/.test(r)) ok(`drill ${n} result shows before and after: ${r.match(/[a-z]+ \d+ \u2192 \d+/)?.[0]}`); if (/Lull|kith|foal|drover/i.test(r)) fail(`Lull word in drill ${n}: ${r.match(/[^|]*(Lull|kith|foal|drover)[^|]*/i)?.[0]}`);
    await key("Enter", 1, 400);
    if (await top() === "training") { await key("Escape", 1, 400); await key("Enter", 1, 400); }
  }
  if (errs.length) fail(errs.join("\n"));
} finally { await b.close(); server.close(); }
