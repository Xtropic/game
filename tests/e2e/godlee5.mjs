// Plays God Lee Part 5, Emberglen. (Header from the Part 1 test:) Plays God Lee's first evening in a real browser (build with npm run build:godlee first): the shed, Puddlebrook,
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
const errors = []; page.on("pageerror", (e) => errors.push(e.message)); page.on("console", (m) => m.type() === "error" && errors.push(m.text()));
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
/** Picks the option whose label contains the text (answer positions move about). */
async function chooseText(t) { const s = await read(); if (!s.choosing) { fail(`expected a choice for ${t}`); return; } const i = await page.evaluate((t) => window.__lull.scene().dialog.options.findIndex((o) => o.label.includes(t)), t); if (i < 0) fail(`no option ${t}`); for (let k = 0; k < i; k++) await tap("ArrowDown"); await tap("Enter", 80); return read(); }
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
// jump to the end of Part 1 and run Part 4 from the sky-ferry
const run = (name) => page.evaluate((n) => { const sc = window.__lull.scene(); sc.runner.run([{ run: n }]); }, name);
const flags = (o) => page.evaluate((o) => Object.assign(window.__lull.game.flags, o), o);
async function fightNow(name) {
  for (let i = 0; i < 120 && !(await page.evaluate(() => !!window.__lull.battle())); i++) { const s = await ex(); if (s.dialog && !s.choosing) await tap("Enter", 60); else await page.waitForTimeout(120); }
  await page.waitForFunction(() => window.__lull.battle()?.debug().mode === "menu", null, { timeout: 15000 });
  console.log("fight:", await page.evaluate(() => { const s = window.__lull.battle().s; return s.def.id + " " + s.units.map((u) => `${u.id}:${u.hp}/${u.maxHp}:L${u.level}`).join(" "); }));
  await page.evaluate(() => { const b = window.__lull.battle(); if (b) { b.autoTiming = true; b.autoBattle = true; } }); // auto timing and auto battle ON (keys are toggles, so set them directly); // auto timing and auto battle: the auto choices, not the first menu item every time
  for (let i = 0; i < 1500; i++) {
    const b = await page.evaluate(() => { const bt = window.__lull.battle(); return bt ? { mode: bt.debug().mode } : null; });
    if (!b) break;
    if (b.mode === "over") { const ph = await page.evaluate(() => window.__lull.battle().s.phase); if (ph !== "won") { fail(`${name} was lost`); console.log(await page.evaluate(() => window.__lull.battle().s.log.slice(-12).join(" / "))); } await tap("Enter"); break; }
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

// Part 4 is over: Tidewhistle floats. This run takes the "tricked Brakk" road, so he is Steamrift's champion.
await flags({ glLight: 2, glSpark: true, glBrakkTrick: true, glClue: true, glClashDone: true, glKind: "bugs", "chair.nan": true, "chair.snooze": true, "chair.marisol": true, "chair.clatter": true, glPageEyes: true });
await page.evaluate(() => window.__lull.game.giveXp("rhea", 1400));
await run("toEmberglen"); await read();
await expect("Emberglen", (s) => s.map === "gl-emberglen" && s.stage === "g50");
await page.screenshot({ path: "test-results/godlee5-emberglen.png" });
await put(7, 12, "up"); await tap("Enter"); await read();
await put(25, 12, "up"); await tap("Enter"); await read();
await expect("both chiefs heard", (s) => s.stage === "g51");
await put(6, 4, "up"); await walk("ArrowUp", 300); await read();
await expect("in the spring cave", (s) => s.map === "gl-springcave");
await walk("ArrowUp", 300); await choose(0); await read();
await expect("dye: one reservoir", (s) => s.map === "gl-emberglen" && s.stage === "g52");
await put(12, 18, "up"); await tap("Enter"); await choose(0); await read();
if (!(await page.evaluate(() => window.__lull.game.flags["chair.panic"]))) fail("Dr Tansy Panic didn't take the healer's chair");
await put(17, 5, "up"); await tap("Enter"); await read();
await expect("debate called", (s) => s.stage === "g53");
await put(16, 7, "up"); await walk("ArrowUp", 300);
await fightNow("brakk2"); await read();
await chooseText("heat come from"); await chooseText("go cold"); await chooseText("who did"); await read();
await expect("debate won, the spring goes cold", (s) => s.stage === "g54");
if ((await page.evaluate(() => window.__lull.game.flags.glAsk)) !== 3) fail("three good questions not counted");
await put(22, 7, "up"); await walk("ArrowUp", 300);
await fightNow("vent"); await read(); await read();
await expect("the feast", (s) => s.stage === "g55");
await put(23, 5, "right"); await tap("Enter"); await choose(0); await read(); await read();
await expect("end of Part 5, on to Sunmarch", (s) => s.stage === "g60");
const f = await page.evaluate(() => window.__lull.game.flags);
if (!f.glPageSon || !f.glToldNan || !f.glNanCourage || !f.glCapLava) fail("Part 5 flags missing: " + JSON.stringify({ son: f.glPageSon, told: f.glToldNan, courage: f.glNanCourage, cap: f.glCapLava }));
await page.screenshot({ path: "test-results/godlee5-end.png" });
if (errors.length) fail("page errors: " + errors.slice(0, 5).join(" | "));
await browser.close(); server.close();
