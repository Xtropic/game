// God Lee equipped critters in a real browser (Mathew 21 Dec: critters take no party place; each is equipped to its
// owner and fights in tandem, and the owner can order its own moves). Equips a critter to Lee from Menu > Party and
// one to a friend from the ledger's Equip page, then fights: the critters stand beside their owners, bonded to them,
// Lee's commands include his critter's moves, and ordering one makes the critter act. DIST=<build> OUT=<folder>.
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
    const mk = (id, name, species, level) => ({ id, name, species, level, xp: 0, potential: [3, 3, 3, 3, 3, 3, 3], trained: z(), traits: [], moves: [], temperament: "bold", strain: "grey", bond: 60, generation: 1 });
    g.kith.mossy = mk("mossy", "Mossy", "fen-wadeskin", 10); g.kith.rook = mk("rook", "Rook", "branchcat", 10);
    Object.assign(g.flags, { stage: "g31", glKind: "bugs", glLight: 2, "chair.nan": true, "base.lv.kennel": 1, "base.day": 3, company: "tashi,founder,mossy,rook", party: "tashi,founder,mossy", "recruited.tashi": true, "recruited.founder": true });
    g.giveXp("rhea", 900); g.scenes.top.follow(["tashi", "founder", "mossy", "ash"]); g.scenes.top.changed();
  });
  for (let i = 0; i < 40; i++) { const d = await page.evaluate(() => window.__lull.explore()); if (!d.dialog && !d.joining && !d.busy && i > 3) break; await page.keyboard.press("Enter"); await page.waitForTimeout(150); }
  const f = () => page.evaluate(() => window.__lull.game.flags);
  let fl = await f();
  if (fl["buddy.rhea"] === "mossy" && !String(fl.party).includes("mossy")) ok("an old save's travelling critter is equipped to Lee and leaves the party"); else fail(`old-save critter not moved: buddy.rhea=${fl["buddy.rhea"]} party=${fl.party}`);
  // away from home the Equip page changes nothing; at the lighthouse Lee swaps Moss for Rook, and Tashi gets Moss
  const equipPage = async () => { await key("KeyL", 1, 300); for (let i = 0; i < 9 && !(await page.evaluate(() => { const b = window.__lull.game.scenes.top.base; return b.pages[b.tab] === "Buddies"; })); i++) await key("KeyL", 1, 200); };
  await equipPage(); await key("Enter", 1, 200);
  if ((await f())["buddy.rhea"] === "mossy" && /back at the lighthouse, or at an inn/.test(await text())) ok("away from home Lee's critter can't be changed, and the page says why"); else fail("the Equip page changed Lee's critter away from home");
  await key("Escape", 1, 300);
  await page.evaluate(() => window.__lull.goto("gl-lighthouse", 14, 12)); await page.waitForTimeout(1200);
  for (let i = 0; i < 40; i++) { const d = await page.evaluate(() => window.__lull.explore()); if (!d.dialog && !d.joining && !d.busy && i > 3) break; await page.keyboard.press("Enter"); await page.waitForTimeout(150); }
  await equipPage();
  for (let i = 0; i < 4 && (await f())["buddy.rhea"] !== "rook"; i++) await key("Enter", 1, 200);
  fl = await f(); await shot("e1-party-equip");
  if (fl["buddy.rhea"] === "rook") ok("the Equip page gives Rook to Lee"); else fail(`Equip page: buddy.rhea=${fl["buddy.rhea"]}`);
  await key("ArrowDown"); // Lee, then Tashi
  for (let i = 0; i < 4 && (await f())["buddy.tashi"] !== "mossy"; i++) await key("Enter", 1, 200);
  fl = await f(); await shot("e2-equip-page");
  if (fl["buddy.tashi"] === "mossy") ok("the Equip page gives Mossy to Tashi"); else fail(`Equip page: buddy.tashi=${fl["buddy.tashi"]}`);
  await key("Escape", 1, 300);
  // a fight: both critters beside their owners, bonded, no own turn; Lee's commands include Rook's moves
  await page.evaluate(() => window.__lull.startBattle("gl-crabs"));
  await page.waitForFunction(() => window.__lull.battle()?.debug().mode === "menu", null, { timeout: 30000 });
  const st = await page.evaluate(() => { const s = window.__lull.battle().s; const u = (id) => s.units.find((x) => x.id === id); return { rook: u("rook") && { bonded: u("rook").bonded, at: u("rook").at }, moss: u("mossy") && { bonded: u("mossy").bonded }, lee: u("rhea").at, party: s.units.filter((x) => x.side === "ally").map((x) => x.id) }; });
  await page.waitForTimeout(1200); await shot("e3-battle");
  if (st.rook?.bonded === "rhea" && st.moss?.bonded === "tashi") ok(`critters bonded to their owners: ${st.party.join(",")}`); else fail("critters not bonded: " + JSON.stringify(st));
  const ash = await page.evaluate(() => window.__lull.battle().s.units.find((x) => x.id === "ash")?.at);
  if (st.rook && Math.hypot(st.rook.at[0] - st.lee[0], st.rook.at[1] - st.lee[1]) < 32) ok("Rook stands beside Lee"); else fail("Rook is not beside Lee: " + JSON.stringify(st));
  if (st.rook && ash && Math.hypot(st.rook.at[0] - ash[0], st.rook.at[1] - ash[1]) > 22) ok("Rook is clear of Charlee, so it can be seen"); else fail(`Rook is hidden by Charlee: rook ${JSON.stringify(st.rook?.at)} charlee ${JSON.stringify(ash)}`);
  // Lee's turn: find Rook's group (Left/Right) and order one of its moves
  let ordered = false;
  for (let i = 0; i < 300 && !ordered; i++) {
    const d = await page.evaluate(() => window.__lull.battle()?.debug());
    if (!d || d.mode === "over") break;
    if (d.mode === "menu" && d.acting === "rhea") {
      if (!d.skills.some((k) => k.startsWith("pet."))) { await key("ArrowRight", 1, 150); continue; }
      await shot("e4-rook-moves");
      if (/\bRook\b/.test(await text())) ok("Lee's critter move tab is named Rook"); else fail("no Rook tab in Lee's menu");
      const before = await page.evaluate(() => window.__lull.battle().s.log.length);
      while (!(await page.evaluate(() => window.__lull.battle().debug().skills[window.__lull.battle().debug().cursor]?.startsWith("pet.")))) await key("ArrowDown", 1, 100);
      await page.evaluate(() => { window.__lull.battle().autoTiming = true; });
      await key("Enter", 1, 200); await key("Enter", 1, 300);
      for (let w = 0; w < 40 && (await page.evaluate(() => window.__lull.battle()?.debug().acting)) === "rhea"; w++) await page.waitForTimeout(200);
      const log = await page.evaluate((n) => window.__lull.battle()?.s.log.slice(n - 1).join(" / "), before);
      if (/Rook/.test(log ?? "")) ok("ordering Rook's move makes Rook act: " + log.slice(0, 160)); else fail("Rook didn't act: " + log);
      ordered = true;
    } else if (d.mode === "menu") { await key("Enter", 1, 120); await key("Enter", 1, 120); }
    await page.waitForTimeout(150);
  }
  if (!ordered) fail("never got to order Rook's move");
  await page.evaluate(() => { const b = window.__lull.battle(); if (b) { b.autoBattle = true; b.autoTiming = true; } });
  for (let i = 0; i < 200 && (await page.evaluate(() => !!window.__lull.battle())); i++) { const d = await page.evaluate(() => window.__lull.battle()?.debug().mode); if (d === "over") await key("Enter", 1, 300); await page.waitForTimeout(250); }
  ok("the fight finished");
  // a full party of six (Lee, two friends and a critter each): every word on the fight's panel stays inside the TV margin (5%)
  for (let i = 0; i < 60 && (await page.evaluate(() => window.__lull.game.scenes.top.id)) !== "explore"; i++) await key("Enter", 1, 200);
  await page.evaluate(() => { const g = window.__lull.game; g.kith.fern = { ...g.kith.rook, id: "fern", name: "Fern" }; Object.assign(g.flags, { party: "tashi,founder", "buddy.rhea": "rook", "buddy.tashi": "mossy", "buddy.founder": "fern", company: "tashi,founder,mossy,rook,fern" }); window.__lull.startBattle("gl-raiders"); });
  await page.waitForFunction(() => window.__lull.battle()?.debug().mode === "menu", null, { timeout: 30000 }); await page.waitForTimeout(1200); await shot("e5-six");
  const six = await page.evaluate(() => {
    const b = window.__lull.battle(), app = window.__lull.game.app, W = app.screen.width, H = app.screen.height, x = W * 0.05 - 1, y = H * 0.05 - 1, out = [], n = b.s.units.filter((u) => u.side === "ally" && !u.benched).length;
    let seen = 0; const walk = (o) => { if (!o.visible || o.alpha === 0) return; if (typeof o.text === "string" && o.text.trim()) { seen++; const r = o.getBounds(); if (r.x < x || r.y < y || r.x + r.width > W - x || r.y + r.height > H - y) out.push(`${o.text.slice(0, 40)} (${Math.round(r.x)},${Math.round(r.y)} to ${Math.round(r.x + r.width)},${Math.round(r.y + r.height)} of ${W}x${H})`); } for (const c of o.children ?? []) walk(c); };
    walk(b.hud); return { n, seen, out };
  });
  if (six.n === 6) ok("a full party of six is in the fight"); else fail(`expected six in the party, got ${six.n}`);
  if (six.seen && !six.out.length) ok(`all ${six.seen} pieces of text are inside the TV margin`); else fail(`text outside the TV margin (${six.seen} seen): ${six.out.join("; ")}`);
  if (errs.length) fail(errs.join("\n"));
} finally { await b.close(); server.close(); }
