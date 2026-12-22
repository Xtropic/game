// Walks one of God Lee's cities or towns in a real browser with real key presses (build it first; DIST=<folder> plays that
// build). CITY=<id> picks the place (cloudspire unless said); its own walk is tests/e2e/city-<id>.mjs, which gets the
// helpers below. PART=<district map id> tours just that district: up to every person and find, and in and out of every room
// (run the districts side by side; each keeps its own log). FULL=1 also walks up to every person and find on each map it tours and says how long that takes.
// WALK=<name> plays city-<name>.mjs instead, for a place with more than one walk.
// Screens to test-results/city-*.jpg.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url));
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
let failed = false; const fail = (m) => { console.error("FAIL:", m); failed = true; process.exitCode = 1; }, ok = (m) => console.log("ok:", m);
mkdirSync("test-results", { recursive: true });
const CITY = process.env.CITY ?? "cloudspire";
const SMALL = { width: 640, height: 360 }, TV = { width: 1920, height: 1080 }; // walked small (a headless browser draws a TV picture about once a second), photographed at TV size: the same nine tiles are in view
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { ...SMALL } }); const errs = []; page.on("pageerror", (e) => errs.push(e.message)); page.setDefaultTimeout(120000);
  if (process.env.SLOW) await (await page.context().newCDPSession(page)).send("Emulation.setCPUThrottlingRate", { rate: Number(process.env.SLOW) }); // SLOW=6 plays it about as slowly as GitHub's machines do
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);
  const press = async (k, ms = 120) => { await page.keyboard.press(k, { delay: 45 }); await page.waitForTimeout(ms); }; // held for a few frames, as a thumb would: a tap shorter than a frame does not turn Lee round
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
    const s = window.__lull.scene(), m = s.map, [fx, fy] = s.feetTile(), id = (a, b) => b * m.width + a, full = new Set(s.shown.filter((q) => !q.a.pickup && !q.a.flee).map((q) => id(q.a.x, q.a.y)));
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
    for (let tries = 0; tries < 40; tries++) {
      const p = await route(x, y, beside); if (!p) { fail(`${map}: no way to ${x},${y}`); return false; }
      if (p.length === 1) return true;
      // Lee can stop a few pixels off a tile's middle and catch on somebody standing beside the way: tap back to the middle first, and walk after a run has failed
      for (let n = 0; n < 12; n++) { const [ox, oy] = await page.evaluate(() => { const s = window.__lull.scene(), p = s.player, [x, y] = s.feetTile(); return [p.x - (x * 16 + 2), p.y - (y * 16 - 2)]; }); const nudge = Math.abs(ox) > 2.5 ? (ox > 0 ? "ArrowLeft" : "ArrowRight") : Math.abs(oy) > 2.5 ? (oy > 0 ? "ArrowUp" : "ArrowDown") : ""; if (!nudge) break; await page.keyboard.press(nudge, { delay: 25 }); await page.waitForTimeout(30); if ((await ex()).map !== map) return true; }
      let i = 0; if (tries % 3 === 0) await page.keyboard.down("Shift");
      while (i < p.length - 1) {
        const dx = p[i + 1][0] - p[i][0], dy = p[i + 1][1] - p[i][1]; let j = i + 1; while (j + 1 < p.length && p[j + 1][0] - p[j][0] === dx && p[j + 1][1] - p[j][1] === dy) j++;
        const k = dx > 0 ? "ArrowRight" : dx < 0 ? "ArrowLeft" : dy > 0 ? "ArrowDown" : "ArrowUp"; walked += (j - i) / RUN; await page.keyboard.down(k);
        const there = await page.waitForFunction(([m, x, y, dx, dy]) => { const s = window.__lull.scene(), p = s.player; if (s.map.file.id !== m || s.runner.busy) return "gone"; const ox = p.x - (x * 16 + 2), oy = p.y - (y * 16 - 2); return (dx ? ox * dx : oy * dy) >= -2 ? "there" : false; }, [map, p[j][0], p[j][1], dx, dy], { polling: "raf", timeout: 6000 + (j - i) * 3000 }).then((h) => h.jsonValue()).catch(() => "stuck");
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
    const way = at[0] > fx ? "right" : at[0] < fx ? "left" : at[1] > fy ? "down" : "up", k = `Arrow${way[0].toUpperCase()}${way.slice(1)}`;
    await page.keyboard.down(k); await page.waitForFunction((w) => window.__lull.explore().facing === w, way, { polling: "raf", timeout: 8000 }).catch(() => fail(`Lee won't turn ${way} to ${id}`)); await page.keyboard.up(k); await page.waitForTimeout(100); // held till he turns: on a slow machine a tap can fall between two frames
    for (let i = 0; i < 3; i++) { await press("Enter", 100); if (await page.waitForFunction(() => { const s = window.__lull.scene(); return !s.dialog || s.dialog.open || s.runner.busy; }, null, { timeout: 2500 }).then(() => true).catch(() => false)) break; } // a busy machine can miss a press
    await page.waitForTimeout(150); return read();
  };
  /** Runs after someone who runs away (Actor.flee) until Lee catches them and they talk; then reads on. The way is worked
   *  out afresh and the keys changed on every frame the game draws: steered from out here, a slow machine's Lee is always
   *  running to where they were a second ago, and never catches anybody. */
  const chase = async (id) => {
    const t0 = Date.now();
    const caught = await page.evaluate((id) => new Promise((done) => {
      const CODES = { up: "ArrowUp", down: "ArrowDown", left: "ArrowLeft", right: "ArrowRight" }, key = (type, code) => window.dispatchEvent(new KeyboardEvent(type, { code, key: code, bubbles: true }));
      const end = performance.now() + 240000; let k = "", still = 0, last = "", aside = 0;
      const hold = (way) => { if (way === k) return; if (k) key("keyup", CODES[k]); k = way; if (k) key("keydown", CODES[k]); };
      const stop = (how) => { hold(""); key("keyup", "ShiftLeft"); done(how); };
      const wayTo = (s, x, y) => {
        const m = s.map, [fx, fy] = s.feetTile(), n = (a, b) => b * m.width + a, full = new Set(s.shown.filter((q) => !q.a.pickup && !q.a.flee).map((q) => n(q.a.x, q.a.y))), from = new Map([[n(fx, fy), -1]]), todo = [[fx, fy]];
        for (const [a, b] of todo) {
          if (a === x && b === y) { const p = []; for (let i = n(a, b); i !== -1; i = from.get(i)) p.unshift([i % m.width, Math.floor(i / m.width)]); return p; }
          for (const [dx, dy] of [[0, 1], [1, 0], [0, -1], [-1, 0]]) { const c = a + dx, d = b + dy; if (from.has(n(c, d)) || m.solidAt(c, d) || full.has(n(c, d)) || ["door", "exit"].includes(m.kindAt(c, d))) continue; from.set(n(c, d), n(a, b)); todo.push([c, d]); }
        }
        return null;
      };
      key("keydown", "ShiftLeft");
      const f = () => {
        const s = window.__lull.scene(), a = s.shown.find((q) => q.a.id === id)?.a;
        if (s.runner.busy || s.dialog.open) return stop("caught"); if (!a) return stop("gone"); if (performance.now() > end) return stop("too quick for him");
        const [fx, fy] = s.feetTile(), ox = s.player.x - fx * 16 - 2, oy = s.player.y - fy * 16 + 2, px = s.player.x - a.x * 16 - 2, py = s.player.y - a.y * 16 + 2, p = wayTo(s, Math.round(a.x), Math.round(a.y));
        let want = p?.length > 1 ? (p[1][0] > fx ? "right" : p[1][0] < fx ? "left" : p[1][1] > fy ? "down" : "up") : Math.abs(px) > Math.abs(py) ? (px > 0 ? "left" : "right") : py > 0 ? "up" : "down";
        if (p?.length > 1) { if (/left|right/.test(want) && Math.abs(oy) > 2) want = oy > 0 ? "up" : "down"; else if (/up|down/.test(want) && Math.abs(ox) > 2) want = ox > 0 ? "left" : "right"; } // squarely round corners
        const here = `${s.player.x},${s.player.y}`; still = here === last ? still + 1 : 0; last = here;
        if (still > 12) { aside = 8; still = 0; } if (aside > 0) { aside--; want = ["up", "right", "down", "left"][Math.floor(performance.now() / 700) % 4]; } // up against somebody: step aside
        hold(want); requestAnimationFrame(f);
      }; requestAnimationFrame(f);
    }), id);
    if (caught !== "too quick for him") ok(`${id} ${caught} after ${Math.round((Date.now() - t0) / 1000)} s`); else fail(`${id}: ${caught}, after ${Math.round((Date.now() - t0) / 1000)} s`);
    return read();
  };
  const door = (map, room) => page.evaluate(([map, room]) => window.__lull.scene().story.steps.find((s) => s.map === map && s.do[0]?.goto?.map === room).at, [map, room]);
  const house = async (id, act) => {
    const map = (await ex()).map, room = `gl-in-${CITY}-${id}`, d = await door(map, room); await through(d[0], d[1], room, `into ${id}`); await shot(`in-${id}`); if (act) await act();
    const e = await door(room, map); await through(e[0], e[1], map, `out of ${id}`);
  };
  const tour = async (name) => { // up to every person and thing on this map, the nearest first
    if (!process.env.FULL && !process.env.PART) return; const t0 = walked, left = new Set(await page.evaluate(() => window.__lull.scene().shown.map((s) => s.a.id))); let n = 0;
    while (left.size) {
      let best = null; for (const id of left) { const at = await find(id); const p = at && await route(at[0], at[1], true); if (p && (!best || p.length < best.n)) best = { id, at, n: p.length }; }
      if (!best) { fail(`${name}: can't reach ${[...left]}`); break; } left.delete(best.id); if (await walk(best.at[0], best.at[1], true)) n++; if (n % 9 === 5) await shot(`${name}-tour${n}`);
    }
    ok(`${name}: walked up to all ${n} people and things in ${Math.round(walked - t0)} s at a run`);
  };

  const part = async (map) => { // one district on its own, everyone walked up to and every room gone into
    await page.evaluate(([map, stage]) => { const l = window.__lull, g = l.game, sp = l.scene().maps[map].entities.find((e) => e.kind === "spawn"); Object.assign(g.flags, { opened: true, stage, glKind: true, "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1 }); l.goto(map, sp.x, sp.y); g.scenes.top.changed(); }, [map, process.env.STAGE ?? "g23"]);
    await page.waitForTimeout(800); await read(); await painted(); await shot(`${map}-in`); await tour(map);
    const rooms = await page.evaluate(([map, pre]) => window.__lull.scene().story.steps.filter((s) => s.map === map && s.do[0]?.goto?.map.startsWith(pre)).map((s) => s.do[0].goto.map.slice(pre.length)), [map, `gl-in-${CITY}-`]);
    for (const r of new Set(rooms)) await house(r, () => tour(`in-${r}`));
  };
  if (process.env.PART) await part(process.env.PART);
  else await (await import(`./city-${process.env.WALK ?? CITY}.mjs`)).default({ page, press, ex, flags, shot, read, pick, painted, walk, through, find, talk, chase, house, tour, ok, fail });
  // the photographs: a TV-sized page, stood where Lee was each time
  const tv = await b.newPage({ viewport: TV }); tv.setDefaultTimeout(120000); await tv.goto(page.url()); await tv.waitForFunction(() => window.__lull?.explore);
  for (const [n, m, x, y, f] of views) {
    await tv.evaluate(([m, x, y, f]) => { const s = window.__lull.scene(); Object.assign(window.__lull.game.flags, f); s.runner.queue = []; s.runner.waiting = false; s.dialog.close?.(); s.load(m, x, y, "down"); }, [m, x, y, f]);
    if (!(await tv.waitForFunction(() => { const s = window.__lull.scene(); return s.painted?.ready && s.world.renderable; }).catch(() => null))) { console.log(`  no photograph of ${n}: this machine was too slow`); continue; } await tv.waitForTimeout(700); await tv.screenshot({ path: `test-results/city-${n}.jpg`, type: "jpeg", quality: 85 });
  }
  console.log(`  walked for ${Math.floor(walked / 60)} min ${Math.round(walked % 60)} s at a run (${Math.round(walked * 104 / 60 / 60 * 10) / 10} min at walking pace), not counting any talking`);
  if (errs.length) fail(errs.join("\n"));
} finally { await b.close(); server.close(); }
console.log(failed ? "city: FAILED" : "city: passed");
