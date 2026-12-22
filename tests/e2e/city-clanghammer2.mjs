// Clanghammer's other three quests, once Lee has a place of his own (CITY=clanghammer WALK=clanghammer2 node tests/e2e/city.mjs):
// the hot pies, Big Marigold the crane (Hob joins) and the knocking in the pipes (Wick joins), done all mixed up together.
export default async function ({ page, flags, shot, read, pick, painted, walk, through, talk, house, ok, fail }) {
  const CH = "gl-clanghammer", LW = "gl-lowerworks", YD = "gl-ch-yards", MK = "gl-ch-market", TR = "gl-ch-terraces", OD = "gl-ch-old";
  const need = async (flag, good) => { if ((await flags())[flag]) ok(good); else fail(`not yet: ${good} (${flag})`); };
  await page.evaluate((MK) => { const l = window.__lull, g = l.game; Object.assign(g.flags, { opened: true, stage: "g36", glEngine: true, glKind: true, "chair.nan": true, "tut.party": true, "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1 }); l.goto(MK, 24, 4); g.scenes.top.changed(); }, MK);
  await page.waitForTimeout(800); await read(); await painted();
  await house("pies", async () => { await talk("clanghammer-piemaker"); await pick("I'll take them"); }); await need("quest.chpies.1", "three pies to carry");
  await through(5, 0, TR, "up to the Terraces"); await talk("clanghammer-washer"); await pick("The thick woolly blanket"); await need("quest.chpies.2", "a blanket for the pies");
  await house("school", async () => { await talk("clanghammer-teacher"); }); await through(47, 12, CH, "to the top town"); await through(31, 14, YD, "to the Yards");
  await talk("clanghammer-rigger"); await talk("clanghammer-hob"); await pick("I'll find them"); await need("quest.chcrane.1", "bits to find for Big Marigold"); await shot("30-crane");
  await through(23, 33, OD, "down to the Old Workings"); await talk("clanghammer-wheeler"); await need("quest.chpies.3", "three hot pies delivered"); await talk("q-chcrane-1a-find");
  await house("lamproom", async () => { await talk("clanghammer-wick"); await pick("I'll go and look"); }); await need("quest.chknock.1", "off to look for Old Tapper");
  await through(0, 25, LW, "along the river"); await talk("clanghammer-bargee"); await walk(12, 13); await through(0, 9, MK, "to the market"); await talk("clanghammer-nuts");
  await house("pies", async () => { await talk("clanghammer-piemaker"); }); await need("quest.chpies.end", "QUEST DONE: hot pies, cold tunnels");
  await through(5, 0, TR, "up to the Terraces again"); await talk("clanghammer-washer"); await need("quest.chcrane.2", "all three bits for the crane");
  await house("nine", async () => { await talk("clanghammer-ninegran"); }); await house("laundry", async () => { await talk("clanghammer-laundress"); }); await need("quest.chknock.2", "two people have told Lee about the pipe");
  await talk("q-chknock-2-find"); await shot("31-pipe"); await pick("A very big mouse"); await talk("q-chknock-2-find"); await pick("The pipe itself, growing as it gets hot"); await need("quest.chknock.3", "it was the pipe all along");
  await through(47, 12, CH, "to the top town"); await through(31, 14, YD, "to the Yards"); await talk("clanghammer-hob"); await pick("On the short end, behind her"); await talk("clanghammer-hob"); await need("quest.chcrane.end", "QUEST DONE: Big Marigold lifts"); await need("met.hob", "RECRUIT: Hob joins");
  await through(23, 33, OD, "down to the Old Workings"); await house("lamproom", async () => { await talk("clanghammer-wick"); }); await need("quest.chknock.end", "QUEST DONE: something is knocking"); await need("met.wick", "RECRUIT: Wick joins"); await shot("32-lanterns");
}
