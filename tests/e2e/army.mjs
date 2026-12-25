// God Lee's army battles played the way Lee plays them: the council, then orders given with the cursor (arrow keys and
// Enter), following the green arrows, with the trick when the fighting starts, to the end. Then one lost by doing
// nothing, with its tip and Try again. Screens to test-results/army-*.png. SPECS=red-dunes:a,cloudspire:d plays others.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { extname, join, resolve } from "node:path"; import { fileURLToPath } from "node:url";
const root = process.env.DIST ? resolve(process.env.DIST) : fileURLToPath(new URL("../../dist-godlee/", import.meta.url)), out = process.env.OUT ?? "test-results";
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".mp3": "audio/mpeg" };
const server = createServer(async (q, r) => { try { const p = join(root, decodeURIComponent(new URL(q.url, "http://x").pathname).replace(/\/$/, "/index.html")); const body = await readFile(p); r.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); r.end(body); } catch { r.writeHead(404); r.end(); } }).listen(0);
let failed = false; const fail = (m) => { console.error("FAIL:", m); failed = true; process.exitCode = 1; }, ok = (m) => console.log("ok:", m);
mkdirSync(out, { recursive: true });
const b = await chromium.launch(process.platform === "darwin" ? { channel: "chromium", args: ["--use-angle=metal"] } : {});
try {
  const page = await b.newPage({ viewport: { width: 1920, height: 1080 } }), errs = []; page.on("pageerror", (e) => errs.push(e.message)); page.on("dialog", (d) => d.accept());
  const shot = (n) => page.screenshot({ path: `${out}/army-${n}.png` }), key = async (k, ms = 150) => { await page.keyboard.press(k, { delay: 40 }); await page.waitForTimeout(ms); };
  await page.goto(`http://127.0.0.1:${server.address().port}/?tv`); await page.evaluate(() => localStorage.clear()); await page.reload(); await page.waitForFunction(() => window.__lull?.explore);
  await page.evaluate(() => { const l = window.__lull, g = l.game; Object.assign(g.flags, { stage: "g66", "chair.nan": true, "chair.brakk": true, "chair.marisol": true, "chair.snooze": true, "chair.clatter": true, "recruited.hetty": true, "recruited.founder": true, "recruited.grimma": true, "tut.ledger": true, tutLedger: true, "guide.army": 1 }); g.giveXp("rhea", 3000); l.goto("gl-lighthouse", 14, 12); g.scenes.top.changed?.(); }); await page.waitForTimeout(3000);
  for (let i = 0; i < 80; i++) { const d = await page.evaluate(() => window.__lull.explore()); if (!d.dialog && !d.busy && !d.joining && !d.fading) break; await key("Enter", 300); }
  await key("KeyL"); for (let i = 0; i < 40 && !(await page.evaluate(() => !!window.__lull.game.scenes.top.base?.host)); i++) { await page.waitForTimeout(250); if (i % 8 === 7) await key(i % 16 === 7 ? "Enter" : "KeyL"); }
  await page.evaluate(() => { window.__field = window.__lull.game.scenes.top; if (!window.__field.base?.host) throw new Error("the ledger never opened"); });
  const start = async (id, attack) => {
    await page.evaluate(([id, a]) => { window.__won = null; if (id.startsWith("gl-")) window.__field.army(id, (w) => { window.__won = w; }); else window.__field.base.host.lead(id, a, (w) => { window.__won = w; }); }, [id, attack]);
    await page.waitForFunction(() => !!window.__lull.armyState()); await page.waitForTimeout(500);
  };
  const phase = () => page.evaluate(() => window.__lull.armyState()?.phase), toField = async () => { for (let i = 0; i < 12 && (await phase()) !== "field"; i++) await key("Enter", 400); if ((await phase()) !== "field") throw new Error("never reached the field"); };
  /** What a player would do next: the first company with nothing good to do, and who the green arrows point it at. */
  const plan = () => page.evaluate(() => {
    const t = window.__lull.game.scenes.top, s = t.s, B = { foot: "pike", pike: "horse", horse: "bow", bow: "foot" }, ok = (c) => c.state === "ok", th = s.cos.filter((c) => c.side === "theirs" && ok(c)), us = s.cos.filter((c) => c.side === "ours" && ok(c));
    const m = (a, c) => (B[a.kind] === c.kind ? 1 : B[c.kind] === a.kind ? -1 : 0), val = (c, e) => Math.hypot(e.x - c.x, e.y - c.y) * 0.5 - 7 * m(c, e) + 2 * us.filter((o) => o !== c && o.order.target === e.id).length;
    for (const c of us) { if (c.pending) continue; const now = th.find((e) => e.id === c.order.target), e = [...th].sort((a, d) => val(c, a) - val(c, d))[0]; if (e && (!now || val(c, e) < val(c, now) - 4)) return { sel: c.id, target: e.id }; }
    return { trick: s.ready <= 0 && th.some((e) => e.engaged > 0) };
  });
  const at = (id) => page.evaluate((id) => { const t = window.__lull.game.scenes.top, c = t.s.cos.find((q) => q.id === id); return { over: !!t.s.over, sel: t.sel, dx: (c?.x ?? 0) - t.cur.x, dy: (c?.y ?? 0) - t.cur.y }; }, id);
  let sent = 0; const send = async ({ sel, target }) => { // Tab to the company, the cursor to the foe, Enter
    for (let i = 0; i < 8 && (await at(sel)).sel !== sel; i++) await key("Tab", 60);
    // at a frame or two a second the cursor takes a minute to cross the field, so after the first few orders GitHub puts it there
    if (process.env.CI && sent++ > 3) await page.evaluate((id) => { const t = window.__lull.game.scenes.top, c = t.s?.cos.find((q) => q.id === id); if (c) { t.cur.x = c.x; t.cur.y = c.y; } }, target);
    for (let i = 0; i < 60; i++) { const p = await at(target); if (p.over) return; if (Math.hypot(p.dx, p.dy) < 1) break; const down = Math.abs(p.dy) > Math.abs(p.dx), k = down ? (p.dy > 0 ? "ArrowDown" : "ArrowUp") : p.dx > 0 ? "ArrowRight" : "ArrowLeft"; await page.keyboard.down(k); await page.waitForTimeout(Math.min(400, Math.max(20, (Math.max(Math.abs(p.dx), Math.abs(p.dy)) / 13) * 700))); await page.keyboard.up(k); await page.waitForTimeout(30); }
    await key("Enter", 60);
  };
  for (const spec of (process.env.SPECS ?? (process.env.CI ? "gl-spire" : "cloudspire:d,wreck-reef:a,gl-spire")).split(",")) {
    const [id, mode] = spec.split(":"), n = spec.replace(":", "-"); await start(id, mode !== "d");
    await shot(`${n}-0-opening`); await key("Enter", 400); for (let i = 0; i < 4 && (await phase()) === "intro"; i++) await key("Enter", 400);
    await shot(`${n}-1-council`); await toField(); await page.waitForTimeout(400); await shot(`${n}-2-start`);
    // GitHub draws only a frame or two a second, so there the battle is moved on by hand between orders, a little at a time
    const on = () => process.env.CI ? page.evaluate(() => { const t = window.__lull.game.scenes.top; for (let i = 0; i < 25 && t.phase === "field"; i++) t.update(0.1); }) : page.waitForTimeout(400);
    console.log(`  ${n}: ${await page.evaluate(async () => { const t = window.__lull.game.scenes.top; const f = async () => { let n = 0; const a = performance.now(); while (performance.now() - a < 3000) { await new Promise(requestAnimationFrame); n++; } return (n / 3).toFixed(1); }; const all = await f(), a = performance.now(); for (let i = 0; i < 50; i++) t.render(); return `${all} frames a second here; drawing the scene takes ${((performance.now() - a) / 50).toFixed(2)} ms of script`; })}`);
    // 12 minutes is plenty here. GitHub's slowest machines draw one frame a second, and one ran out at 133 s of a 150 s battle it was winning, so there it gets 25 (the job stops at 45)
    let orders = 0, shots = 0; const t0 = Date.now(), long = (process.env.CI ? 25 : 12) * 60000;
    while ((await phase()) === "field" && Date.now() - t0 < long) {
      const p = await plan(); if (p.target) { await send(p); await on(); orders++; if (orders === 1) await shot(`${n}-3-first-order`); } else if (p.trick) { await key("KeyR"); await shot(`${n}-4-trick`); } else await on();
      const t = await page.evaluate(() => window.__lull.armyState()?.t ?? 0); if (t > 20 + shots * 30 && shots < 5) await shot(`${n}-5-at${Math.round(t)}`), shots++;
    }
    const st = await page.evaluate(() => { const a = window.__lull.armyState(); return { phase: a?.phase, over: a?.over, t: Math.round(a?.t ?? 0) }; }); await page.waitForTimeout(600); await shot(`${n}-6-over`); await page.waitForTimeout(1500); await shot(`${n}-7-over`);
    if (st.phase !== "over") fail(`${n} never finished (${JSON.stringify(st)})`); else if (st.over !== "won") fail(`${n}: following the green arrows lost after ${st.t} s and ${orders} orders`); else ok(`${n} won in ${st.t} s with ${orders} orders`);
    for (let i = 0; i < 8 && (await phase()); i++) await key(st.over === "won" ? "Enter" : "ArrowRight", 300).then(() => (st.over === "won" ? null : key("Enter", 300)));
    if (await phase()) fail(`${n} would not close`); if ((await page.evaluate(() => window.__won)) !== (st.over === "won")) fail(`${n} told the story the wrong result`);
    for (let i = 0; i < 20; i++) { const d = await page.evaluate(() => window.__lull.explore()); if (!d.dialog && !d.busy) break; await key("Enter", 250); }
  }
  // sitting still loses, kindly: a tip, and Try again goes back to the council
  await start("cloudspire", false); await toField(); await page.evaluate(() => { const s = window.__lull.game.scenes.top.s; s.t = s.def.hold - 1; for (const c of s.cos) if (c.side === "ours") c.men *= 0.6; });
  await page.waitForFunction(() => window.__lull.armyState()?.phase === "over"); await page.waitForTimeout(3000); await shot("lost");
  for (let i = 0; i < 15 && (await phase()) === "over"; i++) await key("Enter", 500); if ((await phase()) !== "council") fail("Try again did not go back to the council"); else ok("a lost battle can be tried again on the spot"); if ((await page.evaluate(() => window.__won)) !== null) fail("the story was told of a loss before Lee gave up");
  if (errs.length) fail(errs.slice(0, 3).join(" | ")); else ok("no page errors");
} finally { await b.close(); server.close(); }
console.log(failed ? "army: FAILED" : "army: passed");
