// Plays a medium town in a real browser with real key presses (build it first; DIST=<folder> plays that build).
//   CITY=higglebridge PART=walk    in from the old map, round every district past every person and find, and home again
//                     PART=rooms   in and out of every house with a room, talking to everybody inside
//                     PART=<quest> plays that quest from the first word to the reward, walking all the way
// Each part takes about a minute, so they can run side by side. No PART runs the lot. SHOTS=1 also photographs each stop at TV size.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url));
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
let failed = false; const fail = (m) => { console.error("FAIL:", m); failed = true; process.exitCode = 1; }, ok = (m) => console.log("ok:", m);
mkdirSync("test-results", { recursive: true });
const TOWNS = {
  higglebridge: { stage: "g31", from: ["gl-brookside", 5, 8], quests: {
    hgpumpkin: ["marrable", "I'll find out", ["q-hgpumpkin-1-find", "twin1", "angler", ["q-hgpumpkin-3-find", "Nobody. She rolled down the hill and floated away!"], "q-hgpumpkin-4-find"]],
    hgswap: ["tuppence", "I'll try", ["bargee", "goatherd", "bridge", "scrap", ["q-hgswap-5-find", "Move the weight up, so it's shorter"]]] } },
  tidewhistle: { stage: "g50", from: ["gl-tidewhistle", 16, 14], quests: {
    twbells: ["tuner", "I'll find them", [["q-twbells-1a-find", "Give her a puzzle she'll like more"], "boats", "potter", ["q-twbells-2-find", "The great big one"], "belllow", "bellhigh", "bellmid"]],
    twpost: ["limpet", "I'll help", [["fiddle", "The long thin one that goes PING"], ["cook", "The square one that smells of onions"], ["purl", "The round one that's snoring"], ["q-twpost-2-find", "Limpet!"]]] } },
};
const ID = process.env.CITY ?? "higglebridge", T = TOWNS[ID], PART = process.env.PART, meta = JSON.parse(await readFile(fileURLToPath(new URL(`../../data/godlee/cities/${ID}.json`, import.meta.url)), "utf8"));
const want = (p) => !PART || PART === p;
const SMALL = { width: 640, height: 360 }, TV = { width: 1920, height: 1080 };
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { ...SMALL } }); const errs = []; page.on("pageerror", (e) => errs.push(e.message)); page.setDefaultTimeout(60000);
  if (process.env.SLOW) await (await page.context().newCDPSession(page)).send("Emulation.setCPUThrottlingRate", { rate: Number(process.env.SLOW) }); // SLOW=6 plays it about as slowly as GitHub's machines do
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);
  const press = async (k, ms = 120) => { await page.keyboard.press(k, { delay: k.startsWith("Arrow") ? 70 : 0 }); await page.waitForTimeout(ms); };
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
    for (let tries = 0; tries < 24; tries++) {
      const p = await route(x, y, beside); if (!p) { fail(`${map}: no way to ${x},${y}`); return false; }
      if (p.length === 1) return true;
      // Lee can stop a few pixels off a tile's middle and catch on somebody standing beside the way: tap back to the middle first, and walk after a run has failed
      for (let n = 0; n < 12; n++) { const [ox, oy] = await page.evaluate(() => { const s = window.__lull.scene(), p = s.player, [x, y] = s.feetTile(); return [p.x - (x * 16 + 2), p.y - (y * 16 - 2)]; }); const nudge = Math.abs(ox) > 2.5 ? (ox > 0 ? "ArrowLeft" : "ArrowRight") : Math.abs(oy) > 2.5 ? (oy > 0 ? "ArrowUp" : "ArrowDown") : ""; if (!nudge) break; await page.keyboard.press(nudge, { delay: 25 }); await page.waitForTimeout(30); if ((await ex()).map !== map) return true; }
      let i = 0; if (tries % 3 === 0) await page.keyboard.down("Shift");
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
    await press(at[0] > fx ? "ArrowRight" : at[0] < fx ? "ArrowLeft" : at[1] > fy ? "ArrowDown" : "ArrowUp", 150); for (let k = 0; k < 4; k++) { await press("Enter", 300); const d = await ex(); if (d.dialog || d.choosing || d.busy || d.joining) break; } return read(); // (a slow machine can miss a tap)
  };

  const start = async () => { await page.evaluate(([stage, [m, x, y]]) => { const l = window.__lull, g = l.game; for (const k of Object.keys(g.flags)) delete g.flags[k]; Object.assign(g.flags, { opened: true, stage, glKind: true, glBellRung: true, glBallast: true, "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1 }); l.goto(m, x, y); g.scenes.top.changed(); }, [T.stage, T.from]); await page.waitForTimeout(500); await read(); await painted(); };
  /** The doors and gates to walk through to get from this map to another, the fewest first. */
  const way = (to) => page.evaluate(([to, stage]) => {
    const s = window.__lull.scene(), at = s.map.file.id, from = new Map([[at, null]]), todo = [at];
    while (todo.length) { const m = todo.shift(); if (m === to) { const p = []; for (let k = to; from.get(k); k = from.get(k)[0]) p.unshift([...from.get(k), k]); return p; }
      for (const st of s.story.steps) { const g = st.map === m && st.do.find((d) => d.goto)?.goto; if (g && !from.has(g.map) && (!st.when?.stage || [st.when.stage].flat().includes(stage))) { from.set(g.map, [m, ...st.at]); todo.push(g.map); } } }
    return null; }, [to, T.stage]);
  const go = async (to) => { const p = await way(to); if (!p) return fail(`no way to ${to}`); for (const [, x, y, m] of p) await through(x, y, m, `on to ${m}`); };
  const home = (id) => page.evaluate((id) => window.__lull.scene().story.actors.find((a) => a.id === id)?.map, id);
  const visit = async (id, answer) => { await go(await home(id)); await shot(id); await talk(id); if (answer) await pick(answer); };

  if (want("walk")) {
    await start(); const t0 = walked;
    for (const m of meta.maps) {
      await go(m); const left = new Set(await page.evaluate(() => window.__lull.scene().shown.map((s) => s.a.id))); let n = 0;
      while (left.size) { let best = null; for (const id of left) { const at = await find(id), p = at && await route(at[0], at[1], true); if (p && (!best || p.length < best.n)) best = { id, at, n: p.length }; }
        if (!best) { fail(`${m}: can't reach ${[...left]}`); break; } left.delete(best.id); if (await walk(best.at[0], best.at[1], true)) n++; if (n % 6 === 3) await shot(`${m}-${n}`); }
      ok(`${m}: walked up to all ${n} people and things`);
    }
    await go(T.from[0]); ok(`home again: ${Math.round(walked - t0)} s of running`);
  }
  if (want("rooms")) { await start(); for (const r of meta.rooms) { await go(r); await shot(r); for (const id of await page.evaluate(() => window.__lull.scene().shown.map((s) => s.a.id))) { const d = await talk(id); if (d.choosing) { await pick((await label()).at(-1)); } } const out = await page.evaluate((r) => window.__lull.scene().story.steps.find((s) => s.map === r && s.do[0]?.goto).do[0].goto.map, r); await go(out); } ok(`in and out of ${meta.rooms.length} rooms`); }
  for (const [q, [giver, yes, stops]] of Object.entries(T.quests)) if (want(q)) {
    await start(); const t0 = walked, who = `${ID}-${giver}`; await visit(who, yes); if (!(await flags())[`quest.${q}.1`]) fail(`${q} didn't start`);
    let k = 0; for (const s of stops) { const [id, answer] = [s].flat(), n = JSON.stringify(await flags()); await visit(id.startsWith("q-") ? id : `${ID}-${id}`, answer); k++; if (JSON.stringify(await flags()) === n) fail(`${q}: ${id} changed nothing`); else ok(`${q}: stop ${k}, ${id}`); }
    await visit(who); const f = await flags(); if (!f[`quest.${q}.end`]) fail(`${q} didn't end`); else ok(`QUEST DONE: ${q}, ${Math.round(walked - t0)} s of running`);
    if (f.stage !== T.stage) fail(`the story moved to ${f.stage}`);
  }
  if (process.env.SHOTS) {
    const tv = await b.newPage({ viewport: TV }); tv.setDefaultTimeout(60000); await tv.goto(page.url()); await tv.waitForFunction(() => window.__lull?.explore); let i = 0;
    for (const [n, m, x, y, f] of views) {
      await tv.evaluate(([m, x, y, f]) => { const s = window.__lull.scene(); Object.assign(window.__lull.game.flags, f); s.runner.queue = []; s.runner.waiting = false; s.dialog.close?.(); s.load(m, x, y, "down"); }, [m, x, y, f]);
      await tv.waitForFunction(() => { const s = window.__lull.scene(); return s.painted?.ready && s.world.renderable; }); await tv.waitForTimeout(500); await tv.screenshot({ path: `test-results/${ID}-${PART ?? "all"}-${String(++i).padStart(2, "0")}-${n}.jpg`, type: "jpeg", quality: 85 });
    }
  }
  if (errs.length) fail(errs.join("\n"));
} finally { await b.close(); server.close(); }
console.log(failed ? `${ID}: FAILED` : `${ID}: passed`);
