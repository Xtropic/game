// Plays God Lee's medium towns in a real browser with real key presses (build it first; DIST=<folder> plays that build).
//   node tests/e2e/town.mjs [emberglen|frostmoor ...] [part ...]      no names: every town below, every part
// Parts, each in a page of its own, all at once: quests (every quest to its end, going the way Lee would, through the gates
// and doors), rooms (into and out of every house), people (up to everyone and everything out of doors, talking to each),
// ways (every gate, both ways). Screens at TV size to test-results/town-<id>-*.jpg.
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
const PARTS = ["quests", "rooms", "people", "ways"], args = process.argv.slice(2);
const towns = Object.keys(TOWNS).filter((t) => existsSync(at(`data/godlee/cities/${t}.json`)) && (!args.some((a) => TOWNS[a]) || args.includes(t))), parts = PARTS.filter((p) => !args.some((a) => PARTS.includes(a)) || args.includes(p));
const story = json("data/godlee/story.json"); let failed = 0;
const gotoOf = (s) => s.do.find((d) => d.goto)?.goto;
const b = await chromium.launch();

async function play(id, part) {
  const c = json(`data/godlee/cities/${id}.json`), T = TOWNS[id], tag = `${id}/${part}`, mine = [...c.from, ...c.maps, ...c.rooms];
  const fail = (m) => { console.error(`FAIL ${tag}: ${m}`); failed++; }, ok = (m) => console.log(`ok ${tag}: ${m}`);
  const page = await (await b.newContext({ viewport: { width: 640, height: 360 } })).newPage(); page.on("pageerror", (e) => fail("page error: " + e.message)); page.setDefaultTimeout(60000);
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.waitForFunction(() => window.__lull?.explore);
  const press = async (k, ms = 90) => { await page.keyboard.press(k); await page.waitForTimeout(ms); };
  const ex = () => page.evaluate(() => window.__lull.explore()), flags = () => page.evaluate(() => ({ ...window.__lull.game.flags }));
  const read = async () => { for (let i = 0; i < 200; i++) { const d = await ex(); if (d.choosing) return d; if (d.dialog || d.joining) { await press("Enter", 60); continue; } if (d.fading || d.busy) { await page.waitForTimeout(100); continue; } return d; } fail("the talking never ends"); return ex(); };
  const labels = () => page.evaluate(() => (window.__lull.scene().dialog.options ?? []).map((o) => o.label));
  const pick = async (i) => { for (let k = 0; k < i; k++) await press("ArrowDown"); await press("Enter", 150); return read(); };
  await page.evaluate(([m, x, y, stage]) => { const l = window.__lull, g = l.game; Object.assign(g.flags, { opened: true, stage, glKind: true, "chair.nan": true, glOyun: true, "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1 }); l.goto(m, x, y); g.scenes.top.changed(); }, [T.map, ...T.at, T.stage]);
  await page.waitForTimeout(700); await read();
  const route = (x, y, beside) => page.evaluate(([x, y, beside]) => {
    const s = window.__lull.scene(), m = s.map, [fx, fy] = s.feetTile(), id = (a, b) => b * m.width + a, full = new Set(s.shown.filter((q) => !q.a.pickup).map((q) => id(q.a.x, q.a.y)));
    const goal = new Set((beside ? [[x, y + 1], [x, y - 1], [x + 1, y], [x - 1, y]] : [[x, y]]).filter(([a, b]) => !m.solidAt(a, b) && !full.has(id(a, b)) && !(beside && ["door", "exit"].includes(m.kindAt(a, b)))).map(([a, b]) => id(a, b))), from = new Map([[id(fx, fy), -1]]), todo = [[fx, fy]];
    while (todo.length) {
      const [a, b] = todo.shift(); if (goal.has(id(a, b))) { const p = []; for (let k = id(a, b); k !== -1; k = from.get(k)) p.unshift([k % m.width, Math.floor(k / m.width)]); return p; }
      for (const [dx, dy] of [[0, 1], [1, 0], [0, -1], [-1, 0]]) { const c = a + dx, d = b + dy; if (from.has(id(c, d)) || m.solidAt(c, d) || full.has(id(c, d)) || (["door", "exit"].includes(m.kindAt(c, d)) && !goal.has(id(c, d)))) continue; from.set(id(c, d), id(a, b)); todo.push([c, d]); }
    } return null; }, [x, y, beside]);
  const walk = async (x, y, beside = false) => {
    const map = (await ex()).map;
    for (let tries = 0; tries < 14; tries++) {
      const p = await route(x, y, beside); if (!p) { fail(`${map}: no way to ${x},${y}`); return false; } if (p.length === 1) return true; let i = 0; await page.keyboard.down("Shift");
      while (i < p.length - 1) {
        const dx = p[i + 1][0] - p[i][0], dy = p[i + 1][1] - p[i][1]; let j = i + 1; while (j + 1 < p.length && p[j + 1][0] - p[j][0] === dx && p[j + 1][1] - p[j][1] === dy) j++;
        const k = dx > 0 ? "ArrowRight" : dx < 0 ? "ArrowLeft" : dy > 0 ? "ArrowDown" : "ArrowUp"; await page.keyboard.down(k);
        const there = await page.waitForFunction(([m, x, y, dx, dy]) => { const s = window.__lull.scene(), p = s.player; if (s.map.file.id !== m || s.runner.busy) return "gone"; const ox = p.x - (x * 16 + 2), oy = p.y - (y * 16 - 2); return (dx ? ox * dx : oy * dy) >= -2 ? "there" : false; }, [map, p[j][0], p[j][1], dx, dy], { polling: "raf", timeout: 4000 + (j - i) * 1500 }).then((h) => h.jsonValue()).catch(() => "stuck");
        await page.keyboard.up(k); if (there === "stuck") break; if (there === "gone") { await page.keyboard.up("Shift"); await page.waitForTimeout(250); return true; } i = j;
      }
      await page.keyboard.up("Shift"); const f = await page.evaluate(() => window.__lull.scene().feetTile()); if (f[0] === p.at(-1)[0] && f[1] === p.at(-1)[1]) return true;
    } fail(`${map}: never got to ${x},${y}`); return false; };
  const through = async (x, y, to) => { await walk(x, y); for (let i = 0; i < 40 && (await ex()).map !== to; i++) await page.waitForTimeout(100); const d = await read(); if (d.map !== to) { fail(`${x},${y} led to ${d.map}, not ${to}`); return false; } return true; };
  /** Goes from map to map by the town's own gates and doors, the shortest way. */
  const travel = async (to) => {
    const start = (await ex()).map, from = new Map([[start, null]]), todo = [start];
    while (todo.length) { const m = todo.shift(); if (m === to) break; for (const s of story.steps) { const g = gotoOf(s); if (s.map === m && g && mine.includes(g.map) && !from.has(g.map)) { from.set(g.map, s); todo.push(g.map); } } }
    const legs = []; for (let m = to; from.get(m); m = from.get(m).map) legs.unshift(from.get(m)); if (start !== to && !legs.length) return fail(`no way from ${start} to ${to}`);
    for (const s of legs) if (!(await through(s.at[0], s.at[1], gotoOf(s).map))) return; };
  const find = (id) => page.evaluate((id) => { const a = window.__lull.scene().shown.find((s) => s.a.id === id)?.a; return a && [a.x, a.y]; }, id);
  const talk = async (id) => { const p = await find(id); if (!p) { fail(`${id} isn't at ${(await ex()).map}`); return false; } if (!(await walk(p[0], p[1], true))) return false; const [fx, fy] = await page.evaluate(() => window.__lull.scene().feetTile());
    await press(p[0] > fx ? "ArrowRight" : p[0] < fx ? "ArrowLeft" : p[1] > fy ? "ArrowDown" : "ArrowUp", 120); await press("Enter", 150); const d = await ex(); if (!d.dialog && !d.choosing && !d.busy) { fail(`${id} says nothing`); return false; } await read(); return true; };
  /** Says no thank you until the talking is over. */
  const leave = async () => { for (let i = 0; i < 6 && (await ex()).choosing; i++) { const l = await labels(), k = l.findIndex((x) => ["Not now", "Leave them be", "Just chat"].includes(x)); await pick(k < 0 ? l.length - 1 : k); } };
  const views = []; const shot = async (n) => { const d = await ex(); views.push([n, d.map, d.x, d.y, await flags()]); };

  if (part === "quests") for (const q of c.quests) {
    const key = (k) => `quest.${q.id}.${k}`, giver = story.actors.find((a) => a.id === q.giver); await travel(giver.map); await talk(q.giver);
    for (let i = 0; i < 5 && !(await flags())[key(1)]; i++) { const l = await labels(), k = l.findIndex((x) => x !== "Not now" && x !== "Just chat"); await pick(k < 0 ? l.indexOf("Just chat") : k); } if (!(await flags())[key(1)]) { fail(`${q.name}: the giver won't ask`); continue; }
    for (let k = 1; k <= q.steps.length; k++) {
      for (let tries = 0; tries < 8 && !(await flags())[key(k + 1)]; tries++) {
        const f = await flags(); const holds = (a) => { const w = a.when ?? {}, arr = (v) => [v ?? []].flat(); return arr(w.flag).every((x) => f[x]) && !arr(w.not).some((x) => f[x]) && (!w.stage || arr(w.stage).includes(f.stage)); };
        const wants = (a) => { const t = JSON.stringify(a.talk ?? []); return t.includes(`"${key(k + 1)}":true`) && !(t.includes(`"${key(k)}.`) && [...t.matchAll(new RegExp(`"(quest\\.${q.id}\\.${k}\\.\\d)":true`, "g"))].every((m) => f[m[1]])); };
        const a = story.actors.find((a) => c.maps.concat(c.rooms).includes(a.map) && holds(a) && wants(a)); if (!a) { fail(`${q.name} ${k}: nobody to talk to`); break; }
        await travel(a.map); await talk(a.id); for (let i = 0; i < 4 && (await ex()).choosing; i++) { const l = await labels(); await pick(l.indexOf("Just chat") >= 0 && l.length < 4 ? l.indexOf("Just chat") : (tries + i) % l.length); }
      }
      if (!(await flags())[key(k + 1)]) { fail(`${q.name}: stuck at step ${k}, ${q.steps[k - 1]}`); break; } await shot(`${q.id}-${k}`);
    }
    await travel(giver.map); await talk(q.giver); await leave(); if (!(await flags())[key("end")]) fail(`${q.name} doesn't end`); else ok(`QUEST DONE: ${q.name}`); await shot(`${q.id}-end`);
    const st = (await ex()).stage; if (st !== T.stage) fail(`the story moved to ${st}`);
  }
  if (part === "rooms") for (const r of c.rooms) { await travel(r); await shot(r.slice(6)); const who = await page.evaluate(() => window.__lull.scene().shown.map((s) => s.a.id)); for (const w of who) { if (await find(w)) { await talk(w); await leave(); } } if ((await ex()).map !== r) fail(`thrown out of ${r}`); else ok(`${r}, ${who.length} to talk to`); }
  if (part === "people") for (const m of c.maps) {
    await travel(m); const left = new Set(await page.evaluate(() => window.__lull.scene().shown.map((s) => s.a.id))); let n = 0;
    while (left.size) { let best = null; for (const id of left) { const p = await find(id), w = p && await route(p[0], p[1], true); if (!p) { left.delete(id); continue; } if (w && (!best || w.length < best.n)) best = { id, n: w.length }; } if (!best) { if (left.size) fail(`${m}: can't reach ${[...left]}`); break; } left.delete(best.id); if (await talk(best.id)) n++; await leave(); if (n % 4 === 1) await shot(`${m.slice(3)}-${n}`); }
    ok(`${m}: talked to all ${n} people and things`);
  }
  if (part === "ways") for (const s of story.steps.filter((s) => c.maps.concat(c.from).includes(s.map) && gotoOf(s) && (c.maps.includes(gotoOf(s).map) || (c.maps.includes(s.map) && c.from.includes(gotoOf(s).map))))) { await travel(s.map); if (await through(s.at[0], s.at[1], gotoOf(s).map)) { ok(`${s.map} ${s.at} to ${gotoOf(s).map}`); await shot(`${s.map.slice(3)}-to-${gotoOf(s).map.slice(3)}-${s.at[0]}`); } }
  // photographs at TV size
  await page.setViewportSize({ width: 1920, height: 1080 });
  for (const [n, m, x, y, f] of views) {
    await page.evaluate(([m, x, y, f]) => { const s = window.__lull.scene(); Object.assign(window.__lull.game.flags, f); s.runner.queue = []; s.runner.waiting = false; s.dialog.close?.(); s.load(m, x, y, "down"); }, [m, x, y, f]);
    if (!(await page.waitForFunction(() => { const s = window.__lull.scene(); return s.painted?.ready && s.world.renderable; }, null, { timeout: 15000 }).catch(() => null))) fail(`no painting at ${m}`); await page.waitForTimeout(350); await page.screenshot({ path: `test-results/town-${id}-${part}-${n}.jpg`, type: "jpeg", quality: 80 });
  }
  await page.context().close();
}
try { await Promise.all(towns.flatMap((t) => parts.map((p) => play(t, p).catch((e) => { failed++; console.error(`FAIL ${t}/${p}: ${e.message}`); })))); } finally { await b.close(); server.close(); }
console.log(failed ? `town: FAILED (${failed})` : "town: passed"); process.exitCode = failed ? 1 : 0;
