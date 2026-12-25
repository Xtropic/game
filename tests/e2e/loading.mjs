// God Lee's loading screen (src/ui/loading): on the page before the game's code arrives, gone at the title; back in the corner while a place's
// pictures are on their way, gone when they come; without Charlee while Skarra has him, also when the game is opened again. DIST=<build> OUT=<folder>.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url)), out = process.env.OUT ?? "test-results"; mkdirSync(out, { recursive: true });
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
let hold = null; const held = []; // answers kept back until let()
const server = createServer(async (q, r) => { const u = decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html"); if (hold?.test(u)) await new Promise((go) => held.push(go)); try { const body = await readFile(join(root, u)); r.writeHead(200, { "content-type": types[extname(u)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
const let_ = () => { hold = null; for (const go of held.splice(0)) go(); };
const check = (c, m) => { if (c) console.log("ok:", m); else { console.error("FAIL:", m); process.exitCode = 1; } };
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { width: 1920, height: 1080 } }), errs = []; page.on("pageerror", (e) => errs.push(e.message)); const url = `http://127.0.0.1:${server.address().port}/`;
  const now = () => page.evaluate(() => { const e = document.getElementById("loading"), vis = (s) => { const x = e.querySelector(s); return !!x && x.getClientRects().length > 0; }, r = e.getBoundingClientRect(); return { on: !e.hidden, say: e.querySelector(".say").textContent, dog: vis(".dog"), logo: vis(".logo"), paws: vis(".paws"), x: r.left / innerWidth, y: r.top / innerHeight, right: r.right / innerWidth, bottom: r.bottom / innerHeight, art: [...e.querySelectorAll("img")].every((i) => i.complete && i.naturalWidth > 0) }; });
  const until = async (f, ms = 30000) => { const t = Date.now(); let s = await now(); while (!f(s) && Date.now() - t < ms) { await page.waitForTimeout(100); s = await now(); } return s; };
  const shot = (n) => page.screenshot({ path: `${out}/loading-${n}.png` }), ready = () => page.waitForFunction(() => window.__lull?.explore, null, { timeout: 60000 });
  const corner = (s) => s.x > 0.55 && s.y > 0.45 && s.right < 0.98 && s.bottom < 0.98;

  hold = /assets\/index-.*\.js$/; await page.goto(`${url}?title&tv`, { waitUntil: "commit" }); await page.waitForSelector("#loading .logo"); let s = await until((x) => x.art); await page.waitForTimeout(400); await shot("opening");
  check(s.on && s.dog && s.logo && !s.paws && s.say === "Lighting the lanterns..." && s.art && corner(s), `it is there before the game's code is, in the corner: ${JSON.stringify(s)}`);
  // Charlee's paws stay put on the road: a planted paw's picture and the cobbles move the same way at the same speed
  const step = await page.evaluate(() => { const an = document.getAnimations(), by = (n) => an.find((a) => a.animationName === n), m = (q) => new DOMMatrix(getComputedStyle(document.querySelector(q)).transform); for (const a of an) a.pause(); const at = (t) => { for (const a of an) a.currentTime = t; return { road: m("#loading .lane b").m41, col: m("#loading .dog img").m41, row: m("#loading .dog div").m42 }; }; const h = document.querySelector("#loading").getBoundingClientRect().height / 100, w = document.querySelector("#loading .dog").getBoundingClientRect(); const all = [...Array(24)].map((_, i) => at(i * 40 + 5)); const r = { frames: new Set(all.map((a) => `${Math.round(-a.col / w.width)},${Math.round(-a.row / w.height)}`)).size, cycle: (at(5).road - at(965).road) / h }; for (const a of an) a.play(); return r; });
  check(step.frames === 24 && Math.abs(step.cycle - (39 * 206.4516) / 590) < 0.05, `24 pictures of his walk, and the road moves one stride for each time round (${JSON.stringify(step)})`);
  let_(); await ready(); s = await until((x) => !x.on); check(!s.on, "the title puts it away"); await page.waitForTimeout(1500); await shot("title");

  await page.goto(`${url}?tv`); await ready(); await page.waitForTimeout(1500);
  const go = async (map, x, y, flags = {}, follow = ["ash"]) => { hold = /packs\/(land|places)-|painted\//; await page.evaluate(([map, x, y, flags, follow]) => { const l = window.__lull, e = l.scene(); e.runner.queue = []; e.runner.waiting = false; Object.assign(l.game.flags, { opened: true, ...flags }); e.follow(follow); l.goto(map, x, y); }, [map, x, y, flags, follow]); };
  await go("gl-cloudspire", 16, 12, { stage: "g36" }); s = await until((x) => x.on); await page.waitForTimeout(900); await shot("place");
  check(s.on && s.dog && !s.logo && !s.paws && s.say === "Loading..." && corner(s), `a slow place shows it: ${JSON.stringify(s)}`);
  await page.evaluate(() => { window.__lull.scene().wait = 20.1; }); s = await until((x) => /internet/.test(x.say)); check(s.on && /Still loading/.test(s.say), "after 20 seconds it asks about the internet"); await shot("slow");
  let_(); s = await until((x) => !x.on, 60000); check(!s.on && await page.evaluate(() => window.__lull.scene().painted.ready), "it goes when the place is there");

  await go("gl-gloam", 5, 10, { stage: "g83", glRefusedKade: true }, []); s = await until((x) => x.on); await page.waitForTimeout(900); await shot("gone");
  check(s.on && !s.dog && s.paws && s.say === "Finding Charlee...", `while Skarra has Charlee he isn't on it: ${JSON.stringify(s)}`); let_(); await until((x) => !x.on, 60000);
  hold = /assets\/index-.*\.js$/; await page.reload({ waitUntil: "commit" }); await page.waitForSelector("#loading .logo", { state: "attached" }); await page.waitForTimeout(500); s = await now(); check(s.on && !s.dog && s.say === "Finding Charlee...", "nor when the game is opened again"); await shot("gone-opening"); let_(); await ready(); await page.waitForTimeout(1500);
  await go("gl-doors", 14, 5, { stage: "g91", glRefusedKade: true }, ["ash"]); s = await until((x) => x.on); check(s.on && s.dog && s.say === "Loading...", "he is back on it once Lee has found him"); let_(); await until((x) => !x.on, 60000);
  check(await page.evaluate(() => localStorage.getItem("godlee.gone")) === null, "and the next time the game is opened");
  await go("gl-emberglen", 12, 10, { stage: "g83", glRefusedKade: false, glWentWithKade: true, hero: "ash" }, ["brakk"]); s = await until((x) => x.on); check(s.on && s.dog, "he stays on it when he is the one looking for Lee");
  // a scene on top (a fight, say) before the place is ready: nobody is left to put it away, so it goes by itself
  await page.evaluate(() => { const l = window.__lull; l.scene().update = () => {}; }); s = await until((x) => !x.on, 5000); check(!s.on, "it doesn't stay up over whatever comes next"); let_();
  check(!errs.length, `no page errors ${errs.slice(0, 3).join(" | ")}`);
} finally { await b.close(); server.close(); }
console.log(process.exitCode ? "loading: FAILED" : "loading: passed");
