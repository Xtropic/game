// Steps for the city and town walkers (city.mjs, towns.mjs). The key goes down and up inside the page, as the same key
// events a keyboard sends, so it is let go on the very frame Lee gets there. Let go from out here it is always late: on a
// machine that draws a few frames a second he is a whole tile further on by then, and never lines up with a doorway.
const CODE = { up: "ArrowUp", down: "ArrowDown", left: "ArrowLeft", right: "ArrowRight" };

/** Holds a direction till Lee reaches that tile: "there", "gone" (a door, a scene) or "stuck". */
export const stride = (page, way, map, x, y, dx, dy) => page.evaluate(([code, map, x, y, dx, dy]) => new Promise((done) => {
  const key = (t) => window.dispatchEvent(new KeyboardEvent(t, { code, key: code, bubbles: true })), g = window.__lull.game; let at = "", t = g.playSeconds, still = 0;
  const stop = (how) => { key("keyup"); done(how); };
  const f = () => {
    const s = window.__lull.scene(), p = s.player; if (s.map.file.id !== map || s.runner.busy) return stop("gone");
    if ((dx ? (p.x - (x * 16 + 2)) * dx : (p.y - (y * 16 - 2)) * dy) >= -2) return stop("there");
    const now = `${p.x},${p.y}`; if (now !== at) { at = now; t = g.playSeconds; still = 0; } else if (++still > 6 && g.playSeconds - t > 0.8) return stop("stuck");
    requestAnimationFrame(f);
  };
  key("keydown"); requestAnimationFrame(f);
}), [CODE[way] ?? way, map, x, y, dx, dy]);

/** Steps back to the middle of the tile he is on, a few pixels at a time. False if that took him off this map. */
export const centre = async (page, map) => {
  for (let n = 0; n < 12; n++) {
    const r = await page.evaluate((map) => new Promise((done) => {
      const s = window.__lull.scene(), p = s.player, [tx, ty] = s.feetTile(), off = () => [p.x - (tx * 16 + 2), p.y - (ty * 16 - 2)], [ox, oy] = off(), i = Math.abs(ox) > 2.5 ? 0 : Math.abs(oy) > 2.5 ? 1 : -1; if (i < 0) return done("middle");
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
