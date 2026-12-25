// The Android app's web side, as its WebView serves it: the packed build (build/android/stage/assets/www, from
// tools/android/build.sh) answered at https://appassets.androidplatform.net/ with the same types and 404s as
// MainActivity.Assets, every other address refused (the app is offline). A phone-sized touch screen plays the
// opening, a voice line plays from the packs, Back (window.lullBack) opens the menu and closes it, the app going
// to the background (window.lullPause) silences the sound, and saves are still there after the app is shut and
// opened again (a persistent browser profile, as the WebView keeps its storage).
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { readFile, mkdtemp } from "node:fs/promises";
import { extname, join } from "node:path";
import { tmpdir } from "node:os";

const root = new URL("../../build/android/stage/assets/www/", import.meta.url).pathname;
const HOST = "https://appassets.androidplatform.net/";
const types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".mp3": "audio/mpeg", ".jpg": "image/jpeg", ".png": "image/png", ".webp": "image/webp" };
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
const profile = await mkdtemp(join(tmpdir(), "lull-android-"));
const outside = [], missing = [];

async function open() {
  const ctx = await chromium.launchPersistentContext(profile, { viewport: { width: 412, height: 915 }, hasTouch: true, isMobile: true, deviceScaleFactor: 1 });
  await ctx.route("**/*", async (route) => {
    const url = route.request().url();
    if (!url.startsWith(HOST)) { outside.push(url); return route.abort(); }
    let p = decodeURIComponent(new URL(url).pathname); if (p === "/") p = "/index.html";
    try { const body = await readFile(join(root, p.replace(/\.\./g, ""))); await route.fulfill({ status: 200, body, contentType: types[extname(p)] ?? "application/octet-stream" }); }
    catch { missing.push(p); await route.fulfill({ status: 404, body: "" }); }
  });
  const page = ctx.pages()[0] ?? await ctx.newPage();
  const errors = []; page.on("pageerror", (e) => errors.push(e.message)); page.on("console", (m) => m.type() === "error" && !/404/.test(m.text()) && errors.push(m.text()));
  await page.goto(HOST + "index.html"); await page.waitForFunction(() => window.__lull?.explore, null, { timeout: 60000 });
  return { ctx, page, errors };
}

// first launch: play the opening by tapping, hear a line, Back, background, save
let { ctx, page, errors } = await open();
const explore = () => page.evaluate(() => window.__lull.explore());
for (let i = 0; i < 80; i++) { const d = await explore(); if (!d.dialog && !d.busy && !d.fading && i > 2) break; await page.touchscreen.tap(206, 80); await page.waitForTimeout(150); }
if ((await explore()).dialog) fail("the opening did not play through by taps");
if ((await page.evaluate(() => window.__lull.sound.ctx?.state)) !== "running") fail("sound did not start from a tap");
const voiced = await page.evaluate(async () => {
  const v = window.__lull.game.voices; const [h] = Object.keys(v.packs ?? {});
  if (!h) return "no packs.json";
  const [p, off, len] = v.packs[h]; const r = await fetch(`vo/pack-${p}.mp3`); const b = await r.arrayBuffer();
  return r.ok && b.byteLength >= off + len ? "ok" : `pack ${p}: ${r.status} ${b.byteLength}`;
});
if (voiced !== "ok") fail(`voice packs: ${voiced}`);
const portraits = await page.evaluate(async () => (await fetch("portraits/rhea.jpg")).ok && (await fetch("battle/index.json")).ok);
if (!portraits) fail("portraits or battle art missing");

const top = () => page.evaluate(() => window.__lull.game.scenes.all.map((s) => s.id ?? s.constructor.name).join(">") + (window.__lull.scene().menu.open ? "+menu" : ""));
const before = await top();
await page.evaluate(() => window.lullBack()); await page.waitForTimeout(400);
const menu = await top();
if (menu === before) fail(`Back did nothing (${before})`);
await page.evaluate(() => window.lullBack()); await page.waitForTimeout(400);
if ((await top()) !== before) fail(`Back again did not close it (${await top()} vs ${before})`);

await page.evaluate(() => window.lullPause(true)); await page.waitForTimeout(300);
if ((await page.evaluate(() => window.__lull.sound.ctx?.state)) !== "suspended") fail("sound kept playing in the background");
await page.evaluate(() => window.lullPause(false)); await page.waitForTimeout(300);
if ((await page.evaluate(() => window.__lull.sound.ctx?.state)) !== "running") fail("sound did not come back");

await page.evaluate(() => window.__lull.scene().save("1"));
const saved = await page.evaluate(() => JSON.stringify(window.__lull.saves()));
const where = await explore();
await page.screenshot({ path: "test-results/android-first-launch.png" });
if (errors.length) fail(`errors: ${errors.slice(0, 5).join(" | ")}`);
await ctx.close();

// the app shut and opened again: same saves, back where the player was
({ ctx, page, errors } = await open());
const slot1 = (j) => JSON.stringify(JSON.parse(j).find((s) => s.slot === "1"));
const again = await page.evaluate(() => JSON.stringify(window.__lull.saves()));
if (!slot1(saved).includes("larkfold") || slot1(again) !== slot1(saved)) fail(`saves lost on reopening:\n${saved}\n${again}`);
const back = await explore();
if (back.map !== where.map || back.stage !== where.stage) fail(`did not resume (${where.map}/${where.stage} -> ${back.map}/${back.stage})`);
await page.screenshot({ path: "test-results/android-reopened.png" });
if (errors.length) fail(`errors after reopening: ${errors.slice(0, 5).join(" | ")}`);
await ctx.close();

if (outside.length) fail(`asked the internet for ${outside.length} things: ${outside.slice(0, 3).join(", ")}`);
const unexpected = missing.filter((p) => !/\/vo\/[0-9a-f]{8}\.mp3$/.test(p));
if (unexpected.length) fail(`missing from the app: ${unexpected.slice(0, 8).join(", ")}`);
console.log(`android: ${process.exitCode ? "FAILED" : "ok"} (saves ${saved.length} bytes kept, ${missing.length} 404s, map ${back.map}, stage ${back.stage})`);
