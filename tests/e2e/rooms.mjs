// Visits every God Lee map and checks it shows a painting (never the old pixel tiles); screenshots each to
// test-results/rooms/<map>.png for review. In every shop it also opens the counter and closes it again.
// HALF=1 or 2 does half of the rooms: all 145 take too long in one go on GitHub, where rooms.mjs does the first half and rooms2.mjs the second.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http";
import { readFile, mkdir, readdir } from "node:fs/promises";
import { extname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url)); // DIST=<folder> plays another build
const types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg" };
const server = createServer(async (req, res) => {
  try { const p = join(root, decodeURIComponent(new URL(req.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); res.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); res.end(body); }
  catch { res.writeHead(404); res.end(); }
}).listen(0);
const url = `http://127.0.0.1:${server.address().port}/`;
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
await mkdir("test-results/rooms", { recursive: true });
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const errors = []; page.on("pageerror", (e) => errors.push(e.message));
if (process.env.SLOW) await (await page.context().newCDPSession(page)).send("Emulation.setCPUThrottlingRate", { rate: Number(process.env.SLOW) }); // SLOW=6 plays it about as slowly as GitHub's machines do
await page.goto(url); await page.waitForFunction(() => window.__lull?.explore);
await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);
for (let i = 0; i < 60; i++) { const s = await page.evaluate(() => window.__lull.explore()); if (!s.dialog && !s.busy && !s.fading) break; await page.keyboard.press("Enter"); await page.waitForTimeout(80); }
const story = JSON.parse(await readFile(new URL("../../data/godlee/story.json", import.meta.url), "utf8"));
const ex = () => page.evaluate(() => window.__lull.explore());
const settle = async () => { for (let i = 0; i < 60; i++) { const s = await ex(); if (s.dialog) { await page.keyboard.press("Enter"); await page.waitForTimeout(80); continue; }
  if (s.joining) { console.log("  (a new friend's card, closed with Enter)"); await page.waitForTimeout(1500); await page.keyboard.press("Enter"); await page.waitForTimeout(200); continue; } // it has the buttons till then
  if (!s.fading && !s.busy) return s; await page.waitForTimeout(120); } return ex(); };
