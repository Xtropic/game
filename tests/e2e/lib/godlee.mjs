// The player's hands for the ten story playthroughs (godlee.mjs to godlee10.mjs): opens the built game in a real
// browser and plays it with real key presses.
//
// Every key press waits until the game has drawn a frame and used it, and every walk holds the key until something
// happens, because a slow machine draws only a few frames a second: a fixed "hold for 300 ms" there never moves Lee at
// all, and two quick presses of one key count as one. (That, not new content, is what broke most of these on GitHub.)
//
// To save time, put() moves Lee straight to a tile, but only after checking he could have walked there from where he
// is, round every wall, shut door and person. So a place a player can't reach fails the test.
//
// The hands-on lessons that step into the story (Nan's ledger, the Party page) are played by read() as they come up,
// with keys. tests/e2e/tutorials.mjs checks their prompts and cards.
import { createRequire } from "node:module";
import { createServer } from "node:http";
import { readFile, mkdir } from "node:fs/promises";
import { extname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
const { chromium } = createRequire(import.meta.url)("playwright");

const types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".map": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };

/** The hands-on lessons Lee has had by the end of Part 3 (godlee.mjs and godlee3.mjs play them), for tests that start later. */
export const LESSONS = { "tut.spar": true, "tut.gear": true, "tut.ledger": true, "tut.drill": true };

/** A family recording that is never in this public repository (.gitignore), so a build made from it can't have it: Big
 *  Bertram's "nothing left". The game plays its own squeal instead (src/audio/music.ts). Any other missing file still fails. */
const PRIVATE = ["/sfx/nothing-left.mp3"];

/** For godlee-whole.mjs: while on, play() only collects the parts, to be played one after another in one game. */
/** hard: Lee breaks with three lands, never makes amends, refuses Kade and leaves Umbrax in the grey (godlee-whole-hard.mjs). */
export const whole = { on: false, parts: [], hard: false };

