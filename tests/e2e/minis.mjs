// The four minigames: each opens from its spot in the world, plays from keys alone, and pays out ranks, caps, salves and notes.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http";
import { readFile, mkdir } from "node:fs/promises";
import { extname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url)); // DIST=<folder> plays another build
const types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".map": "application/json" };
const server = createServer(async (req, res) => {
  try { const p = join(root, decodeURIComponent(new URL(req.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); res.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); res.end(body); }
  catch { res.writeHead(404); res.end(); }
}).listen(0);
const url = `http://127.0.0.1:${server.address().port}/`;
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
await mkdir("test-results", { recursive: true });

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const errors = []; page.on("pageerror", (e) => errors.push(e.message)); page.on("console", (m) => m.type() === "error" && errors.push(m.text()));
if (process.env.SLOW) await (await page.context().newCDPSession(page)).send("Emulation.setCPUThrottlingRate", { rate: Number(process.env.SLOW) }); // SLOW=6 plays it about as slowly as GitHub's machines do
await page.goto(url); await page.waitForFunction(() => window.__lull?.explore);
await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);

const ex = () => page.evaluate(() => window.__lull.explore());
const put = (x, y, facing) => page.evaluate(([x, y, f]) => { const p = window.__lull.game.scenes.top.player; p.x = x * 16 + 2; p.y = y * 16 - 2; p.facing = f; }, [x, y, facing]);
const tap = async (key, ms = 40) => { await page.keyboard.press(key); await page.waitForTimeout(ms); };
const walk = async (key, ms) => { await page.keyboard.down(key); await page.waitForTimeout(ms); await page.keyboard.up(key); await page.waitForTimeout(60); };
async function read(max = 80) {
  for (let i = 0; i < max; i++) {
    const s = await ex();
    if (s.choosing || s.ended) return s;
    if (s.fading) { await page.waitForTimeout(300); continue; }
    if (s.joining) { await page.waitForTimeout(1500); await tap("Enter", 200); continue; }
    if (s.dialog) { await tap("Enter"); const t = await ex(); if (t.dialog === s.dialog && !t.choosing) await tap("Enter", 60); continue; }
    if (!s.busy) { await page.waitForTimeout(150); const t = await ex(); if (!t.busy && !t.dialog && !t.fading) return t; continue; }
    await page.waitForTimeout(100);
  }
  return ex();
}
async function choose(i) { const s = await read(); if (!s.choosing) { fail(`expected a choice, at ${s.stage}: ${s.dialog}`); return; } for (let k = 0; k < i; k++) await tap("ArrowDown"); await tap("Enter", 80); return read(); }
const expect = async (what, ok) => { const s = await ex(); if (!ok(s)) fail(`${what}: ${JSON.stringify({ map: s.map, stage: s.stage, dialog: s.dialog, followers: s.followers })}`); else console.log("ok:", what); return s; };
const flags = (o) => page.evaluate((o) => Object.assign(window.__lull.game.flags, o), o);
const goto = (map, x, y) => page.evaluate(([m, x, y]) => window.__lull.scene().runner.run([{ goto: { map: m, x, y, facing: "down" } }]), [map, x, y]);
const settle = async () => { for (let i = 0; i < 40; i++) { const s = await ex(); if (!s.fading && !s.busy) break; await page.waitForTimeout(150); } };
const talkAt = async (x, y, f) => { await put(x, y, f); await page.waitForTimeout(150); await tap("Enter", 200); return read(); };

await read();
const top = () => page.evaluate(() => window.__lull.game.scenes.top.id);
const sc = (f) => page.evaluate(`(${f})(window.__lull.game.scenes.top)`);
const until = (test) => page.waitForFunction(`(() => { const s = window.__lull.game.scenes.top; return ${test}; })()`, null, { timeout: 60000 });
async function open(id, map, x, y, facing, stage) {
  await flags({ stage, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1, "guide.company": 1, "guide.basics": 1 }); await goto(map, x, y); await settle(); await read();
  await put(x, y, facing); await page.waitForTimeout(150); await tap("Enter", 200);
  const pre = await read();
  const s = await choose(0);
  for (let i = 0; i < 20 && (await top()) !== id; i++) await page.waitForTimeout(100);
  if ((await top()) !== id) { fail(`${id} didn't open from ${map}`); return false; }
  console.log("ok:", id, "opens from", map); await tap("Enter", 200); return true;
}
async function back(id) { for (let i = 0; i < 30 && (await top()) === id; i++) await page.waitForTimeout(100); await settle(); await read(); }

