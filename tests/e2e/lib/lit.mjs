/** Makes every key wait until the place can be seen, as a player would: while a place's painting is still coming, the game
 *  (rightly) lets nobody walk, talk or open the ledger in the dark, and on a slow machine that is longer than any fixed
 *  wait. A painting that never comes still fails the test. */
export function onlyInTheLight(page) {
  const lit = () => page.waitForFunction(() => { const g = window.__lull?.game, s = window.__lull?.scene?.(); return !g || !s || g.scenes.top !== s || s.dialog?.open || s.world.renderable !== false; }, null, { timeout: 60000 }).catch((e) => { if (/Timeout/.test(e.message)) throw new Error("a place's painting never came"); throw e; });
  for (const how of ["press", "down"]) { const send = page.keyboard[how].bind(page.keyboard); page.keyboard[how] = async (...a) => { await lit(); return send(...a); }; }
}
