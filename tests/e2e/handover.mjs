// Carrying a game from the Xbox to a phone, the whole way: played on a faked Xbox with a pad, the code on the TV photographed
// (at an angle, blurred, noisy, with the room round it), the photo given to a phone that has never had the game, by taps alone.
// `one`, `title` or `many` after the name runs that part alone.
// Run `PACK_TEXT=1 npm run build:godlee` first; DIST=<folder> plays another build. No real TV, camera or iPhone is involved.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url));
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")), body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
const url = `http://127.0.0.1:${server.address().port}/?title`, check = (c, m) => { if (c) console.log("ok:", m); else { console.error("FAIL:", m); process.exitCode = 1; } };
mkdirSync("test-results", { recursive: true });
// a Mac draws with its graphics chip: drawing on the processor makes each run several times slower
const browser = await chromium.launch(process.platform === "darwin" ? { channel: "chromium", args: ["--use-angle=metal"] } : {}), errs = [], A = 0, B = 1, UP = 12, DOWN = 13;
const words = (p) => p.evaluate(() => { const out = []; const walk = (o) => { if (!o.visible || o.alpha === 0) return; if (typeof o.text === "string" && o.text) { const b = o.getBounds(); out.push({ t: o.text, x: b.x + b.width / 2, y: b.y + b.height / 2 }); } for (const c of o.children ?? []) walk(c); }; walk(window.__lull.game.app.stage); return out; });
const ready = (p) => p.waitForFunction(() => window.__lull?.explore, null, { timeout: 120000 });
const state = (p) => p.evaluate(() => { const g = window.__lull.game, e = window.__lull.explore(); return { coin: g.coin, flags: Object.keys(g.flags).length, gid: g.flags.gid, map: e.map, x: Math.round(e.x), y: Math.round(e.y), level: g.party.rhea?.level, mark: g.flags["test.mark"], top: g.scenes.top.id, hard: window.__lull.settings.get("difficulty") }; });

/** A photo of the TV: the screen drawn askew on a dim room, softened, with sensor noise and the TV's fine stripes. */
const lens = await browser.newPage();
const photo = async (page, { tilt = 0.06, blur = 1.6, noise = 26 } = {}) => {
  const shot = (await page.screenshot()).toString("base64");
  const out = await lens.evaluate(async ({ shot, tilt, blur, noise }) => {
    const im = new Image(); im.src = `data:image/png;base64,${shot}`; await im.decode();
    const c = document.createElement("canvas"); c.width = 3000; c.height = 2250; const x = c.getContext("2d");
    x.fillStyle = "#3a3028"; x.fillRect(0, 0, 3000, 2250); x.translate(1500, 1125); x.rotate(tilt); 
    const W = 2500, H = W * im.height / im.width; // thin upright strips, each a little shorter than the last: the TV seen from one side
    const far = 1 - Math.abs(tilt) * 2.2, at = (u) => (u * far) / (1 - (1 - far) * u) * im.width; // true perspective
    for (let i = 0; i < 625; i++) { const u = i / 625, h = H * (1 - (1 - far) * u); x.drawImage(im, at(u), 0, at(u + 1 / 625) - at(u), im.height, -W / 2 + i * 4, -h / 2, 4.6, h); }
    x.setTransform(1, 0, 0, 1, 0, 0); x.filter = `blur(${blur}px)`; x.drawImage(c, 0, 0); x.filter = "none"; const d = x.getImageData(0, 0, 3000, 2250); for (let i = 0; i < d.data.length; i += 4) { const y = Math.floor(i / 12000), n = (Math.random() - 0.5) * 2 * noise - (y % 3 === 0 ? 14 : 0); for (let k = 0; k < 3; k++) d.data[i + k] = d.data[i + k] * 0.82 + 22 + n; }
    x.putImageData(d, 0, 0); return c.toDataURL("image/jpeg", 0.8).split(",")[1];
  }, { shot, tilt, blur, noise });
  return { name: "photo.jpg", mimeType: "image/jpeg", buffer: Buffer.from(out, "base64") };
};

