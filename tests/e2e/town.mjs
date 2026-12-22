// Plays God Lee's medium towns in a real browser with real key presses (build it first; DIST=<folder> plays that build).
//   node tests/e2e/town.mjs [emberglen|frostmoor ...] [part ...]      no names: every town below, every part
// Parts: quests (every quest to its end, going the way Lee would, through the gates and doors), rooms (into and out of every
// house), people (up to everyone and everything out of doors, talking to each), ways (every gate, both ways), photos (every
// screenful of every district and room as the TV shows it, to test-results/town-<id>-*.jpg). They're cut into small jobs, four at a
// time, and the game's clock runs SPEED times fast (16), so it takes about a minute. The keys are still really pressed.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync, readFileSync, existsSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const at = (p) => fileURLToPath(new URL("../../" + p, import.meta.url)), json = (p) => JSON.parse(readFileSync(at(p), "utf8"));
const root = process.env.DIST ? resolve(process.env.DIST) : at("dist-godlee/");
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
mkdirSync("test-results", { recursive: true });
// where Lee starts, and the story's flags when he can first be there with the council formed
const TOWNS = { emberglen: { map: "gl-emberglen", at: [16, 16], stage: "g51" }, frostmoor: { map: "gl-frostmoor", at: [13, 13], stage: "g64" } };
const PARTS = ["quests", "rooms", "people", "ways", "photos"], args = process.argv.slice(2);
const towns = Object.keys(TOWNS).filter((t) => existsSync(at(`data/godlee/cities/${t}.json`)) && (!args.some((a) => TOWNS[a]) || args.includes(t))), parts = PARTS.filter((p) => !args.some((a) => PARTS.includes(a)) || args.includes(p));
const story = json("data/godlee/story.json"); let failed = 0;
const gotoOf = (s) => s.do.find((d) => d.goto)?.goto;
const b = await chromium.launch();

/** Runs in the page before the game: several of the game's frames for each real one. */
const fast = (speed) => { let now = 0, waiting = [], n = 0; const raf = window.requestAnimationFrame.bind(window); let blind = false;
  for (const C of [window.WebGL2RenderingContext, window.WebGLRenderingContext]) for (const f of ["drawElements", "drawArrays", "drawElementsInstanced", "drawArraysInstanced", "clear"]) { const old = C?.prototype[f]; if (old) C.prototype[f] = function (...a) { if (!blind) old.apply(this, a); }; } // only the last frame of each lot is drawn performance.now = () => now;
  window.requestAnimationFrame = (f) => { waiting.push([++n, f]); return n; }; window.cancelAnimationFrame = (k) => { waiting = waiting.filter((w) => w[0] !== k); };
  const tick = () => { for (let i = 0; i < speed; i++) { now += 1000 / 60; blind = i < speed - 1; window.__each?.(); const go = waiting; waiting = []; for (const [, f] of go) f(now); } raf(tick); }; raf(tick);
  const held = new Set(), key = (type, code) => window.dispatchEvent(new KeyboardEvent(type, { code, key: code, bubbles: true })), up = () => { for (const k of held) key("keyup", k); held.clear(); }, hold = (...ks) => { for (const k of held) if (!ks.includes(k)) { key("keyup", k); held.delete(k); } for (const k of ks) if (!held.has(k)) { key("keydown", k); held.add(k); } };
  /** Holds the arrow keys (and Shift, to run) along a way of tiles, letting go exactly on each corner. */
  window.__walk = (way) => new Promise((done) => { let i = 1, n = 0, idle = 0, was = ""; const map = window.__lull.scene().map.file.id; const end = (r) => { window.__each = undefined; up(); done(r); };
    window.__each = () => { const s = window.__lull.scene(), p = s.player; if (!s.map || s.map.file.id !== map || s.runner.busy) return end("gone"); if (++n > 6000) return end("slow");
      const at = `${p.x},${p.y}`; idle = at === was ? idle + 1 : 0; was = at; if (idle > 40) return end("stuck");
      while (i < way.length) { const dx = way[i][0] * 16 + 2 - p.x, dy = way[i][1] * 16 - 2 - p.y; if (Math.abs(dx) <= 1.8 && Math.abs(dy) <= 1.8) { i++; continue; } return Math.abs(dx) > 1.8 && (Math.abs(dy) <= 1.8 || Math.abs(dx) < Math.abs(dy)) ? hold("ShiftLeft", dx > 0 ? "ArrowRight" : "ArrowLeft") : hold("ShiftLeft", dy > 0 ? "ArrowDown" : "ArrowUp"); } end("there"); }; });
  /** Presses Enter through the talking until Lee is free, or has a choice to make. */
  window.__read = () => new Promise((done) => { let n = 0, free = 0; window.__each = () => { const d = window.__lull.explore(); n++; if (d.choosing) { window.__each = undefined; up(); key("keyup", "Enter"); return done(d); } free = d.dialog || d.joining || d.fading || d.busy ? 0 : free + 1; if (free > 6 || n > 6000) { window.__each = undefined; up(); return done(n > 6000 ? { ...d, endless: true } : d); } if ((d.dialog || d.joining) && n % 6 === 0) key("keydown", "Enter"); if (n % 6 === 3) key("keyup", "Enter"); }; });
  window.__tap = (code) => new Promise((done) => { let n = 0; window.__each = () => { if (++n === 1) key("keydown", code); if (n === 4) key("keyup", code); if (n === 9) { window.__each = undefined; done(); } }; }); };

