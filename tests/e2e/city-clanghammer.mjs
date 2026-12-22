// Walks Clanghammer (CITY=clanghammer node tests/e2e/city.mjs): Lee has just landed (Part 3, g34), and before he has mended the
// engine he goes all round the city: the Hammer Yards, the Steam Market, the Cliff Terraces and their lifts, the slide, the Old
// Workings and the Lower Works. He finishes the runaway trolley and the eleven lunches, starts Old Bess, goes in and out of
// houses, and then walks into the engine hall and the story carries on as if he'd never been away.
export default async function ({ page, ex, flags, shot, read, pick, painted, walk, through, talk, chase, house, tour, ok, fail }) {
  const CH = "gl-clanghammer", LW = "gl-lowerworks", YD = "gl-ch-yards", MK = "gl-ch-market", TR = "gl-ch-terraces", OD = "gl-ch-old";
  const need = async (flag, good, bad) => { if ((await flags())[flag]) ok(good); else fail(bad); };
  await page.evaluate((CH) => { const l = window.__lull, g = l.game; Object.assign(g.flags, { opened: true, stage: "g34", glKind: true, "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1 }); l.goto(CH, 4, 12); g.scenes.top.changed(); }, CH);
  await page.waitForTimeout(800); await read(); await painted(); await shot("1-topgate");
  const says = await page.evaluate(() => window.__lull.scene().objective.text); if (!/engine/i.test(says)) fail(`the story's own objective is gone: ${says}`); else ok("the story's next step still shows");
  await talk("clanghammer-sign"); await walk(29, 14); await shot("2-gate-east");
  // the Hammer Yards
  await through(31, 14, YD, "through the tunnel to the Hammer Yards"); await shot("3-yards"); await talk("clanghammer-gate");
  await talk("clanghammer-dot"); await pick("I'll catch it!"); await talk("clanghammer-foreman"); await pick("I'll look"); await house("canteen", async () => { await talk("clanghammer-eater"); });
  await chase("q-chtrolley-1-find"); await need("quest.chtrolley.2", "Trundle is off to the market", "Trundle didn't run"); await walk(22, 17); await shot("4-hammer"); await house("forge");
  await house("whistle", async () => { await talk("q-chhen-1-find"); await shot("5-hen"); }); await need("quest.chhen.2", "met Brenda", "no hen"); await walk(39, 18); await shot("6-quay"); await talk("clanghammer-find-heaps"); await need("found.clanghammer.heaps", "the chest that isn't there", "the chest in the heaps didn't open"); await shot("7-heaps");
  await house("patterns"); await tour("yards"); await through(0, 9, CH, "back to the top town"); await through(9, 21, MK, "down the little stair to the Steam Market"); await shot("8-market");
  // Pipe Alley and the Steam Market
  await chase("q-chtrolley-2-find"); await pick("Ask it nicely"); await chase("q-chtrolley-2-find"); await shot("9-trolley"); await pick("Stand a bucket over its chimney"); await need("quest.chtrolley.3", "the bucket nearly worked", "Trundle didn't move on"); await house("kettle", async () => { await talk("clanghammer-poet"); }); await walk(34, 18); await shot("10-kettle");
  await house("pies", async () => { await talk("clanghammer-piemaker"); }); await house("baths", async () => { await talk("clanghammer-bathman"); }); await walk(8, 27); await shot("11-pools"); await talk("clanghammer-find-funnel"); await need("hat.ch-funnel", "a hat at the end of Pipe Alley", "no funnel"); await shot("12-alley"); await house("clocks"); await tour("market");
  // the slide, and the Old Workings
  await walk(42, 29); await shot("13-statue"); await through(44, 30, OD, "down the slide"); await shot("14-landing"); await through(4, 13, MK, "and up the ladder again"); await through(44, 30, OD, "down the slide, because it was good");
  await talk("clanghammer-find-grotto"); await shot("15-grotto"); await walk(23, 10); await shot("16-lanterns"); await house("museum", async () => { await talk("clanghammer-curator"); await shot("in-museum2"); }); await walk(36, 21); await shot("17-wheels");
  await talk("clanghammer-bess1"); await talk("clanghammer-bess2"); await talk("clanghammer-bess1"); await talk("clanghammer-bess3"); await need("city.bess.done", "PUZZLE DONE: Old Bess runs again", "Old Bess didn't start"); await shot("18-bess"); await house("lamproom"); await tour("old");
  // the Lower Works, over the lock
  await through(0, 25, LW, "along the river to the Lower Works"); await shot("19-lowerworks"); await talk("lw-hat"); await need("hat.foundry", "the foundry cap across the canal can be reached now", "the cap over the canal is out of reach"); await walk(12, 13); await shot("20-lock"); await walk(11, 11); ok("over the lock gate"); await through(0, 9, MK, "to the Steam Market by the canal");
  // the Cliff Terraces
  await through(5, 0, TR, "up the long stair to the Cliff Terraces"); await shot("21-terraces"); await talk("q-chtrolley-3-find"); await shot("22-deck"); await pick("Open the tap and let the steam out"); await need("quest.chtrolley.4", "Trundle has stopped", "Trundle jumped");
  await walk(20, 27); const low = await ex(); await walk(20, 26); await read(); await page.waitForTimeout(400); const up = await page.evaluate(() => window.__lull.scene().feetTile()); if (up[1] > 8) fail(`the lift didn't go up (${up}, ${low.map})`); else ok("the lift goes up to the top ledge"); await shot("23-top");
  await house("school", async () => { await talk("clanghammer-teacher"); }); await walk(15, 7); await walk(15, 10); ok("down a ladder"); await house("laundry", async () => { await talk("clanghammer-laundress"); }); await need("quest.chhen.3", "a warm basket for Brenda", "nobody wants a hen"); await walk(1, 20); await shot("24-view"); await house("nine"); await tour("terraces");
  await through(47, 12, CH, "the tunnel to the top town"); await shot("25-gate-west"); await through(31, 14, YD, "and round to the Yards");
  await house("whistle", async () => { await talk("q-chhen-3-find"); await pick("The laundry: as warm as a hen"); }); await talk("clanghammer-foreman"); await need("quest.chhen.end", "QUEST DONE: eleven lunches", "the hen quest didn't end"); await need("hat.ch-hardhat", "a hard hat made for a hen", "no hard hat");
  await talk("clanghammer-dot"); await need("quest.chtrolley.end", "QUEST DONE: the trolley that wouldn't stop", "the trolley quest didn't end"); await through(23, 33, OD, "down the stair to the Old Workings"); await through(23, 0, YD, "and up again"); await through(0, 8, CH, "home to the top town");
  // and the story is just where he left it
  const st = (await ex()).stage; if (st !== "g34") fail(`the story moved to ${st}`); else ok("the story hasn't moved");
  await walk(15, 7); await page.waitForTimeout(600); const d = await read(); if (!d.choosing) fail("the engine hall is quiet"); else ok("the great engine still needs him"); await shot("26-engine");
}
