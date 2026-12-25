// Edge on an Xbox: never losing a game, and playing with nothing but a pad (run `npm run build:godlee` first; DIST=<folder>
// plays another build). ?title gives the page as Lee gets it: title screen, second copy of the saves, timed saves. The pad is
// faked. No real Xbox is involved: docs/xbox-checklist.md is for that.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { existsSync, mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url));
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => {
  const path = decodeURIComponent(new URL(q.url, "http://x").pathname);
  if (path === "/frame") { r.writeHead(200, { "content-type": "text/html" }); return r.end(`<body style="margin:0"><iframe src="/?title" sandbox="allow-scripts" style="border:0;width:100vw;height:100vh"></iframe>`); }
  try { const p = join(root, path.replace(/\/$/, "/index.html")), body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream", "access-control-allow-origin": "*" }); r.end(body); } catch { r.writeHead(404); r.end(); }
}).listen(0);
const base = `http://127.0.0.1:${server.address().port}`;
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; }, ok = (m) => console.log("ok:", m), check = (c, m) => (c ? ok(m) : fail(m));
mkdirSync("test-results", { recursive: true });
const A = 0, B = 1, LB = 4, MENU = 9, DOWN = 13, RIGHT = 15;
const browser = await chromium.launch(process.platform === "darwin" ? { channel: "chromium", args: ["--use-angle=metal"] } : {}); // a Mac draws with its graphics chip: several times faster

const open = async (path = "/?title") => {
  // PLAIN=1: as Lee's own console did on 24 December, with no "Xbox" in its name and a touch screen
  const ctx = await browser.newContext({ viewport: { width: 1920, height: 1080 }, hasTouch: !!process.env.PLAIN, userAgent: (process.env.PLAIN ? "Mozilla/5.0 (Windows NT 10.0; Win64; x64) " : "Mozilla/5.0 (Windows NT 10.0; Win64; x64; Xbox; Xbox Series X) ") + "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0" });
  await ctx.addInitScript(() => {
    const pad = window.__pad = { id: "Xbox Wireless Controller", index: 0, connected: true, mapping: "standard", timestamp: 0, axes: [0, 0, 0, 0], buttons: Array.from({ length: 17 }, () => ({ pressed: false, touched: false, value: 0 })) };
    window.__gone = false; navigator.getGamepads = () => (window.__gone ? [null] : [pad, null]);
  });
  const page = await ctx.newPage(), errs = []; page.on("pageerror", (e) => errs.push(e.message));
  await page.goto(base + path); const f = path === "/frame" ? page.frames()[1] : page.mainFrame();
  const ready = () => f.waitForFunction(() => window.__lull?.explore, null, { timeout: 120000 }); await ready();
  const wait = (ms) => page.waitForTimeout(ms);
  const btn = async (i, ms = 120) => { await f.evaluate((i) => { window.__pad.buttons[i] = { pressed: true, touched: true, value: 1 }; }, i); await wait(ms); await f.evaluate((i) => { window.__pad.buttons[i] = { pressed: false, touched: false, value: 0 }; }, i); await wait(ms); };
  const top = () => f.evaluate(() => window.__lull.game.scenes.top.id), ex = () => f.evaluate(() => window.__lull.explore());
  const settle = async () => { for (let i = 0; i < 150; i++) { const d = await ex(); if (!d.dialog && !d.busy && !d.joining && !d.fading && (await top()) === "explore" && i > 3) return; await btn((await top()) === "guide" ? B : A, 60); } };
  const texts = () => f.evaluate(() => { const out = []; const walk = (o) => { if (!o.visible || o.alpha === 0) return; if (typeof o.text === "string" && o.text) out.push(o.text); for (const c of o.children ?? []) walk(c); }; walk(window.__lull.game.app.stage); return out.join("\n"); });
  const says = () => f.evaluate(() => document.body.innerText);
  const reload = async () => { await page.reload(); await ready(); await wait(800); };
  return { ctx, page, f, errs, wait, btn, top, ex, settle, texts, says, reload, ready, shot: (n) => page.screenshot({ path: `test-results/xbox-${n}.png` }) };
};
/** From the title screen into the game. */
/** Does something that makes the game store what it has and load its page afresh (New Game, loading a save), and waits for the new page, however long a slow machine takes over it. */
const afresh = async (g, act) => { await g.f.evaluate(() => { window.__before = true; }); await act().catch(() => undefined); await g.f.waitForFunction(() => !window.__before && window.__lull?.explore, null, { timeout: 120000 }); await g.wait(800); };
const play = async (g) => { for (let i = 0; i < 6 && (await g.top()) === "title"; i++) await g.btn(A, 200); await g.settle(); };
const coin = (g) => g.f.evaluate(() => window.__lull.game.coin);
const stored = (g) => g.f.evaluate(() => JSON.parse(localStorage.getItem("godlee.save.auto"))?.coin);

