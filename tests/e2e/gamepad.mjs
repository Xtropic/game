// The whole game with nothing but a controller (navigator.getGamepads faked as an Xbox pad; no key is pressed):
// dialogue, walking, B for the menu, the ledger and a training drill, a party battle with LB auto battle, a duel,
// an army battle (council buttons and the field cursor), the right-stick pointer, and prompts that name pad buttons.
// Then the TV run (?tv, 1920x1080, as Edge on Xbox): the screen is drawn bigger and the browser's Back stays in the
// game. Screenshots go to test-results/pad-*.png.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http";
import { readFile, mkdir } from "node:fs/promises";
import { extname, join } from "node:path";

const root = new URL("../../dist/", import.meta.url).pathname;
const types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json" };
const server = createServer(async (req, res) => {
  try { const p = join(root, decodeURIComponent(new URL(req.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); res.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); res.end(body); }
  catch { res.writeHead(404); res.end(); }
}).listen(0);
const url = `http://127.0.0.1:${server.address().port}/`;
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
await mkdir("test-results", { recursive: true });

const browser = await chromium.launch();
const open = async (width, height, query = "") => {
  const page = await browser.newPage({ viewport: { width, height } });
  await page.addInitScript(() => {
    const pad = { id: "Xbox Wireless Controller (STANDARD GAMEPAD)", index: 0, connected: true, mapping: "standard", timestamp: 0, axes: [0, 0, 0, 0], buttons: Array.from({ length: 17 }, () => ({ pressed: false, touched: false, value: 0 })) };
    window.__pad = pad; navigator.getGamepads = () => [pad, null, null, null];
  });
  const errors = []; page.on("pageerror", (e) => errors.push(e.message)); page.on("console", (m) => m.type() === "error" && !/Failed to load resource/.test(m.text()) && errors.push(m.text()));
  await page.goto(url + query); await page.waitForFunction(() => window.__lull?.explore);
  const btn = async (i, ms = 90) => { await page.evaluate((i) => { const b = window.__pad.buttons[i]; b.pressed = true; b.value = 1; }, i); await page.waitForTimeout(ms); await page.evaluate((i) => { const b = window.__pad.buttons[i]; b.pressed = false; b.value = 0; }, i); await page.waitForTimeout(ms); };
  const axes = (a) => page.evaluate((a) => { window.__pad.axes = a; }, a);
  /** Every Text on the Pixi stage that shows now. */
  const texts = () => page.evaluate(() => { const out = []; const walk = (o) => { if (!o.visible || o.alpha === 0) return; if (typeof o.text === "string" && o.text) out.push(o.text); for (const c of o.children ?? []) walk(c); }; walk(window.__lull.game.app.stage); return out.join("\n"); });
  /** Keyboard words that a pad player should never be told to press. */
  const keyWords = async (where) => { const t = await texts(), bad = t.match(/\b(Press Enter|Enter to|Enter:|Esc to|Esc:|Tab or M|Space pauses|arrow keys|Click )[^\n]{0,40}/); if (bad) fail(`${where}: keyboard words on screen with a pad: "${bad[0]}"`); };
  const top = () => page.evaluate(() => window.__lull.game.scenes.top.id);
  const settle = async () => { for (let i = 0; i < 80; i++) { const d = await page.evaluate(() => window.__lull.explore()); if (!d.dialog && !d.joining && !d.busy && !d.fading && i > 3) return; await btn(0); } };
  return { page, errors, btn, axes, texts, keyWords, top, settle };
};
const A = 0, B = 1, X = 2, Y = 3, LB = 4, RB = 5, LT = 6, RT = 7, MENU = 9, UP = 12, DOWN = 13, LEFT = 14, RIGHT = 15;

// ------------------------------------------------------------------ a laptop-sized screen
{
  const { page, errors, btn, axes, keyWords, top, settle } = await open(1280, 720);
  const shot = (n) => page.screenshot({ path: `test-results/pad-${n}.png` });
  // A through the opening
  await settle();
  if (await page.evaluate(() => window.__lull.explore().dialog)) fail("A did not move dialogue on");
  await keyWords("open world");
  // left stick walks
  const pos = () => page.evaluate(() => { const s = window.__lull.game.scenes.top; return [s.player.x, s.player.y]; });
  const p0 = await pos(); await axes([1, 0, 0, 0]); await page.waitForTimeout(700); await axes([0, 0, 0, 0]);
  if ((await pos())[0] <= p0[0]) fail("left stick did not walk right");
  // B opens the menu on the open world, RB pages, B closes
  await btn(B);
  if (!(await page.evaluate(() => window.__lull.game.scenes.top.menu.open))) fail("B on the open world did not open the menu");
  await btn(RB); if ((await page.evaluate(() => window.__lull.game.scenes.top.menu.tab)) !== 1) fail("RB did not page the menu");
  await keyWords("menu"); await shot("menu");
  for (let i = 0; i < 8; i++) await btn(RB); // to Settings
  await shot("settings");
  await btn(B);
  if (await page.evaluate(() => window.__lull.game.scenes.top.menu.open)) fail("B did not close the menu");
  // the Menu button too
  await btn(MENU); if (!(await page.evaluate(() => window.__lull.game.scenes.top.menu.open))) fail("Menu button did not open the menu");
  await btn(MENU);

  // Thornwick: RB the ledger, D-pad and A choose, then a training drill
  await page.evaluate(() => {
    const g = window.__lull.game, s = g.scenes.top, z = [0, 0, 0, 0, 0, 0, 0];
    g.kith.tess = { id: "tess", name: "Tess", species: "reedcat", level: 8, xp: 0, potential: [3, 3, 3, 3, 3, 3, 3], trained: [...z], traits: [], moves: [], temperament: "curious", strain: "grey", bond: 40, generation: 0 };
    Object.assign(g.flags, { stage: "ab5", "base.open": true, "base.lv.pens": 2, company: "ash,tamsin,brannoc,tess", party: "ash,tamsin", "base.day": 4 });
    s.follow(["tamsin", "ash"]); s.changed();
  });
  await settle();
  await btn(RB);
  if (!(await page.evaluate(() => window.__lull.game.scenes.top.base.open))) fail("RB did not open the ledger");
  await btn(DOWN); await btn(DOWN); await btn(A);
  if (!String(await page.evaluate(() => window.__lull.game.flags.party)).includes("brannoc")) fail("A on the ledger Party page did not take Brannoc along");
  await keyWords("ledger"); await shot("ledger");
  // the right-stick pointer clicks the Close button
  const target = await page.evaluate(() => { let hit = null; const walk = (o) => { if (hit || !o.visible) return; if (o.text === "Close ✕" || o.text === "Close") { const b = o.getBounds(); hit = [b.x + b.width / 2, b.y + b.height / 2]; } for (const c of o.children ?? []) walk(c); }; walk(window.__lull.game.app.stage); return hit; });
  if (!target) fail("no Close button on the ledger");
  else {
    await axes([0, 0, 0.6, 0]); await page.waitForTimeout(60); await axes([0, 0, 0, 0]);
    for (let k = 0; k < 160; k++) {
      const at = await page.evaluate(() => { const m = document.querySelector("div[aria-hidden=true]").style.transform.match(/translate\(([-\d.]+)px, ([-\d.]+)px\)/); return [Number(m[1]), Number(m[2])]; });
      const dx = target[0] - at[0], dy = target[1] - at[1]; if (Math.hypot(dx, dy) < 5) break;
      const m = Math.hypot(dx, dy), s = Math.min(1, 0.32 + m / 500); await axes([0, 0, (dx / m) * s, (dy / m) * s]); await page.waitForTimeout(25); await axes([0, 0, 0, 0]); await page.waitForTimeout(20);
    }
    await shot("pointer");
    await btn(A);
    if (await page.evaluate(() => window.__lull.game.scenes.top.base.open)) fail("pointer + A did not click the ledger's Close button");
  }
  await page.waitForTimeout(3700); // the pointer hides again

  // a training drill, all on the pad
  await btn(RB); for (let i = 0; i < 5; i++) await btn(RIGHT);
  await btn(A); await btn(DOWN); await btn(A); await page.waitForTimeout(300);
  if ((await top()) !== "training") fail(`the ledger's Training page did not start a drill with A (top: ${await top()})`);
  else {
    await keyWords("drill intro"); await shot("drill");
    await btn(A); await page.waitForTimeout(1500);
    for (let i = 0; i < 6; i++) { await btn([UP, DOWN, LEFT, RIGHT, A, A][i]); }
    await btn(B); await page.waitForTimeout(1500); await btn(A); await page.waitForTimeout(300);
    if ((await top()) === "training") fail("B then A did not end the drill");
  }
  for (let i = 0; i < 3 && (await page.evaluate(() => window.__lull.game.scenes.top.base?.open)); i++) await btn(B);

  // a party battle: LB auto battle, A through it
  await page.evaluate(() => window.__lull.startBattle("trail-wardens")); await page.waitForTimeout(2500);
  for (let i = 0; i < 6 && (await top()) === "guide"; i++) await btn(B); // a How-it-works card
  await keyWords("battle"); await shot("battle");
  const auto0 = await page.evaluate(() => window.__lull.battle()?.autoBattle);
  await btn(LB);
  if ((await page.evaluate(() => window.__lull.battle()?.autoBattle)) === auto0) fail("LB did not switch auto battle in a fight");
  if (!(await page.evaluate(() => window.__lull.battle()?.autoBattle))) await btn(LB); // let it fight itself
  for (let i = 0; i < 900 && (await top()) === "battle"; i++) { await btn(A, 60); if ((await top()) === "guide") await btn(B); }
  if ((await top()) === "battle") fail("A could not see the battle through");
  await settle();
  await page.evaluate(() => window.__lull.settings.set("autoBattle", false));

  // a duel: D-pad answers, A strikes and goes on
  await page.evaluate(() => window.__lull.duel("lockside-rider")); await page.waitForTimeout(1500);
  for (let i = 0; i < 6 && (await top()) === "guide"; i++) await btn(B);
  await keyWords("duel"); await shot("duel");
  for (let i = 0; i < 500 && (await top()) === "duel"; i++) { await btn([A, UP, A, DOWN, A, LEFT][i % 6], 60); if ((await top()) === "guide") await btn(B); }
  if ((await top()) === "duel") fail("the pad could not finish a duel");
  await page.evaluate(() => { const g = window.__lull.game; while (g.scenes.all.length > 1) g.scenes.pop(); });

  // an army battle: council buttons with the D-pad, the field with the cursor
  await page.evaluate(() => window.__lull.scene().army("thornwick-raid", () => {})); await page.waitForTimeout(800);
  for (let i = 0; i < 6 && (await top()) === "guide"; i++) await btn(B);
  for (let i = 0; i < 12 && (await page.evaluate(() => window.__lull.armyState()?.phase)) === "intro"; i++) await btn(A);
  if ((await page.evaluate(() => window.__lull.armyState()?.phase)) !== "council") fail("A did not reach the war council");
  const officer0 = await page.evaluate(() => JSON.stringify(window.__lull.game.scenes.top.officerOf));
  // up to the top, wrapping round from "To the field": the first company's row is the hero's, so go one more
  for (let i = 0; i < 40; i++) { const fi = await page.evaluate(() => window.__lull.game.scenes.top.fi); if (fi === 1) break; await btn(UP); }
  await btn(A);
  if ((await page.evaluate(() => JSON.stringify(window.__lull.game.scenes.top.officerOf))) === officer0) fail("A on a council row did not change who leads it");
  await keyWords("council"); await shot("council");
  // down to "To the field" (the last button)
  for (let i = 0; i < 40; i++) { const [fi, n] = await page.evaluate(() => [window.__lull.game.scenes.top.fi, window.__lull.game.scenes.top.focusables.length]); if (fi === n - 1) break; await btn(DOWN); }
  await btn(A);
  if ((await page.evaluate(() => window.__lull.armyState()?.phase)) !== "field") fail("A on To the field did not start the battle");
  await btn(X); if (!(await page.evaluate(() => window.__lull.armyState().paused))) fail("X did not pause the army battle");
  await btn(RB); await btn(RB);
  const sel = await page.evaluate(() => window.__lull.game.scenes.top.sel);
  await axes([0.9, -0.3, 0, 0]); await page.waitForTimeout(500); await axes([0, 0, 0, 0]);
  if (!(await page.evaluate(() => window.__lull.game.scenes.top.cur.on))) fail("the left stick did not show the field cursor");
  await btn(A);
  const order = await page.evaluate(() => { const s = window.__lull.game.scenes.top; const c = s.s.cos.find((q) => q.id === s.sel); return { log: s.logShown, pending: !!c?.pending, kind: (c?.pending?.order ?? c?.order)?.kind }; });
  if (!/Order sent/.test(order.log)) fail(`A with the cursor did not send ${sel} an order (${JSON.stringify(order)})`);
  await keyWords("army field"); await shot("army");
  await btn(X);
  await page.evaluate(() => { const g = window.__lull.game; while (g.scenes.all.length > 1) g.scenes.pop(); });

  if (errors.length) fail(errors.join("\n"));
  await page.close();
}

// ------------------------------------------------------------------ Edge on an Xbox: a 1080p TV
{
  const { page, errors, btn, keyWords, settle } = await open(1920, 1080, "?tv");
  await settle();
  const z = await page.evaluate(() => ({ zoom: window.__lull.game.app.renderer.resolution, w: window.__lull.game.width, h: window.__lull.game.height, t: document.getElementById("game").style.transform }));
  if (!/scale\(1\.5\)/.test(z.t) || Math.round(z.w) !== 1280) fail(`TV: the screen was not drawn 1.5x (${JSON.stringify(z)})`);
  await keyWords("TV open world");
  await page.screenshot({ path: "test-results/pad-tv.png" });
  // the browser's Back (B on an Xbox) stays in the game and opens the menu
  const before = page.url();
  await page.goBack({ timeout: 3000 }).catch(() => undefined); await page.waitForTimeout(400);
  if (page.url() !== before || !(await page.evaluate(() => !!window.__lull))) fail("TV: Back left the game");
  else if (!(await page.evaluate(() => window.__lull.game.scenes.top.menu.open))) fail("TV: Back did not open the menu");
  await page.screenshot({ path: "test-results/pad-tv-menu.png" });
  await btn(B);
  // a battle on the TV
  await page.evaluate(() => window.__lull.startBattle("trail-wardens")); await page.waitForTimeout(2500);
  for (let i = 0; i < 6 && (await page.evaluate(() => window.__lull.game.scenes.top.id)) === "guide"; i++) await btn(B);
  await page.screenshot({ path: "test-results/pad-tv-battle.png" });
  if (errors.length) fail(errors.join("\n"));
  await page.close();
}

console.log(process.exitCode ? "gamepad: FAILED" : "gamepad: ok");
await browser.close(); server.close();
