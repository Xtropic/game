// God Lee's sound in the real game: played with real key presses, it checks that the right music and effects play at
// the right moment (walking, choosing, a fight and back, a voice) and that the sound settings are remembered.
// Loudness and joins are measured in sound.mjs. Needs a build: npm run build:godlee.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { extname, join } from "node:path";
const root = new URL("../../dist-godlee/", import.meta.url).pathname;
const types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg" };
// one made-up voice line (a two-second tone), so the dip under a voice runs through the real player without any recording
const WHO = "mum", LINE = "Testing, testing.";
const hash = (s) => { let h = 0x811c9dc5; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; } return h.toString(16).padStart(8, "0"); };
const wav = Buffer.alloc(44 + 48000 * 2); wav.write("RIFF", 0); wav.writeUInt32LE(36 + 96000, 4); wav.write("WAVEfmt ", 8); wav.writeUInt32LE(16, 16); wav.writeUInt16LE(1, 20); wav.writeUInt16LE(1, 22); wav.writeUInt32LE(24000, 24); wav.writeUInt32LE(48000, 28); wav.writeUInt16LE(2, 32); wav.writeUInt16LE(16, 34); wav.write("data", 36); wav.writeUInt32LE(96000, 40);
for (let i = 0; i < 48000; i++) wav.writeInt16LE(Math.round(6000 * Math.sin(i / 10)), 44 + i * 2);
const server = createServer(async (req, res) => {
  const path = decodeURIComponent(new URL(req.url, "http://x").pathname), id = hash(`${WHO}|${LINE}`);
  if (path === "/vo/index.json") { res.writeHead(200, { "content-type": "application/json" }); return res.end(JSON.stringify({ [id]: "5".repeat(40) })); }
  if (path === `/vo/${id}.mp3`) { res.writeHead(200, { "content-type": "audio/wav", "content-length": wav.length, "accept-ranges": "bytes" }); return res.end(wav); }
  try { const p = join(root, path.replace(/\/$/, "/index.html")); const body = await readFile(p); res.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); res.end(body); }
  catch { res.writeHead(404); res.end(); }
}).listen(0);
const url = `http://127.0.0.1:${server.address().port}/`;
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; }, ok = (m) => console.log("ok:", m);
const browser = await chromium.launch({ args: ["--autoplay-policy=no-user-gesture-required"] });
try {
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  const errors = []; page.on("pageerror", (e) => errors.push(e.message));
  const ready = () => page.waitForFunction(() => window.__lull?.explore);
  const ex = () => page.evaluate(() => window.__lull.explore());
  const wait = (ms) => page.waitForTimeout(ms), press = async (k) => { await page.keyboard.press(k); await wait(90); };
  const settle = async () => { for (let i = 0; i < 200; i++) { const s = await ex(); if (!s.dialog && !s.fading && !s.busy) return; if (s.dialog) await page.keyboard.press("Enter"); await wait(100); } };
  const cur = () => page.evaluate(() => window.__lull.sound.cur);
  /** Every effect played from here on, as {kind, m, at}. */
  const listen = () => page.evaluate(() => { const a = window.__lull.sound; if (!window.heard) { const real = a.voice.bind(a); a.voice = (k, m, t, d, v, o) => { if (o === a.effects) window.heard.push({ k, m, at: performance.now() }); real(k, m, t, d, v, o); }; const c = a.ctx, mk = c.createOscillator.bind(c); c.createOscillator = () => { window.oscs = (window.oscs ?? 0) + 1; return mk(); }; } window.heard = []; });
  const heard = (k) => page.evaluate((k) => window.heard.filter((h) => !k || h.k === k), k);
  await page.goto(url); await ready(); await page.evaluate(() => localStorage.clear()); await page.reload(); await ready();
  await settle();
  await page.evaluate(() => { const l = window.__lull; Object.assign(l.game.flags, { stage: "g20", scene: "", glNeedle: true, "guide.items": 1, "guide.basics": 1, "guide.wounds": 1, "guide.levels": 1, "tip.sniff": true }); l.goto("gl-puddlebrook", 14, 12); l.refresh(); });
  await press("Shift"); await settle(); await wait(600);
  if (!(await page.evaluate(() => window.__lull.sound.running))) fail("the sound never started"); else ok("sound starts on the first press");
  if ((await cur()) !== "gl-puddlebrook") fail(`Puddlebrook plays ${await cur()}`); else ok("Puddlebrook plays its own theme");

  // walking: feet, at a walking pace
  await listen(); let feet = 0, legs = 0;
  for (; legs < 4 && feet < 3; legs++) { for (const k of ["ArrowRight", "ArrowLeft"]) { await page.keyboard.down(k); await wait(1200); await page.keyboard.up(k); } feet = (await heard("step")).length; } // a slow machine walks slowly too
  if (feet < 3 || feet > 16 * legs) fail(`${feet} footsteps in ${2.4 * legs} seconds of walking`); else ok(`${feet} footsteps in ${2.4 * legs} seconds`);
  await listen(); await wait(900); if ((await heard("step")).length) fail("footsteps while standing still"); else ok("no footsteps while standing still");
  await settle();

  // a choice: moving makes a small tok, picking a bell
  await page.evaluate(() => window.__lull.scene().runner.run([{ choose: "Which?", options: [{ label: "One", do: [] }, { label: "Two", do: [] }] }])); await wait(400);
  await listen(); await page.evaluate(() => { window.oscs = 0; }); await press("ArrowDown"); if (!(await page.evaluate(() => window.oscs))) fail("moving in a choice is silent"); else ok("moving in a choice makes a sound");
  await press("Enter"); await wait(200); if (!(await heard("bell")).length) fail("picking in a choice is silent"); else ok("picking makes a sound"); await settle();

  // menus: every move and every way out is heard
  const tok = async (k, what) => { const n = await page.evaluate(() => window.__lull.sound.asked); await press(k); await wait(150); if ((await page.evaluate(() => window.__lull.sound.asked)) === n) fail(`${what}: silent`); else ok(`${what}: heard`); };
  await press("Escape"); await wait(300); for (const [k, w] of [["ArrowRight", "the menu's next page"], ["ArrowDown", "into the page"], ["ArrowDown", "down the page"], ["Escape", "leaving the menu"]]) await tok(k, w); await settle(); if (await page.evaluate(() => window.__lull.scene().panelUp)) await press("Escape");
  await press("Escape"); await wait(300); await page.evaluate(() => { const m = window.__lull.scene().menu; m.goTab(m.tabs.indexOf("Settings")); m.focus = "list"; m.i = m.settingRows().findIndex((r) => r.label === "Text speed"); }); await tok("ArrowRight", "changing a setting"); await press("Escape"); await wait(200); if (await page.evaluate(() => window.__lull.scene().panelUp)) await press("Escape");
  await listen();

  // a scene asks for a feeling, then hands the place its theme back
  await page.evaluate(() => { window.__lull.game.flags.scene = "sad"; }); await wait(700); if ((await cur()) !== "gl-sad") fail(`a sad scene plays ${await cur()}`);
  await page.evaluate(() => { window.__lull.game.flags.scene = ""; }); await wait(700); if ((await cur()) !== "gl-puddlebrook") fail(`after the scene: ${await cur()}`); else ok("a scene's feeling plays, then the place's theme returns");

  // a fight and back
  await page.evaluate(() => window.__lull.startBattle("gl-crabs")); await wait(900);
  if ((await cur()) !== "gl-bandits") fail(`the crabs fight plays ${await cur()}`); else ok("a scrap plays the scrap theme");
  await page.waitForFunction(() => window.__lull.battle()?.mode === "menu", null, { timeout: 60000 }); await tok("ArrowDown", "moving in the fight's list");
  await press("g"); await wait(300); await tok("ArrowDown", "moving in the guide"); await tok("Escape", "closing the guide"); await wait(200);
  await page.evaluate(() => { const b = window.__lull.battle(); b.autoBattle = true; b.autoTiming = true; for (const u of b.s.units) if (u.side === "foe") u.hp = 1; }); await listen();
  let over = false; for (let i = 0; i < 300 && !over; i++) { over = await page.evaluate(() => (window.__lull.battle()?.mode ?? "over") === "over"); if (!over) { await page.keyboard.press("Enter"); await wait(150); } }
  if (!over) fail(`the fight never ended: ${await page.evaluate(() => JSON.stringify([window.__lull.scene()?.constructor.name, window.__lull.battle()?.debug()]).slice(0, 900))}`); await wait(700);
  const sting = (await heard("flute")).map((h) => h.m).slice(-3).join(); if (sting !== "74,79,79") fail(`winning plays ${sting || "nothing"}`); else ok("winning plays Lee's own three notes");
  if ((await cur()) !== "gl-puddlebrook") fail(`the result screen plays ${await cur()}`); else ok("the place's theme is back while the result shows");
  for (let i = 0; i < 20 && (await page.evaluate(() => !!window.__lull.battle())); i++) await press("Enter"); await settle(); await wait(500);
  if ((await cur()) !== "gl-puddlebrook") fail(`after the fight: ${await cur()}`); else ok("and still there back on the map");

  // a voice: the music steps back while it speaks, then returns
  const dip = () => page.evaluate(() => window.__lull.sound.dip.gain.value);
  await wait(2500); const before = await dip(); if (!(await page.evaluate(([w, l]) => window.__lull.game.voices.play(w, l), [WHO, LINE]))) fail("the test voice did not play");
  const until = async (want, ms) => { let g = await dip(); for (let i = 0; i < ms / 100 && !want(g); i++) { await wait(100); g = await dip(); } return g; }, during = await until((g) => g < 0.45, 5000), after = await until((g) => g > 0.95, 9000);
  if (before < 0.95 || during > 0.5 || after < 0.95) fail(`music level ${before.toFixed(2)}, ${during.toFixed(2)} under a voice, ${after.toFixed(2)} after`); else ok(`the music dips to ${during.toFixed(2)} under a voice and comes back to ${after.toFixed(2)}`);

  // an Xbox lost all its sound, music and voices together, and never got it back (24 December 2026): however it goes, it comes back by itself
  const speaks = () => page.evaluate(async ([w, l]) => { const v = window.__lull.game.voices; v.play(w, l); for (let i = 0; i < 40 && !v.playing; i++) await new Promise((r) => setTimeout(r, 100)); return v.playing; }, [WHO, LINE]);
  for (const [how, break_] of [["the browser closes it", () => window.__lull.sound.ctx.close()], ["a broken number gets into it", () => { const s = window.__lull.sound, b = s.ctx.createBuffer(1, 4800, 48000), n = s.ctx.createBufferSource(); b.getChannelData(0).fill(NaN); n.buffer = b; n.loop = true; /* a filter that has gone wrong stays wrong */ n.connect(s.master); n.start(); }], ["it stands still", () => { const a = window.__lull.sound.ctx; a.resume = () => Promise.resolve(); void a.suspend(); }], ["sound off and on", () => { window.__lull.sound.setOn(false); window.__lull.sound.setOn(true); }]]) {
    const was = await page.evaluate(() => window.__lull.sound.remade); await page.evaluate(break_); await wait(500);
    let back = false; for (let i = 0; i < 80 && !back; i++) { await wait(100); back = await page.evaluate((n) => { const s = window.__lull.sound; if (s.remade <= n || !s.running) return false; const o = new Float32Array(2048); s.ear.getFloatTimeDomainData(o); return o.some((x) => x !== 0) && o.every(Number.isFinite); }, was); }
    if (!back) fail(`the music doesn't come back when ${how}`); else if (!(await speaks())) fail(`no voice after ${how}`); else ok(`music and voices come back when ${how}`);
  }

  // settings, changed in the menu's own store, are heard at once and survive a reload; N is remembered too
  await page.evaluate(() => { const s = window.__lull.settings; s.set("music", 0.3); s.set("effects", 0.5); s.set("voices", 0.6); });
  await press("n"); await wait(300); await page.reload(); await ready(); await wait(300);
  const kept = await page.evaluate(() => { const l = window.__lull; return [l.sound.musicLevel, l.sound.effectsLevel, l.game.voices.volume, l.sound.on, l.game.voices.muted]; });
  if (kept.join() !== "0.3,0.5,0.6,false,true") fail(`after a reload the sound settings are ${kept}`); else ok("volume settings and sound off are remembered after a reload");
  const bad = await page.evaluate(() => window.__lull.sound.errors); if (bad) fail(`${bad} notes failed to play`);
  if (errors.length) fail(`page errors: ${errors.slice(0, 3).join(" | ")}`); else ok("no errors");
} finally { await browser.close(); server.close(); }
