// Steps for the city and town walkers (city.mjs, towns.mjs). The key goes down and up inside the page, as the same key
// events a keyboard sends, so it is let go on the very frame Lee gets there. Let go from out here it is always late: on a
// machine that draws a few frames a second he is a whole tile further on by then, and never lines up with a doorway.
const CODE = { up: "ArrowUp", down: "ArrowDown", left: "ArrowLeft", right: "ArrowRight" };

/** Call before the page opens. window.__foot() is the tile Lee sets off from: the one his feet are on, unless he is leaning
 *  on somebody. Then his feet can count as on their tile, a few pixels in, and he is really on the free one next to it.
 *  (Lined up with the middle of their tile instead, he pushed into the rigger in the Hammer Yards for ever.) */
export const setOff = (page) => page.addInitScript(() => {
  window.__foot = () => {
    const s = window.__lull.scene(), m = s.map, [x, y] = s.feetTile(), taken = (a, b) => s.shown.some((q) => !q.a.pickup && !q.a.flee && q.a.x === a && q.a.y === b);
    if (!taken(x, y)) return [x, y];
    const far = ([a, b]) => Math.hypot(s.player.x - (a * 16 + 2), s.player.y - (b * 16 - 2));
    return [[0, 1], [1, 0], [0, -1], [-1, 0]].map(([a, b]) => [x + a, y + b]).filter(([a, b]) => !m.solidAt(a, b) && !taken(a, b)).sort((a, b) => far(a) - far(b))[0] ?? [x, y];
  };
});

/** Holds a direction till Lee reaches that tile: "there", "gone" (a door, a scene) or "stuck". */
export const stride = (page, way, map, x, y, dx, dy) => page.evaluate(([code, map, x, y, dx, dy]) => new Promise((done) => {
  const key = (t) => window.dispatchEvent(new KeyboardEvent(t, { code, key: code, bubbles: true })), g = window.__lull.game; let at = "", t = g.playSeconds, still = 0; const t0 = t, p0 = window.__lull.scene().player, long = 4 + (Math.abs(p0.x - x * 16) + Math.abs(p0.y - y * 16)) / 16, been = []; // four times what the walk should take, and a bit: moving, but not getting anywhere
  const stop = (how) => { key("keyup"); done(how); };
  const f = () => {
    const s = window.__lull.scene(), p = s.player; if (s.map.file.id !== map || s.runner.busy) return stop("gone");
    if ((dx ? (p.x - (x * 16 + 2)) * dx : (p.y - (y * 16 - 2)) * dy) >= -2) return stop("there");
    if (been.push([Math.round(p.x), Math.round(p.y), +(g.playSeconds - t0).toFixed(1)]) > 14) been.shift(); if (g.playSeconds - t0 > long) { console.log(`STRIDE ${code} to ${x},${y}: ${JSON.stringify(been)} axis ${JSON.stringify(g.input.axis())}`); return stop("stuck"); }
    const now = `${p.x},${p.y}`; if (now !== at) { at = now; t = g.playSeconds; still = 0; } else if (++still > 6 && g.playSeconds - t > 0.8) return stop("stuck");
    requestAnimationFrame(f);
  };
  key("keydown"); requestAnimationFrame(f);
}), [CODE[way] ?? way, map, x, y, dx, dy]);

/** Steps back to the middle of the tile he is on, a few pixels at a time. False if that took him off this map. */
export const centre = async (page, map) => {
  for (let n = 0; n < 12; n++) {
    const r = await page.evaluate((map) => new Promise((done) => {
      const s = window.__lull.scene(), p = s.player, [tx, ty] = window.__foot(), off = () => [p.x - (tx * 16 + 2), p.y - (ty * 16 - 2)], [ox, oy] = off(), i = Math.abs(ox) > 2.5 ? 0 : Math.abs(oy) > 2.5 ? 1 : -1; if (i < 0) return done("middle");
      const sign = Math.sign([ox, oy][i]), code = i ? (sign > 0 ? "ArrowUp" : "ArrowDown") : sign > 0 ? "ArrowLeft" : "ArrowRight", key = (t) => window.dispatchEvent(new KeyboardEvent(t, { code, key: code, bubbles: true })); let frames = 0;
      const f = () => { const q = window.__lull.scene(); if (q.map.file.id !== map) { key("keyup"); return done("gone"); } if (off()[i] * sign <= 1.5 || ++frames > 40) { key("keyup"); return done("moved"); } requestAnimationFrame(f); };
      key("keydown"); requestAnimationFrame(f);
    }), map);
    if (r === "middle") return true; if (r === "gone") return false;
  }
  return true;
};

/** What is going on when Lee can't get somewhere: what is on top of the map, and what the game thinks he is doing. */
export const stuckOn = (page) => page.evaluate(() => { const g = window.__lull.game, s = window.__lull.scene(), e = window.__lull.explore(); return JSON.stringify({ top: g.scenes.top.id, tile: s.feetTile(), off: [s.player.x - s.feetTile()[0] * 16 - 2, s.player.y - s.feetTile()[1] * 16 + 2].map(Math.round), axis: g.input.axis(), settle: s.settle, lit: s.world.renderable, busy: e.busy, dialog: e.dialog, fading: e.fading, joining: e.joining, glide: !!s.glide, pages: ["menu", "base", "shop", "ring", "namer", "notes", "company"].filter((k) => s[k]?.open), nothing: s.pageWait ? "waiting for a page" : "" }); });

/** People take up less than a whole tile, so Lee can slip between two of them into a corner the whole-tile route sees no way
 *  out of (Pia's telescope in Tidewhistle). He gets out as a person would: walks one way till he stops, then another, till
 *  there is a route again. Gives that route, or null if there really is no way out. */
export const slipOut = async (page, map, route) => {
  for (const code of ["ArrowDown", "ArrowLeft", "ArrowDown", "ArrowRight", "ArrowUp", "ArrowLeft", "ArrowUp", "ArrowRight"]) {
    const gone = await page.evaluate(([code, map]) => new Promise((done) => {
      const key = (t) => window.dispatchEvent(new KeyboardEvent(t, { code, key: code, bubbles: true })); let at = "", still = 0, frames = 0;
      const f = () => { const s = window.__lull.scene(), now = `${s.player.x},${s.player.y}`; still = now === at ? still + 1 : 0; at = now; if (s.map.file.id !== map || still > 6 || ++frames > 90) { key("keyup"); return done(s.map.file.id !== map); } requestAnimationFrame(f); };
      key("keydown"); requestAnimationFrame(f);
    }), [code, map]);
    if (gone) return null; const p = await route(); if (p) return p;
  }
  return null;
};
