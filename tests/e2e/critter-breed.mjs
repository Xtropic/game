// God Lee breeding in a real browser (Mathew 21 Dec): the Critter pens' hands-on tutorial must be played through;
// breeding asks twice, then both parents leave for the wild meadows and the baby joins; Lee names it.
// DIST=<build> OUT=<folder>.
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
    const g = window.__lull.game, z = () => [0, 0, 0, 0, 0, 0, 0];
    const mk = (id, name, species) => ({ id, name, species, level: 12, xp: 0, potential: [3, 3, 3, 3, 3, 3, 3], trained: [8, 8, 8, 8, 8, 8, 8], traits: [], moves: [], temperament: "bold", strain: "grey", bond: 100, generation: 1 });
    g.kith.ma = mk("ma", "Marigold", "reedcat"); g.kith.pa = mk("pa", "Pepper", "fen-wadeskin");
    Object.assign(g.flags, { stage: "g31", glKind: "bugs", glLight: 2, "chair.nan": true, "base.lv.kennel": 2, "base.day": 3, company: "ma,pa", party: "" });
    g.scenes.top.changed();
  });
  for (let i = 0; i < 40; i++) { const d = await page.evaluate(() => window.__lull.explore()); if (!d.dialog && !d.joining && !d.busy && i > 3) break; await page.keyboard.press("Enter"); await page.waitForTimeout(150); }
  await page.evaluate(() => { const f = window.__lull.game.flags; for (const k of Object.keys(f)) if (k.startsWith("named.") || k.startsWith("name.")) delete f[k]; f["named.ma"] = true; f["named.pa"] = true; });
  await key("KeyL", 1, 400);
  for (let i = 0; i < 9 && !/Breed with|Try it \(1 of 5\)/.test(await text()); i++) await key("KeyL", 1, 250);
  let t = await text(); await shot("b1-coach");
  if (/Try it \(1 of/.test(t)) ok("the pens tutorial starts: " + t.match(/Try it[^|]*/)[0]); else fail("no tutorial box on the pens");
  await key("ArrowDown"); await key("ArrowUp"); await key("Enter"); await key("ArrowRight"); await key("ArrowDown", 3); await key("ArrowRight"); await key("ArrowLeft");
  t = await text(); await shot("b2-coach-steps");
  if (/Try it \(\d of \d\): Press/.test(t) || /You've got it/.test(t)) ok("the tutorial moves on as Lee does each step"); else fail("tutorial stuck: " + (t.match(/Try it[^|]*/)?.[0] ?? "no box"));
  await key("ArrowDown");
  const inView = () => page.evaluate(() => { const b = window.__lull.game.scenes.top.base, s = b.scroller, [y, h] = b.focusSpan; return { ok: y - s.scroll >= s.area.y - 1 && y + h - s.scroll <= s.area.y + s.area.h + 1, part: b.part, y, h, scroll: s.scroll, max: s.max, area: s.area }; });
  let v = await inView(); await shot("b2-breed-row"); if (v.ok && v.part === 4) ok("the Breed row is fully in view before it is pressed"); else fail("the Breed row is out of view: " + JSON.stringify(v));
  await key("Enter", 1, 300);
  v = await inView(); await shot("b2-warning"); if (v.ok) ok("and still in view with the warning under it"); else fail("the warning pushes the Breed row out of view: " + JSON.stringify(v));
  t = await text(); if (/won't come back/.test(t)) ok("breeding asks first: parents will leave"); else fail("no warning before breeding: " + t.slice(-300));
  await key("Enter", 1, 800);
  const after = await page.evaluate(() => Object.values(window.__lull.game.kith).map((k) => `${k.id}:${k.name}`));
  await shot("b3-bred");
  if (!after.some((x) => x.startsWith("ma:") || x.startsWith("pa:")) && after.some((x) => x.startsWith("foal-"))) ok("both parents left, the baby joined: " + after.join(", ")); else fail("parents/baby wrong: " + after.join(", "));
  await key("Escape", 1, 400); await key("Escape", 1, 400);
  // the welcome card, then the naming choice
  let named = false;
  for (let i = 0; i < 40 && !named; i++) {
    const d = await page.evaluate(() => window.__lull.explore());
    if (d.choosing) { await shot("b4-name"); const q = await text(); if (/What will Lee call/.test(q)) ok("Lee is asked to name the baby");
      // spell a name on the letter pad with direction keys and Enter only, as a controller does
      await key("ArrowUp", 1, 300); await key("Enter", 1, 500); await key("ArrowRight", 2); await key("Enter"); await key("ArrowLeft", 2); await key("Enter"); await key("ArrowRight"); await key("Enter", 1, 300);
      await shot("b5-letters"); if (/Space \| Delete \| Done/.test(await text())) ok("the letter pad is open"); else fail("no letter pad: " + (await text()).slice(-300));
      await key("ArrowUp"); await key("ArrowLeft"); await key("Enter", 1, 500); named = true; break; }
    if (d.dialog || d.joining) await key("Enter", 1, 400); else await page.waitForTimeout(400); // only answer what is on screen
  }
  if (!named) { await shot("b4-noname"); console.log("state:", JSON.stringify(await page.evaluate(() => { const s = window.__lull.game.scenes.top; return { q: s.nameQueue, busy: s.runner?.busy, dlg: s.dialog?.open, base: s.base?.open, menu: s.menu?.open, joins: s.joins?.showing, top: window.__lull.game.scenes.top.id, ex: window.__lull.explore() }; }))); }
  const baby = await page.evaluate(() => Object.values(window.__lull.game.kith).find((k) => k.id.startsWith("foal-")));
  if (named && baby?.name === "Cab") ok(`the baby is named ${baby.name}`); else fail(`naming failed: ${JSON.stringify(baby?.name)}`);
  if (errs.length) fail(errs.join("\n"));
} finally { await b.close(); server.close(); }
