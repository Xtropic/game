// God Lee critter card, pens and training in a real browser (DIST=<build folder>, default dist-godlee/).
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
  // Menu > Party: Pipkin's card
  await key("KeyM", 1, 300); await key("KeyL", 1, 300); // the menu opens on Quests; Party is the next page
  const m = () => page.evaluate(() => { const m = window.__lull.game.scenes.top.menu; return { open: m.open, i: m.i, focus: m.focus }; });
  if (!(await m()).open) fail("M did not open the menu");
  for (let i = 0; i < 8; i++) { const t = await text(); if (/Pipkin/.test(t) && /Drills 3 \/ 12/.test(t)) break; await key("ArrowDown"); }
  let t = await text(); await shot("1-party-pip");
  if (/★★★★★/.test(t) && /Drills 3 \/ 12/.test(t)) ok("the card shows stars and drill points"); else fail("no stars/drill points on Pipkin's card: " + t.slice(0, 400));
  const cardHp = Number((t.match(/Health \d+ \/ (\d+) \(grit from training: \+\d+\)/) ?? [])[1]);
  if (cardHp) ok(`the card shows health ${cardHp} with trained grit`); else fail("card health line wrong: " + (t.match(/Health[^|]*/) ?? [""])[0]);
  if (/Moves: /.test(t)) ok("the card lists its moves"); else fail("no moves on the card");
  if (/Personality: Bold\./.test(t) && /Story: /.test(t)) ok("the card shows personality and story"); else fail("no personality/story on the card");
  await key("KeyM", 1, 300);
  // the ledger: pens with Rook and Dune
  await key("KeyL", 1, 300);
  for (let i = 0; i < 8; i++) { if (/Critter pens/.test(await text()) && /Likely baby|Breed with/.test(await text())) break; await key("KeyL", 1, 200); }
  await key("ArrowDown"); // Rook
  await key("Enter"); await key("ArrowDown", 3); // breed-with row
  for (let i = 0; i < 3 && !/Dune/.test((await text()).match(/Breed with[^|]*\|[^|]*/)?.[0] ?? ""); i++) await key("ArrowRight");
  t = await text(); await shot("2-pens-breed");
  if (/Likely baby: [A-Z][a-z]+/.test(t)) ok("pens say the likely baby: " + t.match(/Likely baby: [^|]*/)[0]); else fail("no likely baby line: " + t.slice(0, 500));
  await key("Escape");
  for (let i = 0; i < 9 && !/drills \d+ \/ \d+|learned all it can/.test(await text()); i++) await key("KeyL", 1, 200); // to Training
  t = await text(); await shot("3-train");
  if (/drills \d+ \/ \d+/.test(t) && /★/.test(t)) ok("drill rows show what they can add"); else fail("drill rows lack room/stars: " + t.slice(0, 500));
  // the Critter Book: found kinds have lore, unfound ones a hint
  for (let i = 0; i < 9 && !/Kinds found:/.test(await text()); i++) await key("KeyL", 1, 200);
  t = await text(); await shot("5-book");
  if (/Kinds found: \d+ of \d+/.test(t) && /Real animals:/.test(t)) ok("the book opens on a found kind with lore: " + t.match(/Kinds found:[^|]*/)[0]); else fail("book page wrong: " + t.slice(0, 500));
  for (let i = 0; i < 60 && !/Look for rustling grass|Breed an? .* with an? |A secret critter/.test(await text()); i++) await key("ArrowDown", 1, 80); // down the list to a kind not found yet
  t = await text(); await shot("6-book-unfound");
  if (/Lives in .*Look for rustling grass|Breed an? .* with an? /.test(t)) ok("an unfound kind gives a hint"); else fail("no hint for an unfound kind");
  await key("Escape"); await key("KeyM", 1, 200); await key("KeyM", 1, 200);
  // a real fight: the travelling critter's health includes 2 per trained grit point
  await page.evaluate(() => window.__lull.startBattle("gl-crabs"));
  await page.waitForFunction(() => window.__lull.battle()?.debug().mode, null, { timeout: 20000 });
  const u = await page.evaluate(() => { const u = window.__lull.battle().s.units.find((x) => x.id === "pipkin"); return u && { maxHp: u.maxHp, level: u.level }; });
  await page.waitForTimeout(1500); await shot("4-battle");
  if (u && u.maxHp > 26 + 2 * u.level && u.maxHp === cardHp) ok(`Pip fights at level ${u.level} with ${u.maxHp} health, as the card says (trained grit adds)`); else fail(`Pip in battle ${JSON.stringify(u)}, card said ${cardHp}`);
  if (errs.length) fail(errs.join("\n"));
} finally { await b.close(); server.close(); }
