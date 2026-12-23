// Visits every God Lee map and checks it shows a painting (never the old pixel tiles); screenshots each to
// test-results/rooms/<map>.png for review.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http";
import { readFile, mkdir, readdir } from "node:fs/promises";
import { extname, join } from "node:path";

const root = new URL("../../dist-godlee/", import.meta.url).pathname;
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
await page.goto(url); await page.waitForFunction(() => window.__lull?.explore);
await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);
for (let i = 0; i < 60; i++) { const s = await page.evaluate(() => window.__lull.explore()); if (!s.dialog && !s.busy && !s.fading) break; await page.keyboard.press("Enter"); await page.waitForTimeout(80); }
const story = JSON.parse(await readFile(new URL("../../data/godlee/story.json", import.meta.url), "utf8"));
const ex = () => page.evaluate(() => window.__lull.explore());
const settle = async () => { for (let i = 0; i < 60; i++) { const s = await ex(); if (s.dialog) { await page.keyboard.press("Enter"); await page.waitForTimeout(80); continue; } if (!s.fading && !s.busy) return s; await page.waitForTimeout(120); } return ex(); };
await page.evaluate(() => Object.assign(window.__lull.game.flags, { stage: "g40", "guide.items": 1, "guide.basics": 1, "guide.wounds": 1, "guide.levels": 1 }));
// holds a direction until Lee is through (GitHub's machines draw so slowly that half a second is not a whole step)
const hold = async (key, from) => { await page.keyboard.down(key); for (let i = 0; i < 50; i++) { await page.waitForTimeout(100); const s = await ex(); if (s.map !== from || s.fading || s.busy || s.dialog) break; } await page.keyboard.up(key); };
const ins = story.steps.filter((s) => s.do?.[0]?.goto?.map?.startsWith("gl-in-"));
const only = process.argv[2];
for (const s of ins) {
  const room = s.do[0].goto.map; if (only && !room.includes(only)) continue;
  const [dx, dy] = s.at;
  await page.evaluate(([m, x, y]) => window.__lull.scene().load(m, x * 16 + 2, y * 16 - 2, "up"), [s.map, dx, dy + 1]);
  await settle();
  await hold("ArrowUp", s.map);
  let st = await settle();
  if (st.map !== room) { fail(`${s.map} door ${dx},${dy} didn't lead into ${room} (at ${st.map})`); continue; }
  let ok = false;
  for (let i = 0; i < 60; i++) { ok = await page.evaluate(() => { const sc = window.__lull.scene(); return !!sc.painted?.ready && sc.world.renderable; }); if (ok) break; await page.waitForTimeout(150); }
  if (!ok) fail(`${room}: no painting showing`);
  // talk to everyone in the room
  const people = story.actors.filter((a) => a.map === room);
  for (const a of people) {
    const lines = await page.evaluate((a) => { const sc = window.__lull.scene(); const sh = sc.shown.find((x) => x.a.id === a.id); if (!sh) return -1; const t = sh.a.talk, chat = sh.a.trader && t[0]?.options?.find((o) => o.label === "Just chat"); sc.runner.run(chat ? chat.do : t); return 1; /* a trader: chat, or the shop opens and stays open */ }, a);
    if (lines < 0) { if (!a.when) fail(`${room}: ${a.id} not shown`); continue; }
    let said = 0; for (let i = 0; i < 40; i++) { const t = await ex(); if (t.choosing) { await page.keyboard.press("Enter"); } else if (t.dialog) { said++; await page.keyboard.press("Enter"); } else if (!t.busy) break; await page.waitForTimeout(90); }
    if (!said) fail(`${room}: ${a.id} said nothing`);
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