const xbox = async (w, h) => {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1920 / w, userAgent: "Mozilla/5.0 (Windows NT 10.0; Win64; x64; Xbox; Xbox Series X) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0" });
  await ctx.addInitScript(() => { const pad = window.__pad = { id: "Xbox Wireless Controller", index: 0, connected: true, mapping: "standard", timestamp: 0, axes: [0, 0, 0, 0], buttons: Array.from({ length: 17 }, () => ({ pressed: false, touched: false, value: 0 })) }; navigator.getGamepads = () => [pad, null]; });
  const p = await ctx.newPage(); p.on("pageerror", (e) => errs.push("xbox: " + e.message)); await p.goto(url); await ready(p); await p.waitForTimeout(800);
  p.btn = async (i, ms = 110) => { for (const on of [true, false]) { await p.evaluate(([i, on]) => { window.__pad.buttons[i] = { pressed: on, touched: on, value: +on }; }, [i, on]); await p.waitForTimeout(ms); } };
  check(!(await words(p)).some((o) => /Bring my Xbox|Continue/.test(o.t)), `${w} x ${h}: the Xbox's first title screen still offers New Game alone`);
  for (let i = 0; i < 6 && (await state(p)).top === "title"; i++) await p.btn(A, 200);
  for (let i = 0; i < 150; i++) { const d = await p.evaluate(() => window.__lull.explore()); if (!d.dialog && !d.busy && !d.joining && !d.fading && i > 3 && (await state(p)).top === "explore") break; await p.btn((await state(p)).top === "guide" ? B : A, 60); }
  return p;
};
/** Menu > Save > Continue on a phone, with the pad. */
const codes = async (p) => {
  await p.evaluate(() => window.__lull.menu()); await p.waitForTimeout(300);
  for (let i = 0; i < 12 && !(await words(p)).some((o) => /^Continue on a phone/.test(o.t)); i++) await p.btn(5); // RB: next page
  await p.btn(DOWN);
  for (let i = 0; i < 14; i++) { if (await p.evaluate(() => { const m = window.__lull.scene().menu; return m.focus === "list" && m.saveRows()[m.i]?.label === "Continue on a phone"; })) break; await p.btn(DOWN); }
  await p.btn(A); await p.waitForTimeout(700);
};
const phone = async (w, h) => {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, hasTouch: true, isMobile: true, deviceScaleFactor: 2, userAgent: "Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36" });
  const p = await ctx.newPage(); p.on("pageerror", (e) => errs.push("phone: " + e.message)); await p.goto(url); await ready(p); await p.waitForTimeout(1200); return p;
};
/** A ten-minute game already on the phone. */
const older = (p) => p.evaluate(() => { const g = window.__lull.game; g.leaving = true; g.saves.write("auto", { playSeconds: 600, place: { map: "gl-puddlebrook", x: 210, y: 180, facing: "down" }, flags: { ...g.flags, stage: "g1", gid: "phone-game" }, party: { ...g.party }, gear: {}, coin: 77, kith: {} }); });
const tapWord = async (p, re) => { const o = (await words(p)).find((o) => re.test(o.t)); if (!o) return false; await p.touchscreen.tap(o.x, o.y); await p.waitForTimeout(500); return true; };
const give = async (p, pic) => { const [ch] = await Promise.all([p.waitForEvent("filechooser", { timeout: 8000 }), p.getByText("Take a photo", { exact: true }).tap()]); await ch.setFiles(pic); await p.waitForFunction(() => !/Reading the code/.test(document.body.innerText), null, { timeout: 60000 }); await p.waitForTimeout(400); };
const part = process.argv[2], want = (n) => !part || part === n;
const says = (p) => p.evaluate(() => document.body.innerText);

