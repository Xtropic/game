// The rooms inside the lighthouse's buildings, with an Xbox pad (navigator.getGamepads faked; no key is pressed): up to each marker,
// "Go inside?", out again by the door; who is home; what comes with a level; and that all of it is shut in the raid and on visiting day.
import { createRequire } from "node:module"; const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url));
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
let failed = false; const fail = (m) => { console.error("FAIL:", m); failed = true; process.exitCode = 1; }, ok = (m) => console.log("ok:", m), check = (c, m) => (c ? ok(m) : fail(m));
mkdirSync("test-results", { recursive: true });
const LH = "gl-lighthouse", A = 0, UP = 12, DOWN = 13, LEFT = 14, RIGHT = 15;
const HOME = ["lhamo", "fizz", "tock", "mo", "wren", "crumb", "bertram", "roya", "hesketh", "saran", "beachkid"];
// the lighthouse's lessons start by themselves the first time Lee is there: they have all been had; and no incident (hqincidents.mjs) starts in the middle of this
const LESSONS = {"inc.on": true, "tut.ledger": true, "thanked.humdrum.lhamo": true, "pinned.humdrum.lhamo": true, "thanked.humdrum.wren": true, "pinned.humdrum.wren": true, "thanked.muddlewood.nan": true, "pinned.muddlewood.nan": true, "thanked.morning.azar": true, "pinned.morning.azar": true};
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { width: 640, height: 360 } }); page.setDefaultTimeout(60000);
  await page.addInitScript(() => { const pad = { id: "Xbox Wireless Controller (STANDARD GAMEPAD)", index: 0, connected: true, mapping: "standard", timestamp: 0, axes: [0, 0, 0, 0], buttons: Array.from({ length: 17 }, () => ({ pressed: false, touched: false, value: 0 })) }; window.__pad = pad; navigator.getGamepads = () => [pad, null, null, null]; });
  const errs = []; page.on("pageerror", (e) => errs.push(e.stack.slice(0, 400)));
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.waitForFunction(() => window.__lull?.explore);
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

  // the cottage: the first time its door says what it always said, and then it opens
  await set("g30", { "chair.nan": null }, LH, 13, 7);
  let d = await step(UP, (e) => e.dialog || e.map !== LH); check(d.map === "gl-in-hq-cottage" && d.said.some((t) => /toast and old books/.test(t)), "Nan's cottage opens at once, with its old line first");
  d = await step(DOWN, (e) => e.map === LH); check(d.map === LH && d.feet[0] === 12 && d.feet[1] === 6, "out again under the cottage door");
  d = await step(UP, (e) => e.map !== LH); check(d.map === "gl-in-hq-cottage" && !d.said.length, "the second time it just opens");
  check(!(await here()).some((i) => i.startsWith("hq-in-")), "nobody has moved in yet");
  // nothing built: no markers
  await set("g37", {}, LH, 25, 11); check(!(await here()).some((i) => /^hq-b-/.test(i)), "no way in before anything is built");
  // each building: its marker says what it said, then asks
  await set("g51", { ...built(1), ...Object.fromEntries(HOME.flatMap((r) => [[`recruited.${r}`, true], [`met.${r}`, true]])) }, LH, 25, 10);
  for (const [id, x, y, was] of [["workshop", 25, 9, /^The workshop\./], ["kennel", 5, 13, /^The critter kennel\./], ["hall", 14, 14, /council calls/], ["garden", 22, 4, /herb/i]]) {
    await set("g51", {}, LH, x, y + 1); await face(UP); await btn(A); d = await read(); check(d.said.some((t) => was.test(t.replace(/^"/, ""))) && d.options.join() === "Go in,Not now", `the ${id}'s marker says its line, then asks`);
    await pick("Not now"); check((await ex()).map === LH, `not now: still outside the ${id}`);
    await face(UP); await btn(A); await read(); await pick("Go in"); d = await read(); check(d.map === `gl-in-hq-${id}`, `into the ${id}`);
    const who = (await here()).filter((i) => i.startsWith("hq-in-")); check(who.length >= 2, `friends at home in the ${id}: ${who.map((w) => w.slice(6))}`);
    d = await step(DOWN, (e) => e.map === LH); check(d.map === LH && d.feet[0] === x && d.feet[1] === y + 1, `out of the ${id}, under its door`);
  }
  // somebody who travels with Lee isn't at home as well
  await page.evaluate(() => { const s = window.__lull.scene(); window.__lull.game.flags.party = "fizz"; s.syncParty?.(); }); await set("g51", { party: "fizz" }, "gl-in-hq-workshop", 5, 6);
  const trav = await page.evaluate(() => window.__lull.scene().baseStaying().includes("fizz")); check(!trav && !(await here()).includes("hq-in-fizz"), "Fizz isn't in the workshop while travelling with Lee"); await set("g51", { party: null }, "gl-in-hq-workshop", 5, 6);
  // levels
  const things = () => page.evaluate(() => window.__lull.scene().painted.some.filter((s) => s.view.visible).length);
  await page.waitForFunction(() => window.__lull.scene().painted?.ready); await page.waitForTimeout(200);
  const at = () => page.evaluate(() => window.__lull.scene().painted.some.map((s) => (s.view.visible ? 1 : 0)).join("")); const one = await at(); await set("g51", built(3), "gl-in-hq-workshop", 5, 6); await page.waitForFunction(() => window.__lull.scene().painted?.ready); await page.waitForTimeout(300); const three = await at(); check(one !== three && (await things()) > 0, "the workshop changes with its level");
  // under the tower: the trapdoor, the cellar, the cove, and all the way back up
  await set("g51", {}, "gl-lamproom", 9, 8); await face(RIGHT); await btn(A); d = await read(); check(d.options.join() === "Down we go,Not now", "the trapdoor asks first"); await pick("Down we go"); d = await read(); check(d.map === "gl-in-hq-cellar", "down into the cellar");
  await set("g51", {}, "gl-in-hq-cellar", 5, 4); d = await step(DOWN, (e) => e.map === "gl-hq-cove"); check(d.map === "gl-hq-cove", "through the tunnel to the cove"); check((await here()).filter((i) => i.startsWith("hq-in-")).length === 2, "Saran and Hekla are on the beach");
  await set("g51", {}, "gl-hq-cove", 17, 12); d = await step(DOWN, (e) => e.feet[1] >= 14); check(d.map === "gl-hq-cove" && d.feet[1] === 14, "out along the jetty, and no further than its end");
  await set("g51", {}, "gl-hq-cove", 12, 6); d = await step(UP, (e) => e.map !== "gl-hq-cove"); check(d.map === "gl-in-hq-cellar", "back up the tunnel"); await set("g51", {}, "gl-in-hq-cellar", 2, 2); d = await step(UP, (e) => e.map === "gl-lamproom"); check(d.map === "gl-lamproom", "up the ladder to the lamp room");
  // the old keeper's ten brass gulls: the count each time, then the rail, once
  const toast = () => page.evaluate(() => window.__lull.scene().toastLabel.text);
  await set("g51", { ...built(1) }, "gl-in-hq-cellar", 6, 2); await face(UP); await btn(A); d = await read(); check(d.said.some((t) => /ten little pegs/.test(t)) && /none of 10/.test(await toast()), "the rail tells Lee what to look for, and how many he has");
  const GULLS = [[LH, 23, 15, 22, 14], ["gl-in-hq-cottage", 9, 3, 8, 3], ["gl-lamproom", 1, 8, 2, 8], ["gl-in-hq-workshop", 8, 6, 7, 6], ["gl-in-hq-kennel", 2, 6, 3, 6], ["gl-in-hq-hall", 10, 7, 9, 7], ["gl-in-hq-garden", 8, 6, 7, 6], ["gl-in-hq-cellar", 9, 3, 8, 3], ["gl-hq-cove", 20, 9, 19, 9], ["gl-hq-cove", 17, 14, 17, 13]];
  for (const [i, [m, gx, gy, x, y]] of GULLS.entries()) {
    const at = await (async () => { await set("g51", {}, m, m === LH ? 23 : x, m === LH ? 14 : y); return page.evaluate((i) => { const a = window.__lull.scene().shown.find((s) => s.a.id === `hq-gull${i}-find`)?.a; return a && [a.x, a.y]; }, i + 1); })();
    if (!at || at[0] !== gx || at[1] !== gy) { fail(`gull ${i + 1} isn't at ${m} ${gx},${gy}: ${at}`); continue; }
    const fx = m === LH ? 23 : x, fy = m === LH ? 14 : y; await face(gx > fx ? RIGHT : gx < fx ? LEFT : gy > fy ? DOWN : UP); await btn(A); d = await read();
    check(d.said.some((t) => /brass gull|GULL/.test(t)) && new RegExp(i === 9 ? "10 of 10" : `${i + 1} of 10`).test(await toast()), `gull ${i + 1}: ${await toast()}`);
    if (i === 3) { await set("g51", {}, "gl-in-hq-cellar", 6, 2); await page.waitForFunction(() => window.__lull.scene().painted?.ready); await page.waitForTimeout(300); check((await things()) === 4, "four gulls on the rail"); await face(UP); await btn(A); await read(); check(/4 of 10/.test(await toast()), "and the rail counts four"); }
  }
  await set("g51", {}, "gl-in-hq-cellar", 6, 2); const coin = () => page.evaluate(() => window.__lull.game.coin); const c0 = await coin(); await face(UP); await btn(A); d = await read();
  check(d.said.some((t) => /TOLD YOU/.test(t)) && (await coin()) === c0 + 100 && (await flags())["have.gl-brassgull"] === 1, "the reward: 100 coin and the keeper's gull"); await face(UP); await btn(A); await read(); check((await coin()) === c0 + 100, "once only");
  // shut on visiting day and in the raid
  for (const st of ["g70", "g72", "g79", "g80"]) { await set(st, { "hq.cottage.in": true }, LH, 13, 7); check(!(await here()).some((i) => /^hq-b-/.test(i)), `${st}: no markers`); await set(st, { glRaidOver: true }, "gl-lamproom", 9, 8); check(!(await here()).includes("hq-trapdoor"), `${st}: no trapdoor`); await set(st, { glRaidOver: null }, LH, 13, 7); d = await step(UP, (e) => e.dialog || e.map !== LH); check(d.map === LH && d.said.some((t) => /toast and old books/.test(t)), `${st}: the cottage door only says its line`); }
  // a saved game: go in, save, load
  await set("g51", {}, "gl-in-hq-hall", 6, 7); await page.evaluate(() => window.__lull.scene().save("auto")); const saved = await page.evaluate(() => JSON.stringify(window.__lull.saves())); check(/gl-in-hq-hall/.test(saved) || (await page.evaluate(() => Object.values(localStorage).join())).includes("gl-in-hq-hall"), "a game saved in the hall remembers it");
  if (errs.length) fail(errs.join("\n")); else ok("no page errors");
} finally { await b.close(); server.close(); }
console.log(failed ? "hqrooms: FAILED" : "hqrooms: passed");