await read();
// ---- Mr Pottle Says: copy 10, then slip -> Master
if (await open("pottle", "gl-harbour", 6, 14, "down", "g20")) {
  const K = { tip: "ArrowUp", hop: "ArrowLeft", spin: "ArrowRight", bow: "ArrowDown" };
  for (let guard = 0; guard < 3000; guard++) {
    const st = await sc((s) => ({ ph: s.phase, seq: s.game2.seq, at: s.game2.at }));
    if (st.ph === "copy") { if (st.seq.length > 10) { await tap(K[st.seq[st.at]] === "ArrowUp" ? "ArrowDown" : "ArrowUp", 80); continue; } await tap(K[st.seq[st.at]], 60); continue; }
    if (st.ph === "over") break;
    await page.waitForTimeout(120);
  }
  await page.screenshot({ path: "test-results/mini-pottle.png" });
  await tap("Enter", 200); await back("pottle");
  const f = await page.evaluate(() => window.__lull.game.flags);
  if (f["rank.pottle"] !== 4 || !f.glCapHmm || f["have.salve"] < 2 || !f["learned.workingmemory"]) fail("pottle prizes: " + JSON.stringify({ r: f["rank.pottle"], cap: f.glCapHmm, salve: f["have.salve"] }));
  else console.log("ok: Mr Pottle Master gives the cap, salves and note");
}
// ---- Jude's Why Chain: all right -> Legend
if (await open("why", "gl-brookside", 11, 8, "up", "g40")) {
  for (let guard = 0; guard < 80; guard++) {
    const st = await sc((s) => ({ ph: s.phase, a: s.w.answer, i: s.sel.i }));
    if (st.ph === "ask") { for (let k = 0; k < (st.a - st.i + 3) % 3; k++) await tap("ArrowDown", 50); await page.screenshot({ path: "test-results/mini-why.png" }); await tap("Enter", 80); continue; }
    if (st.ph === "said") { await tap("Enter", 80); continue; }
    if (st.ph === "over") break;
  }
  await tap("Enter", 200); await back("why");
  const r = await page.evaluate(() => window.__lull.game.flags["rank.why"]);
  if (r !== 5) fail("why rank " + r); else console.log("ok: Why Chain Legend");
}
// ---- Light Bender: solve all 8 at par -> Legend
if (await open("light", "gl-lamproom", 2, 5, "up", "g40")) {
  for (let lv = 0; lv < 8; lv++) {
    const sol = await sc((s) => { const P = s.puzzle, ps = P.pieces(), C = P.constructor; let best = null;
      for (let m = 0; m < 1 << ps.length; m++) { const q = new C(P.level); let n = 0; ps.forEach((c, i) => { if (m & (1 << i)) { q.turn(c.x, c.y); n++; } }); if (q.solved() && (!best || n < best.length)) best = ps.map((c, i) => i).filter((i) => m & (1 << i)); }
      return best; });
    for (const i of sol) { await page.evaluate((i) => { window.__lull.game.scenes.top.cur = i; }, i); const n = await sc((s) => s.puzzle.turns); await tap("Enter", 60); await until(`s.puzzle.turns > ${n}`); }
    if (lv === 2) await page.screenshot({ path: "test-results/mini-light.png" });
    // the game takes the next press only after 1.4 seconds of its own time, which a slow machine takes longer over
    await until("s.phase === 'lit' && s.clock > 1.4"); await tap("Enter", 120); await until("s.phase !== 'lit'");
  }
  await tap("Enter", 200); await back("light");
  const f = await page.evaluate(() => window.__lull.game.flags);
  if (f["rank.light"] !== 5 || !f.glCapPrism) fail("light rank " + f["rank.light"]); else console.log("ok: Light Bender Legend + prism cap");
}
// ---- Shadow Cave: light the lamp only when needed -> Legend
if (await open("cave", "gl-lamproom", 10, 6, "up", "g40")) {
  for (let guard = 0; guard < 80; guard++) {
    const st = await sc((s) => ({ ph: s.phase, need: s.s.done ? false : s.s.round.needsTop, lit: s.s.topLit, k: s.s.done ? 0 : s.s.round.options.indexOf(s.s.round.answer) }));
    if (st.ph === "ask") {
      if (st.need && !st.lit) { await tap("Enter", 80); await page.screenshot({ path: "test-results/mini-cave.png" }); continue; }
      for (let k = 0; k < st.k + (st.lit ? 0 : 1); k++) await tap("ArrowDown", 50); await tap("Enter", 80); continue;
    }
    if (st.ph === "said") { await tap("Enter", 80); continue; }
    if (st.ph === "over") break;
  }
  await tap("Enter", 200); await back("cave");
  const f = await page.evaluate(() => window.__lull.game.flags);
  if (f["rank.cave"] !== 5) fail("cave rank " + f["rank.cave"]); else console.log("ok: Shadow Cave Legend");
}
if (errors.length) fail("page errors: " + errors.slice(0, 3).join(" | "));
await browser.close(); server.close();