try {
  if (want("one")) {
  // a new game, one code
  const x = await xbox(1920, 1080);
  await x.evaluate(() => { const g = window.__lull.game; g.coin = 77; g.flags["test.mark"] = "Zoë"; window.__lull.settings.set("difficulty", 0); });
  await codes(x); check(/Continue on a phone/.test(await says(x)), "the Xbox shows the code, chosen with the pad"); await x.screenshot({ path: "test-results/handover-tv.png" });
  const before = await state(x), p = await phone(412, 915); await p.screenshot({ path: "test-results/handover-title.png" });
  check((await words(p)).some((o) => /New Game/.test(o.t)) && !(await words(p)).some((o) => /Continue/.test(o.t)), "a phone that has never played offers New Game and the Xbox game, not Continue");
  check(await tapWord(p, /Bring my Xbox game/) && /Take a photo/.test(await says(p)), "a tap on Bring my Xbox game opens it"); await p.screenshot({ path: "test-results/handover-phone.png" });
  await give(p, { name: "a.jpg", mimeType: "image/jpeg", buffer: Buffer.from("not a picture") }); check(/Couldn't read/.test(await says(p)), "a bad picture says so and lets him try again");
  await p.evaluate(() => { window.__before = 1; }); await give(p, await photo(x)).catch(() => undefined); await p.waitForFunction(() => !window.__before && window.__lull?.explore, null, { timeout: 60000 }); await p.waitForTimeout(1500);
  const after = await state(p); for (const k of ["coin", "map", "x", "y", "mark", "hard"]) check(before[k] === after[k], `${k} came over: ${after[k]}`);
  check(after.top === "explore", "...straight into the game"); await p.screenshot({ path: "test-results/handover-arrived.png" });
  await p.reload(); await ready(p); await p.waitForTimeout(1000); check((await words(p)).some((o) => /Continue/.test(o.t)) && (await state(p)).coin === 77, "...and still there when the phone's page is opened again");
  await x.btn(B); check((await state(x)).top === "explore" && (await state(x)).coin === 77, "the Xbox goes back to its own game");

  await x.context().close(); await p.context().close(); }

  if (want("title")) {
  // the title screen by finger alone: New Game over an old one, back out, then start
  const p = await phone(412, 915); await tapWord(p, /New Game/); await p.screenshot({ path: "test-results/handover-title-new.png" }); await tapWord(p, /NORMAL/); await p.waitForTimeout(800); await older(p);
  await p.reload(); await ready(p); await p.waitForTimeout(1000);
  await tapWord(p, /New Game/); await p.screenshot({ path: "test-results/handover-title-sure.png" }); check((await words(p)).some((o) => /Yes, start again/.test(o.t)), "a tap on New Game asks first");
  await tapWord(p, /No, go back/); check((await words(p)).some((o) => /Continue/.test(o.t)), "...a tap goes back"); await tapWord(p, /New Game/); await tapWord(p, /Yes, start again/); await p.screenshot({ path: "test-results/handover-title-level.png" });
  { const o = await p.evaluate(() => { const b = window.__lull.game.scenes.top.hint.getBounds(); return [b.x + 60, b.y + b.height - 10]; }); await p.touchscreen.tap(...o); await p.waitForTimeout(500); } check((await words(p)).some((o) => /Continue/.test(o.t)), "...and back from the three levels"); await tapWord(p, /Continue/); await p.waitForTimeout(600); check((await state(p)).top === "explore" && (await state(p)).coin === 77, "a tap on Continue plays the game");
  const q = await phone(390, 844); await tapWord(q, /New Game/); await tapWord(q, /STORY/); await q.waitForTimeout(800); check((await state(q)).top === "explore" && (await state(q)).hard === 0, "a new phone starts a new game by taps alone"); await q.context().close(); await p.context().close(); }

  if (want("many")) {
  // a long game: several codes, on the smaller screen an Xbox can call itself; and the phone, on its side, already has a game
  const y = await xbox(960, 540);
  await y.evaluate(() => { const g = window.__lull.game; g.coin = 9001; for (let i = 0; i < 900; i++) g.flags[`t${(i * 7919) % 99991}.${i}`] = i % 2 ? true : i * 37; });
  await codes(y); const total = Number(/of (\d+)/.exec(await says(y))?.[1]); check(total > 2, `a very full game needs several codes (${total})`); await y.screenshot({ path: "test-results/handover-tv-many.png" });
  const p = await phone(915, 412); await tapWord(p, /New Game/); await tapWord(p, /NORMAL/); await p.waitForTimeout(800); await older(p); await p.reload(); await ready(p); await p.waitForTimeout(1000); check(await tapWord(p, /Bring my Xbox game/), "the phone on its side offers it too"); await p.screenshot({ path: "test-results/handover-phone-side.png" });
  await p.evaluate(() => { window.__before = 1; });
  for (let i = 0; i < total; i++) {
    await give(p, await photo(y, { tilt: i % 2 ? -0.05 : 0.05 })).catch(() => undefined);
    if (i === 0) { check(new RegExp(`Got 1 of ${total}`).test(await says(p)), "the phone says how many are left"); await p.reload(); await ready(p); await p.waitForTimeout(1000); await p.evaluate(() => { window.__before = 1; }); await tapWord(p, /Bring my Xbox game/); check(new RegExp(`Got 1 of ${total}`).test(await says(p)), "...and remembers them if the page had to start again"); }
    await y.btn(A); await y.waitForTimeout(150);
  }
  await p.waitForFunction(() => !window.__before && window.__lull?.explore, null, { timeout: 60000 }).catch(() => undefined); await p.waitForTimeout(1500);
  const b2 = await state(y), a2 = await state(p); check(a2.coin === 9001 && a2.flags >= b2.flags, `the full game came over (${a2.flags} of ${b2.flags} facts)`);
  check(await p.evaluate(() => window.__lull.saves().some((s) => s.slot === "old" || s.slot === "last")), "...and the phone's own game was kept"); }
  check(!errs.length, `no page errors ${errs.join(" | ")}`);
} catch (e) { console.error("FAIL:", e.stack ?? e); process.exitCode = 1; }
await browser.close(); server.close();