await page.evaluate(() => Object.assign(window.__lull.game.flags, { stage: "g40", "guide.items": 1, "guide.basics": 1, "guide.wounds": 1, "guide.levels": 1 }));
// holds a direction until Lee is through (GitHub's machines draw so slowly that half a second is not a whole step)
// It presses only once the game is ready for a fresh press: after arriving anywhere, a direction already held is ignored until it is let go.
const hold = async (key, from) => { await page.waitForFunction(() => !window.__lull.scene().settle, null, { timeout: 60000 }); await page.keyboard.down(key); for (let i = 0; i < 50; i++) { await page.waitForTimeout(100); const s = await ex(); if (s.map !== from || s.fading || s.busy || s.dialog) break; } await page.keyboard.up(key); };
const ins = story.steps.filter((s) => s.do?.[0]?.goto?.map?.startsWith("gl-in-"));
const only = process.argv[2], half = Number(process.env.HALF ?? (process.env.CI ? 1 : 0)), mid = Math.ceil(ins.length / 2);
const shopUp = () => page.evaluate(() => window.__lull.scene().panelUp);
const shut = async () => { for (let i = 0; i < 20 && await shopUp(); i++) { await page.keyboard.press("Escape"); await page.waitForTimeout(150); } return !(await shopUp()); };
for (const s of half === 1 ? ins.slice(0, mid) : half === 2 ? ins.slice(mid) : ins) {
  if (await shopUp()) { fail("a panel was still open from the room before"); await shut(); } // so that one fault isn't blamed on every door after it
  const room = s.do[0].goto.map; if (only && !room.includes(only)) continue;
  const [dx, dy] = s.at;
  await page.evaluate(([m, x, y]) => window.__lull.scene().load(m, x * 16 + 2, y * 16 - 2, "up"), [s.map, dx, dy + 1]);
  await settle();
  await hold("ArrowUp", s.map);
  let st = await settle();
  if (st.map !== room) { fail(`${s.map} door ${dx},${dy} didn't lead into ${room} (at ${st.map}: ${JSON.stringify({ x: st.x, y: st.y, joining: st.joining, busy: st.busy, dialog: st.dialog })})`); continue; }
  let ok = false;
  for (let i = 0; i < 60; i++) { ok = await page.evaluate(() => { const sc = window.__lull.scene(); return !!sc.painted?.ready && sc.world.renderable; }); if (ok) break; await page.waitForTimeout(150); }
  if (!ok) fail(`${room}: no painting showing`);
  // talk to everyone in the room
  const people = story.actors.filter((a) => a.map === room);
  for (const a of people) {
    // a trader: chat, as the shop would open and stay open. The question can sit inside an "if" (do they still like Lee?)
    const lines = await page.evaluate((a) => { const sc = window.__lull.scene(); const sh = sc.shown.find((x) => x.a.id === a.id); if (!sh) return -1;
      const pick = (t, label) => { for (const st of t ?? []) { const o = st.options?.find((o) => o.label === label) ?? (st.if ? pick(st.then, label) ?? pick(st.else, label) : undefined); if (o) return o; } };
      const chat = sh.a.trader && pick(sh.a.talk, "Just chat"); sc.runner.run(chat ? chat.do : sh.a.talk); return 1; }, a);
    if (lines < 0) { if (!a.when) fail(`${room}: ${a.id} not shown`); continue; }
    // the first answer to each question; if the same one comes round again ("Another go?"), the last, which is always the way out
    let said = 0; const asked = new Set();
    for (let i = 0; i < 80; i++) { const t = await ex();
      if (t.choosing) { if (asked.has(t.dialog)) await page.keyboard.press("ArrowUp"); asked.add(t.dialog); await page.waitForTimeout(60); await page.keyboard.press("Enter"); }
      else if (t.dialog) { said++; await page.keyboard.press("Enter"); } else if (!t.busy) break; await page.waitForTimeout(90); }
    if (!said) fail(`${room}: ${a.id} said nothing`);
    if (a.trader) { // the shop itself: it opens, and Esc (B on the pad) closes it, so nobody is stuck at the counter
      await page.evaluate((id) => { const sc = window.__lull.scene(), pick = (t) => { for (const st of t ?? []) { const o = st.options?.find((o) => o.do?.[0]?.shop) ?? (st.if ? pick(st.then) ?? pick(st.else) : undefined); if (o) return o; } };
        const o = pick(sc.shown.find((x) => x.a.id === id).a.talk); if (o) sc.runner.run(o.do); }, a.id);
      let up = false; for (let i = 0; i < 40 && !(up = await shopUp()); i++) await page.waitForTimeout(100);
      if (!up) fail(`${room}: ${a.id}'s shop didn't open`); else if (!(await shut())) fail(`${room}: ${a.id}'s shop wouldn't close`); else console.log("ok:", a.id, "shop opens and closes");
    }
  }
  await page.screenshot({ path: `test-results/rooms/${room}.png` });
  // out again
  const exit = await page.evaluate(() => { const sc = window.__lull.scene(), m = sc.map; for (let y = 0; y < m.height; y++) for (let x = 0; x < m.width; x++) if (m.kindAt(x, y) === "exit") return [x, y]; });
  await page.evaluate(([x, y]) => { const p = window.__lull.scene().player; p.x = x * 16 + 2; p.y = (y - 1) * 16 - 2; p.facing = "down"; }, exit);
  await hold("ArrowDown", room);
  st = await settle();
  if (st.map !== s.map) fail(`${room}: exit didn't lead back to ${s.map} (at ${st.map})`); else console.log("ok:", room);
}
if (errors.length) fail("page errors: " + errors.slice(0, 5).join(" | "));
await browser.close(); server.close();
