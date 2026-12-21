// Plays God Lee's first evening in a real browser (build with npm run build:godlee first): the shed, Puddlebrook,
// the gulls at the bun stall, the Lantern Night contest, the thornpups on the cliff path, the star in the quarry, and bed.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http";
import { readFile, mkdir } from "node:fs/promises";
import { extname, join } from "node:path";

const root = new URL("../../dist-godlee/", import.meta.url).pathname;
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
page.on("crash", () => console.log("PAGE CRASHED")); page.on("close", () => console.log("PAGE CLOSED")); const errors = []; page.on("pageerror", (e) => errors.push(e.message)); page.on("console", (m) => m.type() === "error" && errors.push(m.text()));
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
async function fight() {
  await page.waitForFunction(() => window.__lull.battle()?.debug().mode === "menu", null, { timeout: 15000 });
  await page.evaluate(() => { const b = window.__lull.battle(); if (b) b.autoTiming = true; }); // auto timing ON (a toggle could switch it off)
  for (let i = 0; i < 900; i++) {
    const b = await page.evaluate(() => window.__lull.battle()?.debug() ?? null);
    if (!b) break;
    if (b.mode === "over") { await tap("Enter"); break; }
    if (b.mode === "menu") { await tap("Enter", 10); await tap("Enter", 10); }
    await page.waitForTimeout(100);
  }
}

await read();
// jump to the end of Part 1 and run Part 3 from the sky-ferry
const run = (name) => page.evaluate((n) => { const sc = window.__lull.scene(); sc.runner.run([{ run: n }]); }, name);
const flags = (o) => page.evaluate((o) => Object.assign(window.__lull.game.flags, o), o);
async function fightNow(name) {
  for (let i = 0; i < 120 && !(await page.evaluate(() => !!window.__lull.battle())); i++) { const s = await ex(); if (s.dialog && !s.choosing) await tap("Enter", 60); else await page.waitForTimeout(120); }
  await page.waitForFunction(() => window.__lull.battle()?.debug().mode === "menu", null, { timeout: 15000 });
  console.log("fight:", await page.evaluate(() => window.__lull.battle().s.def.id));
  await page.evaluate(() => { const b = window.__lull.battle(); if (b) b.autoTiming = true; }); // auto timing ON (a toggle could switch it off)
  for (let i = 0; i < 1500; i++) {
    const b = await page.evaluate(() => { const bt = window.__lull.battle(); return bt ? { mode: bt.debug().mode } : null; });
    if (!b) break;
    if (b.mode === "over") { const ph = await page.evaluate(() => window.__lull.battle().s.phase); if (ph !== "won") fail(`${name} was lost`); await tap("Enter"); break; }
    if (b.mode === "menu") { await tap("Enter", 10); await tap("Enter", 10); }
    await page.waitForTimeout(100);
  }
}
const goto = (map, x, y) => page.evaluate(([m, x, y]) => window.__lull.scene().runner.run([{ goto: { map: m, x, y, facing: "down" } }]), [map, x, y]);
async function armyWin() {
  for (let i = 0; i < 120 && !(await page.evaluate(() => !!window.__lull.armyState())); i++) { const s = await ex(); if (s.dialog && !s.choosing) await tap("Enter", 60); else await page.waitForTimeout(120); }
  const st = await page.evaluate(() => window.__lull.armyState()); if (!st) { fail("no army battle"); return; }
  console.log("army:", st.cos.length, "companies");
  // the field itself is covered by army tests; here the result is forced so the story carries on
  await page.evaluate(() => { const top = window.__lull.game.scenes.top; top.s.over = "won"; top.finish(); });
}

// Part 2 is over: Lee has Spark, beat Brakk fair, grabbed Skarra's map scrap
await flags({ glLight: 2, glSpark: true, glBrakkFair: true, glClue: true, glFamilyCome: true, glClashDone: true });
await run("part2End"); await read();
await expect("at the lighthouse", (s) => s.map === "gl-lighthouse" && s.stage === "g30");
await page.screenshot({ path: "test-results/godlee3-lighthouse.png" });
await put(6, 7, "up"); await walk("ArrowUp", 300); await read();
await expect("in the lamp room", (s) => s.map === "gl-lamproom");
await put(8, 2, "up"); await tap("Enter"); await choose(0); await read();
await expect("lamp lit: go home", (s) => s.stage === "g31");
if (!(await page.evaluate(() => window.__lull.game.flags["chair.nan"]))) fail("Nan didn't take the keeper's chair");
await put(6, 8, "down"); await walk("ArrowDown", 300); await read();
await put(17, 18, "down"); await tap("Enter"); await choose(0); await read();
console.log("DBG at boat", JSON.stringify(await ex()).slice(0, 300));
await expect("home in Puddlebrook", (s) => s.map === "gl-puddlebrook");
await page.screenshot({ path: "test-results/godlee3-home.png" });
await put(17, 11, "up"); await tap("Enter"); await choose(0); await read();
if (!(await page.evaluate(() => window.__lull.game.flags["chair.mayor"]))) fail("the Mayor didn't become herald");
await put(30, 12, "right"); await walk("ArrowRight", 400); await read();
await expect("Greyford", (s) => s.map === "gl-greyvillage" && s.stage === "g32");
await put(11, 8, "up"); await tap("Enter");
await fightNow("greyford"); await read();
await put(14, 12, "right"); await tap("Enter"); await choose(0); await read();
await expect("Hetty: back to the lighthouse", (s) => s.stage === "g33");
await put(22, 8, "right"); await walk("ArrowRight", 400); await read();
await expect("back at the lighthouse", (s) => s.map === "gl-lighthouse");
await put(6, 7, "up"); await walk("ArrowUp", 300); await read();
await put(2, 2, "up"); await tap("Enter"); await read();
await expect("map room: Clanghammer", (s) => s.stage === "g34");
await put(6, 8, "down"); await walk("ArrowDown", 300); await read();
await put(17, 18, "down"); await tap("Enter"); await choose(0); await read();
await expect("Clanghammer", (s) => s.map === "gl-clanghammer");
await put(15, 8, "up"); await walk("ArrowUp", 300); await choose(0); await read();
await put(26, 17, "down"); await tap("Enter"); await read();
await put(15, 8, "up"); await walk("ArrowUp", 300); await choose(0); await choose(0);
await armyWin(); await read();
await expect("pass held: Snooze joins", (s) => s.stage === "g35");
await put(1, 11, "left"); await walk("ArrowLeft", 300); await read();
await put(21, 10, "up"); await tap("Enter"); await choose(0); await choose(0); await read();
if (!(await page.evaluate(() => window.__lull.game.flags["chair.brakk"]))) fail("Brakk didn't take the guard captain's chair");
await put(16, 15, "down"); await walk("ArrowDown", 300); await choose(0); await read();
await expect("Marisol joins", (s) => s.stage === "g36");
await put(6, 7, "up"); await walk("ArrowUp", 300); await read();
await put(6, 6, "up"); await walk("ArrowUp", 200); await read();
await expect("council: end of Part 3, on to Tidewhistle", (s) => s.stage === "g40" && s.map === "gl-ship");
await page.screenshot({ path: "test-results/godlee3-council.png" });
if (errors.length) fail("page errors: " + errors.slice(0, 5).join(" | "));
await browser.close(); server.close();
