// God Lee's kingdom in a real browser (run `npm run build:godlee` first; DIST=<folder> plays another build).
// Opens the ledger's Kingdom page in Part 4, builds walls and sets a guard at Cloudspire, lets days pass until the
// Armada marches, leads the defence (army battle, result forced), sends a friend against the Grey Watch, and leads
// an assault on it. Screens to test-results/kingdom-*.png.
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
  const page = await b.newPage({ viewport: { width: 1920, height: 1080 } }); onlyInTheLight(page); const errs = []; page.on("pageerror", (e) => errs.push(e.message));
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);
  const key = async (k, ms = 400) => { await page.keyboard.press(k); await page.waitForTimeout(ms); };
  const shot = (n) => page.screenshot({ path: `test-results/kingdom-${n}.png` });
  const ex = () => page.evaluate(() => window.__lull.explore());
  const F = () => page.evaluate(() => ({ ...window.__lull.game.flags, coin: window.__lull.game.coin }));
  const settle = async () => { for (let i = 0, quiet = 0; i < 80 && quiet < 3; i++) { const d = await ex(); if (!d.dialog && !d.busy && !d.joining && !d.fading) { quiet++; await page.waitForTimeout(300); } else { quiet = 0; await key("Enter", 300); } } }; // quiet three looks running: a slow machine can still be bringing the next line up
  const ledger = async (tab) => { await key("KeyL", 600); for (let i = 0; i < 8 && (await page.evaluate(() => window.__lull.game.scenes.top.base.tab)) !== tab; i++) await key("ArrowRight", 350); };
  await page.evaluate(() => { const l = window.__lull, g = l.game; Object.assign(g.flags, { stage: "g42", glLight: 2, "chair.nan": true, "chair.brakk": true, "chair.snooze": true, "chair.marisol": true, glNeedle: true, "recruited.founder": true }); g.coin = 600; g.giveXp("rhea", 3000); l.goto("gl-lighthouse", 14, 12); g.scenes.top.changed(); });
  await page.waitForTimeout(700); await settle();
  await ledger(2); await shot("1-kingdom");
  const tab = await page.evaluate(() => { const p = window.__lull.game.scenes.top.base; return p.open ? p.view.children.length : 0; });
  if (!tab) fail("the ledger did not open");
  // Cloudspire is the 3rd realm in the list (lighthouse, puddlebrook, greyford, cloudspire): rows in REALMS order, far ones skipped
  const rows = () => page.evaluate(() => window.__lull.game.scenes.top.base.realms().map((r) => r.id));
  console.log("  realms:", (await rows()).join(", "));
  const go = async (id) => { // real key presses, checked against the highlighted row
    const want = (await rows()).indexOf(id);
    for (let i = 0; i < 30; i++) { const at = await page.evaluate(() => window.__lull.game.scenes.top.base.i); if (at === want) return; await key(at > want ? "ArrowUp" : "ArrowDown", 250); }
    fail(`could not reach ${id} in the list`);
  };
  await go("cloudspire"); await key("Enter", 400); await key("Enter", 400); // walls
  await key("ArrowDown", 300); await key("Enter", 400); // guard: first friend
  await shot("2-cloudspire");
  let f = await F();
  if (f["kd.wall.cloudspire"] !== 1) fail(`walls not built (${f["kd.wall.cloudspire"]})`); else ok("walls built at Cloudspire");
  if (!f["kd.garrison.cloudspire"]) fail("nobody on guard at Cloudspire"); else ok(`${f["kd.garrison.cloudspire"]} guards Cloudspire`);
  // pressing on goes round every friend who could stand guard, not the same two
  const free = await page.evaluate(() => window.__lull.game.scenes.top.base.guards("cloudspire")), met = new Set(), first = f["kd.garrison.cloudspire"];
  for (let i = 0; i <= free.length + 1; i++) { met.add((await F())["kd.garrison.cloudspire"]); await key("Enter", 300); }
  const missed = free.filter((id) => !met.has(id)); if (missed.length) fail(`never offered for guard: ${missed.join(", ")}`); else ok(`all ${free.length} friends at home can be put on guard`);
  for (let i = 0; i <= free.length && (await F())["kd.garrison.cloudspire"] !== first; i++) await key("Enter", 300);
  await key("Escape", 300); await key("Escape", 300);
  // days pass until a march is on the road
  for (let st = 43; st <= 49 && !(await F())["kd.march"]; st++) { await page.evaluate((st) => { const l = window.__lull; l.game.flags.stage = `g${st}`; l.game.scenes.top.changed(); }, st); await page.waitForTimeout(500); await settle(); }
  f = await F(); console.log("  march:", f["kd.march"], "day", f["kd.day"], "coin", f.coin);
  if (!f["kd.march"]) { await page.evaluate(() => { window.__lull.game.flags["kd.march"] = "grey-watch>cloudspire:2"; }); console.log("  (no march rolled in 7 days; set one to test the defence)"); }
  if (!(f["kd.day"] >= 1)) fail("no kingdom days passed");
  const target = String((await F())["kd.march"]).split(">")[1].split(":")[0];
  await ledger(2); await go(target); await key("Enter", 400); await shot("3-march");
  const acts = await page.evaluate(() => window.__lull.game.scenes.top.base.realmActs().map((a) => a.label));
  console.log("  actions:", acts.join(" | "));
  const leadAt = acts.findIndex((a) => /Lead the defence/.test(a));
  if (leadAt < 0) fail("no Lead the defence option for the realm under attack");
  else {
    for (let i = 0; i < leadAt; i++) await key("ArrowDown", 250);
    await key("Enter", 1500);
    for (let i = 0; i < 40 && !(await page.evaluate(() => !!window.__lull.armyState())); i++) await page.waitForTimeout(300);
    const st = await page.evaluate(() => window.__lull.armyState());
    if (!st) fail("leading the defence did not start an army battle"); else { ok(`defence battle: ${st.cos.length} companies`); await shot("4-defend"); await page.evaluate(() => { const top = window.__lull.game.scenes.top; top.s.over = "won"; top.finish(); }); }
    await page.waitForTimeout(800); await settle();
    f = await F(); if (f["kd.march"]) fail("the march was not settled after the battle"); else ok(`defence settled: ${f["kd.lastNews"]}`);
  }
  // a lost defence at one of the story's towns: a raid, told plainly in the corner, and the town is still his
  const before = await page.evaluate(() => { const l = window.__lull, g = l.game; Object.assign(g.flags, { "kd.day": 300, "kd.march": "grey-watch>puddlebrook:1", "kd.wall.puddlebrook": 1, stage: "g50" }); const c = g.coin; g.scenes.top.changed(); return c; });
  await page.waitForTimeout(500); await shot("4b-raid");
  const words = await page.evaluate(() => { const out = [], walk = (c) => { if (c.visible === false) return; if (typeof c.text === "string") out.push(c.text); c.children?.forEach(walk); }; walk(window.__lull.game.app.stage); return out.join(" | "); });
  f = await F(); const said = /Puddlebrook was raided![^|]*/.exec(words)?.[0];
  if (!said || f["kd.own.puddlebrook"] || f["kd.wall.puddlebrook"] !== 0) fail(`the raid on Puddlebrook: "${said}", owner ${f["kd.own.puddlebrook"]}, wall ${f["kd.wall.puddlebrook"]}`); else ok(`${said} (coin ${before} -> ${f.coin}, with the day's income)`);
  await page.evaluate(() => { window.__lull.game.flags["kd.day"] = 10; }); await settle();
  // march on the Grey Watch: Lee leading
  await ledger(2); await go("grey-watch"); await key("Enter", 400); await shot("5-fort");
  const acts2 = await page.evaluate(() => window.__lull.game.scenes.top.base.realmActs().map((a) => a.label));
  console.log("  fort actions:", acts2.join(" | "));
  if (!acts2.some((a) => /Lee leading/.test(a))) fail("no march option on the Grey Watch");
  const waitArmy = async () => { for (let i = 0; i < 40 && !(await page.evaluate(() => !!window.__lull.armyState())); i++) await page.waitForTimeout(300); };
  const council = async () => { for (let i = 0; i < 10 && (await page.evaluate(() => window.__lull.armyState()?.phase)) === "intro"; i++) await key("Enter", 500); };
  const purse = (await F()).coin; await key("ArrowRight", 400); if ((await F()).coin !== purse || (await page.evaluate(() => !!window.__lull.armyState()))) fail("a sideways nudge started a march"); else ok("a sideways nudge does nothing");
  await key("Enter", 1500); await waitArmy(); await council(); await shot("5b-council"); await key("Escape", 900);
  if (await page.evaluate(() => !!window.__lull.armyState())) fail("no way out of the war council"); else if ((await F()).coin !== purse) fail(`Not now kept the coin (${purse} -> ${(await F()).coin})`); else ok("Not now leaves the council and gives the coin back");
  await settle(); await ledger(2); await go("grey-watch"); await key("Enter", 400); await key("Enter", 1500); await waitArmy();
  if (!(await page.evaluate(() => !!window.__lull.armyState()))) fail("the march did not start an army battle");
  else { await shot("6-assault"); await page.evaluate(() => { const top = window.__lull.game.scenes.top; top.s.over = "won"; top.finish(); }); }
  await page.waitForTimeout(800); await settle();
  f = await F(); if (f["kd.own.grey-watch"] !== "lee") fail(`the Grey Watch was not taken (${f["kd.own.grey-watch"]})`); else ok(`Grey Watch taken; coin ${f.coin}`);
  await ledger(2); await shot("7-after");
  // a rift with Emberglen: the warning, asked twice, called off, then gone through with and lost
  await key("Escape", 600);
  await page.evaluate(() => { const g = window.__lull.game; Object.assign(g.flags, { stage: "g60", "kd.rift.emberglen": true, "riftScene.emberglen": "rift", "recruited.grimma": true, "kd.march": "" }); g.scenes.top.changed(); }); await page.waitForTimeout(700); await settle();
  await ledger(2); await go("emberglen"); await shot("8-rift"); await key("Enter", 400);
  const at = await page.evaluate(() => window.__lull.game.scenes.top.base.realmActs().findIndex((a) => /^Break with/.test(a.label))); if (at < 0) fail("no way to march on Emberglen in a rift");
  for (let i = 0; i < at; i++) await key("ArrowDown", 250); await key("Enter", 400); await shot("9-really"); await key("ArrowDown", 250); await key("ArrowUp", 250); await key("Enter", 1200);
  if (await page.evaluate(() => !!window.__lull.armyState())) fail("the second ask was skipped after moving away"); await key("Enter", 1500); await waitArmy(); await council(); await shot("10-break-council");
  if ((await page.evaluate(() => window.__lull.armyState()?.cos.some((c) => /Grimma/.test(c.name))))) fail("Grimma marches on her own home"); else ok("Grimma stays out of a march on her own home");
  await key("Escape", 900); if ((await F())["kd.broken.emberglen"]) fail("calling it off broke the alliance"); else ok("called off, and still friends");
  // the ledger's other pages at television size
  await settle(); await ledger(0); for (let i = 0; i < 8; i++) { await shot(`tab-${i}`); await key("ArrowRight", 400); }
  // after the ending: the page says how days pass, plural places read properly, and beating a former friend is quiet
  await key("Escape", 600); const seen = () => page.evaluate(() => { const out = [], walk = (c) => { if (c.visible === false) return; if (typeof c.text === "string") out.push(c.text); c.children?.forEach(walk); }; walk(window.__lull.game.app.stage); return out.join(" | "); });
  await page.evaluate(() => { const g = window.__lull.game; Object.assign(g.flags, { stage: "g110", glAfter: true, "kd.broken.emberglen": true, "kd.own.red-dunes": "lee", "kd.was.red-dunes": "wild", "kd.march": "" }); g.coin = 300; g.scenes.top.changed(); }); await page.waitForTimeout(700); await settle();
  await ledger(2); await go("red-dunes"); await page.waitForTimeout(400); await shot("11-after-ending");
  if (!/days pass only when Lee says so/.test(await seen())) fail("the Kingdom page doesn't say how days pass after the ending"); else ok("after the ending, the page says how days pass");
  await go("emberglen"); await key("Enter", 400); const on = await page.evaluate(() => window.__lull.game.scenes.top.base.realmActs().findIndex((a) => /Lee leading/.test(a.label)));
  if (on < 0) fail("no march on a former friend after the ending");
  else {
    for (let i = 0; i < on; i++) await key("ArrowDown", 250); await key("Enter", 1500); await waitArmy(); await council(); await shot("12-former-friend-council");
    for (let i = 0; i < 6 && (await page.evaluate(() => window.__lull.armyState()?.phase)) === "council"; i++) await key("Enter", 700);
    await page.evaluate(() => { for (const c of window.__lull.game.scenes.top.s.cos) if (c.side === "theirs") c.morale = 0; }); // they all give up, as at the end of a won battle
    for (let i = 0; i < 60 && (await page.evaluate(() => window.__lull.armyState()?.phase)) === "field"; i++) await page.waitForTimeout(300);
    if ((await page.evaluate(() => window.__lull.armyState()?.phase)) === "field") await page.evaluate(() => { window.__lull.game.scenes.top.s.over = "won"; });
    for (let i = 0; i < 60 && !/Go on/.test(await seen()); i++) await page.waitForTimeout(300);
    const w = await seen(), paper = await page.evaluate(() => window.__lull.game.scenes.top.bits.filter((q) => q.kind === "paper").length); await shot("13-former-friend-won");
    if (!/The battle is won/.test(w) || /Hooray|VICTORY|Star of the battle|Not the hat/.test(w) || paper) fail(`beating a former friend isn't quiet (${paper} bits of confetti): ${w.slice(0, 400)}`); else ok("beating a former friend: no confetti, cheers or jokes");
  }
  if (errs.length) fail(errs.join("\n"));
} finally { await b.close(); server.close(); }
console.log(failed ? "kingdom: FAILED" : "kingdom: passed");
