// Being carried off: the wind, a slide, a rope ladder, a toadstool. For the adventure places' playthroughs.
/** Walks up to a tile that carries him off (the wind, a slide), steps onto it, and says where Lee came down. */
export const fly = async (a, x, y, tx, ty) => {
  let from = null; for (const [dx, dy] of [[0, 1], [1, 0], [-1, 0], [0, -1]]) if (!from && !(await a.page.evaluate(([x, y]) => { const s = window.__lull.scene(); return s.story.steps.some((t) => t.map === s.map.file.id && t.at[0] === x && t.at[1] === y); }, [x + dx, y + dy])) && (await a.route(x + dx, y + dy, false))) from = [dx, dy];
  if (!from) { a.fail(`no way to the wind at ${x},${y}`); throw new Error("no way"); } const [dx, dy] = from, key = dx > 0 ? "ArrowLeft" : dx < 0 ? "ArrowRight" : dy > 0 ? "ArrowUp" : "ArrowDown";
  await a.to(x + dx, y + dy); await a.page.keyboard.down(key); await a.page.waitForFunction(() => { const s = window.__lull.scene(); return s.glide || s.runner.busy || s.dialog.open; }, null, { timeout: 20000 }).catch(() => a.fail(`no wind at ${x},${y}`)); await a.page.keyboard.up(key);
  for (let i = 0; i < 6; i++) { await a.read(); await a.page.waitForFunction(() => !window.__lull.scene().glide, null, { timeout: 20000 }); await a.frame(2); } const s = await a.state(), t = s.tile;
  if (Math.abs(t[0] - tx) + Math.abs(t[1] - ty) > 1) a.fail(`carried from ${x},${y} to ${t}, not ${tx},${ty}`); else console.log(`ok: carried over to ${tx},${ty}`);
};
export const ladder = async (a, id, want = "Yes") => { await a.use(id); await a.choose(want); };