try {
  // ---------------------------------------------------------------- the first minute, then never losing a game
  const g = await open();
  await g.wait(2500); await g.f.evaluate(() => { window.dispatchEvent(new Event("pagehide")); }); await g.reload(); await g.wait(1500);
  check(/New Game/.test(await g.texts()) && !/Continue/.test(await g.texts()), "a title screen opened and closed before anybody plays leaves no Continue");
  check(/Use game controls/.test(await g.says()), "says how to give the controller to the game, over the title screen"); await g.shot("title");
  // a stray touch or key event must not turn the Xbox's words back into a keyboard's or a phone's
  await g.f.evaluate(() => { for (const pointerType of ["touch", "mouse"]) window.dispatchEvent(new PointerEvent("pointerdown", { pointerType })); window.dispatchEvent(new KeyboardEvent("keydown", { key: "F8" })); }); await g.wait(300);
  check(/A to choose/.test(await g.texts()) && !/Enter|Tap/.test(await g.texts()), "still names A, not Enter or Tap, after a stray touch, click and key");
  await play(g); check(!/Use game controls/.test(await g.says()), "that note goes once a button gets through");
  check(await g.f.evaluate(() => !!window.__lull.sound.ctx), "sound starts from a pad button alone");
  check((await g.ex()).stage === "g1", "a new game starts on the pad");
  // half a minute's play saves itself, wherever he is
  await g.f.evaluate(() => { window.__lull.game.coin = 41; }); await g.wait(33000); check((await stored(g)) === 41, "saved without being asked within half a minute");
  // the page put away
  await g.f.evaluate(() => { window.__lull.game.coin = 42; dispatchEvent(new Event("pagehide")); }); check((await stored(g)) === 42, "saved as the page goes away");
  await g.reload(); await play(g); check((await coin(g)) === 42, "comes back after a reload");
  // console switched off before the browser wrote localStorage; browsing data half cleared
  await g.f.evaluate(() => { window.__lull.game.leaving = true; localStorage.clear(); }); await g.reload(); await g.shot("back"); check(/Continue/.test(await g.texts()), "localStorage wiped: the title still says Continue"); await play(g); check((await coin(g)) === 42, "...and the game is all there");
  // a save cut off half-way
  await g.f.evaluate(() => { window.__lull.game.leaving = true; const k = "godlee.save.auto"; localStorage.setItem(k, localStorage.getItem(k).slice(0, 200)); }); await g.reload(); await play(g); check((await coin(g)) === 42, "a damaged save is mended");
  // everything damaged but the spare
  await g.f.evaluate(async () => { window.__lull.game.leaving = true; const k = "godlee.save.auto"; localStorage.setItem(k, "{"); await new Promise((r) => { const q = indexedDB.deleteDatabase("godlee.save.copy"); q.onsuccess = q.onerror = r; }); }); await g.reload(); await play(g); check((await coin(g)) === 42, "the spare is used when both are damaged");
  // the place has been redrawn, with Lee's spot now in a wall; and a place that no longer exists
  const edit = (fn) => g.f.evaluate((fn) => { window.__lull.game.leaving = true; const k = "godlee.save.auto", d = JSON.parse(localStorage.getItem(k)); (0, eval)(fn)(d); localStorage.setItem(k, JSON.stringify(d)); }, fn);
  await edit("(d) => { d.place = { map: 'gl-puddlebrook', x: 2, y: 2, facing: 'down' }; d.flags.stage = 'g10'; }"); await g.reload(); await play(g);
  const free = () => g.f.evaluate(() => { const s = window.__lull.scene(), p = s.player; return !s.map.boxBlocked(p.x + 1, p.y + 11, 10, 6); });
  check(await free(), "an old save whose spot is now a wall lands on open ground"); await g.shot("landed");
  await edit("(d) => { d.place.map = 'gl-gone'; }"); await g.reload(); await play(g); check((await g.ex()).map === "gl-puddlebrook" && (await coin(g)) === 42, "a place that's gone puts him in the village with everything he has");
  // New Game keeps the old one
  await g.reload(); await g.btn(DOWN); await g.btn(A); await g.shot("newgame"); await g.btn(A);
  await afresh(g, () => g.btn(A));
  await g.wait(2500); check(!/Using an Xbox controller/.test(await g.says()), "the controller card doesn't cover the story's first lines after New Game"); await g.settle();
  check((await g.ex()).stage === "g1" && (await coin(g)) === 0, "New Game starts afresh");
  check(await g.f.evaluate(() => window.__lull.saves().some((s) => s.slot === "old")), "...and the old game is kept");
  await g.f.evaluate(() => window.__lull.menu()); await afresh(g, () => g.f.evaluate(() => window.__lull.scene().menu.host.load("old"))); check(await g.f.evaluate(() => window.__lull.saves().some((s) => s.slot === "last" || s.slot === "old")), "the game a load replaced is kept"); await play(g); check((await coin(g)) === 42, "...and loads again from Menu > Save (and isn't saved over on the way out)");

  // ---------------------------------------------------------------- the pad
  await g.f.evaluate(() => { window.__lull.goto("gl-puddlebrook", 11, 9); }); await g.settle();
  const at = async () => { const d = await g.ex(); return [d.x, d.y].join(); }, axes = (a) => g.f.evaluate((a) => { window.__pad.axes = a; }, a);
  // asleep
  await axes([1, 0, 0, 0]); await g.wait(200); await g.f.evaluate(() => { window.__gone = true; }); await g.wait(300); const p0 = await at(); await g.wait(500);
  check((await at()) === p0 && /gone to sleep/.test(await g.says()), "the pad falls asleep: the game waits and says what to do"); await g.shot("asleep");
  await axes([0, 0, 0, 0]); await g.f.evaluate(() => { window.__gone = false; }); await g.wait(500); check(/gone to sleep/.test(await g.says()), "...until a button is pressed"); const menuOpen = () => g.f.evaluate(() => window.__lull.scene().menu.open);
  await g.btn(B); check(!/gone to sleep/.test(await g.says()) && !(await menuOpen()), "...and that press only wakes it");
  // worn sticks
  await axes([0, 0, 0.4, 0]); await g.wait(7500); await g.btn(MENU); await g.btn(DOWN); const focus = () => g.f.evaluate(() => window.__lull.scene().menu.open); check(await focus(), "a worn right stick doesn't turn every A into a click"); await g.btn(B); await g.btn(B); 
  // a gentle push held still isn't a worn stick: he keeps on, and doesn't walk back when it's let go
  const x = () => g.f.evaluate(() => window.__lull.explore().x); await axes([0, 0, 0, 0]); await g.wait(500); const x0 = await x(); await axes([-0.55, 0, 0, 0]); await g.wait(3500); await axes([0, 0, 0, 0]); await g.wait(400); const x1 = await x(); await g.wait(2500); check((await x()) <= x1 && x1 <= x0, "a gentle push isn't taken for a worn stick");
  // worn from the moment it's switched on
  await axes([0.55, 0, 0, 0]); await g.f.evaluate(() => { window.__gone = true; }); await g.wait(600); await g.f.evaluate(() => { window.__gone = false; }); await g.wait(300); await g.btn(A); await g.wait(3500); const p1 = await at(); await g.wait(400); check((await at()) === p1, "a worn left stick stops walking Lee about"); await axes([0, 0, 0, 0]); await g.wait(3000);
  if (await menuOpen()) await g.btn(B);
  // B is also the browser's Back: many in a row, none leaves the game
  const url = g.page.url(); for (let i = 0; i < 12; i++) { await g.page.goBack({ timeout: 1500 }).catch(() => undefined); await g.wait(250); }
  check(g.page.url() === url && (await g.f.evaluate(() => !!window.__lull)), "Back twelve times running stays in the game");
  if (await menuOpen()) await g.btn(B); await g.wait(300);
  await g.f.evaluate(() => { window.__pad.buttons[1] = { pressed: true, value: 1 }; }); await g.wait(60); await g.page.goBack({ timeout: 1500 }).catch(() => undefined); await g.f.evaluate(() => { window.__pad.buttons[1] = { pressed: false, value: 0 }; }); await g.wait(300);
  check(await menuOpen(), "B that arrives twice (as a button and as Back) counts once"); await g.btn(B);
  // naming a critter with the pad: the browser's own box does nothing on the published page
  await g.f.evaluate(() => { const l = window.__lull; l.game.flags["name.ash"] = "?type"; }); await g.wait(400); check(await g.f.evaluate(() => window.__lull.scene().namer.open), "a name of his own opens the letters");
  await g.btn(RIGHT); await g.btn(A); await g.btn(DOWN); await g.btn(A); await g.shot("name"); await g.btn(MENU); await g.wait(300); check((await g.f.evaluate(() => window.__lull.game.kith.ash.name)) === "Bi", "letters picked on the pad make the name");
  await g.f.evaluate(() => { window.__lull.game.kith.ash.name = "Charlee"; });
  // the console takes the graphics back and returns them
  await g.wait(1000); const lose = await g.f.evaluate(async () => { const gl = window.__lull.game.app.renderer.gl, x = gl.getExtension("WEBGL_lose_context"); if (!x) return false; x.loseContext(); await new Promise((r) => setTimeout(r, 800)); x.restoreContext(); return true; });
  if (lose) { await g.wait(4000); const pic = (await g.shot("graphics-back")).toString("base64");
    const black = await g.f.evaluate(async (b) => { const m = await createImageBitmap(await (await fetch(`data:image/png;base64,${b}`)).blob()), c = new OffscreenCanvas(m.width, m.height).getContext("2d"); c.drawImage(m, 0, 0); const d = c.getImageData(0, 0, m.width, m.height).data; let n = 0; for (let i = 0; i < d.length; i += 4) if (!d[i] && !d[i + 1] && !d[i + 2]) n++; return n / (d.length / 4); }, pic); check(black < 0.01, `no black squares where pictures were (${(black * 100).toFixed(1)}% black)`); check(await g.f.evaluate(() => !window.__lull.game.app.renderer.gl.isContextLost()), "the picture comes back after the graphics are lost (see xbox-graphics-back.png)"); }
  // the page opened twice: the tab left behind never writes over the newer one
  const quiet = (f) => f.waitForFunction(() => window.__lull?.explore, null, { timeout: 120000 });
  await g.f.evaluate(() => { window.__lull.game.coin = 60; dispatchEvent(new Event("pagehide")); }); const p2 = await g.ctx.newPage(); await p2.goto(`${base}/?title`); await quiet(p2); await p2.waitForTimeout(500);
  await p2.evaluate(() => { const l = window.__lull; while (l.game.scenes.all.length > 1) l.game.scenes.pop(); l.game.coin = 300; l.scene().save("auto"); }); await p2.waitForTimeout(500);
  await g.f.evaluate(() => { window.__lull.game.coin = 61; window.__lull.scene().save("auto"); }).catch(() => undefined); await g.wait(1500); await g.ready(); check((await stored(g)) === 300, "an old tab doesn't save over a newer one"); await p2.close(); await play(g); check((await coin(g)) === 300, "...it starts again from the newer save");
  // closing the game in the talk after a won fight: the scene starts again, and the fight doesn't
  await g.f.evaluate(async () => { const l = window.__lull, s = l.scene(); l.settings.set("tutorials", false); l.settings.set("autoBattle", true); s.save("auto"); s.runner.run([{ battle: "gl-clash1", win: [{ say: "", text: "Beaten." }, { say: "", text: "Beaten, truly." }] }]); await new Promise((r) => setTimeout(r, 1500)); const b = l.battle(); for (const u of b.s.units) if (u.side === "foe") u.hp = 1; });
  for (let i = 0; i < 120 && (await g.top()) !== "explore"; i++) await g.btn(A, 250);
  await g.reload(); await play(g); check(await g.f.evaluate(() => !!window.__lull.game.flags["beaten.gl-clash1"]), "a fight won part-way through a scene is kept when the game is closed in the talk after it");
  await g.f.evaluate(() => { window.__lull.scene().runner.run([{ battle: "gl-clash1", win: [{ say: "", text: "Beaten." }] }]); }); await g.wait(1200); check((await g.top()) === "explore" && (await g.ex()).dialog, "...and isn't fought again"); await g.settle();
  // Bertram's long wail (a private file, so only where it's there): the narrator waits for it, and A moves on to him
  if (existsSync(join(root, "sfx/nothing-left.mp3"))) {
    await g.f.evaluate(() => { const start = AudioBufferSourceNode.prototype.start; AudioBufferSourceNode.prototype.start = function (...a) { if (this.buffer?.duration > 15) { window.__wail = { t0: performance.now(), on: true }; this.addEventListener("ended", () => { window.__wail.on = false; }); } return start.apply(this, a); }; window.__lull.scene().runner.run([{ sfx: "nothingleft" }, { say: "", text: "And then a noise comes out of him." }]); });
    const wail = () => g.f.evaluate(() => ({ t: (performance.now() - window.__wail.t0) / 1000, on: window.__wail.on })); await g.wait(4000); const w = await wail(); check(w.on && w.t > 2.5, "Bertram's wail keeps going under the narrator's line");
    await g.btn(A); await g.wait(1800); check((await g.ex()).dialog && (await wail()).on, "...an early A doesn't cut his words off"); await g.wait(2500);
    await g.btn(A); check((await g.ex()).dialog, "...A goes to the narrator, not past him"); await g.wait(2200); check(!(await wail()).on, "...and the wail fades"); await g.settle();
  }
  check(!g.errs.length, `no page errors ${g.errs.join(" | ")}`); await g.ctx.close();

  // ---------------------------------------------------------------- a frame that may keep nothing at all
  const s = await open("/frame"); await s.wait(1000); check(/won't keep saved games/.test(await s.texts()), "a page that can't save says so"); await s.shot("frame");
  await play(s); check((await s.ex()).stage === "g1", "...and still plays"); await s.f.evaluate(() => { const l = window.__lull; l.game.coin = 7; l.scene().save("1"); l.game.coin = 1; l.menu(); }); await afresh(s, () => s.f.evaluate(() => window.__lull.scene().menu.host.load("1")));
  await play(s); check((await coin(s)) === 7, "...and loading a slot works, even there"); const bad = s.errs.filter((e) => !/Tainted canvases/.test(e)); check(!bad.length, `no page errors in the frame ${bad.join(" | ")}`) /* a frame with no address of its own may not reuse its own pictures; a the published page page keeps saves, so it has one */;
} catch (e) { fail(e.stack); }
await browser.close(); server.close(); console.log(process.exitCode ? "xbox: FAILED" : "xbox: ok");
