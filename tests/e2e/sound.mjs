// God Lee's sound, measured (nobody can hear a test). Every track and sound effect in src/audio/music.ts is rendered
// offline in a real browser through the engine's own graph, and checked for loudness, clipping, clicks and silence.
// Needs no build: node tests/e2e/sound.mjs   (ONLY=gl-home,gl-boss for a few, sfx, change; OUT=<folder> keeps a table as JSON)
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { mkdirSync, writeFileSync } from "node:fs";
const require = createRequire(import.meta.url), { chromium } = require("playwright");
const { build } = createRequire(require.resolve("vite"))("esbuild");
const root = fileURLToPath(new URL("../../", import.meta.url));
const src = process.env.SRC ?? "src/audio/music.ts"; // another branch's music.ts can be measured too
const js = (await build({ stdin: { contents: `import * as M from "${root}${src}"; window.M = M;`, resolveDir: root, loader: "ts" }, bundle: true, write: false, format: "iife", define: { "import.meta.env.VITE_EDITION": '"godlee"', "import.meta.glob": "Object", "import.meta.env.BASE_URL": '"./"' } })).outputFiles[0].text;
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; }, ok = (m) => console.log("ok:", m);
const only = process.env.ONLY?.split(",");

/** Runs in the page: renders `secs` of whatever `play` does to the engine, and measures it. */
function harness() {
  const Real = window.OfflineAudioContext, SR = 48000;
  const biquad = (x, b0, b1, b2, a1, a2) => { const y = new Float32Array(x.length); let x1 = 0, x2 = 0, y1 = 0, y2 = 0; for (let i = 0; i < x.length; i++) { const v = b0 * x[i] + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2; x2 = x1; x1 = x[i]; y2 = y1; y1 = v; y[i] = v; } return y; };
  const kw = (x) => biquad(biquad(x, 1.53512485958697, -2.69169618940638, 1.19839281085285, -1.69065929318241, 0.73248077421585), 1, -2, 1, -1.99004745483398, 0.99007225036621); // ITU-R BS.1770 at 48 kHz
  window.render = async (secs, events) => {
    const c = new Real(2, SR * secs, SR), E = window.M.audio;
    window.AudioContext = function () { return c; };
    E.ctx = null; E.bus = null; E.cur = null; E.on = true; E.talking = false; E.left?.clear(); E.setLevels(0.8, 0.8); E.start();
    for (const ev of events.filter((q) => q.at === 0)) window.act(ev);
    let step = 0; // how far the tune had got: read as it plays, because the engine starts afresh once this context closes
    for (let t = 0.1; t < secs - 0.05; t += 0.1) { const T = t; c.suspend(T).then(() => { for (const ev of events) if (ev.at > 0 && !ev.done && ev.at <= T + 0.001) { ev.done = true; window.act(ev); } E.schedule(); step = E.step; void c.resume(); }); }
    E.schedule();
    const buf = await c.startRendering(), L = buf.getChannelData(0), R = buf.getChannelData(1);
    let peak = 0, jump = 0; for (const d of [L, R]) for (let i = 1; i < d.length; i++) { const a = Math.abs(d[i]); if (a > peak) peak = a; const j = Math.abs(d[i] - d[i - 1]); if (j > jump) jump = j; }
    const kl = kw(L), kr = kw(R), hop = SR / 10, e = []; for (let i = 0; i + hop <= kl.length; i += hop) { let s = 0; for (let k = i; k < i + hop; k++) s += kl[k] * kl[k] + kr[k] * kr[k]; e.push(s / hop); }
    const db = (x) => -0.691 + 10 * Math.log10(x + 1e-12), mom = e.map((_, i) => { const w = e.slice(Math.max(0, i - 3), i + 1); return db(w.reduce((a, b) => a + b, 0) / w.length); });
    const p = mom.map((d) => Math.pow(10, (d + 0.691) / 10)), mean = (q) => q.reduce((a, b) => a + b, 0) / Math.max(1, q.length);
    const g1 = p.filter((_, i) => mom[i] > -70), g2 = g1.filter((x) => db(x) > db(mean(g1)) - 10);
    let quiet = 0, q = 0; mom.slice(15).forEach((d) => { q = d < -55 ? q + 1 : 0; quiet = Math.max(quiet, q); });
    let rise = 0; for (let i = 8; i < mom.length; i++) rise = Math.max(rise, mom[i] - mom[i - 5]);
    let len = 0; mom.forEach((d, i) => { if (d > -55) len = (i + 1) / 10; });
    return { lufs: +db(mean(g2)).toFixed(1), max: +Math.max(...mom).toFixed(1), peak: +peak.toFixed(3), jump: +jump.toFixed(3), quiet: quiet / 10, rise: +rise.toFixed(1), len, mom: mom.map((x) => +x.toFixed(1)), errors: E.errors, step };
  };
  window.act = (ev) => { const A = window.M.audio; if ("track" in ev) A.track(ev.track); if (ev.sfx) (window.M.sfx[ev.sfx] ?? window.M.FUNNY[ev.sfx])(...(ev.args ?? [])); if (ev.duck) A.duck(ev.duck); if ("voice" in ev) A.speech?.(ev.voice); if (ev.levels) A.setLevels(...ev.levels); if (ev.log) ev.log; };
}

