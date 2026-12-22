// Lee can only travel to lands the story has reached (Mathew 2026-12-21), in a real browser (run `npm run build:godlee`
// first; DIST=<folder> plays another build). At early stages it stands Lee on each way out of a land (doors, edges,
// story zones) and talks to the boats (Kade's, Captain Ami's), and checks he never ends up in a land that isn't open yet;
// then that an open route still works. tests/unit/travel.test.ts checks every goto in the story without a browser.
import { onlyInTheLight } from "./lib/lit.mjs";
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url));
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; }, ok = (m) => console.log("ok:", m);
mkdirSync("test-results", { recursive: true });
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { width: 1280, height: 720 } }); onlyInTheLight(page); const errs = []; page.on("pageerror", (e) => errs.push(e.message));
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);
  const key = async (k, ms = 300) => { await page.keyboard.press(k); await page.waitForTimeout(ms); };
  const ex = () => page.evaluate(() => window.__lull.explore());
  const settle = async () => { for (let i = 0; i < 60; i++) { const d = await ex(); if (!d.dialog && !d.busy && !d.joining && !d.fading && !d.choosing) return; if (d.choosing) return; await key("Enter", 250); } };
  /** Puts Lee on a map at a stage (the debug hook stands in for however he got there). */
  const at = async (stage, map, x, y, flags = {}) => {
    await page.evaluate(([stage, map, x, y, flags]) => { const l = window.__lull, g = l.game; Object.assign(g.flags, { opened: true, ...flags, stage }); l.goto(map, x, y); g.scenes.top.changed(); }, [stage, map, x, y, flags]);
    await page.waitForTimeout(500); await settle(); here = map;
  };
  /** Stands Lee next to a tile and walks onto it with the arrow keys; the scene's own doors, steps and zones decide what happens. */
  const stepOn = async (x, y, dir) => {
    const [dx, dy] = { ArrowDown: [0, 1], ArrowUp: [0, -1], ArrowLeft: [-1, 0], ArrowRight: [1, 0] }[dir];
    await page.evaluate(([x, y]) => { const p = window.__lull.scene().player; p.x = x * 16 + 2; p.y = y * 16 - 2; }, [x - dx, y - dy]);
    await page.waitForTimeout(300);
    for (let i = 0; i < 8 && (await ex()).map === m0(); i++) { await page.keyboard.down(dir); await page.waitForTimeout(150); await page.keyboard.up(dir); await page.waitForTimeout(100); if ((await ex()).busy) break; }
    await page.waitForTimeout(400); await settle(); return (await ex()).map;
  };
  let here = ""; const m0 = () => here;
  const shown = () => page.evaluate(() => window.__lull.scene().shown.map((s) => s.a.id));
  /** Walks up to an actor (stands below it, facing up) and talks with the confirm key; returns the choice's labels. */
  const talk = async (id) => {
    const a = await page.evaluate((id) => window.__lull.scene().story.actors.find((a) => a.id === id && a.map === window.__lull.explore().map), id);
    if (!a) return null;
    await page.evaluate(([x, y]) => { const p = window.__lull.scene().player; p.x = x * 16 + 2; p.y = (y + 1) * 16 - 2; p.facing = "up"; }, [a.x, a.y]);
    await page.waitForTimeout(200); await key("Enter", 500);
    for (let i = 0; i < 20 && !(await ex()).choosing; i++) await key("Enter", 300);
    return page.evaluate(() => (window.__lull.scene().dialog.options ?? []).map((o) => o.label));
  };
  const pick = async (label) => {
    const labels = await page.evaluate(() => window.__lull.scene().dialog.options.map((o) => o.label)), i = labels.indexOf(label);
    for (let k = 0; k < i; k++) await key("ArrowDown", 200);
    await key("Enter", 800); await settle();
  };
  const leave = async () => { if ((await ex()).choosing) { const n = await page.evaluate(() => window.__lull.scene().dialog.options.length); for (let k = 0; k < n - 1; k++) await key("ArrowDown", 150); await key("Enter", 400); } await settle(); };

  // ---- g5: Part 1, Puddlebrook. The way to Cloudspire is only the story's (g9 onwards) ----
  await at("g5", "gl-puddlebrook", 11, 9);
  let m = await stepOn(16, 11, "ArrowDown"); // the harbour zone that sends Lee off to Cloudspire at g9
  if (m !== "gl-puddlebrook" || (await ex()).stage !== "g5") fail(`g5: the g9 harbour zone moved Lee (${m}, ${(await ex()).stage})`); else ok("g5: the Cloudspire zone does nothing yet");
  m = await stepOn(14, 18, "ArrowDown");
  if (m !== "gl-harbour") fail(`g5: the harbour edge (same land) didn't work (${m})`); else ok("g5: Puddlebrook's harbour edge still works");

  // ---- the story's own crossing to Cloudspire: once the scene is over, the autosave holds Lee at the sky-ferry at g20 ----
  // (a reload must never leave him standing in a land at a stage before it opens)
  await at("g13", "gl-shed", 4, 5);
  await page.evaluate(() => window.__lull.scene().runner.run([{ run: "toFerry" }]));
  for (let i = 0; i < 120 && (await ex()).busy; i++) { const d = await ex(); if (d.choosing) await key("Enter", 300); else if (d.fading) await page.waitForTimeout(300); else await key("Enter", 250); }
  const saved = await page.evaluate(() => { const d = JSON.parse(localStorage.getItem("godlee.save.auto") ?? "{}"); return { map: d.place?.map, stage: d.flags?.stage }; });
  if (saved.map !== "gl-ferry" || saved.stage !== "g20") fail(`after the crossing the autosave holds ${saved.map} at ${saved.stage}`); else ok("after the crossing the autosave holds the sky-ferry at g20");

  // ---- g22: Part 2, Cloudspire. No boats to the lighthouse lands yet ----
  await at("g22", "gl-cloudspire", 16, 20, { "hq.dock1": true });
  if ((await shown()).includes("hq-boat-gl-cloudspire")) fail("g22: Ami's boat is at Cloudspire before the lighthouse"); else ok("g22: no Ami's boat at Cloudspire");
  await at("g22", "gl-lighthouse", 14, 12, { "hq.dock1": true });
  const lh22 = await shown();
  for (const id of ["hq-b-dock", "kade-boat"]) if (lh22.includes(id)) fail(`g22: ${id} is at the lighthouse`);
  for (const [x, y, dir, what] of [[29, 10, "ArrowRight", "the east road (g80)"], [16, 17, "ArrowDown", "the caravan to Sunmarch (g60)"]]) {
    await at("g22", "gl-lighthouse", 14, 12, { "hq.dock1": true, glStill: true });
    m = await stepOn(x, y, dir);
    if (m !== "gl-lighthouse") fail(`g22: ${what} moved Lee to ${m}`); else ok(`g22: ${what} is shut`);
  }

  // ---- g35: Part 3. Clanghammer is open; Tidewhistle and beyond are not ----
  await at("g35", "gl-lighthouse", 14, 12, { "hq.dock1": true, "chair.nan": true });
  let opts = await talk("hq-b-dock");
  if (!opts) fail("g35: no Ami's boat at the lighthouse dock");
  else {
    console.log("  Ami's boat at g35:", opts.join(" | "));
    for (const land of ["Tidewhistle", "Emberglen", "Sunmarch", "Frostmoor"]) if (opts.includes(`Sail to ${land}`)) fail(`g35: Ami's boat offers ${land}`);
    if (!opts.includes("Sail to Clanghammer")) fail("g35: Ami's boat doesn't offer Clanghammer");
    else { await pick("Sail to Clanghammer"); m = (await ex()).map; if (m !== "gl-clanghammer") fail(`g35: sailing to Clanghammer went to ${m}`); else ok("g35: Ami's boat sails to Clanghammer (open)"); }
    await leave();
  }
  await at("g35", "gl-lighthouse", 14, 12);
  opts = await talk("kade-boat");
  if (opts && opts.some((o) => o !== "Nowhere just now")) fail(`g35: Kade's boat offers ${opts.join(", ")}`); else ok(`g35: Kade's boat goes nowhere new (${opts?.join(", ") ?? "not here"})`);
  await leave();
  await at("g35", "gl-lamproom", 6, 8);
  m = await stepOn(6, 5, "ArrowUp"); // the council zone that sails for Tidewhistle at g36
  if (m !== "gl-lamproom") fail(`g35: the lamp room sent Lee to ${m}`); else ok("g35: the lamp room council doesn't sail early");

  // ---- g63: Sunmarch is open, Frostmoor is not; g64 opens it ----
  await at("g63", "gl-lighthouse", 14, 12, { "hq.dock1": true, "chair.nan": true });
  opts = await talk("hq-b-dock");
  if (opts?.includes("Sail to Frostmoor")) fail("g63: Ami's boat offers Frostmoor"); else ok("g63: no boat to Frostmoor yet");
  await leave();
  await at("g63", "gl-sunmarch", 2, 10);
  m = await stepOn(31, 10, "ArrowRight"); // the pass to Frostmoor (the story's, at g62)
  if (m === "gl-frostmoor") fail("g63: the Sunmarch pass reached Frostmoor"); else ok("g63: the Sunmarch pass is shut");
  await at("g64", "gl-lighthouse", 14, 12, { "hq.dock1": true, "chair.nan": true });
  opts = await talk("hq-b-dock");
  if (!opts?.includes("Sail to Frostmoor")) fail("g64: Ami's boat doesn't offer Frostmoor"); else { await pick("Sail to Frostmoor"); m = (await ex()).map; if (m !== "gl-frostmoor") fail(`g64: sailing to Frostmoor went to ${m}`); else ok("g64: Ami's boat sails to Frostmoor (open)"); }
  await page.screenshot({ path: "test-results/travel-frostmoor.png" });
  if (errs.length) fail(`page errors: ${errs.join(" | ")}`);
} finally { await b.close(); server.close(); }