/** Runs one playthrough: story(p) plays, p is the player. Any thrown error or failed check fails the run, with a picture of where it stopped. */
export async function play(name, story) {
  if (whole.on) { whole.parts.push({ name, story }); return; }
  const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../../dist-godlee/", import.meta.url)); // DIST=<folder> plays another build
  const server = createServer(async (req, res) => {
    try { const p = join(root, decodeURIComponent(new URL(req.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); res.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); res.end(body); }
    catch { res.writeHead(404); res.end(); }
  }).listen(0);
  await mkdir("test-results", { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (m) => m.type() === "error" && !m.text().startsWith("Failed to load resource") && errors.push(m.text()));
  page.on("response", (r) => r.status() >= 400 && !PRIVATE.includes(new URL(r.url()).pathname) && errors.push(`${r.status()} ${new URL(r.url()).pathname}`)); // says which file is missing; the browser's own message doesn't
  const p = player(page, name);
  try {
    await page.goto(`http://127.0.0.1:${server.address().port}/`); await page.waitForFunction(() => window.__lull?.explore);
    await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);
    await p.read();
    await story(p);
  } catch (e) {
    p.fail(e.stack ?? String(e)); console.error("stopped at:", JSON.stringify(await p.state().catch(() => null)));
    await p.shot("stopped").catch(() => undefined);
  }
  if (errors.length) p.fail("page errors: " + [...new Set(errors)].slice(0, 8).join(" | "));
  await browser.close(); server.close();
  console.log(process.exitCode ? `${name}: FAILED` : `${name}: passed`);
}

function player(page, name) {
  const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
  const wait = (ms) => page.waitForTimeout(ms);
  const shot = (n) => page.screenshot({ path: `test-results/${name}-${n}.png` });
  /** Everything a player can see is going on: the scene on top, open pages, and the story's own state. */
  const state = () => page.evaluate(() => {
    const l = window.__lull, t = l.game.scenes.top, s = l.scene(), e = l.explore();
    return { top: t.id, page: s.shop.open ? "shop" : s.base.open ? "ledger" : s.menu.open ? "menu" : "", tab: s.base.open ? s.base.tab : -1, menuTab: s.menu.open ? ["Quests", "Party", "Gear"][s.menu.tab] ?? "" : "", tile: s.feetTile(),
      map: e.map, stage: e.stage, dialog: e.dialog, choosing: e.choosing, busy: e.busy || (t.id === "explore" && s.world.renderable === false) /* the place's painting is still coming, and nobody can walk or talk until it has */, fading: e.fading, joining: e.joining, ended: e.ended, followers: e.followers };
  });
  const flags = () => page.evaluate(() => ({ ...window.__lull.game.flags }));
  /** Waits until the game has run n more frames (so a key just pressed has been used). */
  const frame = (n = 1) => page.evaluate((n) => new Promise((done) => {
    const g = window.__lull.game, end = performance.now() + 5000; let t = g.playSeconds;
    const f = () => { if (g.playSeconds > t) { t = g.playSeconds; n--; } if (n <= 0 || performance.now() > end) done(); else requestAnimationFrame(f); };
    requestAnimationFrame(f);
  }), n);
  const tap = async (key, ms = 0) => { await page.keyboard.press(key); await frame(); if (ms) await wait(ms); };

  /** Moves the highlight in a list to the wanted row with the arrow keys; at() reads where it is now. */
  async function moveTo(want, at, what) {
    for (let i = 0; i < 60; i++) { const now = await at(); if (now === want) return; await tap(now > want ? "ArrowUp" : "ArrowDown"); }
    throw new Error(`couldn't reach row ${want} of ${what}`);
  }

  /** A page the story opened for Lee to use: does what the friend asked, then closes it. */
  async function usePage(s) {
    if (s.page === "ledger" && s.tab === 2) { // Nan's lesson: a wall at the lighthouse, and a friend on guard
      const want = await page.evaluate(() => window.__lull.scene().base.realms().findIndex((r) => r.id === "lighthouse"));
      await moveTo(want, () => page.evaluate(() => window.__lull.scene().base.i), "the Kingdom page");
      await tap("Enter"); await tap("Enter"); await tap("ArrowDown"); await tap("Enter");
      const f = await flags(); console.log(`  Kingdom page: wall ${f["kd.wall.lighthouse"] ?? 0}, guard ${f["kd.garrison.lighthouse"] ?? "nobody"}`);
      if (!(f["kd.wall.lighthouse"] >= 1)) fail("Nan's lesson: no wall was built at the lighthouse");
    } else if (s.page === "menu" && s.menuTab === "Gear") { // Daddy's lesson on the ferry: Lee, his wrench's gadget part, the magnet head
      await tap("Enter", 200); await tap("Enter", 200); await tap("Enter", 200);
      const fitted = await page.evaluate(() => window.__lull.game.gear.rhea?.work); console.log(`  Gear page: ${fitted ?? "nothing"} on the wrench`);
      if (fitted !== "gl-magnet") fail(`Daddy's lesson: the magnet head was not fitted (${fitted})`);
    } else if (s.page === "ledger" && await page.evaluate(() => window.__lull.scene().base.pages[window.__lull.scene().base.tab] === "Party")) { // the team lesson: pick the friend who asked to come
      const who = await page.evaluate(() => window.__lull.scene().base.members().findIndex((id) => window.__lull.game.flags[`recruited.${id}`] && !window.__lull.game.flags[`travels.${id}`]));
      if (who >= 0) { await moveTo(who, () => page.evaluate(() => window.__lull.scene().base.i), "the Team page"); await tap("Enter"); }
      console.log("  Team page: travelling with", (await flags()).party || "nobody");
    } else console.log(`  closed the ${s.page}${s.tab >= 0 ? ` (page ${s.tab})` : ""}`);
    for (let i = 0; i < 6 && (await state()).page; i++) await tap("Escape");
    if ((await state()).page) throw new Error(`the ${s.page} would not close`);
  }

  /** Reads on until Lee can walk about, or has to choose, or a fight, minigame or the end card is up. */
  async function read(ms = 180000) {
    const t0 = Date.now(); let quiet = 0;
    while (Date.now() - t0 < ms) {
      const s = await state();
      if (s.top === "guide") { await tap("Enter", 100); continue; }
      if (s.top !== "explore" || s.ended) return s;
      if (s.page) { await usePage(s); quiet = 0; continue; }
      if (s.choosing) {
        if (!s.dialog?.startsWith("What will Lee call the new")) return s;
        await tap("Enter"); continue; // a new critter's name: the first one offered
      }
      if (s.dialog || s.joining) { await tap("Enter"); quiet = 0; continue; }
      if (s.busy || s.fading) { await wait(100); quiet = 0; continue; }
      if (++quiet >= 2) return s; // nothing going on, twice in a row: a script can pause for a moment between steps
      await frame(2);
    }
    throw new Error("still reading after " + ms / 1000 + " s");
  }

  /** Picks an answer: by its place in the list, or by words in it. Then reads on. */
  async function choose(which) {
    const s = await read();
    if (!s.choosing) throw new Error(`expected a choice (${which}) at ${s.map} ${s.stage}, got ${s.top}: ${s.dialog}`);
    const labels = await page.evaluate(() => window.__lull.scene().dialog.options.map((o) => o.label));
    const i = typeof which === "number" ? which : labels.findIndex((l) => l.includes(which));
    if (!labels[i]) throw new Error(`no answer ${which} to "${s.dialog}": ${labels.join(" / ")}`);
    await moveTo(i, () => page.evaluate(() => window.__lull.scene().dialog.cursor), "the answers");
    console.log(`  chose: ${labels[i]}`);
    await tap("Enter"); return read();
  }

  /** Waits for the place's painting: until it is up, the game (rightly) lets nobody walk or talk in the dark. */
  const lit = () => page.waitForFunction(() => window.__lull.game.scenes.top.id !== "explore" || window.__lull.scene().world.renderable !== false, null, { timeout: 60000 });

  /** Puts Lee on a tile, once it's sure he could have walked there from where he stands. */
  async function put(x, y, facing) {
    await lit();
    const r = await page.evaluate(([x, y, f]) => {
      const s = window.__lull.scene(), m = s.map, key = (a, b) => `${a},${b}`;
      const ok = (a, b) => !m.boxBlocked(a * 16 + 3, b * 16 + 9, 10, 6) && !s.blockedByActor(a * 16 + 3, b * 16 + 9);
      const from = s.feetTile(), seen = new Set([key(...from)]), todo = [from];
      for (let i = 0; i < todo.length; i++) for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = todo[i][0] + dx, b = todo[i][1] + dy; if (!seen.has(key(a, b)) && ok(a, b)) { seen.add(key(a, b)); todo.push([a, b]); } }
      s.player.x = x * 16 + 2; s.player.y = y * 16 - 2; s.player.facing = f;
      return { map: m.file.id, from, reached: seen.has(key(x, y)) };
    }, [x, y, facing]);
    if (!r.reached) fail(`${r.map}: Lee can't walk from ${r.from} to ${x},${y}`);
    await frame();
  }

  /** What is going on, in one line, leaving out where Lee stands: when it changes, something has happened. */
  const going = () => page.evaluate(() => { const l = window.__lull, e = l.explore(), s = l.scene(); return [l.game.scenes.top.id, e.map, e.stage, e.dialog, e.busy, e.fading, e.joining, s.menu.open, s.base.open, s.shop.open].join("|"); });

  /**
   * Holds a direction until something happens (a door, a scene, a fight), as a player walking into it would. before: how
   * things were before Lee got to this tile, because a door opens the moment he steps on it, before the key goes down.
   */
  async function walk(key, { nothing = false, before } = {}) {
    await lit(); before ??= await going();
    await frame(2); // a new place waits for the keys to be let go
    if ((await going()) !== before) return;
    await page.keyboard.down(key);
    const what = await page.evaluate((before) => new Promise((done) => {
      const l = window.__lull, g = l.game, now = () => { const e = l.explore(), s = l.scene(); return [g.scenes.top.id, e.map, e.stage, e.dialog, e.busy, e.fading, e.joining, s.menu.open, s.base.open, s.shop.open].join("|"); };
      const pos = () => { const e = l.explore(); return `${e.x},${e.y}`; }; let at = pos(), t = g.playSeconds;
      const f = () => {
        if (now() !== before) return done("");
        if (pos() !== at) { at = pos(); t = g.playSeconds; } else if (g.playSeconds - t > 1.5) return done("stopped");
        requestAnimationFrame(f);
      };
      requestAnimationFrame(f);
    }), before);
    await page.keyboard.up(key); await frame();
    if (what && !nothing) { const s = await state(); fail(`walked ${key} at ${s.map} ${s.stage} and nothing happened (tile ${s.tile})`); await shot(`nothing-${s.map}-${s.stage}`); }
  }
  /** Walks into something from a tile, then reads what happens. */
  const go = async (x, y, facing) => { const before = await going(); await put(x, y, facing); await walk({ up: "ArrowUp", down: "ArrowDown", left: "ArrowLeft", right: "ArrowRight" }[facing], { before }); return read(); };
  /** Talks to (or looks at) whatever is in front of that tile, then reads what they say. */
  async function talk(x, y, facing) {
    await put(x, y, facing); const before = await going(); await tap("Enter");
    if ((await going()) === before) { const s = await state(); fail(`nobody to talk to at ${s.map} ${s.stage}, from ${x},${y} facing ${facing}`); await shot(`nobody-${s.map}-${s.stage}`); }
    return read();
  }

  const expect = async (what, ok) => { const s = await state(); if (!ok(s)) { fail(`${what}: ${JSON.stringify(s)}`); await shot(`failed-${s.map}-${s.stage}`); } else console.log("ok:", what); return s; };

  /**
   * Reads up to a fight and wins it with the game's own auto battle and auto timing, switched on as the
   * menu's settings do. Losing isn't a fault by itself: the game lets Lee try again, so this does, up to six times, and says so.
   * Returns { burst, losses }. id: the fight it has to be.
   */
  async function fight(id) {
    const what = await read();
    if (what.top !== "battle") throw new Error(`expected the fight ${id} at ${what.map} ${what.stage}, got ${what.top}: ${what.dialog}`);
    const look = () => page.evaluate(() => { const b = window.__lull.battle(); return b ? { def: b.s.def.id, phase: b.s.phase, mode: b.mode, timing: b.autoTiming, auto: b.debug().auto, burst: b.s.spark?.burst ?? 0, units: b.s.units.map((u) => `${u.id}:${u.hp}/${u.maxHp}:L${u.level}`).join(" "), log: b.s.log.slice(-10).join(" / ") } : null; });
    let b = await look(), burst = false, losses = 0; const t0 = Date.now();
    console.log(`fight: ${b.def} ${b.units}`);
    if (id && b.def !== id) fail(`expected the fight ${id}, got ${b.def}`);
    while (Date.now() - t0 < 900000) {
      if ((await state()).top === "guide") { await tap("Enter", 100); continue; }
      b = await look(); if (!b) break;
      if (!b.timing || !b.auto) await page.evaluate(() => { const l = window.__lull, b = l.battle(); if (!b) return; b.autoTiming = b.autoBattle = true; l.settings.set("autoTiming", true); l.settings.set("autoBattle", true); }); // as Menu > Settings does: the keys only switch them off now
      if (b.burst > 0 && !burst) { burst = true; await shot(`${b.def}-burst`); }
      if (b.mode === "over") {
        if (b.phase === "lost") { losses++; console.log(`  lost ${b.def} (${losses}): ${b.log}`); if (losses >= 6) throw new Error(`${b.def} was lost six times`); }
        await tap("Enter", 300); continue;
      }
      await wait(150);
    }
    if (b) throw new Error(`${b.def} went on for 15 minutes: ${b.units}`);
    console.log(`  won after ${Math.round((Date.now() - t0) / 1000)} s${losses ? `, ${losses} lost first` : ""}`);
    await read(); return { burst, losses };
  }

  /**
   * Reads up to an army battle, goes through its opening and the war council to the field with keys, then gives it to
   * Lee. The battle on the field itself is played out by the army tests (tests/unit), not here.
   */
  async function army(id) {
    const what = await read();
    if (what.top !== "army") throw new Error(`expected the army battle ${id} at ${what.map} ${what.stage}, got ${what.top}: ${what.dialog}`);
    const look = () => page.evaluate(() => { const a = window.__lull.game.scenes.top; return a.id === "army" ? { phase: a.phase, def: a.s.def.id, cos: a.s.cos.length } : null; });
    let a = await look(); console.log(`army: ${a.def}, ${a.cos} companies`);
    if (a.def !== id) fail(`expected the army battle ${id}, got ${a.def}`);
    for (let i = 0; i < 12 && (a = await look())?.phase !== "field"; i++) await tap("Enter", 200);
    if (a?.phase !== "field") fail(`${id} never reached the field (${JSON.stringify(a)})`);
    await shot(id);
    await page.evaluate(() => { const top = window.__lull.game.scenes.top; top.s.over = "won"; top.phase = "over"; });
    for (let i = 0; i < 12 && (await look()); i++) await tap("Enter", 300);
    if (await look()) throw new Error(`${id} would not end`);
    return read();
  }

  /** Marches on a friend's region from Nan's ledger, with keys: the Kingdom page, the region, "Break with ..." asked twice, then the army battle. */
  async function march(id, land) {
    await read(); await tap("KeyL"); await page.waitForFunction(() => window.__lull.scene().base.open, null, { timeout: 30000 });
    const base = (what, x) => page.evaluate(([what, x]) => { const b = window.__lull.scene().base; return what === "tab" ? b.tab : what === "i" ? b.i : what === "row" ? b.realms().findIndex((r) => r.id === x) : what === "part" ? b.part : b.realmActs().findIndex((a) => a.label.startsWith("Break with") && a.label.includes("Lee leading")); }, [what, x]);
    for (let i = 0; i < 12 && (await base("tab")) !== 2; i++) await tap("ArrowRight");
    const row = await base("row", id); if (row < 0) throw new Error(`${id} isn't on the Kingdom page`);
    await moveTo(row, () => base("i"), "the Kingdom page"); await tap("Enter");
    const act = await base("act"); if (act < 0) throw new Error(`no way to march on ${id} in a rift`);
    for (let i = 0; i < 8 && (await base("part")) !== act; i++) await tap("ArrowDown");
    await shot(`march-${id}`); await tap("Enter"); await tap("Enter"); await army("gl-assault");
    const f = await flags(); if (!f[`kd.broken.${land}`]) fail(`marching on ${id} didn't break with ${land}`); else console.log(`ok: broke with ${land}`);
    return read();
  }

  return { page, fail, wait, shot, state, flags, frame, tap, read, choose, put, walk, go, talk, expect, fight, army,
    whole: whole.parts.length > 0, hard: whole.hard, march,
    /** Leaves the game and comes back: reloads the page, which carries on from the autosave, as Continue does. */
    leaveAndReturn: async () => {
      const a = await state(); await frame(5); // the autosave is written once the scene is over
      await page.reload(); await page.waitForFunction(() => window.__lull?.explore); const b = await read();
      if (b.map !== a.map || b.stage !== a.stage || b.followers.join() !== a.followers.join()) fail(`came back to the wrong place: left ${a.map} ${a.stage} with ${a.followers}, came back to ${b.map} ${b.stage} with ${b.followers}`);
      else console.log(`ok: left the game at ${a.map} ${a.stage} and came back to the same place`);
    },
    /** Test set-up only: starts a part where the one before it ends. In the whole story (godlee-whole.mjs) that part has just been played, so there is nothing to set up. */
    setUp: async ({ flags: f = {}, xp = 0, start }) => {
      if (whole.parts.length) return read();
      await page.evaluate(([f, xp, start]) => { const l = window.__lull; Object.assign(l.game.flags, f); if (xp) l.game.giveXp("rhea", xp); l.scene().runner.run([{ run: start }]); }, [f, xp, start]);
      return read();
    } };
}
