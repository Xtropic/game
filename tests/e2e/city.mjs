// Walks Cloudspire, God Lee's first city, in a real browser with real key presses (build it first; DIST=<folder> plays
// that build). Lee starts in the old square, takes the new stair down to the Market Steps, goes through the Weavers'
// Quarter, the Undercliff and Cloud Docks and Monastery Heights, talks to people, goes in and out of houses, finishes
// the lost-yak quest and the hat-thief quest, and walks home. FULL=1 also walks up to every person and every find in
// every district and says how long that takes. Screens to test-results/city-*.jpg.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url));
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
let failed = false; const fail = (m) => { console.error("FAIL:", m); failed = true; process.exitCode = 1; }, ok = (m) => console.log("ok:", m);
mkdirSync("test-results", { recursive: true });
const CS = "gl-cloudspire", MK = "gl-cs-market", WV = "gl-cs-weavers", HT = "gl-cs-heights", DK = "gl-cs-docks";
const SMALL = { width: 640, height: 360 }, TV = { width: 1920, height: 1080 }; // walked small (a headless browser draws a TV picture about once a second), photographed at TV size: the same nine tiles are in view
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { ...SMALL } }); const errs = []; page.on("pageerror", (e) => errs.push(e.message)); page.setDefaultTimeout(120000);
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);
  const press = async (k, ms = 120) => { await page.keyboard.press(k); await page.waitForTimeout(ms); };
  const ex = () => page.evaluate(() => window.__lull.explore());
  const flags = () => page.evaluate(() => ({ ...window.__lull.game.flags }));
  const views = []; const shot = async (n) => { const d = await ex(); views.push([n, d.map, d.x, d.y, await flags()]); }; // photographed at the end, on a TV-sized page
  const label = () => page.evaluate(() => (window.__lull.scene().dialog.options ?? []).map((o) => o.label));
  /** Reads on until Lee is free to walk or has a choice to make. */
  const read = async () => { for (let i = 0; i < 160; i++) { const d = await ex(); if (d.choosing) return d; if (d.dialog || d.joining) { await press("Enter"); continue; } if (d.fading || d.busy) { await page.waitForTimeout(150); continue; } return d; } return ex(); };
  /** Picks an answer by its label with the arrow keys. */
  const pick = async (want) => { const l = await label(), i = l.indexOf(want); if (i < 0) { fail(`no "${want}" in ${JSON.stringify(l)}`); return read(); } for (let k = 0; k < i; k++) await press("ArrowDown"); await press("Enter", 250); return read(); };
  const painted = async () => { await page.waitForFunction(() => { const s = window.__lull.scene(); return s.painted?.ready && s.world.renderable; }).catch(() => fail("no painting showing")); await page.waitForTimeout(300); };

  /** The way from Lee's feet to a tile (or next to it), round walls and people, as straight runs. */
  const route = (x, y, beside) => page.evaluate(([x, y, beside]) => {
    const s = window.__lull.scene(), m = s.map, [fx, fy] = s.feetTile(), id = (a, b) => b * m.width + a, full = new Set(s.shown.filter((q) => !q.a.pickup).map((q) => id(q.a.x, q.a.y)));
    const goal = new Set((beside ? [[x, y + 1], [x, y - 1], [x + 1, y], [x - 1, y]] : [[x, y]]).filter(([a, b]) => !m.solidAt(a, b) && !full.has(id(a, b)) && !(beside && ["door", "exit"].includes(m.kindAt(a, b)))).map(([a, b]) => id(a, b))), from = new Map([[id(fx, fy), -1]]), todo = [[fx, fy]];
    while (todo.length) {
      const [a, b] = todo.shift();
      if (goal.has(id(a, b))) { const p = []; for (let k = id(a, b); k !== -1; k = from.get(k)) p.unshift([k % m.width, Math.floor(k / m.width)]); return p; }
      for (const [dx, dy] of [[0, 1], [1, 0], [0, -1], [-1, 0]]) { const c = a + dx, d = b + dy; if (from.has(id(c, d)) || m.solidAt(c, d) || full.has(id(c, d)) || (["door", "exit"].includes(m.kindAt(c, d)) && !goal.has(id(c, d)))) continue; from.set(id(c, d), id(a, b)); todo.push([c, d]); }
    }
    return null;
  }, [x, y, beside]);
  let walked = 0; // seconds of walking, by the game's own running speed
  const RUN = 104 / 16;
  /** Walks there with the arrow keys held down (Shift to run). True once there, or once a door or a gate has taken Lee elsewhere. */
  const walk = async (x, y, beside = false) => {
    const map = (await ex()).map;
    for (let tries = 0; tries < 12; tries++) {
      const p = await route(x, y, beside); if (!p) { fail(`${map}: no way to ${x},${y}`); return false; }
      if (p.length === 1) return true;
      let i = 0; await page.keyboard.down("Shift");
      while (i < p.length - 1) {
        const dx = p[i + 1][0] - p[i][0], dy = p[i + 1][1] - p[i][1]; let j = i + 1; while (j + 1 < p.length && p[j + 1][0] - p[j][0] === dx && p[j + 1][1] - p[j][1] === dy) j++;
        const k = dx > 0 ? "ArrowRight" : dx < 0 ? "ArrowLeft" : dy > 0 ? "ArrowDown" : "ArrowUp"; walked += (j - i) / RUN; await page.keyboard.down(k);
        const there = await page.waitForFunction(([m, x, y, dx, dy]) => { const s = window.__lull.scene(), p = s.player; if (s.map.file.id !== m || s.runner.busy) return "gone"; const ox = p.x - (x * 16 + 2), oy = p.y - (y * 16 - 2); return (dx ? ox * dx : oy * dy) >= -2 ? "there" : false; }, [map, p[j][0], p[j][1], dx, dy], { polling: "raf", timeout: 4000 + (j - i) * 1500 }).then((h) => h.jsonValue()).catch(() => "stuck");
        await page.keyboard.up(k); if (there === "stuck") break; if (there === "gone") { await page.keyboard.up("Shift"); await page.waitForTimeout(500); return (await read()).map !== map || !!(await read()); } i = j;
      }
      await page.keyboard.up("Shift"); const at = await page.evaluate(() => window.__lull.scene().feetTile()); if (at[0] === p.at(-1)[0] && at[1] === p.at(-1)[1]) return true;
    }
    fail(`${map}: never got to ${x},${y}`); return false;
  };
  /** Goes through a gate or door and says where Lee ends up. */
  const through = async (x, y, to, name) => { await walk(x, y); for (let i = 0; i < 40 && (await ex()).map !== to; i++) await page.waitForTimeout(150); const d = await read(); if (d.map !== to) fail(`${name}: Lee is at ${d.map}, not ${to}`); else ok(name); await painted(); };
  const find = (id) => page.evaluate((id) => { const a = window.__lull.scene().shown.find((s) => s.a.id === id)?.a; return a && [a.x, a.y]; }, id);
  /** Walks up to someone, turns to face them and talks. */
  const talk = async (id) => {
    const at = await find(id); if (!at) { fail(`${id} isn't here (${(await ex()).map})`); return read(); }
    if (!(await walk(at[0], at[1], true))) return read(); const [fx, fy] = await page.evaluate(() => window.__lull.scene().feetTile());
    await press(at[0] > fx ? "ArrowRight" : at[0] < fx ? "ArrowLeft" : at[1] > fy ? "ArrowDown" : "ArrowUp", 150); await press("Enter", 300); return read();
  };
  const door = (map, room) => page.evaluate(([map, room]) => window.__lull.scene().story.steps.find((s) => s.map === map && s.do[0]?.goto?.map === room).at, [map, room]);
  const house = async (id, act) => {
    const map = (await ex()).map, room = `gl-in-cloudspire-${id}`, d = await door(map, room); await through(d[0], d[1], room, `into ${id}`); await shot(`in-${id}`); if (act) await act();
    const e = await door(room, map); await through(e[0], e[1], map, `out of ${id}`);
  };
  const tour = async (name) => { // up to every person and thing on this map, the nearest first
    if (!process.env.FULL) return; const t0 = walked, left = new Set(await page.evaluate(() => window.__lull.scene().shown.map((s) => s.a.id))); let n = 0;
    while (left.size) {
      let best = null; for (const id of left) { const at = await find(id); const p = at && await route(at[0], at[1], true); if (p && (!best || p.length < best.n)) best = { id, at, n: p.length }; }
      if (!best) { fail(`${name}: can't reach ${[...left]}`); break; } left.delete(best.id); if (await walk(best.at[0], best.at[1], true)) n++; if (n % 9 === 5) await shot(`${name}-tour${n}`);
    }
    ok(`${name}: walked up to all ${n} people and things in ${Math.round(walked - t0)} s at a run`);
  };

  // ---- Lee is new in Cloudspire (Part 2, g23), in the middle of the old square ----
  await page.evaluate((CS) => { const l = window.__lull, g = l.game; Object.assign(g.flags, { opened: true, stage: "g23", glKind: true, "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1 }); l.goto(CS, 16, 14); g.scenes.top.changed(); }, CS);
  await page.waitForTimeout(800); await read(); await painted();
  if (!/Wren/.test(await page.evaluate(() => window.__lull.scene().objective.text))) fail("the story's own objective is gone"); else ok("the story's next step still shows");
  await walk(18, 18); await shot("1-gate"); await through(26, 22, MK, "down the new stair to the Market Steps"); await shot("2-market");
  let d = await talk("cloudspire-warden"); await house("teahouse", async () => { await talk("cloudspire-teakeep"); });
  // the thief of hats
  await talk("cloudspire-choden"); await pick("I'll catch it!"); await tour("market");
  await talk("q-csthief-1-find"); await shot("3-thief"); if (!(await flags())["quest.csthief.2"]) fail("the monkey didn't run"); else ok("the monkey is off over the roofs");
  // the lost yak
  await talk("cloudspire-pem"); await pick("I'll find her"); await talk("cloudspire-chimi"); if (!(await flags())["quest.csyak.2"]) fail("Chimi said nothing about the yak"); else ok("a clue from the tea stall");
  await talk("cloudspire-find-backlane"); if (!(await flags())["found.cloudspire.backlane"]) fail("the chest in the lane didn't open"); else ok("a chest in the back lane");
  await walk(22, 24); await shot("4-market-low"); await through(21, 33, WV, "down to the Weavers' Quarter"); await shot("5-weavers");
  d = await talk("cloudspire-wash"); if (!(await flags())["quest.csyak.3"]) fail("no clue from the washerwoman"); else ok("a clue from the washing");
  d = await talk("q-csthief-2-find"); await pick("Sit down, yawn, and look at something else"); if (!(await flags())["quest.csthief.3"]) fail("the monkey wasn't fooled"); else ok("the monkey took the biscuit");
  await walk(30, 19); await shot("6-dyeyard"); await tour("weavers"); await house("looms", async () => { await talk("cloudspire-singer"); });
  await through(47, 26, DK, "over the rope bridge to the Undercliff"); await shot("7-undercliff"); await house("tinker"); await walk(25, 19); await shot("8-cave");
  await walk(38, 19); await walk(38, 14); await shot("9-docks"); await talk("q-csthief-3-find"); if (!(await flags())["quest.csthief.4"]) fail("the monkey kept the hat"); else ok("an apricot for a hat"); await shot("10-piers"); await tour("docks");
  await through(0, 13, MK, "along the ledge to the market"); await talk("cloudspire-choden"); let f = await flags(); if (!f["quest.csthief.end"] || !f["hat.cs-fox"]) fail("the hat quest didn't end"); else ok("QUEST DONE: the thief of hats");
  await through(44, 0, HT, "up the pilgrim stair to Monastery Heights"); await shot("11-heights"); await walk(23, 16); await shot("12-monastery");
  await house("greathall", async () => { await talk("q-csyak-3-find"); await shot("13-yak"); }); await house("library"); await tour("heights");
  for (const w of ["wheel1", "wheel2", "wheel3"]) await talk(`cloudspire-${w}`); if (!(await flags())["city.wheels.done"]) fail("the three wheels did nothing"); else ok("PUZZLE DONE: the three old wheels"); await shot("14-garden");
  await through(45, 33, MK, "down the pilgrim stair"); await talk("cloudspire-pem"); f = await flags(); if (!f["quest.csyak.end"]) fail("the yak quest didn't end"); else ok("QUEST DONE: has anyone seen Dumpling?");
  // home by the piers, and round by the Terraces and the Kite Meadow
  await through(47, 29, DK, "the east gate to the docks"); await through(0, 8, CS, "the pier back to the old town");
  await through(30, 6, "gl-terraces", "the rope bridge to the Terraces"); await shot("15-terraces"); await through(7, 0, HT, "the Terraces' stair up to the monastery"); await through(0, 20, "gl-kitemeadow", "along the ridge to the Kite Meadow"); await shot("16-kitemeadow");
  await through(15, 19, CS, "down the cliff stair to the old town"); await walk(16, 14); ok("home in the old square");
  const tv = await b.newPage({ viewport: TV }); tv.setDefaultTimeout(120000); await tv.goto(page.url()); await tv.waitForFunction(() => window.__lull?.explore);
  for (const [n, m, x, y, f] of views) {
    await tv.evaluate(([m, x, y, f]) => { const s = window.__lull.scene(); Object.assign(window.__lull.game.flags, f); s.runner.queue = []; s.runner.waiting = false; s.dialog.close?.(); s.load(m, x, y, "down"); }, [m, x, y, f]);
    await tv.waitForFunction(() => { const s = window.__lull.scene(); return s.painted?.ready && s.world.renderable; }); await tv.waitForTimeout(700); await tv.screenshot({ path: `test-results/city-${n}.jpg`, type: "jpeg", quality: 85 });
  }
  const st = (await ex()).stage; if (st !== "g23") fail(`the story moved to ${st}`); else ok("the story hasn't moved");
  console.log(`  walked for ${Math.floor(walked / 60)} min ${Math.round(walked % 60)} s at a run (${Math.round(walked * 104 / 60 / 60 * 10) / 10} min at walking pace), not counting any talking`);
  if (errs.length) fail(errs.join("\n"));
} finally { await b.close(); server.close(); }
console.log(failed ? "city: FAILED" : "city: passed");
