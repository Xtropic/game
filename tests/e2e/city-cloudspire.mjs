// Cloudspire's walk, played by city.mjs. Lee starts in the old square, takes the new stair down to the Market Steps, goes
// through the Weavers' Quarter, the Undercliff and Cloud Docks and Monastery Heights, talks to people, goes in and out of
// houses, finishes the lost-yak and hat-thief quests and the three-wheels puzzle, and walks home.
const CS = "gl-cloudspire", MK = "gl-cs-market", WV = "gl-cs-weavers", HT = "gl-cs-heights", DK = "gl-cs-docks";
export default async function cloudspire({ page, ex, flags, shot, read, pick, painted, walk, through, talk, house, tour, ok, fail }) {
  // ---- Lee is new in Cloudspire (Part 2, g23), in the middle of the old square ----
  await page.evaluate((CS) => { const l = window.__lull, g = l.game; Object.assign(g.flags, { opened: true, stage: "g23", glKind: true, "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1 }); l.goto(CS, 16, 14); g.scenes.top.changed(); }, CS);
  await page.waitForTimeout(800); await read(); await painted();
  if (!/Wren/.test(await page.evaluate(() => window.__lull.scene().objective.text))) fail("the story's own objective is gone"); else ok("the story's next step still shows");
  await walk(18, 18); await shot("1-gate"); await through(26, 22, MK, "down the new stair to the Market Steps"); await shot("2-market");
  let d = await talk("cloudspire-warden"); await house("teahouse", async () => { await talk("cloudspire-teakeep"); });
  // the thief of hats
  await talk("cloudspire-choden"); await pick("I'll catch it!"); await tour("market");
  for (let i = 0; i < 20 && !(await flags())["quest.csthief.1.run11"]; i++) { const at = await page.evaluate(() => { const a = window.__lull.scene().shown.find((s) => /^q-csthief-1run/.test(s.a.id))?.a; return a && [a.x, a.y]; }); if (!at) break; await walk(at[0], at[1], true); await read(); } // it bounds off each time Lee gets close
  if (!(await flags())["quest.csthief.1.run11"]) fail("the chase stopped"); else ok("chased it right round the market");
  await talk("q-csthief-1-find"); await shot("3-thief"); if (!(await flags())["quest.csthief.2"]) fail("the monkey didn't run"); else ok("the monkey is off over the roofs");
  // the lost yak
  await talk("cloudspire-pem"); await pick("I'll find her"); await talk("cloudspire-chimi"); if (!(await flags())["quest.csyak.2"]) fail("Chimi said nothing about the yak"); else ok("a clue from the tea stall");
  await talk("cloudspire-find-backlane"); if (!(await flags())["found.cloudspire.backlane"]) fail("the chest in the lane didn't open"); else ok("a chest in the back lane");
  await walk(22, 24); await shot("4-market-low"); await through(21, 33, WV, "down to the Weavers' Quarter"); await shot("5-weavers");
  d = await talk("cloudspire-wash"); if (!(await flags())["quest.csyak.3"]) fail("no clue from the washerwoman"); else ok("a clue from the washing");
  for (let i = 0; i < 8 && !(await flags())["quest.csthief.2.run4"]; i++) { const at = await page.evaluate(() => { const a = window.__lull.scene().shown.find((s) => /^q-csthief-2run/.test(s.a.id))?.a; return a && [a.x, a.y]; }); if (!at) break; await walk(at[0], at[1], true); await read(); }
  d = await talk("q-csthief-2-find"); await pick("Sit down, yawn, and look at something else"); if (!(await flags())["quest.csthief.3"]) fail("the monkey wasn't fooled"); else ok("the monkey took the biscuit");
  await walk(30, 19); await shot("6-dyeyard"); await tour("weavers"); await house("looms", async () => { await talk("cloudspire-singer"); });
  await through(47, 26, DK, "over the rope bridge to the Undercliff"); await shot("7-undercliff"); await house("tinker"); await walk(25, 19); await shot("8-cave");
  await walk(38, 19); await walk(38, 14); await shot("9-docks"); await talk("q-csthief-3-find"); if (!(await flags())["quest.csthief.4"]) fail("the monkey kept the hat"); else ok("an apricot for a hat"); await shot("10-piers"); await tour("docks");
  await through(0, 13, MK, "along the ledge to the market"); await talk("cloudspire-choden"); let f = await flags(); if (!f["quest.csthief.end"] || !f["hat.cs-fox"]) fail("the hat quest didn't end"); else ok("QUEST DONE: the thief of hats");
  await through(44, 0, HT, "up the pilgrim stair to Monastery Heights"); await shot("11-heights"); await walk(23, 16); await shot("12-monastery");
  await house("greathall", async () => { await talk("q-csyak-3-find"); await shot("13-yak"); }); await house("library"); await tour("heights");
  for (const w of ["wheel1", "wheel2", "wheel3"]) await talk(`cloudspire-${w}`); if (!(await flags())["city.wheels.done"]) fail("the three wheels did nothing"); else ok("PUZZLE DONE: the three old wheels"); await shot("14-garden");
  await through(45, 33, MK, "down the pilgrim stair"); await talk("cloudspire-pem"); f = await flags(); if (!f["quest.csyak.end"]) fail("the yak quest didn't end"); else ok("QUEST DONE: has anyone seen Dumpling?");
  // home by the piers, and round by the Terraces and the Kite Meadow
  await through(47, 29, DK, "the east gate to the docks"); await through(0, 8, CS, "the pier back to the old town");
  await through(30, 6, "gl-terraces", "the rope bridge to the Terraces"); await shot("15-terraces"); await through(7, 0, HT, "the Terraces' stair up to the monastery"); await through(0, 20, "gl-kitemeadow", "along the ridge to the Kite Meadow"); await shot("16-kitemeadow");
  await through(15, 19, CS, "down the cliff stair to the old town"); await walk(16, 14); ok("home in the old square");
  const st = (await ex()).stage; if (st !== "g23") fail(`the story moved to ${st}`); else ok("the story hasn't moved");
}