async function play(id, part, only) {
  const c = json(`data/godlee/cities/${id}.json`), T = TOWNS[id], tag = `${id}/${part}${only !== undefined ? " " + only : ""}`, mine = [...c.from, ...c.maps, ...c.rooms];
  const fail = (m) => { console.error(`FAIL ${tag}: ${m}`); failed++; }, ok = (m) => console.log(`ok ${tag}: ${m}`);
  const page = await (await b.newContext({ viewport: part === "photos" ? { width: 1280, height: 720 } : { width: 320, height: 180 } })).newPage(); if (part !== "photos") await page.addInitScript(fast, Number(process.env.SPEED ?? 16)); page.on("pageerror", (e) => fail("page error: " + e.message)); page.setDefaultTimeout(60000);
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.waitForFunction(() => window.__lull?.explore, null, { timeout: 90000 }); // four games start at once here: a slow machine took over 20 s (one on its own takes about 3)
  const press = (k) => page.evaluate((k) => window.__tap(k), k);
  const ex = () => page.evaluate(() => window.__lull.explore()), flags = () => page.evaluate(() => ({ ...window.__lull.game.flags }));
  const read = async () => { const d = await page.evaluate(() => window.__read()); if (d.endless) fail("the talking never ends"); return d; };
  const labels = () => page.evaluate(() => (window.__lull.scene().dialog.options ?? []).map((o) => o.label));
  const pick = async (i) => { for (let k = 0; k < i; k++) await press("ArrowDown"); await press("Enter"); return read(); };
  await page.evaluate(([m, x, y, stage, met]) => { const l = window.__lull, g = l.game; Object.assign(g.flags, { opened: true, stage, glKind: true, "chair.nan": true, ...(met ? { glOyun: true } : {}), "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1 }); l.goto(m, x, y); g.scenes.top.changed(); }, [T.map, ...T.at, T.stage, id === "frostmoor" && part !== "photos"]);
  await page.waitForTimeout(700); if (part !== "photos") await read(); else await page.evaluate(() => { const s = window.__lull.scene(); s.runner.queue = []; s.runner.waiting = false; s.dialog.close?.(); });
  const route = (x, y, beside) => page.evaluate(([x, y, beside]) => {
    const s = window.__lull.scene(), m = s.map, [fx, fy] = s.feetTile(), id = (a, b) => b * m.width + a, full = new Set(s.shown.filter((q) => !q.a.pickup).map((q) => id(q.a.x, q.a.y)));
    const goal = new Set((beside ? [[x, y + 1], [x, y - 1], [x + 1, y], [x - 1, y]] : [[x, y]]).filter(([a, b]) => !m.solidAt(a, b) && !full.has(id(a, b)) && !(beside && ["door", "exit"].includes(m.kindAt(a, b)))).map(([a, b]) => id(a, b))), from = new Map([[id(fx, fy), -1]]), todo = [[fx, fy]];
    while (todo.length) {
      const [a, b] = todo.shift(); if (goal.has(id(a, b))) { const p = []; for (let k = id(a, b); k !== -1; k = from.get(k)) p.unshift([k % m.width, Math.floor(k / m.width)]); return p; }
      for (const [dx, dy] of [[0, 1], [1, 0], [0, -1], [-1, 0]]) { const c = a + dx, d = b + dy; if (from.has(id(c, d)) || m.solidAt(c, d) || full.has(id(c, d)) || (["door", "exit"].includes(m.kindAt(c, d)) && !goal.has(id(c, d)))) continue; from.set(id(c, d), id(a, b)); todo.push([c, d]); }
    } return null; }, [x, y, beside]);
  const walk = async (x, y, beside = false) => { const map = (await ex()).map; let how;
    for (let tries = 0; tries < 8; tries++) { const p = await route(x, y, beside); if (!p) { fail(`${map}: no way to ${x},${y}`); return false; } if (p.length === 1) return true; how = await page.evaluate((p) => window.__walk(p), p); if (how === "gone") return true; }
    const f = await page.evaluate(() => window.__lull.scene().feetTile()); if (how === "there" && !(await route(x, y, beside)).slice(1).length) return true; fail(`${map}: ${how} at ${f} on the way to ${x},${y}`); return false; };
  const through = async (x, y, to) => { await walk(x, y); for (let i = 0; i < 60 && (await ex()).map !== to; i++) await page.waitForTimeout(50); const d = await read(); if (d.map !== to) { fail(`${x},${y} led to ${d.map}, not ${to}`); return false; } return true; };
  /** Goes from map to map by the town's own gates and doors, the shortest way. */
  const travel = async (to) => {
    const start = (await ex()).map, from = new Map([[start, null]]), todo = [start];
    while (todo.length) { const m = todo.shift(); if (m === to) break; for (const s of story.steps) { const g = gotoOf(s); if (s.map === m && g && mine.includes(g.map) && !from.has(g.map)) { from.set(g.map, s); todo.push(g.map); } } }
    const legs = []; for (let m = to; from.get(m); m = from.get(m).map) legs.unshift(from.get(m)); if (start !== to && !legs.length) return fail(`no way from ${start} to ${to}`);
    for (const s of legs) if (!(await through(s.at[0], s.at[1], gotoOf(s).map))) return; };
  const find = (id) => page.evaluate((id) => { const a = window.__lull.scene().shown.find((s) => s.a.id === id)?.a; return a && [a.x, a.y]; }, id);
  const talk = async (id) => { const p = await find(id); if (!p) { fail(`${id} isn't at ${(await ex()).map}`); return false; } if (!(await walk(p[0], p[1], true))) return false; const [fx, fy] = await page.evaluate(() => window.__lull.scene().feetTile());
    await press(p[0] > fx ? "ArrowRight" : p[0] < fx ? "ArrowLeft" : p[1] > fy ? "ArrowDown" : "ArrowUp"); await press("Enter"); const d = await ex(); if (!d.dialog && !d.choosing && !d.busy) { fail(`${id} says nothing`); return false; } await read(); return true; };
  /** Says no thank you until the talking is over. */
  const leave = async () => { for (let i = 0; i < 6 && (await ex()).choosing; i++) { const l = await labels(), k = l.findIndex((x) => ["Not now", "Leave them be", "Just chat", "I'm on it"].includes(x)); await pick(k < 0 ? l.length - 1 : k); } };

  if (part === "quests") for (const q of c.quests.filter((q) => q.id === only)) {
    const key = (k) => `quest.${q.id}.${k}`, giver = story.actors.find((a) => a.id === q.giver); await travel(giver.map); await talk(q.giver);
    for (let i = 0; i < 5 && !(await flags())[key(1)]; i++) { const l = await labels(), k = l.findIndex((x) => x !== "Not now" && x !== "Just chat"); await pick(k < 0 ? l.indexOf("Just chat") : k); } if (!(await flags())[key(1)]) { fail(`${q.name}: the giver won't ask`); continue; }
    for (let k = 1; k <= q.steps.length; k++) {
      for (let tries = 0; tries < 8 && !(await flags())[key(k + 1)]; tries++) {
        const f = await flags(); const holds = (a) => { const w = a.when ?? {}, arr = (v) => [v ?? []].flat(); return arr(w.flag).every((x) => f[x]) && !arr(w.not).some((x) => f[x]) && (!w.stage || arr(w.stage).includes(f.stage)); };
        const wants = (a) => { const t = JSON.stringify(a.talk ?? []); return t.includes(`"${key(k + 1)}":true`) && !(t.includes(`"${key(k)}.`) && [...t.matchAll(new RegExp(`"(quest\\.${q.id}\\.${k}\\.\\d)":true`, "g"))].every((m) => f[m[1]])); };
        const a = story.actors.find((a) => c.maps.concat(c.rooms).includes(a.map) && holds(a) && wants(a)); if (!a) { fail(`${q.name} ${k}: nobody to talk to`); break; }
        await travel(a.map); await talk(a.id); for (let i = 0; i < 4 && (await ex()).choosing; i++) { const l = await labels(); if (l.includes("I'm on it")) { fail(`${q.name} ${k}: ${a.id} only reminds Lee of the job he has come to finish`); await pick(l.indexOf("Just chat")); continue; } await pick((tries + i) % l.length); }
      }
      if (!(await flags())[key(k + 1)]) { fail(`${q.name}: stuck at step ${k}, ${q.steps[k - 1]}`); break; }
    }
    await travel(giver.map); await talk(q.giver); await leave(); if (!(await flags())[key("end")]) fail(`${q.name} doesn't end`); else ok(`QUEST DONE: ${q.name}`);
    const st = (await ex()).stage; if (st !== T.stage) fail(`the story moved to ${st}`);
  }
  if (part === "rooms") for (const r of c.rooms.filter((_, i) => i % 3 === only)) { await travel(r); const who = await page.evaluate(() => window.__lull.scene().shown.map((s) => s.a.id)); for (const w of who) { if (await find(w)) { await talk(w); await leave(); } } if ((await ex()).map !== r) fail(`thrown out of ${r}`); else ok(`${r}, ${who.length} to talk to`); }
  if (part === "people") for (const m of c.maps.filter((m) => m === only)) {
    await travel(m); const left = new Set(await page.evaluate(() => window.__lull.scene().shown.map((s) => s.a.id))); let n = 0;
    while (left.size) { const next = await page.evaluate((ids) => { const s = window.__lull.scene(), [x, y] = s.feetTile(), here = s.shown.filter((q) => ids.includes(q.a.id)).map((q) => [Math.abs(q.a.x - x) + Math.abs(q.a.y - y), q.a.id]).sort((a, b) => a[0] - b[0]); return here[0]?.[1]; }, [...left]); if (!next) break; left.delete(next); if (/^(wild|ring)-/.test(next)) { const w = await find(next); if (await walk(w[0], w[1], true)) n++; continue; } /* those open a lesson or a fight: tests/e2e/critters.mjs plays them */ if (await talk(next)) n++; await leave(); }
    ok(`${m}: talked to all ${n} people and things`);
  }
  if (part === "ways") for (const s of story.steps.filter((s) => c.maps.concat(c.from).includes(s.map) && gotoOf(s) && (c.maps.includes(gotoOf(s).map) || (c.maps.includes(s.map) && c.from.includes(gotoOf(s).map))))) { await travel(s.map); if (await through(s.at[0], s.at[1], gotoOf(s).map)) { ok(`${s.map} ${s.at} to ${gotoOf(s).map}`); } }
  if (part === "photos") for (const m of [...c.maps, ...c.rooms].filter((_, i) => i % 3 === only)) {
    const g = json(`data/maps/${m}.json`), W = g.rows[0].length, H = g.rows.length, spots = [], free = (x, y) => ["grass", "path", "cobble", "plank", "snow", "bridge", "cavefloor", "trail"].includes(g.legend[g.rows[y]?.[x]]);
    for (let y = Math.min(4, H >> 1); y < H; y += 8) for (let x = Math.min(8, W >> 1); x < W; x += 15) { let best; for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) if (free(i, j) && (!best || Math.hypot(i - x, j - y) < Math.hypot(best[0] - x, best[1] - y))) best = [i, j]; spots.push(best); }
    for (const [i, [x, y]] of spots.entries()) {
      await page.evaluate(([m, x, y, first]) => { const s = window.__lull.scene(); if (first) window.__lull.goto(m, x, y); else { s.player.x = x * 16 + 2; s.player.y = y * 16 - 2; } }, [m, x, y, !i]);
      if (!(await page.waitForFunction(() => { const s = window.__lull.scene(); return s.painted?.ready && s.world.renderable; }, null, { timeout: 15000 }).catch(() => null))) fail(`no painting at ${m}`); await page.waitForTimeout(i ? 500 : 900); await page.screenshot({ path: `test-results/town-${m.slice(3)}-${String(i + 1).padStart(2, "0")}.jpg`, type: "jpeg", quality: 80 });
    } ok(`${m}: ${spots.length} photos`);
  }
  await page.context().close();
}
const jobs = towns.flatMap((t) => { const c = json(`data/godlee/cities/${t}.json`); return parts.flatMap((p) => p === "quests" ? c.quests.map((q) => [t, p, q.id]) : p === "people" ? c.maps.map((m) => [t, p, m]) : p === "ways" ? [[t, p]] : [0, 1, 2].map((i) => [t, p, i])); });
try { await Promise.all([1, 2, 3, 4].map(async () => { while (jobs.length) { const j = jobs.shift(), t0 = Date.now(); await play(...j).catch((e) => { failed++; console.error(`FAIL ${j.join("/")}: ${e.message}`); }); console.log(`  ${j.join("/")} took ${Math.round((Date.now() - t0) / 1000)} s`); } })); } finally { await b.close(); server.close(); }
console.log(failed ? `town: FAILED (${failed})` : "town: passed"); process.exitCode = failed ? 1 : 0;
