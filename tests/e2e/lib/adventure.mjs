// Plays an adventure place (tools/godlee/adventures.py) in a real browser: every step is walked with the arrow keys held
// down, every wheel, boat and gate used with the real button. On top of the story playthroughs' hands (godlee.mjs).
//   await adventure("gurgle", { map, x, y, flags }, async (a) => { await a.use("pearl"); await a.pick("We'll find him"); await a.to(37, 7); ... });
// It is walked in a small window (a machine with no graphics card draws a TV picture about once a second) and photographed at TV size.
import { play } from "./godlee.mjs";

const SMALL = { width: 640, height: 360 }, TV = { width: 1920, height: 1080 };
const KEY = { "1,0": "ArrowRight", "-1,0": "ArrowLeft", "0,1": "ArrowDown", "0,-1": "ArrowUp" };

export const adventure = (id, start, story) => play(`adventure-${id}`, async (p) => {
  const { page, fail, state, flags, frame, tap } = p, short = (m) => m.slice(6); let walked = 0;
  await page.setViewportSize(SMALL);
  if (process.env.SLOW) await (await page.context().newCDPSession(page)).send("Emulation.setCPUThrottlingRate", { rate: Number(process.env.SLOW) }); // SLOW=8 plays it as a slow machine would, a few pictures a second
  await page.evaluate(([s]) => { const l = window.__lull, f = l.game.flags; Object.assign(f, { opened: true, light: "day", "tip.sniff": true, "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1 }, s.flags); if (s.xp) l.game.giveXp("rhea", s.xp); const e = l.scene(); e.runner.queue = []; e.runner.waiting = false; l.goto(s.map, s.x, s.y); e.follow(["ash"]); e.changed(); }, [start]);
  const ready = async () => { await page.waitForFunction(() => { const s = window.__lull.scene(); return s.painted?.ready && s.world.renderable; }, null, { timeout: 60000 }).catch(() => fail("this place has no painting showing")); };
  await p.read(); await ready();

  /** The way to a tile (or to a tile beside it), round walls, water and people, never across a door or a step that would set something off. */
  const route = (x, y, beside) => page.evaluate(([x, y, beside]) => {
    let [fx, fy] = window.__lull.scene().feetTile(); const s = window.__lull.scene(), m = s.map, W = m.width, id = (a, b) => b * W + a, full = new Set(s.shown.filter((q) => !q.a.pickup).map((q) => id(q.a.x, q.a.y))), w = s.where();
    const f = w.flags, all = (v) => (v === undefined ? [] : [v].flat()), on = (c) => !c || (all(c.flag).every((k) => f[k]) && !all(c.not).some((k) => f[k]) && Object.entries(c.atLeast ?? {}).every(([k, v]) => Number(f[k] ?? 0) >= v) && Object.entries(c.below ?? {}).every(([k, v]) => Number(f[k] ?? 0) < v));
    const goes = new Set(s.story.steps.filter((t) => t.map === w.map && on(t.when) && !JSON.stringify(t.do).startsWith('[{"set"')).map((t) => id(...t.at)));
    const ok = (a, b) => !m.solidAt(a, b) && !full.has(id(a, b)), goal = new Set((beside ? [[x, y + 1], [x - 1, y], [x + 1, y], [x, y - 1]].filter(([a, b]) => !goes.has(id(a, b))) : [[x, y]]).filter(([a, b]) => ok(a, b)).map(([a, b]) => id(a, b)));
    if (full.has(id(fx, fy))) { // leaning on somebody: his feet count as on their tile, but he's really on the one next to it, and has to set off from there
      const off = ([a, b]) => Math.hypot(s.player.x - (a * 16 + 2), s.player.y - (b * 16 - 2)), at = [[0, 1], [1, 0], [0, -1], [-1, 0]].map(([a, b]) => [fx + a, fy + b]).filter(([a, b]) => ok(a, b)).sort((a, b) => off(a) - off(b))[0];
      if (at) [fx, fy] = at;
    }
    const from = new Map([[id(fx, fy), -1]]), todo = [[fx, fy]];
    for (let i = 0; i < todo.length; i++) {
      const [a, b] = todo[i], me = id(a, b); if (goal.has(me)) { const path = []; for (let k = me; k !== -1; k = from.get(k)) path.unshift([k % W, (k / W) | 0]); return path; }
      if (goes.has(me) && i) continue;
      for (const [dx, dy] of [[0, 1], [1, 0], [0, -1], [-1, 0]]) { let c = a + dx, d = b + dy; if (ok(c, d) && (m.kindAt(a, b) === "ice" || m.kindAt(c, d) === "ice")) while (m.kindAt(c, d) === "ice" && ok(c + dx, d + dy)) { c += dx; d += dy; } /* on ice he goes till something stops him */ if (!from.has(id(c, d)) && ok(c, d)) { from.set(id(c, d), me); todo.push([c, d]); } }
    }
    return null;
  }, [x, y, beside]);
  /** Holds a direction until Lee has passed the middle of that tile (soon: has set foot on it), is stopped, or something happens. */
  const leg = async (key, x, y, dx, dy, soon = false) => {
    // the key goes down and up inside the page, as the same events a keyboard sends: let go from out here it is late, and on a slow machine he is a tile too far by then
    return page.evaluate(([code, x, y, dx, dy, soon]) => new Promise((end) => {
      const send = (t) => window.dispatchEvent(new KeyboardEvent(t, { code, key: code, bubbles: true })), done = (how) => { send("keyup"); requestAnimationFrame(() => end(how)); }; send("keydown");
      const l = window.__lull, s = l.scene(), map = s.map.file.id, g = l.game, pos = () => `${s.player.x},${s.player.y}`; let at = pos(), t = g.playSeconds;
      const f = () => {
        if (s.map.file.id !== map || s.runner.busy || s.dialog.open || g.scenes.top !== s || s.fading) return done("happened");
        if (s.glide) { t = g.playSeconds; return requestAnimationFrame(f); }
        if ((dx ? (s.player.x - (x * 16 + 2)) * dx : (s.player.y - (y * 16 - 2)) * dy) >= -0.5 || (soon && s.feetTile().join() === `${x},${y}`)) return done("there");
        if (pos() !== at) { at = pos(); t = g.playSeconds; } else if (g.playSeconds - t > 0.7) return done("stopped"); requestAnimationFrame(f);
      }; requestAnimationFrame(f);
    }), [key, x, y, dx, dy, soon]);
  };
  /** Walks (at a run) to a tile, or beside it. Reads whatever comes up on the way and goes on. */
  const to = async (x, y, beside = false, gently = false, maybe = false) => {
    const map = (await state()).map;
    for (let tries = 0; tries < 14; tries++) {
      const path = await route(x, y, beside); if (!path) { const s = await state(); if (maybe) return s; /* the test has its own answer to being carried off somewhere else */ fail(`${map}: no way from ${s.tile} to ${x},${y}`); await p.shot(`noway-${short(map)}-${x}-${y}`); throw new Error("no way"); }
      if (path.length === 1) { const s = await state(); return s; }
      await frame(2); const care = gently || tries > 1; if (!care) await page.keyboard.down("Shift"); /* a slow machine draws so seldom that at a run he can hop right over a tile, and back, for ever: then he walks, and lets go sooner */ let i = 0, stop = false, last = "";
      while (i < path.length - 1 && !stop) {
        const dx = Math.sign(path[i + 1][0] - path[i][0]), dy = Math.sign(path[i + 1][1] - path[i][1]); let j = i + 1; while (j + 1 < path.length && path[j + 1][0] - path[j][0] === dx && path[j + 1][1] - path[j][1] === dy) j++;
        const offset = () => page.evaluate(([x, y, dx]) => { const p = window.__lull.scene().player; return dx ? p.y - (y * 16 - 2) : p.x - (x * 16 + 2); }, [path[i][0], path[i][1], dx]);
        for (let n = 0, off = await offset(); n < 12 && Math.abs(off) > 3; n++, off = await offset()) { // into the middle of the path first. On a slow machine one step can carry him past it, so he has a few goes
          const d = -Math.sign(off); if (n === 1 && !care) await page.keyboard.up("Shift"); await leg(KEY[dx ? `0,${d}` : `${d},0`], path[i][0], path[i][1], dx ? 0 : d, dx ? d : 0); if ((await page.evaluate(() => window.__lull.scene().map.file.id)) !== map) break;
        }
        if (!care) await page.keyboard.down("Shift");
        const what = await leg(KEY[`${dx},${dy}`], path[j][0], path[j][1], dx, dy, tries > 1 && j === path.length - 1); walked += j - i; last = what; if (what !== "there") stop = true; i = j;
      }
      if (!care) await page.keyboard.up("Shift"); const s = await p.read(); if (stop && i >= path.length - 1 && last === "happened") return s; // stepping there set something off (a ledge he hops down)
      if (s.map !== map || s.top !== "explore" || s.choosing) { if (s.map !== map) await ready(); return s; }
    }
    fail(`${map}: never got to ${x},${y}; ${JSON.stringify(await page.evaluate(() => { const s = window.__lull.scene(); return [s.player.x, s.player.y, s.feetTile()]; }))} by ${JSON.stringify(await route(x, y, beside))}`); throw new Error("never got there");
  };
  const actor = (name) => page.evaluate((id) => { const a = window.__lull.scene().shown.find((s) => s.a.id === id)?.a; return a && [a.x, a.y]; }, name[0] === "=" ? name.slice(1) : `${id}-${name}`); // "=hb-salt": somebody who isn't this place's own
  /** Turns to face a tile next to Lee. */
  const face = async (x, y) => { const s = await state(), dx = Math.sign(x - s.tile[0]), dy = Math.sign(y - s.tile[1]); const k = KEY[dx && dy ? `${dx},0` : `${dx},${dy}`]; if (!k) return; await page.keyboard.down(k); await page.waitForFunction((w) => window.__lull.scene().player.facing === w || window.__lull.scene().dialog.open, k.slice(5).toLowerCase(), { timeout: 4000 }).catch(() => {}); await page.keyboard.up(k); await frame(1); };
  /** Walks up to somebody or something, turns to it and presses the button. */
  const sum = () => page.evaluate(() => JSON.stringify(Object.entries(window.__lull.game.flags).filter(([k]) => !/^(guide|learned|tip)\./.test(k))));
  const use = async (name) => {
    const at = await actor(name); if (!at) { const s = await state(); fail(`${name} isn't here (${s.map})`); throw new Error(`no ${name}`); }
    const s = await to(at[0], at[1], true); if (s.choosing || s.top !== "explore") return s;
    for (let i = 0; i < 3; i++) { // a "New" card can come up first and take the button: then he presses it again
      const was = await sum(); await p.read(); await face(...at); await tap("Enter"); await frame(2); const n = await state();
      if (n.top !== "guide" && (n.dialog || n.choosing || n.busy || n.top !== "explore" || (await sum()) !== was || !(await actor(name)) || i === 2)) return p.read();
    }
    return p.read();
  };
  /** Uses a wheel and, if it has three settings, picks one. */
  const wheel = async (name, want) => { const s = await use(name); if (s.choosing) await p.choose(want); await p.read(); await frame(3); return flags(); };
  /** Goes through a door, a cave mouth or a passage. */
  const through = async (x, y, map) => { const s = await to(x, y); if (s.map !== map) { fail(`${x},${y} led to ${s.map}, not ${map}`); throw new Error("wrong way"); } console.log(`ok: through to ${short(map)}`); return s; };
  /** Shoves whatever stands at that side of Lee so many tiles. One too many (a slow machine is slow to let go of the key) is shoved back, as a player would. */
  const shove = async (name, dx, dy, n) => {
    const from = await actor(name); let left = n;
    for (let k = 0; k < n + 4 && left; k++) {
      const [x, y] = await actor(name), d = Math.sign(left), a = dx * d, b = dy * d, key = KEY[`${a},${b}`]; await to(x - a, y - b, false, true); await frame(2); await page.keyboard.down(key);
      const went = await page.waitForFunction(([id, x, y]) => { const s = window.__lull.scene(), a = s.shown.find((q) => q.a.id === id)?.a; return s.runner.busy || s.dialog.open || s.glide || (a && (a.x !== x || a.y !== y)); }, [`${id}-${name}`, x, y], { timeout: 20000 }).catch(async () => { fail(`${name} wouldn't move from ${x},${y}: ${await page.evaluate(() => { const s = window.__lull.scene(); return JSON.stringify([s.player.x, s.player.y, s.player.facing, s.feetTile(), s.shoving, s.settle, s.glide && 1, window.__lull.game.input.axis()]); })}`); });
      await page.keyboard.up(key); if (!went) return; await page.waitForFunction(() => { const s = window.__lull.scene(); return !s.glide && !s.runner.busy || s.dialog.open; }); await p.read(); await frame(2);
      const now = await actor(name); if (!now || (await flags())[`set.${id}-${name}`]) return; left = n - ((now[0] - from[0]) * dx + (now[1] - from[1]) * dy);
      if (left < 0 && (await page.evaluate(([x, y, a, b]) => { const m = window.__lull.scene().map; return m.kindAt(x, y) === "ice" || m.kindAt(a, b) === "ice"; }, [x, y, ...now]))) return; // on ice it slides till something stops it: that isn't one too many
    }
  };
  /** A photograph at TV size, exactly as it is now. */
  const shot = async (n) => { await page.setViewportSize(TV); await frame(3); await p.wait(500); await page.screenshot({ path: `test-results/adventure-${id}-${n}.jpg`, type: "jpeg", quality: 84 }); await page.setViewportSize(SMALL); await frame(2); };
  const has = async (what, ...names) => { const f = await flags(), no = names.filter((n) => !f[n]); if (no.length) { fail(`${what}: missing ${no}`); await shot(`failed-${names[0]}`); } else console.log("ok:", what); };
  /** What the goal line says now. */
  const aim = () => page.evaluate(() => window.__lull.explore().objective);
  await story({ ...p, to, use, wheel, through, shove, shot, has, aim, ready, actor, face, route, steps: () => walked });
  console.log(`  walked ${walked} tiles: ${Math.round(walked / (104 / 16) / 60 * 10) / 10} min at a run, ${Math.round(walked / (60 / 16) / 60 * 10) / 10} min at a walk, not counting talking, fights and thinking`);
});
