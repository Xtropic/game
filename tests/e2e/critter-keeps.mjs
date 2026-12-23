// God Lee: things about critters that must never be lost or hidden, played with an Xbox pad on a 1920x1080 screen:
// the breeding warning is asked afresh each time, a parent that has gone stays in the Critter Book, a resting friend's
// critter is back in the kennel, Equip never takes a critter somebody else has, every drill can be read, B leaves a
// drill before it starts, and closing the game while naming a critter asks again. DIST=<build> OUT=<folder>.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url));
const out = process.env.OUT ?? "test-results"; mkdirSync(out, { recursive: true });
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; }, ok = (m) => console.log("ok:", m), check = (c, m) => (c ? ok(m) : fail(m));
const A = 0, B = 1, RB = 5, UP = 12, DOWN = 13;
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { width: 1920, height: 1080 } }); const errs = []; page.on("pageerror", (e) => errs.push(e.message));
  await page.addInitScript(() => { const pad = { id: "Xbox", index: 0, connected: true, mapping: "standard", timestamp: 0, axes: [0, 0, 0, 0], buttons: Array.from({ length: 17 }, () => ({ pressed: false, touched: false, value: 0 })) }; window.__pad = pad; navigator.getGamepads = () => [pad, null, null, null]; });
  const ready = () => page.waitForFunction(() => window.__lull?.explore, null, { timeout: 60000 });
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await ready(); await page.evaluate(() => localStorage.clear()); await page.reload(); await ready();
  const frames = (n) => page.evaluate((n) => new Promise((r) => { const go = () => (n-- > 0 ? requestAnimationFrame(go) : r()); go(); }), n);
  const btn = async (i, n = 1) => { for (; n > 0; n--) { await page.evaluate((i) => { window.__pad.buttons[i] = { pressed: true, touched: true, value: 1 }; }, i); await frames(3); await page.evaluate((i) => { window.__pad.buttons[i] = { pressed: false, touched: false, value: 0 }; }, i); await frames(3); } };
  const shot = (n) => page.screenshot({ path: `${out}/keeps-${n}.png` });
  const text = () => page.evaluate(() => { const t = []; const walk = (c) => { if (c.visible === false) return; if (typeof c.text === "string") t.push(c.text); for (const k of c.children ?? []) walk(k); }; walk(window.__lull.game.scenes.top.view ?? window.__lull.game.app?.stage); return t.join(" | "); });
  const flags = () => page.evaluate(() => ({ ...window.__lull.game.flags }));
  const settle = async () => { for (let i = 0; i < 80; i++) { const d = await page.evaluate(() => window.__lull.explore()); if (!d.dialog && !d.joining && !d.busy && i > 3) return; await btn(A); } };
  const has = (re) => async () => re.test(await text());
  const page_ = async (re, what) => { for (let i = 0; i < 12; i++) { if (re.test(await text())) return true; await btn(RB); } fail(`could not find ${what}`); return false; };
  await page.evaluate(() => {
    const l = window.__lull, g = l.game, mk = (id, name, species, level) => ({ id, name, species, level, xp: 0, potential: [3, 3, 3, 3, 3, 3, 3], trained: [0, 0, 0, 0, 0, 0, 0], traits: [], moves: [], temperament: "bold", strain: "grey", bond: 60, generation: 1, energy: 100 });
    g.kith.mossy = mk("mossy", "Mossy", "fen-wadeskin", 12); g.kith.rook = mk("rook", "Rook", "branchcat", 12); g.kith.pipkin = mk("pipkin", "Pipkin", "reedcat", 12);
    // Founder is at home with Pipkin still down as his; Rook is with Lee; Moss is free
    Object.assign(g.flags, { stage: "g31", glKind: "bugs", glLight: 2, "chair.nan": true, "base.lv.kennel": 2, "base.day": 3, company: "tashi,founder,mossy,rook,pipkin", party: "tashi", "recruited.tashi": true, "recruited.founder": true, "named.mossy": true, "named.rook": true, "named.pipkin": true, "buddy.first": true, "buddy.rhea": "rook", "buddy.founder": "pipkin" });
    g.giveXp("rhea", 900); g.scenes.top.follow(["tashi", "ash"]); g.scenes.top.changed();
  });
  await settle();
  const kennel = () => page.evaluate(() => window.__lull.scene().baseKith().sort().join(","));
  check(await kennel() === "mossy,pipkin", `a resting friend's critter is in the kennel (${await kennel()})`);

  // Equip: going round Tashi's choices never takes Lee's Rook, and Pipkin moves over cleanly
  await page.evaluate(() => window.__lull.scene().openBase()); await frames(5);
  await page_(/Critter: |No critter/, "the Equip page"); await btn(DOWN);
  const seen = new Set(); for (let i = 0; i < 5; i++) { await btn(A); const f = await flags(); seen.add(f["buddy.tashi"] ?? "none"); if (f["buddy.rhea"] !== "rook") fail("Equip took Rook from Lee"); if (f["buddy.tashi"] && Object.keys(f).filter((k) => k.startsWith("buddy.") && f[k] === f["buddy.tashi"]).length !== 1) fail("one critter has two owners"); }
  check(seen.has("mossy") && seen.has("pipkin") && !seen.has("rook"), `Tashi can have ${[...seen].join(", ")}`); await shot("equip");
  await page.evaluate(() => { const f = window.__lull.game.flags; delete f["buddy.tashi"]; });

  // Training: every drill's words are on the page, and the lit one is on the screen
  await page_(/drills \d+ \/ \d+|learned all it can/, "the Training page"); await btn(A); await btn(DOWN, 7); await shot("training");
  const low = await page.evaluate(() => { let y = 0; const walk = (c) => { if (c.visible === false) return; if (typeof c.text === "string" && /\d+ energy|energy/.test(c.text)) y = Math.max(y, c.getBounds().y); for (const k of c.children ?? []) walk(k); }; walk(window.__lull.scene().view ?? window.__lull.game.app.stage); return y; });
  await btn(A); await frames(10);
  const top = () => page.evaluate(() => window.__lull.game.scenes.top.id);
  check(await top() === "training", `the last drill opens (its words reach down to ${Math.round(low)})`); await page.waitForTimeout(800); await shot("drill");
  const t = await text(); check(!/kith|arrow keys|\bEnter\b/i.test(t), `the drill speaks to a pad player: ${t.slice(0, 260)}`);
  await btn(B); check(await top() === "explore" && !Object.keys(await flags()).some((k) => k.startsWith("drilled.")), "B leaves a drill before it starts, and nothing is used up");

  // Breeding: the warning is asked again after he has moved away
  await btn(B, 2); await page.evaluate(() => { const s = window.__lull.scene(); if (!s.base.open) s.openBase(); }); await frames(4);
  const armed = () => page.evaluate(() => window.__lull.scene().base.confirmBreed);
  await page.evaluate(() => { window.__lull.scene().base.confirmBreed = "mossy+pipkin"; }); await btn(DOWN);
  check(await armed() === "", "moving away takes the breeding warning back");
  // a parent that goes off to the meadows is remembered
  await page.evaluate(() => { const s = window.__lull.scene(); delete window.__lull.game.flags["seen.fen-wadeskin"]; s.base.host.retireKith("mossy"); });
  check((await flags())["seen.fen-wadeskin"] === true, "the Critter Book remembers a kind that has gone to the meadows");
  for (let i = 0; i < 4 && await page.evaluate(() => window.__lull.scene().base.open); i++) await btn(B);

  // Naming: the game is closed while he is choosing, and asks again when it opens
  await page.evaluate(() => { const g = window.__lull.game, k = JSON.parse(JSON.stringify(g.kith.rook)); k.id = "wild9"; k.name = "Scamp"; g.kith.wild9 = k; g.scenes.top.changed(); g.scenes.top.save("auto"); /* as a fight won does, before its card is read */ });
  for (let i = 0; i < 40 && !(await has(/Keep "Scamp"/)()); i++) { await frames(20); if (await page.evaluate(() => window.__lull.scene().joining || !!window.__lull.explore().joining)) await btn(A); }
  check(await has(/Keep "Scamp"/)(), "a new critter asks for its name");
  await page.reload(); await ready(); await page.waitForTimeout(1500);
  for (let i = 0; i < 40 && !(await has(/Keep "Scamp"/)()); i++) { await frames(20); const e = await page.evaluate(() => window.__lull.explore()); if (await has(/Continue/)() && !e.dialog) await btn(A); }
  check(await has(/Keep "Scamp"/)(), "after closing the game while naming, it asks again"); await shot("naming");
  for (let i = 0; i < 12 && !(await flags())["named.wild9"]; i++) await btn(A);
  check((await flags())["named.wild9"] === true && !(await flags())["naming.wild9"], "once named, it is settled");
  if (errs.length) fail(errs.join("\n"));
} catch (e) { fail(e.stack); } finally { await b.close(); server.close(); }
