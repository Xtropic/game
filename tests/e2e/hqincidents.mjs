// The lighthouse's incidents (tools/godlee/hqincidents.py), with an Xbox pad (navigator.getGamepads faked; no key is pressed): how each one starts,
// every choice, what Lee sees afterwards and much later, and when they must not start. ONLY=perrin,escape runs some of them.
import { createRequire } from "node:module"; const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url));
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
let failed = false; const fail = (m) => { console.error("FAIL:", m); failed = true; process.exitCode = 1; }, ok = (m) => console.log("ok:", m), check = (c, m) => (c ? ok(m) : fail(m));
mkdirSync("test-results", { recursive: true });
const LH = "gl-lighthouse", A = 0, UP = 12, DOWN = 13, LEFT = 14, RIGHT = 15;
// the lighthouse's lessons start by themselves the first time Lee is there: they have all been had
const LESSONS = {"tut.ledger": true, "thanked.humdrum.lhamo": true, "pinned.humdrum.lhamo": true, "thanked.humdrum.wren": true, "pinned.humdrum.wren": true, "thanked.muddlewood.nan": true, "pinned.muddlewood.nan": true, "thanked.morning.azar": true, "pinned.morning.azar": true};
const b = await chromium.launch();
try {
  const errs = []; let page;
  const fresh = async () => { // a new game, with nothing saved before it
    await page?.context().close(); page = await (await b.newContext({ viewport: { width: 640, height: 360 } })).newPage(); page.setDefaultTimeout(60000);
    await page.addInitScript(() => { const pad = { id: "Xbox Wireless Controller (STANDARD GAMEPAD)", index: 0, connected: true, mapping: "standard", timestamp: 0, axes: [0, 0, 0, 0], buttons: Array.from({ length: 17 }, () => ({ pressed: false, touched: false, value: 0 })) }; window.__pad = pad; navigator.getGamepads = () => [pad, null, null, null]; });
    page.on("pageerror", (e) => errs.push(e.stack.slice(0, 400))); await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.waitForFunction(() => window.__lull?.explore);
  };
  await fresh();
  const hold = (i, on) => page.evaluate(([i, on]) => { const x = window.__pad.buttons[i]; x.pressed = on; x.value = on ? 1 : 0; }, [i, on]);
  const btn = async (i, ms = 90) => { await hold(i, true); await page.waitForTimeout(ms); await hold(i, false); await page.waitForTimeout(130); };
  const ex = () => page.evaluate(() => { const s = window.__lull.scene(), d = window.__lull.explore(); return { ...d, feet: s.feetTile(), options: (s.dialog.options ?? []).map((o) => o.label) }; });
  const flags = () => page.evaluate(() => ({ ...window.__lull.game.flags }));
  const read = async () => { const said = []; for (let i = 0; i < 80; i++) { const d = await ex(); if (d.choosing) return { ...d, said }; if (d.dialog) { if (said.at(-1) !== d.dialog) said.push(d.dialog); await btn(A); continue; } if (d.joining) { await btn(A); continue; } if (d.busy || d.fading) { await page.waitForTimeout(120); continue; } return { ...d, said }; } return { ...(await ex()), said }; };
  const set = async (stage, more, map, x, y) => { more = { ...LESSONS, ...more }; await page.evaluate(([stage, more, map, x, y]) => { const l = window.__lull, s = l.scene(); s.runner.queue = []; s.runner.waiting = false; s.dialog.close?.(); for (const [k, v] of Object.entries({ opened: true, stage, "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1, "chair.nan": true, glKind: true, ...more })) if (v === null) delete l.game.flags[k]; else l.game.flags[k] = v; l.goto(map, x, y); l.game.scenes.top.changed(); }, [stage, more, map, x, y]); await page.waitForTimeout(500); await read(); };
  const pick = async (want) => { const l = (await ex()).options, i = l.indexOf(want); if (i < 0) { fail(`no "${want}" in ${JSON.stringify(l)}`); return; } for (let k = 0; k < i; k++) await btn(DOWN); await btn(A); await page.waitForTimeout(250); };
  const face = (dir) => btn(dir, 60);
  const step = async (dir, until, ms = 4000) => { await hold(dir, true); for (let t = 0; t < ms; t += 60) { await page.waitForTimeout(60); if (until(await ex())) break; } await hold(dir, false); await page.waitForTimeout(250); return read(); };
  const here = () => page.evaluate(() => window.__lull.scene().shown.map((s) => s.a.id));
  const built = (k) => Object.fromEntries(["workshop", "kennel", "hall", "garden"].flatMap((r) => [1, 2, 3].slice(0, k).map((i) => [`hq.${r}${i}`, true])));

  const only = process.env.ONLY?.split(","), part = async (id, fn) => { if (only && !only.includes(id)) return; const which = id.split("-")[0]; if (id.includes("-") && !(await there(which))) { console.log("left out:", which); return; } console.log("--", id); await fresh(); await fn(); }; // a new game each time: nothing left over, such as a question nobody answered
  const there = (id) => page.evaluate((id) => window.__lull.scene().story.actors.some((a) => a.id.startsWith({ perrin: "inc-perrin", escape: "inc-out", larder: "inc-joss", spoon: "inc-homeboard" }[id])), id); // an incident left out of the game is left out here
  const wipe = () => page.evaluate(() => { const f = window.__lull.game.flags; for (const k of Object.keys(f)) if (/^(inc\.|quest\.inc-)/.test(k)) delete f[k]; });
  const f = async (k) => (await flags())[k], seen = async (id) => (await here()).includes(id), said = (d, re) => d.said.some((t) => re.test(t));
  const BASE = { ...built(1), "base.lv.kennel": 1, "chair.marisol": true, "chair.snooze": true, "chair.mayor": true, "riftScene.clanghammer": true, "riftScene.emberglen": true };
  /** Home by the dock, up the steps and onto the headland. */
  const homecoming = async (stage, more = {}) => { await set(stage, { ...BASE, ...more }, LH, 16, 17); await hold(UP, true); for (let t = 0; t < 4000; t += 60) { await page.waitForTimeout(60); const e = await ex(); if (e.dialog || e.feet[1] <= 12) break; } await hold(UP, false); await page.waitForTimeout(150); return read(); };
  /** Stands beside somebody (on whichever side is free), turns to them, and talks. */
  const talk = async (id, stage, map) => {
    const at = await (async () => { await set(stage, {}, map, ...DOOR[map]); return page.evaluate((id) => { const s = window.__lull.scene(), a = s.shown.find((x) => x.a.id === id)?.a; return a && [a.x, a.y]; }, id); })();
    if (!at) { fail(`${id} isn't on ${map} at ${stage}`); return { said: [], options: [] }; }
    for (const [dx, dy, dir] of [[0, 1, UP], [-1, 0, RIGHT], [1, 0, LEFT], [0, -1, DOWN]]) {
      if (await page.evaluate(([x, y]) => window.__lull.scene().shown.some((s) => s.a.x === x && s.a.y === y), [at[0] + dx, at[1] + dy])) continue; // somebody else is standing there
      await set(stage, {}, map, at[0] + dx, at[1] + dy); const e = await ex(); if (e.feet[0] !== at[0] + dx || e.feet[1] !== at[1] + dy) continue;
      await face(dir); await btn(A); const d = await read(); if (d.said.length || d.choosing) return d;
    }
    fail(`nobody could talk to ${id}`); return { said: [], options: [] };
  };
  const DOOR = { "gl-emberglen": [16, 19], "gl-sunmarch": [14, 18], "gl-frostmoor": [13, 18], [LH]: [16, 13], "gl-hq-cove": [12, 6], "gl-in-hq-cottage": [5, 6], "gl-in-hq-kennel": [5, 6], "gl-in-hq-cellar": [5, 4], "gl-in-hq-hall": [6, 7], "gl-lamproom": [6, 8] };


  /** Past the grey patrol (hqchallenges.py), from the rocks to the log to the tunnel; the first time, getting everything wrong first. */
  const past = async (badly) => {
    const M = "gl-hq-cove", feet = async () => (await ex()).feet, opts = async () => (await ex()).options; let d;
    const go = async (dirs, until) => { for (const dir of dirs) { d = await step(dir, (e) => e.dialog || e.choosing || until?.(e), 1500); if (d.said.length || d.choosing) return d; } return d; };
    check((await opts()).length === 5 && (await f("light")) === "dusk", "the patrol: lanterns in the dusk, and Lee may think first");
    if (badly) {
      await pick("Throw a stone at the cliff"); d = await read(); check(said(d, /It's a cliff/) && d.options.length === 5, "the wrong sound: a joke, and another go"); await pick("Get Charlee to howl"); d = await read(); check(said(d, /Wolf/), "and another"); await pick("Wait, and think"); await read();
      d = await step(RIGHT, (e) => e.dialog, 2500); check(said(d, /boy and a dog/) && (await feet()).join() === "6,8", "seen in the light: they send him back to the rocks"); d = await step(RIGHT, (e) => e.dialog, 2500); check(said(d, /You again/), "and again");
      d = await talk("inc-perrin", "g51", M); check(said(d, /seals/), "what they say is said again"); await pick("Leave Perrin well hidden, and come back later"); d = await read(); check(d.map === "gl-in-hq-cellar" && (await f("light")) === "day" && (await f("inc.patrol")) === 1, "Lee may slip away");
      await page.evaluate(() => { const s = window.__lull.scene(); s.save("auto"); }); await set("g51", {}, "gl-in-hq-cellar", 5, 4); await hold(DOWN, true); for (let t = 0; t < 4000; t += 60) { await page.waitForTimeout(60); if ((await ex()).map === M) break; } await hold(DOWN, false); await page.waitForTimeout(400); d = await read(); check((await feet()).join() === "6,8" && (await f("light")) === "dusk", "and creep back in"); d = await talk("inc-perrin", "g51", M);
    }
    await pick("Throw a stone in the sea"); d = await read(); check(said(d, /A SEAL/) && (await f("inc.patrol.sea")), "a seal!");
    await set("g51", {}, M, 6, 8); d = await go([DOWN, RIGHT], (e) => e.feet[1] >= 9 && e.feet[0] >= 9); check((await f("inc.patrol.2")) && d.options.length === 5, `to the log, along the dark sand: ${await feet()}`);
    if (badly) { await pick("Rattle the fishing net"); d = await read(); check(said(d, /that net again/) && d.options.length === 5, "the net is no use"); await pick("Wait, and think"); await read(); await set("g51", {}, M, 10, 7); d = await step(UP, (e) => e.dialog || e.feet[1] <= 6, 900); d = await step(RIGHT, (e) => e.dialog, 2000); check(said(d, /You again/) && (await feet()).join() === "10,9", `seen by the tunnel: back to the log, not to the rocks: ${d.said} ${await feet()}`); d = await talk("inc-perrin-log", "g51", M); }
    await pick("Throw a stone on to the jetty"); d = await read(); check(said(d, /after a boat/) && (await f("inc.patrol.jetty")), "off they run to the jetty");
    const way = badly ? UP : RIGHT; await set("g51", {}, M, badly ? 13 : 10, badly ? 8 : 6); await hold(way, true); for (let t = 0; t < 2500; t += 60) { await page.waitForTimeout(60); if ((await ex()).busy) break; } await hold(way, false); /* up the right-hand side the first time, and in from the left the second */ for (let t = 0; t < 15000 && !(await ex()).dialog; t += 60) await page.waitForTimeout(60); const now = await here(); check(now.some((i) => i.startsWith("inc-perrin-door")) && !now.includes("inc-perrin-log") && now.includes("inc-corporal-off") && (await f("light")) === "dusk", "by the tunnel Perrin is beside him, while the troopers find their crab in the dusk"); { const at = await page.evaluate(() => { const s = window.__lull.scene(), a = s.shown.find((x) => x.a.id.startsWith("inc-perrin-door")).a; return [a.x, s.feetTile()[0]]; }); check(at[0] !== at[1], `side by side: ${at}`); } d = await read(); check(said(d, /crab, Corporal/) && !(await f("inc.patrol")) && (await f("light")) === "day", "through the tunnel, and daylight again"); return { ...(await ex()), said: d.said };
  };
  for (const way of ["stay", "sent"]) await part(`perrin-${way}`, async () => {
      let d = await homecoming("g51", { "kd.own.yak-pass": null, "kd.broken.emberglen": null }); check(said(d, /wind gets up/) && (await f("quest.inc-perrin.1")), "the storm");
      d = await homecoming("g52"); check(!said(d, /./) && !(await f("quest.inc-escape.1")), "nothing else starts while Perrin is in the cove");
      await talk("inc-hobday", "g51", LH); d = await talk("inc-perrin", "g51", "gl-hq-cove"); check(said(d, /let go of it/) && d.options.length === 3, "Perrin tells Lee, and there are three things to do");
      await pick("Ask what people up on the headland think first"); await read(); d = await talk("inc-hobday", "g51", LH); check(said(d, /he's cold/), "Hobday would keep him"); d = await talk("inc-reddaway", "g51", LH); check(said(d, /red gate/), "Mrs Reddaway would not");
      d = await talk("inc-perrin", "g51", "gl-hq-cove"); check(said(d, /still here/), "he's still there"); await pick(way === "stay" ? "Bring him up to the lighthouse" : "Send him home on Ami's boat, with food and a coat"); d = await read(); if (await f("inc.patrol")) d = await past(way === "stay"); // its challenge, if it's in the game
      check(d.map === (way === "stay" ? "gl-in-hq-cottage" : "gl-hq-cove") && (await f(`inc.perrin.${way}`)) && !(await f("inc.on")), `${way}: done, and nothing else is going on`);
      d = await talk(way === "stay" ? "inc-reddaway" : "inc-hobday", "g51", LH); check(said(d, way === "stay" ? /not ready/ : /I'd have kept him/) && (way === "sent" || said(d, /You did ask me/)), `${way}: somebody disagrees, and remembers being asked`);
      await homecoming("g51"); check(!(await f("inc.on")) && !(await f("inc.perrin.later")), "nothing more that stage");
      await set("g53", {}, LH, 18, 9); await step(LEFT, (e) => e.feet[0] < 17, 900); check(await f("inc.perrin.later"), "a stage later");
      if (way === "stay") { d = await talk("inc-perrin-in", "g53", "gl-in-hq-cottage"); check(said(d, /YELLOW/), "the door was yellow"); d = await talk("inc-perrin-in", "g104", "gl-in-hq-cottage"); check(said(d, /knock/), "and much later"); }
      else { d = await talk("inc-bottle", "g53", "gl-hq-cove"); check(said(d, /DOOR IS YELLOW/) && !(await seen("inc-bottle")), "a letter in a bottle, once"); }
      for (const id of ["inc-hobday", "inc-reddaway"]) { const x = await talk(id, "g53", LH), y = await talk(id, "g104", LH); check(x.said.length && y.said.length && x.said[0] !== y.said[0], `${id} has something new to say later, and later still`); }
      for (const st of ["g70", "g72", "g79", "g80"]) { await set(st, {}, LH, 16, 13); check(!(await here()).some((i) => i.startsWith("inc-")), `${st}: none of them in the way`); }
  });
  await part("perrin-left", async () => { // the patrol left unfinished: on visiting day it's all put away, and the beach is itself again
    if (!(await page.evaluate(() => !!window.__lull.scene().story.scripts["inc.patrol.rocks"]))) return;
    const M = "gl-hq-cove", lights = () => page.evaluate(async () => { const p = window.__lull.scene().painted; return p.some.filter((s) => s.view.visible).length; }), look = async (stage) => { await set(stage, {}, M, 12, 9); await page.waitForFunction(() => window.__lull.scene().painted?.ready); await page.waitForTimeout(300); return lights(); };
    await homecoming("g51", { "recruited.saran": true, "met.saran": true, party: "fizz", "recruited.fizz": true, "met.fizz": true }); const none = await look("g51"); check(await seen("hq-in-saran"), "Saran is on the beach");
    for (const sea of [false, true]) {
      await talk("inc-perrin", "g51", M); await pick("Bring him up to the lighthouse"); await read(); const who = await page.evaluate(() => window.__lull.explore().followers.join()); check(who === "ash", `only Charlee comes along: ${who}`); check(!(await seen("hq-in-saran")), "nobody else is on the beach");
      if (sea) { await pick("Throw a stone in the sea"); await read(); } else { await pick("Leave Perrin well hidden, and come back later"); await read(); check((await page.evaluate(() => window.__lull.explore().followers.join())).includes("fizz"), "friends are back"); }
      check((await look("g51")) > none, "lanterns"); await set("g70", {}, LH, 18, 9); await step(LEFT, (e) => e.feet[0] < 17, 900); check((await f("inc.perrin")) === "gone" && !(await f("inc.patrol")) && (await f("light")) === "day", "visiting day: he has gone home by himself, and it's daylight");
      check((await look("g110")) === none && (await seen("hq-in-saran")) && !(await here()).some((i) => /tired|corporal|gruff/.test(i)), "much later: no lanterns, no troopers, and Saran is back"); if (!sea) { await wipe(); await set("g51", { "quest.inc-perrin.1": true, "inc.on": true, "inc.perrin.met": true }, M, 12, 6); }
    }
  });
  await part("perrin-gone", async () => {
    await homecoming("g66"); check(await f("quest.inc-perrin.1"), "it can start as late as g66"); await set("g70", {}, LH, 18, 9); await step(LEFT, (e) => e.feet[0] < 17, 900); check((await f("inc.perrin")) === "gone" && !(await f("inc.on")), "nobody came: he went home by himself");
    let d = await talk("inc-chalk", "g104", "gl-hq-cove"); check(said(d, /LEAVING THE LAMP ON/), "and left a note"); check(!(await seen("inc-perrin")), "he isn't there as well");
    for (const id of ["inc-hobday", "inc-reddaway"]) { const x = await talk(id, "g110", LH); check(x.said.length && !said(x, /coat|that boy|letters/), `${id} never met him: ${x.said}`); }
    await set("g104", { "inc.perrin.met": true }, LH, 16, 13); for (const [id, re] of [["inc-hobday", /said? goodbye|say goodbye/], ["inc-reddaway", /made up my mind/]]) { const x = await talk(id, "g104", LH); check(said(x, re), `${id} remembers him, if Lee met him and left him there: ${x.said}`); }
    await wipe(); await homecoming("g110"); check(!(await f("quest.inc-perrin.1")), "never after the war");
  });

  /** After the flower pot, one tile at a time, round whatever stands in between. */
  const chase = async (st) => {
      await set(st, {}, LH, 13, 14); let held = -1, still = 0, was = ""; for (let t = 0; t < 500; t++) { const v = await page.evaluate(() => { const s = window.__lull.scene(), a = s.shown.find((x) => x.a.id === "inc-out1")?.a; if (!a || window.__lull.explore().dialog) return null; const f = s.feetTile(), to = [Math.round(a.x), Math.round(a.y)], from = { [f.join()]: null }, todo = [f]; for (const [x, y] of todo) { if (x === to[0] && y === to[1]) break; for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const n = [x + dx, y + dy], k = n.join(); if (k in from || s.map.solidAt(...n) || s.shown.some((o) => o.a !== a && Math.round(o.a.x) === n[0] && Math.round(o.a.y) === n[1])) continue; from[k] = [x, y]; todo.push(n); } } let at = to; while (from[at.join()] && from[at.join()].join() !== f.join()) at = from[at.join()]; return { f, at }; });
        if (!v) break; const pos = await page.evaluate(() => { const e = window.__lull.explore(); return `${Math.round(e.x)},${Math.round(e.y)}`; }); still = pos === was ? still + 1 : 0; was = pos; if (still > 5) { if (held >= 0) await hold(held, false); held = -1; still = 0; await step([UP, LEFT, DOWN, RIGHT][t % 4], (e) => e.dialog, 260); continue; } // caught on a corner: a step to the side, as anybody would
        const [dx, dy] = [v.at[0] - v.f[0], v.at[1] - v.f[1]], k = dx > 0 ? RIGHT : dx < 0 ? LEFT : dy > 0 ? DOWN : UP; if (k !== held) { if (held >= 0) await hold(held, false); await hold(k, true); held = k; } await page.waitForTimeout(50); } if (held >= 0) await hold(held, false);
  };
  /** Marnie's bag (hqchallenges.py), if it's in the game: what each of the five wants, wrong first if asked. */
  const coax = async (i, d, wrong) => {
    if (!d.choosing) return d; const BAG = ["The warm brick, wrapped in a sock", "The dark box, with a lid", "The bucket of sea water", "The bunch of flowers", "The spare flower pot, a size bigger"], want = [4, 0, 1, 2, 3][i - 1];
    if (wrong) for (let k = 0; k < 5; k++) if (k !== want) { await pick(BAG[k]); d = await read(); check(d.said.length === 1 && d.choosing && !(await f(`inc.escape.out${i}`)), `${i}, not that: ${d.said}`); }
    await pick(BAG[want]); d = await read(); return d;
  };
  for (const way of ["owned", "covered"]) await part(`escape-${way}`, async () => {
    const DONE = { "quest.inc-perrin.1": true, "quest.inc-perrin.end": true, "inc.perrin": "sent", "inc.perrin.sent": true, "inc.perrin.later": true };
    const kith = () => page.evaluate(() => JSON.stringify(window.__lull.game.kith ?? null)), before = await kith();
    await homecoming("g51", { ...DONE, "hq.kennel1": null, "base.lv.kennel": 0 }); check(!(await f("quest.inc-escape.1")), "no kennel, no escape");
      await wipe(); let d = await homecoming(way === "owned" ? "g60" : "g52", DONE); const st = way === "owned" ? "g60" : "g52"; check(said(d, /flower pot/), `it starts at ${st}`);
      if (way === "covered" && (await page.evaluate(() => !!window.__lull.scene().story.scripts["inc.escape.coax1"]))) { await chase(st); d = await read(); { const b = await talk("inc-sat1", st, LH); check(said(b, /sitting very still/) && !b.choosing, "it can be talked to, from the front"); } check((await f("inc.escape.sat")) && !(await f("inc.escape.out1")) && (await seen("inc-sat1")) && !(await seen("inc-out1")), "caught before he has met Marnie: it sits down, and doesn't run off again"); }
      d = await talk("inc-marnie", st, LH); check(said(d, /not lost/), "Marnie says that they're safe"); const marnie = (await flags())["quest.inc-escape.2"]; check(!marnie, "not done yet");
      for (const [i, m] of [[2, "gl-in-hq-cottage"], [3, "gl-in-hq-cellar"], [4, "gl-hq-cove"], [5, LH]]) { d = await talk(`inc-out${i}`, st, m); d = await coax(i, d, way === "owned" && i > 3); check(d.said.length > 0 && (await f(`inc.escape.out${i}`)) && !(await seen(`inc-out${i}`)), `critter ${i} goes home: ${d.said}`); }
      // the flower pot runs: chase it
      // the way there, one tile at a time, round whatever stands in between
      if (await f("inc.escape.sat")) d = await talk("inc-sat1", st, LH); else { await chase(st); d = await read(); }
      d = await coax(1, d, way === "owned"); check(await f("inc.escape.out1"), "the flower pot is caught"); check((await f("inc.escape.n")) === 5 && (await f("quest.inc-escape.2")), "all five are home");
      d = await talk("inc-marnie", st, LH); check(said(d, /half a sandwich/) && d.options.length === 3, "whose fault was it?"); if (await there("escape") && (await f("inc.escape.bag"))) check(said(d, /Five out of five/) === (way === "covered"), "she notices when every one was right first time"); await pick("Blame the newt in the flower pot"); d = await read(); check(said(d, /can't reach the latch/) && d.options.length === 3, "not the newt's");
      const c0 = await f("have.pasty") ?? 0; await pick(way === "owned" ? "Say nothing, and look at Minnow" : '"It was me. Sorry, Marnie."'); d = await read(); check((await f(`inc.escape.${way}`)) && !(await f("inc.on")) && (await f("have.pasty")) === c0 + 1, `${way}: done`);
      await set(st, {}, LH, 16, 13); check(!(await seen("inc-marnie")) && (await seen("inc-sign")), "they've gone in, and there's a sign");
      d = await talk("inc-sign", st, LH); check(said(d, way === "owned" ? /ASSISTANT KEEPER/ : /THIS MEANS LEE/), "the sign says whose fault it was"); d = await talk("inc-minnow-in", st, "gl-in-hq-kennel"); check(d.said.length > 0, "Minnow is in the kennel");
      await set(way === "owned" ? "g61" : "g53", {}, LH, 18, 9); await step(LEFT, (e) => e.feet[0] < 17, 900); check(await f("inc.escape.later"), "later");
      if (way === "covered") { d = await talk("inc-minnow-in", "g69", "gl-in-hq-kennel"); check(said(d, /I told her/), "Minnow owns up by herself"); d = await talk("inc-sign", "g69", LH); check(said(d, /crossed out/), "and the sign is put right"); }
      if (way === "covered") { await set("g104", { "inc.escape.told": false }, "gl-in-hq-kennel", 5, 6); d = await talk("inc-minnow-in", "g104", "gl-in-hq-kennel"); check(said(d, /I told her/), "if Lee hasn't been back since, she tells him that first"); }
      d = await talk("inc-minnow-in", "g104", "gl-in-hq-kennel"); check(said(d, /not one of them ran/), "much later"); d = await talk("inc-marnie-in", "g104", "gl-in-hq-kennel"); check(d.said.length > 0, "Marnie");
    check((await kith()) === before, "Lee's own critters were never touched");
  });

  const DONE = { ...Object.fromEntries(["perrin", "escape"].flatMap((i) => [[`quest.inc-${i}.1`, true], [`quest.inc-${i}.end`, true], [`inc.${i}.later`, true]])) }, after = async (stage) => { await set(stage, {}, LH, 18, 9); await step(LEFT, (e) => e.feet[0] < 17, 900); };
  for (const way of ["job", "firm"]) await part(`larder-${way}`, async () => {
    let d = await homecoming("g54", DONE); check(said(d, /ABOUT a cheese/), "it starts"); d = await talk("inc-pettifer", "g54", LH); check(said(d, /count to eleven/), "Miss Pettifer tells Lee"); check(!(await seen("inc-joss")), "nobody on the headland yet");
    for (const [i, m] of [[1, LH], [2, "gl-in-hq-cottage"], [3, "gl-in-hq-cellar"]]) { await set("g54", {}, "gl-hq-cove", 12, 6); check(!(await seen("inc-joss")), "nobody in the cove until the blanket is found"); d = await talk(`inc-clue${i}`, "g54", m); check(await f(`inc.larder.clue${i}`), `clue ${i}: ${d.said}`); }
    const hard = await page.evaluate(() => !!window.__lull.scene().story.scripts["inc.larder.guess"]);
    if (hard && way === "job") { // its challenge, if it's in the game: who, and where
      check(!(await f("quest.inc-larder.3")), "three clues aren't an answer yet"); d = await talk("inc-pettifer", "g54", LH); check(said(d, /who's been at my cheese/) && d.options.length === 5, "Miss Pettifer asks what he thinks");
      if (way === "job") { // everything wrong first
        await pick("Two of the kennel critters, a big one and a small one"); d = await read(); check(said(d, /biscuit tin/) && !d.choosing, "not the critters: look in the tin again"); d = await talk("inc-clue2", "g54", "gl-in-hq-cottage"); check(said(d, /SORRY/) && (await f("inc.larder.n")) === 3, "the clue is still there, and counts once");
        d = await talk("inc-pettifer", "g54", LH); await pick("One very hungry sailor"); d = await read(); check(said(d, /footprints/), "not a sailor: look at the footprints again");
        d = await talk("inc-pettifer", "g54", LH); await pick("Forewoman Snooze: she's up all night"); d = await read(); check(said(d, /I heard that/) && (await f("inc.larder.blamed")), "Snooze heard that"); d = await talk("hq-stores", "g54", LH); check(said(d, /EATING CHEESE/), "the stores are shut"); d = await talk("inc-pettifer", "g54", LH); check(said(d, /sorry to Forewoman Snooze/) && !d.choosing, "sorry first");
        d = await talk("snooze-lh", "g54", LH); await pick("Well, DO you?"); d = await read(); check(said(d, /hiccups/), "that isn't sorry"); d = await talk("snooze-lh", "g54", LH); await pick("I'm sorry. I should have looked harder"); d = await read(); check(said(d, /who's hungry/) && !(await f("inc.larder.blamed")), "that is"); d = await talk("hq-stores", "g54", LH); check(!said(d, /EATING CHEESE/), "the stores are open again"); await page.evaluate(() => { const s = window.__lull.scene(); s.shop?.open && s.shop.close?.(); });
        d = await talk("inc-pettifer", "g54", LH); await pick("Go and look at the clues again"); await read(); d = await talk("inc-pettifer", "g54", LH); }
      await pick("Somebody grown up, with a small child"); d = await read(); check(said(d, /where are they now/) && d.options.length === 4, "who: right");
      if (way === "job") { await pick("Up at the top of the tower"); d = await read(); check(said(d, /blanket/), "not the tower"); d = await talk("inc-pettifer", "g54", LH); check(said(d, /where have they got to/), "she remembers the first half"); await pick("On a ship, far away by now"); await read(); } else { await pick("Go and look at the clues again"); await read(); }
      d = await talk("inc-pettifer", "g54", LH); await pick("Down in the cove"); d = await read(); check(said(d, /Wet sand/) && (await f("quest.inc-larder.3")), "where: right"); d = await talk("inc-pettifer", "g54", LH); check(said(d, /Two of them/), "and she wonders which comes first"); }
    d = await talk("inc-joss", "g54", "gl-hq-cove"); check(said(d, /on holiday/) && d.options.length === 3, "Joss and Elsie"); await pick("Go away and think about it"); await read(); d = await talk("inc-joss", "g54", "gl-hq-cove"); check(said(d, /still here/), "they wait");
    await pick(way === "job" ? "Offer him a job in the stores, and a fair share" : "It has to stop. Pay it all back, and find work in town"); await read(); check((await f(`inc.larder.${way}`)) && !(await f("inc.on")), `${way}: done`);
    const first = await talk("inc-pettifer-after", "g54", LH); check(said(first, /without me/) === (hard && way === "firm"), "Miss Pettifer notices if he found them by himself"); await after("g55"); check(await f("inc.larder.later"), "later"); const second = await talk("inc-pettifer-after", "g55", LH), third = await talk("inc-pettifer-after", "g104", LH); check(new Set([first, second, third].map((x) => x.said.join())).size === 3 && third.said.length === 1, "Miss Pettifer has three different things to say");
    if (way === "job") { await set("g55", { glSavedCrew: true, "met.gale": null, ...built(1) }, "gl-in-hq-hall", 6, 7); await hold(DOWN, true); for (let t = 0; t < 3000; t += 60) { await page.waitForTimeout(60); if ((await ex()).map === LH) break; } await hold(DOWN, false); await read(); await step(LEFT, (e) => e.feet[0] <= 11, 2500); check((await ex()).feet[0] <= 12, `out of the hall and away, with everybody about: ${(await ex()).feet}`); await set("g55", { glSavedCrew: null }, LH, 16, 13); }
    if (way === "job") { for (const id of ["inc-joss-after", "inc-elsie-after"]) { const a = await talk(id, "g55", LH), b = await talk(id, "g104", LH); check(a.said.length && b.said.length && a.said[0] !== b.said[0], `${id} lives here now`); } } else { d = await talk("inc-list", "g55", LH); check(said(d, /FOUR BISCUITS, PAID/), "the list, paid"); }
  });
  for (const way of ["drawer", "meeting", "board"]) await part(`spoon-${way}`, async () => {
    const D2 = { ...DONE, "quest.inc-larder.1": true, "quest.inc-larder.end": true, "inc.larder.later": true, "hurtle.done": null };
    let d = await homecoming("g55", { ...D2, "kd.broken.clanghammer": true, "amends.clanghammer.1": true }); check(!(await f("quest.inc-spoon.1")), "not while Snooze has bigger things to be cross about"); await wipe();
    d = await homecoming("g55", { ...D2, "kd.broken.clanghammer": null, "amends.clanghammer.1": null }); check(said(d, /about a spoon/), "it starts");
    if (way === "drawer") { await set("g55", { "kd.broken.clanghammer": true }, LH, 18, 9); await step(LEFT, (e) => e.feet[0] < 17, 900); check((await f("inc.spoon")) === "dropped" && !(await f("inc.on")) && !(await seen("inc-notice")), "if Lee marches on her home, nobody mentions it again"); await wipe(); await homecoming("g55", { ...D2, "kd.broken.clanghammer": null }); }
    if (await page.evaluate(() => !!window.__lull.scene().story.scripts["inc.spoon.gilda"])) { // its challenge, if it's in the game: calm it down, and find out why
      const T = async () => (await f("inc.spoon.t")) ?? 0, S = async (id, line) => { d = await talk(id, "g55", LH); if (line) { await pick(line); d = { ...(await read()), first: d.said }; } return d; }, deep = "What happens when you've counted them?", why = "Who came to the meeting?";
      d = await S("inc-gilda"); check(said(d, /from her first/), "Gilda sends him to Snooze first"); d = await S("snooze-lh"); check(said(d, /Forty spoons/) && !d.options.includes(deep) && !d.options.includes("I'll go") && !d.options.includes("I'm ready to settle this"), "Snooze first; he doesn't know what to ask yet"); await pick("I'll listen a bit more first"); await read(); check((await T()) === 0, "listening winds nobody up");
      if (way === "board") { // badly first, and mended
        await S("snooze-lh", "It's only a spoon"); check((await T()) === 1 && (await seen("inc-side1")), "making light of it: a sign goes up"); await S("mayor-lh", "Couldn't you just shout?"); check((await T()) === 2 && (await seen("inc-side2")), "and another");
        d = await S("snooze-lh"); check(said(d, /SIGNS/) && !d.choosing, "now she won't talk"); d = await S("mayor-lh"); check(said(d, /SIGNS/) && !d.choosing, "nor will he"); d = await S("inc-peck"); check(said(d, /Hers went up first/) && (await T()) === 2, "Mr Peck won't go first"); await S("inc-gilda", "Yours!"); check((await T()) === 3 && (await seen("inc-side3")), "taking sides: a chalk line"); await S("inc-gilda", "Yours!"); check((await T()) === 3, "and it can't get any worse"); for (const id of ["inc-side1", "inc-side2", "inc-side3"]) check((await S(id)).said.length === 1, `${id} can be read`);
        await S("inc-gilda", "Nobody's. Could the sign come down, please?"); check(!(await seen("inc-side1")) && (await T()) === 3, "Gilda's comes down"); await S("inc-peck"); check((await T()) === 0 && !(await seen("inc-side2")) && !(await seen("inc-side3")), "and then his, and the line"); }
      d = await S("mayor-lh"); check(!d.options.includes(why) && d.options.includes("I'm ready to settle this"), "he may settle it now, one way or the other"); await pick("I'm ready to settle this"); d = await read(); check(d.options.length === 3 && !d.options.some((o) => /counts/.test(o)), "only two sides to take, so far"); await pick("Not yet"); await read();
      if (way === "board") { d = await S("inc-gilda"); check(said(d, /at the DOOR/), "what Gilda saw"); d = await S("snooze-lh", deep); check(said(d, /walked in/), "why Snooze counts"); d = await S("mayor-lh", "I'm ready to settle this"); check(d.options.length === 3, "one half isn't enough"); await pick("Not yet"); await read(); d = await S("inc-peck"); check(said(d, /ALWAYS says a word/), "what Mr Peck saw"); d = await S("mayor-lh", why); check(said(d, /some use to somebody/), "why the Mayor wants a meeting"); check((await T()) === 0, "and nobody is wound up"); }
    } else {
    d = await talk("snooze-lh", "g55", LH); check(said(d, /Forty spoons/) && !d.options.includes("I'm ready to settle this"), "Snooze's side"); await pick("It's only a spoon"); await read();
    d = await talk("mayor-lh", "g55", LH); check(said(d, /perfectly good spoon/) && d.options.includes("I'm ready to settle this"), "the Mayor's side, and then Lee may settle it"); await pick("I'm ready to settle this"); d = await read(); check(d.options.length === 3 && !d.options.some((o) => /counts/.test(o)), "only two sides to take, so far"); await pick("Not yet"); await read();
    d = await talk("snooze-lh", "g55", LH); check(!d.options.includes("I'll go"), "the spoon comes before anything else she wants"); await pick("It's only a spoon"); await read();
    if (way === "board") { d = await talk("mayor-lh", "g55", LH); await pick("Who came to the meeting?"); d = await read(); check(said(d, /some use to somebody/), "why the Mayor wants a meeting"); d = await talk("mayor-lh", "g55", LH); await pick("I'm ready to settle this"); d = await read(); check(d.options.length === 3, "one half isn't enough"); await pick("Not yet"); await read(); d = await talk("snooze-lh", "g55", LH); await pick("What happens when you've counted them?"); d = await read(); check(said(d, /walked in/), "why Snooze counts"); }
    }
    d = await talk("snooze-lh", "g55", LH); await pick("I'm ready to settle this"); await read(); await pick({ drawer: "Snooze is right. The spoon goes back", meeting: "The Mayor is right. He can keep the spoon", board: "One of you counts. One of you calls. Do it together" }[way]); d = await read(); check((await f(`inc.spoon.${way}`)) && !(await f("inc.on")), `${way}: settled`);
    d = await talk(way === "board" ? "inc-homeboard" : "inc-notice", "g55", LH); check(d.said.length === 1, `there's something to see: ${d.said}`); d = await talk("mayor-lh", "g55", LH); check(d.said.length === 1, `the Mayor has something to say about it: ${d.said}`); d = await talk("mayor-lh", "g55", LH); check(said(d, /ANNOUNCING/), "and then he is himself again"); await after("g56"); check(await f("inc.spoon.later"), "later");
    for (const id of ["mayor-lh", "snooze-lh"]) { const a = await talk(id, "g104", LH), b = await talk(id, "g104", LH); if (!a.said.length) console.log(JSON.stringify(a), await page.evaluate(() => JSON.stringify(window.__lull.game.flags))); check(a.said.length === 1 && a.said[0] !== b.said[0], `${id}, much later, once: ${a.said}`); }
  });
  const CROSS = { "gl-emberglen": [16, 19], "gl-sunmarch": [14, 18], "gl-frostmoor": [13, 18] }, away = async (stage, map, more = {}) => { await set(stage, { ...BASE, ...more }, map, ...CROSS[map]); await hold(UP, true); for (let t = 0; t < 3500; t += 60) { await page.waitForTimeout(60); const e = await ex(); if (e.dialog || e.feet[1] <= CROSS[map][1] - 5) break; } await hold(UP, false); await page.waitForTimeout(150); return read(); };
  const GULL = /gull lands/, quest = async (id, k) => await f(`quest.inc-${id}-note.${k}`);
  await part("nudge", async () => {
    let d = await away("g50", "gl-emberglen"); check(!said(d, GULL), "no gull while the chiefs are shouting"); d = await away("g54", "gl-emberglen"); check(!said(d, GULL), "nor while the spring is dying");
    d = await away("g51", "gl-emberglen", { "tut.ledger": null }); check(!said(d, GULL), "nor before Lee knows what the ledger is"); d = await away("g51", "gl-emberglen"); check(said(d, GULL) && said(d, /FUNNY SORT OF WEATHER/) && (await quest("perrin", 1)) && (await f("inc.lift")), "a note from Nan, and a lift, as there is no dock");
    check((await ex()).stage === "g51", "the story hasn't moved"); d = await away("g52", "gl-emberglen"); check(!said(d, GULL), "one note at a time");
    await set("g52", { "hq.dock1": true, "base.lv.dock": 1 }, "gl-emberglen", 16, 19); check((await seen("hq-boat-gl-emberglen")) && !(await seen("inc-lift-gl-emberglen")), "once there's a dock, it's the usual boat");
    const boat = await talk("hq-boat-gl-emberglen", "g52", "gl-emberglen"); check(boat.options.includes("Yes, back to the lighthouse"), "Ami's boat is there"); await pick("Yes, back to the lighthouse"); await read(); await hold(UP, true); for (let t = 0; t < 4000; t += 60) { await page.waitForTimeout(60); if ((await ex()).dialog) break; } await hold(UP, false); d = await read(); check(said(d, /wind gets up/) && !(await quest("perrin", 1)), "home: the storm, and the note is put away");
    d = await away("g62", "gl-sunmarch"); check(!said(d, GULL), "no notes while Perrin is waiting"); await wipe();
    const had = { "quest.inc-perrin.1": true, "quest.inc-perrin.end": true, "inc.perrin.later": true }; // the thief is written about before there was ever a kennel: he still comes first
    d = await away("g62", "gl-sunmarch", { ...had, "hq.kennel1": null, "base.lv.kennel": 0 }); check(said(d, /MICE/) && (await quest("larder", 1)), "the next note"); await homecoming("g63", { ...had, "hq.kennel1": true, "base.lv.kennel": 1 }); check((await f("quest.inc-larder.1")) && !(await f("quest.inc-escape.1")), "what Nan wrote about happens first");
    await wipe(); d = await away("g64", "gl-frostmoor", had); check(said(d, /NOTHING IS ON FIRE/), "Frostmoor"); await set("g70", {}, LH, 18, 9); await step(LEFT, (e) => e.feet[0] < 17, 900); check(!(await quest("escape", 1)) && !(await f("inc.note")), "an old note is put away on visiting day"); d = await away("g64", "gl-frostmoor"); check(!said(d, /ON FIRE/), "never the same note twice");
    // the story brings him home at g60: two may happen, never at once
    await wipe(); await homecoming("g60"); check((await f("quest.inc-perrin.1")) && !(await f("quest.inc-escape.1")), "g60: the first"); await homecoming("g60", { "quest.inc-perrin.end": true, "inc.on": false }); check(await f("quest.inc-escape.1"), "g60: the second, once the first is over"); await homecoming("g60", { "quest.inc-escape.end": true, "inc.on": false }); check(!(await f("quest.inc-larder.1")), "g60: no third");
  });
  // no dock: Ami comes to fetch him, waits, and brings him back; then it's over
  // after the sad scene at Frostmoor nothing starts by itself, but a note from Nan is still kept
  await part("sad", async () => {
    await wipe(); let d = await homecoming("g69"); check(!d.said.length && !(await f("inc.on")), "g69: nothing starts by itself");
    await wipe(); d = await homecoming("g69", { "inc.note": true, "inc.perrin.told": true, "quest.inc-perrin-note.1": true }); check(said(d, /wind gets up/), "g69: but what Nan wrote about does");
  });
  for (const [stage, map, from] of [["g62", "gl-sunmarch", "Sunmarch"], ["g64", "gl-frostmoor", "Frostmoor"]]) await part(`lift${from}`, async () => {
      let d; const none = { "hq.dock1": null, "base.lv.dock": 0 }, lift = `inc-lift-${map}`, go = async () => { const a = await talk(lift, stage, map); if (!a.options.length) console.log("instead:", a.said); await pick("Yes, back to the lighthouse"); return read(); }, ret = async (who = "inc-lift-home") => { d = await talk(who, stage, LH); check(d.options.join() === `Sail to ${from},Not now`, `${from}: back to where he was, and nowhere else`); await pick(`Sail to ${from}`); return read(); };
      await set(stage, { ...BASE, ...none }, map, ...CROSS[map]); check(!(await seen(lift)), `${from}: no boat before the note`); d = await away(stage, map, none); check(said(d, GULL) && (await seen(lift)), `${from}: the note, and Ami's boat`);
      d = await go(); check(d.map === LH && (await f("quest.inc-lift.1")), `${from}: home, and the notebook says how to get back`); d = await ret("marisol-lh"); check(d.map === map && (await seen(lift)) && (await f("inc.note")), `${from}: back too soon: she'll still take him`);
      await go(); await hold(UP, true); for (let t = 0; t < 4000; t += 60) { await page.waitForTimeout(60); if ((await ex()).dialog) break; } await hold(UP, false); d = await read(); check(said(d, /wind gets up/) && !(await f("inc.note")), `${from}: what it was about`);
      d = await ret(); check(d.map === map && (await seen(lift)), `${from}: back in the middle of it: she'll still take him home`); await go(); await set(stage, { "quest.inc-perrin.end": true, "inc.on": false }, LH, 16, 17); check(await seen("inc-lift-home"), `${from}: errand done, she's still waiting`);
      d = await ret(); check(d.map === map && !(await seen(lift)) && !(await f("inc.lift")) && !(await f("quest.inc-lift.1")) && d.stage === stage, `${from}: back where he was, the lift is over, and so is the errand`); d = await away(stage, map); check(!said(d, GULL), `${from}: no second note that stage`);
      if (from === "Sunmarch") { await wipe(); await homecoming("g60", none); check((await f("inc.on")) && (await f("inc.lift")), "something starts at g60, and the story takes him away"); await away("g62", map, none); check((await seen(lift)) && (await f("quest.inc-lift2.1")), "Ami will take him home to finish it"); await go(); check(!(await f("quest.inc-lift2.1")), "home"); await ret(); }
  });
  await part("oldsave", async () => { // a game saved half way through a gentle version goes on in the challenge
    const on = (id, more) => ({ ...BASE, ...DONE, "quest.inc-perrin.end": id !== "perrin", "quest.inc-escape.end": id !== "escape", [`quest.inc-${id}.1`]: true, "inc.on": true, "inc.last": "g54", ...more }); let d;
    await set("g54", on("perrin", { "inc.perrin.met": true }), "gl-hq-cove", 12, 6); d = await talk("inc-perrin", "g54", "gl-hq-cove"); check(said(d, /still here/) && d.options.includes("Bring him up to the lighthouse"), "Perrin, met already"); await pick("Ask what people up on the headland think first"); await read(); await wipe();
    await set("g54", on("escape", { "inc.escape.n": 2, "inc.escape.out2": true, "inc.escape.out3": true }), LH, 16, 13); d = await talk("inc-out5", "g54", LH); check(d.said.length === 1, "the loftbuck, two home already"); if (await page.evaluate(() => !!window.__lull.scene().story.scripts["inc.escape.coax5"])) { check(!d.choosing && !(await f("inc.escape.out5")), "no bag yet: it won't budge"); await talk("inc-marnie", "g54", LH); check(await f("inc.escape.bag"), "Marnie gives him the bag"); d = await talk("inc-out5", "g54", LH); d = await coax(5, d); } check((await f("inc.escape.n")) === 3, "three home"); await wipe();
    await set("g54", on("larder", { "quest.inc-larder.2": true, "inc.larder.n": 3, "inc.larder.clue1": true, "inc.larder.clue2": true, "inc.larder.clue3": true }), LH, 16, 13); d = await talk("inc-pettifer", "g54", LH); check(said(d, /who's been at my cheese|Two of them/), "Miss Pettifer, all the clues found"); if (d.choosing) { await pick("Go and look at the clues again"); await read(); } await wipe();
    await set("g54", on("spoon", { "inc.spoon.s": true, "inc.spoon.why1": true }), LH, 16, 13); d = await talk("mayor-lh", "g54", LH); check(said(d, /perfectly good spoon/) && (await f("quest.inc-spoon.2")), "the Mayor, once Snooze has been heard"); await pick("I'm ready to settle this"); d = await read(); check(d.options.length === 3, "and it can be settled"); await pick("Not yet"); await read();
  });
  await part("late", async () => { // everything else can still be met once the war is over, one after another
    for (const id of ["escape", "larder", "spoon"]) { if (!(await there(id))) continue; await homecoming("g110"); check(await f(`quest.inc-${id}.1`), `${id} starts at g110`); await homecoming("g110"); await set("g110", { [`quest.inc-${id}.end`]: true, "inc.on": false }, LH, 16, 13); await read(); check((await f(`inc.${id}.before`)) === undefined, "and nobody says that they were here before"); }
    await homecoming("g110"); check(!(await f("inc.on")), "then all is quiet");
  });
  await part("quiet", async () => {
    await homecoming("g36", { "hq.kennel1": null, "base.lv.kennel": 0, "chair.snooze": null }); check(!(await f("quest.inc-perrin.1")), "no storm on the eve of sailing"); await wipe();
    // not while anything else is going on
    for (const [why, stage, more] of [["Bodge is waiting", "g36", { "riftScene.clanghammer": null }], ["Grimma is waiting", "g60", { "riftScene.emberglen": null }], ["Pasang is waiting", "g51", { "kd.own.yak-pass": "lee" }], ["a broken realm's envoy is waiting", "g51", { "kd.own.yak-pass": null, "kd.broken.emberglen": true }], ["visiting day", "g70", { "kd.broken.emberglen": null }], ["the lamp is out", "g79", {}], ["the ledger isn't explained", "g51", { "tut.ledger": null }], ["before the council", "g35", {}]]) {
      await homecoming(stage, more); check(!(await flags())["inc.on"], `nothing starts: ${why}`); await wipe(); }
  });
  if (errs.length) fail(errs.join("\n")); else ok("no page errors");
} finally { await b.close(); server.close(); }
console.log(failed ? "hqincidents: FAILED" : "hqincidents: passed");
