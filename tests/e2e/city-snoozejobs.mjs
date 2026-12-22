// Snooze's two jobs, one at a time (CITY=clanghammer WALK=snoozejobs node tests/e2e/city.mjs): her own town's cold Old Workings first, and the
// Hurtlestone Mine only once that is finished or turned down. Both can still be started, either way round.
export default async function ({ page, ex, flags, shot, read, pick, painted, walk, through, talk, ok, fail }) {
  const LH = "gl-lighthouse", CH = "gl-clanghammer", YD = "gl-ch-yards", OD = "gl-ch-old", MINE = "gl-hs-halt";
  const need = async (flag, want, good) => { const v = !!(await flags())[flag]; if (v === want) ok(good); else fail(`${good}: ${flag} is ${v}`); };
  const start = async (map, x, y, more = {}) => { await page.evaluate(([map, x, y, more]) => { const l = window.__lull, g = l.game; for (const k of Object.keys(g.flags)) if (/^(ch\.|quest\.chcold|sent\.|hurtle)/.test(k)) delete g.flags[k]; Object.assign(g.flags, { opened: true, stage: "g35", glEngine: true, glKind: true, "chair.nan": true, "chair.snooze": true, "tut.ledger": true, "tut.party": true, "tip.sniff": true, "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1 }, more); l.goto(map, x, y); g.scenes.top.changed(); }, [map, x, y, more]); await page.waitForTimeout(900); await read(); await painted(); };
  const snooze = async () => { const s = await page.evaluate(() => { const a = window.__lull.scene().shown.find((q) => /^snooze/.test(q.a.id))?.a; return a?.id; }); if (!s) fail("Snooze isn't here"); return talk(s); };
  // 1: says yes, does the Old Workings, and only then hears of the mine
  await start(LH, 19, 10); await snooze(); await need("sent.hurtle", false, "she doesn't mention the mine first"); await pick("I'll go"); await need("quest.chcold.1", true, "JOB ONE started: the Old Workings");
  await snooze(); await need("sent.hurtle", false, "and not while that job is still to do");
  await start(OD, 24, 6, { "ch.sent": true, "quest.chcold.1": true }); await talk("clanghammer-valve"); await need("ch.warm", true, "the Old Workings are warm");
  await page.evaluate((LH) => window.__lull.goto(LH, 19, 10), LH); await page.waitForTimeout(900); await read(); await painted(); await snooze(); await need("quest.chcold.end", true, "she thanks him"); await need("sent.hurtle", false, "without starting on the mine in the same breath"); await snooze(); await need("sent.hurtle", true, "JOB TWO offered: the Hurtlestone Mine"); await shot("40-snooze");
  // 2: turns it down, hears of the mine, and can still take the first job
  await start(LH, 19, 10); await snooze(); await pick("Not just now"); await need("quest.chcold.1", false, "turned down"); await snooze(); await need("sent.hurtle", true, "so she tells him about the mine"); await snooze(); await pick("I'll go"); await need("quest.chcold.1", true, "and the Old Workings can still be taken on");
  // and both places can be walked into
  await page.evaluate((CH) => window.__lull.goto(CH, 27, 14), CH); await page.waitForTimeout(900); await read(); await painted(); await through(31, 14, YD, "the way to the Old Workings is open"); await through(0, 9, CH, "and back");
  await through(8, 0, MINE, "up the stair to the Hurtlestone Mine"); await shot("41-mine");
}
