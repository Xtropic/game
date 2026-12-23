// God Lee's hands-on tutorials in a real browser (run `npm run build:godlee` first; DIST=<folder> plays another build).
// Plays four of them with real key presses for every guided step, and checks the friend's prompt on screen at each
// step and the "How it works" card at the end (?guide turns cards on under the test browser):
//   1 Daddy's pillow fight (Orla's first talk): Wrench combo, timed presses, a block        card: battles
//   2 Mrs Haddock's stall: buy with her free coin, throw the smelly sock at Pinchy, Run       card: items
//   2b Daddy on the sky-ferry: fit the magnet head on the Gear page, try it on Sid            card: gear
//   3 Nan's ledger: the Buildings page, then a wall and a guard on the Kingdom page          cards: thornwick, kingdom
//   3b a friend who has just joined: pick them on the Party page                            card: company
//   4 Snooze's drill before the Clanghammer pass: council, an order, pause                   card: army
// Screens to test-results/tutorials-*.png.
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
  const page = await b.newPage({ viewport: { width: 1280, height: 720 } }); onlyInTheLight(page); const errs = []; page.on("pageerror", (e) => errs.push(e.message));
  if (process.env.SLOW) await (await page.context().newCDPSession(page)).send("Emulation.setCPUThrottlingRate", { rate: Number(process.env.SLOW) }); // SLOW=6 plays it about as slowly as GitHub's machines do
  await page.goto(`http://127.0.0.1:${server.address().port}/?guide`); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);
  const key = async (k, ms = 250) => { await page.keyboard.press(k); await page.waitForTimeout(ms); };
  const shot = (n) => page.screenshot({ path: `test-results/tutorials-${n}.png` });
  const F = () => page.evaluate(() => ({ ...window.__lull.game.flags, coin: window.__lull.game.coin }));
  const top = () => page.evaluate(() => { const t = window.__lull.game.scenes.top, s = window.__lull.scene(); return { id: t.id, queue: t.id === "guide" ? [...(t.mode?.ids ?? []), ...(t.queue ?? [])] : [], shop: s.shop.open, base: s.base.open, tab: s.base.open ? s.base.tab : -1, menu: s.menu.open, ...window.__lull.explore() }; });
  /** What is going on, for a failure to say. */
  const what = () => page.evaluate(() => { const g = window.__lull.game, s = window.__lull.scene(), e = window.__lull.explore(); return JSON.stringify({ scenes: g.scenes.all.map((x) => x.id), map: e.map, stage: e.stage, dialog: e.dialog, busy: e.busy, fading: e.fading, joining: e.joining, lit: s.world.renderable, pageWait: !!s.pageWait, tut: Object.keys(g.flags).filter((k) => k.startsWith("tut.")) }); });
  const run = (name) => page.evaluate((name) => window.__lull.scene().runner.run([{ run: name }]), name);
  const cards = new Set();
  /** Reads the story on until `until` holds (or nothing is left to read), closing any cards on the way (noting them). */
  const settle = async (until = () => false, tries = 300) => {
    let quiet = 0;
    for (let i = 0; i < tries; i++) {
      const t = await top();
      if (process.env.TRACE) console.log("   ", t.id, t.map, t.busy ? "busy" : "", t.choosing ? "choosing" : "", (t.dialog ?? "").slice(0, 60));
      if (await until(t)) return t;
      if (t.id === "guide") { t.queue.forEach((c) => cards.add(c)); await key("Enter", 200); continue; }
      if (t.id !== "explore" || t.shop || t.base || t.menu) return t;
      // quiet three times running: a scene can take a moment to say its first words, and there are gaps between its steps
      if (!t.dialog && !t.busy && !t.joining && !t.fading) { if (++quiet >= 3) return t; await page.waitForTimeout(150); continue; }
      quiet = 0; if (t.choosing) { await key("Enter", 300); continue; }
      await key("Enter", 220);
    }
    return top();
  };
  const coachNow = () => page.evaluate(() => window.__lull.battle()?.coachShown ?? "");
  // every prompt shown in a fight, noted on each frame: on a slow machine one can come and go between two looks from here
  await page.evaluate(() => { window.__coach = new Set(); const f = () => { const c = window.__lull.battle()?.coachShown; if (c) window.__coach.add(c); requestAnimationFrame(f); }; f(); });
  /** One battle with real keys. pick(debug) returns the skill to choose (default: the first); every ring gets a timed press. */
  const fight = async (pick = () => null, ms = 150000) => {
    const lines = new Set(); const t0 = Date.now(); await page.evaluate(() => window.__coach.clear());
    while (Date.now() - t0 < ms) {
      const d = await page.evaluate(() => { const bt = window.__lull.battle(); if (!bt) return null; const q = bt.qte; return { ...bt.debug(), q: q ? { t: q.t, lead: q.lead, mode: q.mode, grade: q.grade } : null, coach: bt.coachShown }; });
      if (!d) { if ((await top()).id === "guide") { await settle(); continue; } break; }
      if (d.coach) lines.add(d.coach);
      if (process.env.TRACE) console.log("    fight", d.mode, d.acting, d.skills.join(","), d.cursor, d.q ? `${d.q.mode} ${d.q.t.toFixed(2)}/${d.q.lead}` : "", d.units.map((u) => `${u.id}:${u.hp}`).join(" "));
      if (d.q && !d.q.grade) { if (d.q.t >= d.q.lead - 0.06) await page.keyboard.press("Space"); else await page.waitForTimeout(15); continue; }
      if (d.mode === "over") { await key("Enter", 400); continue; }
      if (d.mode === "menu") {
        const want = pick(d), at = want ? d.skills.indexOf(want) : 0;
        if (at < 0) { await key("ArrowRight", 200); continue; } // in another move group
        for (let i = 0; i < 12 && (await page.evaluate(() => window.__lull.battle().debug().cursor)) !== at; i++) await key("ArrowDown", 120);
        await key("Enter", 200);
        if ((await page.evaluate(() => window.__lull.battle()?.debug().mode)) === "target") { const c = await coachNow(); if (c) lines.add(c); await key("Enter", 200); }
        continue;
      }
      await page.waitForTimeout(40);
    }
    return [...new Set([...lines, ...(await page.evaluate(() => [...window.__coach]))])];
  };

  // ---------------- 1. the pillow fight ----------------
  await settle(() => false, 300); // the opening in the shed
  console.log("  opening read:", JSON.stringify((await top()).dialog ?? null));
  await page.evaluate(() => { const l = window.__lull; Object.assign(l.game.flags, { stage: "g1" }); l.goto("gl-puddlebrook", 6, 7); });
  await page.waitForTimeout(700); await settle();
  await run("mum");
  await settle((t) => t.id === "battle");
  if ((await top()).id !== "battle") fail("Orla's first talk did not lead to the pillow fight");
  await page.waitForTimeout(900); await shot("1-pillow");
  let said = await fight();
  console.log("  Daddy said:", said.join(" | "));
  for (const [what, re] of [["menu", /Pick Wrench combo/], ["target", /Now choose Sid/], ["hit", /just as the ring closes/], ["brace", /blue ring to block/]])
    if (!said.some((l) => re.test(l))) fail(`no ${what} prompt from Daddy`); else ok(`Daddy's ${what} prompt`);
  if (!said.every((l) => !/\{/.test(l))) fail("a prompt still has a {placeholder}");
  await settle((t) => t.id === "guide");
  let t = await top(); await shot("2-pillow-card");
  if (t.id !== "guide" || !t.queue.includes("battles")) fail(`no battles card at the end (${t.id} ${t.queue})`); else ok("the Battles card ends the pillow fight");
  await settle();
  let f = await F();
  if (!f["tut.spar"] || f.stage !== "g2") fail(`pillow fight not finished (tut.spar ${f["tut.spar"]}, stage ${f.stage})`); else ok("pillow fight done, Lee is off to the Mayor (g2)");

  // ---------------- 2. Mrs Haddock's stall ----------------
  const coin0 = f.coin;
  await page.evaluate(() => { const l = window.__lull; l.goto("gl-harbour", 20, 6); });
  await page.waitForTimeout(700); await settle();
  await page.evaluate(() => { const s = window.__lull.scene(); s.runner.run(s.story.actors.find((a) => a.id === "hb-market").talk); });
  t = await settle((t) => t.shop);
  if (!t.shop) fail("the stall did not open"); else ok(`the stall opens with Mrs Haddock's coin (${coin0} -> ${(await F()).coin})`);
  await shot("3-stall");
  await key("Enter", 400); // the salve is first on the list
  f = await F(); if (!(f["have.salve"] >= 1)) fail("the salve was not bought"); else ok("bought a honey salve");
  await key("Escape", 400);
  await settle((t) => t.id === "battle");
  await page.waitForTimeout(900); await shot("4-pinchy");
  said = await fight((d) => (d.skills.includes("sock") ? "sock" : d.skills.includes("run") ? "run" : null));
  console.log("  Mrs Haddock said:", said.join(" | "));
  if (!said.some((l) => /Throw the smelly sock/.test(l))) fail("no prompt to throw the sock"); else ok("prompted to throw the sock");
  if (!said.some((l) => /pick Run/.test(l))) fail("no prompt to Run"); else ok("prompted to Run once the sock was thrown");
  await settle((t) => t.id === "guide");
  await settle(); await shot("5-stall-after");
  for (let i = 0; i < 10 && (await top()).shop; i++) await key("Escape", 400); // Lee stands at the stall: one press too many asks for the shop again
  f = await F();
  if (!cards.has("items")) fail("no items card at the end of the stall"); else ok("items card shown");
  if (cards.has("thrown") || cards.has("leaving")) fail("the stall ends on more than one card"); else ok("just the one card");
  if (!f["tut.shop"] || f["have.sock"]) fail(`stall lesson not finished (tut.shop ${f["tut.shop"]}, socks kept ${f["have.sock"]})`); else ok("stall lesson done; the sock was for that fight only");

  // ---------------- 2b. Daddy on the sky-ferry: the Gear page ----------------
  await page.evaluate(() => { const l = window.__lull; Object.assign(l.game.flags, { stage: "g20", glEgg: false }); l.goto("gl-ferry", 11, 4); });
  await page.waitForTimeout(700); await settle();
  await run("ferryDad");
  t = await settle((t) => t.menu);
  if (!t.menu) fail(`Daddy's lesson did not open the Gear page: ${await what()}`);
  else {
    ok("Daddy's lesson opens the Gear page");
    await key("Enter", 300); await shot("5b-gear-slots"); // Lee, then the gadget part
    await key("Enter", 300); await shot("5c-gear-pick");
    await key("Enter", 300); // the magnet head is the only one he has
    const fitted = await page.evaluate(() => window.__lull.game.gear.rhea?.work);
    if (fitted !== "gl-magnet") fail(`the magnet head was not fitted (${fitted})`); else ok("the magnet head is on the wrench");
    await key("Tab", 400);
    await settle((t) => t.id === "battle");
    if ((await top()).id !== "battle") fail("no go at Sid with the magnet"); else { ok("Lee tries it on Sid"); await page.waitForTimeout(900); await shot("5d-gear-sid"); await fight(); }
    await settle((t) => t.id === "guide"); await shot("5e-gear-card"); await settle();
    f = await F();
    if (!cards.has("gear") || !f["tut.gear"]) fail("no gear card / gear lesson unfinished"); else ok("gear card shown; gear lesson done");
    const o = (await top()).objective ?? await page.evaluate(() => window.__lull.scene().objective.text);
    if (!/Talk to him again/.test(o)) fail(`after the lesson the goal says: ${o}`); else ok("the goal sends Lee back to Daddy");
  }

  // ---------------- 3. Nan's ledger and the Kingdom page ----------------
  await page.evaluate(() => { const l = window.__lull, g = l.game; Object.assign(g.flags, { stage: "g42", glLight: 2, "chair.nan": true, "chair.brakk": true, "chair.snooze": true, glNeedle: true, "recruited.founder": true, "guide.thornwick": 1, "guide.kingdom": 1 }); g.giveXp("rhea", 3000); l.goto("gl-lighthouse", 14, 12); g.scenes.top.changed(); });
  await page.waitForTimeout(800); await settle(); await page.waitForTimeout(1500); await settle(); // any cards for what Lee has met on the way
  const coinL = (await F()).coin;
  for (const k of ["ArrowDown", "ArrowLeft", "ArrowUp", "ArrowRight"]) { // a step on the headland: Nan calls Lee over
    if ((await top()).dialog) break;
    await page.keyboard.down(k); await page.waitForTimeout(400); await page.keyboard.up(k); await page.waitForTimeout(300);
  }
  t = await settle((t) => t.base);
  const tabs = await page.evaluate(() => window.__lull.game.scenes.top.base.view.children.length);
  if (!t.base || !tabs) fail(`Nan's lesson did not open the ledger: ${await what()}`); else ok(`ledger opened at page ${t.tab} (Buildings)`);
  await shot("6-ledger-works");
  await key("Tab", 400); if ((await top()).base) await key("Escape", 400);
  t = await settle((t) => t.base);
  if (!t.base || t.tab !== 2) fail(`the Kingdom page did not open (tab ${t.tab})`); else ok("Kingdom page opened");
  await shot("7-ledger-kingdom");
  if (!t.base) throw new Error("stopping: the Kingdom page is not open");
  const rows = await page.evaluate(() => window.__lull.game.scenes.top.base.realms().map((r) => r.id)), want = rows.indexOf("lighthouse");
  for (let i = 0; i < 30; i++) { const at = await page.evaluate(() => window.__lull.game.scenes.top.base.i); if (at === want) break; await key(at > want ? "ArrowUp" : "ArrowDown", 200); }
  await key("Enter", 400); await key("Enter", 400); // walls
  await key("ArrowDown", 300); await key("Enter", 400); // a friend on guard
  await shot("8-ledger-wall");
  f = await F(); if (!(f["kd.wall.lighthouse"] >= 1)) fail(`no wall at the lighthouse (${f["kd.wall.lighthouse"]})`); else ok(`wall built at the lighthouse; ${f["kd.garrison.lighthouse"] ?? "nobody"} on guard`);
  await key("Escape", 300); await key("Escape", 300); if ((await top()).base) await key("Tab", 300);
  const nanSaid = [];
  for (let i = 0; i < 40; i++) { const tt = await top(); if (tt.dialog) nanSaid.push(tt.dialog); if (tt.id === "guide") break; if (!tt.dialog && !tt.busy) break; await key("Enter", 220); }
  console.log("  Nan said:", nanSaid.filter((x, i, a) => a.indexOf(x) === i).slice(-3).join(" | "));
  await settle((t) => t.id === "guide"); await shot("9-ledger-card"); await settle();
  f = await F();
  for (const c of ["thornwick", "kingdom"]) if (!cards.has(c)) fail(`no ${c} card after Nan's lesson`); else ok(`${c} card shown`);
  if (!f["tut.ledger"]) fail("Nan's lesson not finished"); else ok(`Nan's lesson done (coin ${coinL} -> ${f.coin}: her 60 went on the wall)`);

  // ---------------- 3b. the Party page: a friend who has just joined wants to come along ----------------
  // (the generator hooks this onto every "joins the lighthouse" moment; here Peg has just joined)
  await page.evaluate(() => { const l = window.__lull; l.game.flags["recruited.peg"] = true; l.game.scenes.top.changed(); });
  await page.waitForTimeout(600); await settle();
  await run("tutParty.peg");
  t = await settle((t) => t.menu);
  if (!t.menu) fail("Peg's ask did not open the Party page");
  else {
    const who = await page.evaluate(() => window.__lull.scene().menu.members().map((m) => m.id)), at = who.indexOf("peg");
    for (let i = 0; i < 40; i++) { const cur = await page.evaluate(() => window.__lull.scene().menu.i); if (cur === at) break; await key(cur > at ? "ArrowUp" : "ArrowDown", 150); }
    await shot("9b-party"); await key("Enter", 400);
    await key("Tab", 400); if ((await top()).menu) await key("Escape", 400);
    await settle((t) => t.id === "guide"); await settle();
    f = await F();
    if (!f["travels.peg"]) fail("Peg was not picked on the Party page"); else ok("picked Peg on the Party page: she travels with Lee");
    if (!cards.has("company") || !f["tut.party"]) fail("no company card / party lesson unfinished"); else ok("company card shown; party lesson done");
  }

  // ---------------- 4. Snooze's drill ----------------
  await page.evaluate(() => { const l = window.__lull; Object.assign(l.game.flags, { stage: "g34" }); l.goto("gl-clanghammer", 15, 8); });
  await page.waitForTimeout(700); await settle();
  await run("passPrep");
  await settle((t) => t.id === "army");
  const army = () => page.evaluate(() => { const a = window.__lull.game.scenes.top; return a.id === "army" ? { phase: a.phase, def: a.s.def.id, coach: a.coachBox.children.map((c) => c.text).filter(Boolean).join(""), paused: a.paused } : null; });
  let a = await army();
  if (!a || a.def !== "gl-drill") fail(`the drill did not start (${JSON.stringify(a)})`);
  else {
    ok("Snooze's drill starts");
    for (let i = 0; i < 6 && (await army()).phase === "intro"; i++) await key("Enter", 300);
    a = await army(); await shot("10-drill-council");
    if (a.phase !== "council" || !/war council/.test(a.coach)) fail(`no council prompt (${JSON.stringify(a)})`); else ok(`council prompt: ${a.coach}`);
    await key("Enter", 500); // "To battle!" has the focus
    a = await army();
    if (a.phase !== "field" || !/Swords beat spears/.test(a.coach)) fail(`no first order prompt (${JSON.stringify(a)})`); else ok(`order prompt: ${a.coach}`);
    // the cursor goes onto the scarecrows Snooze names (only the right match-up counts), and Enter sends the picked
    // company at them: held while they are far off, then tapped, because a slow browser moves the cursor a long way in one frame
    const send = async (kind) => {
      const straw = () => page.evaluate((k) => { const t = window.__lull.game.scenes.top, c = t.s.cos.find((q) => q.side === "theirs" && q.kind === k), sel = t.s.cos.find((q) => q.id === t.sel), at = t.cur.on ? t.cur : sel; return { dx: c.x - at.x, dy: c.y - at.y }; }, kind);
      for (let i = 0; i < 200; i++) {
        const { dx, dy } = await straw(); if (Math.hypot(dx, dy) < 0.9) break;
        const down = Math.abs(dy) > Math.abs(dx), far = Math.max(Math.abs(dx), Math.abs(dy)) > 4, k = down ? (dy > 0 ? "ArrowDown" : "ArrowUp") : (dx > 0 ? "ArrowRight" : "ArrowLeft");
        await page.keyboard.down(k); await page.waitForTimeout(far ? 120 : 20); await page.keyboard.up(k); await page.waitForTimeout(80);
      }
      await key("Enter", 400);
    };
    await send("pike");
    a = await army(); await shot("11-drill-order");
    if (!/Spears beat riders/.test(a.coach)) fail(`no second order prompt (${a.coach})`); else ok(`next prompt: ${a.coach}`);
    const picked = () => page.evaluate(() => { const t = window.__lull.game.scenes.top; return t.s.cos.find((q) => q.id === t.sel)?.kind; });
    for (let i = 0; i < 4 && (await picked()) !== "pike"; i++) await key("Tab", 200);
    await send("horse");
    a = await army();
    if (!/press R/.test(a.coach)) fail(`no trick prompt (${a.coach})`); else ok(`trick prompt: ${a.coach}`);
    await key("KeyR", 400);
    a = await army();
    if (!/press Space/.test(a.coach)) fail(`no pause prompt after the trick (${a.coach})`); else ok(`pause prompt: ${a.coach}`);
    await key("Space", 400);
    a = await army();
    await page.waitForTimeout(600); await shot("11b-drill-paused");
    if (await page.evaluate(() => window.__lull.game.scenes.top.panel.children.some((c) => /^PAUSED/.test(c.text ?? "")))) fail("PAUSED shows through Snooze's words");
    if (!a.paused || !/Stopped!/.test(a.coach)) fail(`pause not taught (${JSON.stringify(a)})`); else ok(`paused: ${a.coach}`);
    await key("Space", 400);
    a = await army(); if (a.paused || a.coach) fail(`still paused or prompting (${JSON.stringify(a)})`); else ok("carried on; the drill prompts are done");
    await page.evaluate(() => { const top = window.__lull.game.scenes.top; top.s.over = "won"; top.phase = "over"; }); // the scarecrows' rout itself isn't the lesson
    for (let i = 0; i < 14 && (await top()).id === "army"; i++) await key("Enter", 600);
  }
  await settle((t) => t.id === "guide"); await shot("12-drill-card"); await settle();
  f = await F();
  if (!cards.has("army")) fail("no army card after the drill"); else ok("army card shown");
  if (!f["tut.drill"]) fail("the drill was not finished"); else ok("drill done");
  await settle((t) => t.id === "army");
  a = await army();
  if (a?.def !== "gl-pass") fail(`the real battle for the pass did not follow the drill (${JSON.stringify(a)})`); else ok(`the real battle follows: ${a.def}, no prompts (${a.coach ? "prompting!" : "quiet"})`);
  if (errs.length) fail(errs.join("\n"));
} finally { await b.close(); server.close(); }
console.log(failed ? "tutorials: FAILED" : "tutorials: passed");