const b = await chromium.launch();
try {
  const page = await b.newPage(); await page.goto("about:blank"); await page.addScriptTag({ content: js }); await page.evaluate(harness);
  const names = await page.evaluate(() => Object.entries(window.M.TRACKS).filter(([k]) => k.startsWith("gl-")).map(([k, t]) => [k, t.bpm]));
  const rows = {};
  for (const [name, bpm] of names) {
    if (only && !only.includes(name)) continue;
    const secs = Math.min(100, Math.ceil(136 * 30 / bpm)); // past the end of a 16-bar loop, so the seam is in it
    const r = await page.evaluate(([n, s]) => window.render(s, [{ at: 0, track: n }]), [name, secs]); rows[name] = r;
    console.log(`${name.padEnd(26)} ${r.lufs} LUFS  loudest ${r.max}  peak ${r.peak}  click ${r.jump}  quiet ${r.quiet}s  rise ${r.rise}`);
  }
  const fx = {}, grounds = ["path", "plank", "snow", "water"];
  if (!only || only.includes("sfx")) for (const n of await page.evaluate(() => [...Object.keys(window.M.sfx), ...Object.keys(window.M.FUNNY).filter((k) => !k.startsWith("nothingleft"))])) {
    const args = n === "note" ? [69] : n === "rail" ? [0.5] : [];
    const r = await page.evaluate(([n, args]) => window.render(6, [{ at: 0, sfx: n, args }]), [n, args]); fx[n] = r;
    if (n === "step") for (const g of grounds) fx[`step:${g}`] = await page.evaluate((g) => window.render(2, [{ at: 0, sfx: "step", args: [g] }]), g);
    console.log(`sfx ${n.padEnd(14)} loudest ${r.max} LUFS  peak ${r.peak}  click ${r.jump}  ${r.len}s`);
  }
  // ---- what counts as right ----
  const soft = (n) => n.endsWith("-soft"), fight = /battle|boss|armada|warden|skarra|bandits|scouts|duel|drill|guardian|heroic|triumph/;
  for (const [n, r] of Object.entries(rows)) {
    if (!n.startsWith("gl-")) continue;
    const [lo, hi] = soft(n) ? [-34, -28] : fight.test(n) ? [-26, -20.5] : [-28.5, -23.5];
    if (r.lufs < lo || r.lufs > hi) fail(`${n}: ${r.lufs} LUFS, wanted ${lo} to ${hi}`);
    if (r.peak > 0.7) fail(`${n}: peaks at ${r.peak}`); if (r.jump > 0.08) fail(`${n}: a click of ${r.jump}`);
    if (r.quiet > 1.5) fail(`${n}: ${r.quiet}s of silence`); if (r.rise > 20) fail(`${n}: jumps ${r.rise} dB in half a second`); if (r.errors) fail(`${n}: ${r.errors} bad notes`);
  }
  if (Object.keys(rows).length && !process.exitCode) ok(`${Object.keys(rows).length} tracks: even loudness, no clipping, clicks, holes or jumps`);
  const often = { step: [-60, -40], bump: [-50, -34], next: [-48, -34], choose: [-42, -28], door: [-45, -30], swing: [-48, -32] };
  for (const [n, r] of Object.entries(fx)) { const [lo, hi] = often[n.split(":")[0]] ?? [-48, -17]; if (r.max < lo || r.max > hi) fail(`sfx ${n}: ${r.max} LUFS, wanted ${lo} to ${hi}`); if (r.peak > 0.5) fail(`sfx ${n}: peaks at ${r.peak}`); }
  for (const g of grounds) if (fx[`step:${g}`]) console.log(`sfx step on ${g}: ${fx[`step:${g}`].max} LUFS`);
  if (Object.keys(fx).length && !process.exitCode) ok(`${Object.keys(fx).length} effects: all heard, none that shouts`);
  // ---- how it changes: map, talk, fight and back; a door; a voice; the settings ----
  if (!only || only.includes("change")) {
    const run = (secs, ev) => page.evaluate(([s, ev]) => window.render(s, ev), [secs, ev]), avg = (r, a, b) => { const q = r.mom.slice(a * 10, b * 10); return q.reduce((x, y) => x + y, 0) / q.length; };
    const round = await run(44, [{ at: 0, track: "gl-puddlebrook" }, { at: 12, track: "funny" }, { at: 22, track: "battle" }, { at: 32, track: "gl-puddlebrook" }]);
    const holes = round.mom.slice(20).filter((d) => d < -45).length; if (holes || round.rise > 20 || round.jump > 0.08) fail(`map, talk, fight and back: ${holes / 10}s nearly silent, rise ${round.rise} dB, click ${round.jump}`); else ok(`map, talk, fight and back: no hole, no jump (rise ${round.rise} dB)`);
    if (round.step < 60) fail(`Puddlebrook started again after the fight (step ${round.step})`); else ok(`Puddlebrook carried on after the fight (step ${round.step})`);
    const door = await run(26, [{ at: 0, track: "gl-puddlebrook" }, { at: 12, track: "gl-puddlebrook-soft" }]), drop = avg(door, 6, 12) - avg(door, 18, 25); if (drop < 2 || drop > 10) fail(`indoors is ${drop.toFixed(1)} dB quieter`); else ok(`going indoors: the same tune, ${drop.toFixed(1)} dB quieter`);
    const plain = await run(30, [{ at: 0, track: "gl-tender" }]), said = await run(30, [{ at: 0, track: "gl-tender" }, { at: 10, voice: true }, { at: 16, voice: false }]);
    const under = avg(plain, 11, 16) - avg(said, 11, 16), after = avg(plain, 22, 29) - avg(said, 22, 29); if (under < 5 || under > 12 || Math.abs(after) > 1.5) fail(`voice: music drops ${under.toFixed(1)} dB and ends ${after.toFixed(1)} dB down`); else ok(`voice: the music drops ${under.toFixed(1)} dB under it and comes back (${after.toFixed(1)} dB off)`);
    const duck = await run(20, [{ at: 0, track: "gl-tender" }, { at: 6, sfx: "join" }, { at: 7, track: "gl-puddlebrook" }]); if (avg(duck, 16, 19) < -34) fail("the music never came back after the fanfare"); else ok("the music comes back after a fanfare, even if the track changed during it");
    const mute = await run(12, [{ at: 0, track: "gl-home" }, { at: 4, levels: [0, 0.8] }]); if (avg(mute, 9, 12) > -55) fail("music at 0 can still be heard"); else ok("music at 0 is silent");
  }
  if (process.env.OUT) { mkdirSync(process.env.OUT, { recursive: true }); writeFileSync(`${process.env.OUT}/sound.json`, JSON.stringify({ rows, fx })); }
} finally { await b.close(); }
