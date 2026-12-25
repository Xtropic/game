// God Lee's lighthouse ledger in a real browser (run `npm run build:godlee` first; DIST=<folder> plays another build).
// Talks to Nan's ledger, starts a building, lets days pass until it stands, checks the story's hq.* flags follow,
// changes a job, opens the ledger from the menu, and carries over a save from before the ledger. Screens to
// test-results/lighthouse-*.png.
import { onlyInTheLight } from "./lib/lit.mjs";
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { mkdirSync } from "node:fs";
import { extname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url));
const types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (req, res) => {
  try { const p = join(root, decodeURIComponent(new URL(req.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); res.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); res.end(body); }
  catch { res.writeHead(404); res.end(); }
}).listen(0);
const url = `http://127.0.0.1:${server.address().port}/?tv`;
let failed = false;
const fail = (m) => { console.error("FAIL:", m); failed = true; process.exitCode = 1; };
const ok = (m) => console.log("ok:", m);
mkdirSync("test-results", { recursive: true });

const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } }); onlyInTheLight(page);
  const errors = []; page.on("pageerror", (e) => errors.push(e.message)); page.on("console", (m) => m.type() === "error" && errors.push(m.text()));
  await page.goto(url); await page.evaluate(() => localStorage.clear()); await page.reload();
  await page.waitForFunction(() => window.__lull?.explore);
  const flags = () => page.evaluate(() => ({ ...window.__lull.game.flags, coin: window.__lull.game.coin }));
  const settle = async () => { for (let i = 0; i < 60; i++) { const d = await page.evaluate(() => window.__lull.explore()); if (!d.dialog && !d.joining && !d.busy && !d.fading && i > 2) break; await page.waitForTimeout(150); if (await page.evaluate(() => window.__lull.scene().base.open)) { await page.keyboard.press("Escape"); continue; } /* Nan's lesson opened it: only look */ await page.keyboard.press("Enter"); } };
  const shot = (n) => page.screenshot({ path: `test-results/lighthouse-${n}.png` });
  const stage = async (st) => { await page.evaluate((st) => { const l = window.__lull; l.game.flags.stage = st; l.game.scenes.top.changed(); }, st); await page.waitForTimeout(250); await settle(); };

  // Part 5: the council sits, six friends have joined, two of them travel with Lee
  await page.evaluate(() => {
    const l = window.__lull, g = l.game;
    Object.assign(g.flags, { stage: "g51", glLight: 2, "chair.nan": true, "chair.brakk": true, "chair.snooze": true, "chair.mayor": true, "chair.marisol": true, glNeedle: true, "recruited.founder": true, "hq.garden1": true });
    g.coin = 400; g.giveXp("rhea", 4000);
    l.goto("gl-lighthouse", 11, 6); g.scenes.top.changed();
  });
  await page.waitForTimeout(400); await settle(); await page.waitForTimeout(1500); await settle(); // Nan calls him over for her lesson
  let f = await flags();
  if (!f["base.open"]) fail("the lighthouse did not open with Nan's chair");
  if (f["base.lv.garden"] !== 1) fail(`an old save's herb garden was not carried over (base.lv.garden = ${f["base.lv.garden"]})`); else ok("old save: herb garden carried over");
  if (f["base.job.founder"] !== "build") fail(`Big Ada has no default job (${f["base.job.founder"]})`); else ok("recruits start on their own job");
  await shot("1-headland");

  // the real way in: face Nan's ledger and press A
  await page.evaluate(() => { const p = window.__lull.game.scenes.top.player; p.facing = "left"; }); // Nan stands just below her ledger, so he comes at it from the side
  await page.keyboard.press("Enter"); await page.waitForTimeout(300);
  for (let i = 0; i < 40; i++) { if (await page.evaluate(() => window.__lull.game.scenes.top.base?.open)) break; // Nan's lesson comes first the first time
    await page.keyboard.press("Enter"); await page.waitForTimeout(250); }
  await page.waitForTimeout(400);
  if (!(await page.evaluate(() => window.__lull.game.scenes.top.base.open))) fail("Nan's ledger did not open the ledger panel"); else ok("Nan's ledger opens the panel");
  await shot("2-buildings");

  // build the kennel (60 coin, 1 recruit): fourth row
  await page.evaluate(() => { const g = window.__lull.game; delete g.flags["base.build"]; delete g.flags["base.work"]; g.coin = 400; }); // a press hurried through the lesson may have started something
  const coin0 = (await flags()).coin;
  for (let i = 0; i < 3; i++) { await page.keyboard.press("ArrowDown"); await page.waitForTimeout(60); }
  await shot("3-kennel");
  await page.keyboard.press("Enter"); await page.waitForTimeout(200);
  f = await flags();
  if (f["base.build"] !== "kennel") fail(`the kennel did not start (base.build = ${f["base.build"]})`); else ok("kennel started");
  if (f.coin !== coin0 - 60) fail(`the kennel cost ${coin0 - f.coin} coin, not 60`);
  await shot("4-building");
  // jobs page: everyone at home, each with a job
  await page.keyboard.press("ArrowRight"); await page.waitForTimeout(150);
  await shot("5-jobs");
  await page.keyboard.press("Escape"); await page.waitForTimeout(200); await settle();

  // days pass as the story moves on
  await page.evaluate(() => window.__lull.goto("gl-lighthouse", 14, 12)); await page.waitForTimeout(300); // step away from the ledger: Enter must not reopen it
  let days = 0;
  for (const st of ["g52", "g53", "g54", "g55", "g56", "g57"]) { await stage(st); days++; const x = await flags(); console.log(`  ${st}: day ${x["base.day"]}, work ${x["base.work"]}, level ${x["base.lv.kennel"] ?? 0}`); if (x["base.lv.kennel"] === 1) break; }
  f = await flags();
  if (f["base.lv.kennel"] !== 1 || days > 2) fail(`the kennel took ${days} days with Big Ada building (work ${f["base.work"]})`); else ok(`kennel built in ${days} day(s)`);
  if (!f["hq.kennel1"]) fail("the story flag hq.kennel1 did not follow the ledger"); else ok("story flags follow the ledger");
  { const at = await page.evaluate(() => window.__lull.explore().map); if (at !== "gl-lighthouse") fail(`the finished kennel moved Lee to ${at}`); else ok("Lee is still at home when a building is finished"); } // it used to drop him in Thornwick, the other game's town
  await shot("6-built");

  // a building that needs more recruits than have joined says so
  await page.keyboard.press("KeyL"); await page.waitForTimeout(300);
  if (!(await page.evaluate(() => window.__lull.game.scenes.top.base.open))) fail("L / RB did not open the ledger"); else ok("L / RB opens the ledger");
  await page.keyboard.press("ArrowDown"); await page.waitForTimeout(60); // watchtower: 3 recruits... we have 6; council hall needs 4
  await shot("7-next");
  await page.keyboard.press("Escape"); await page.waitForTimeout(200);

  // far from home (Part 8) the ledger stays shut, and says why
  await stage("g82");
  await page.keyboard.press("KeyL"); await page.waitForTimeout(300);
  if (await page.evaluate(() => window.__lull.game.scenes.top.base.open)) fail("the ledger opened in Part 8"); else ok("ledger shut in Part 8");
  await shot("8-part8");
  const real = errors.filter((e) => !(process.env.DIST && /404/.test(e))); // a test build has no voice packs
  if (real.length) fail(real.join("\n"));
} finally { await browser.close(); server.close(); }
console.log(failed ? "lighthouse: FAILED" : "lighthouse: passed");
