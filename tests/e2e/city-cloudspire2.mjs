// Cloudspire's second walk (WALK=cloudspire2): after the raid. Dema's bell ("After you") through three districts, what people say
// about the grey ships, and the missing green with the dyeing game after it, all by real key presses.
const MK = "gl-cs-market", WV = "gl-cs-weavers", HT = "gl-cs-heights", DK = "gl-cs-docks";
export default async function cloudspire2({ page, ex, flags, shot, read, pick, painted, walk, through, talk, house, ok, fail }) {
  await page.evaluate((HT) => { const l = window.__lull, g = l.game; Object.assign(g.flags, { opened: true, stage: "g36", glKind: true, glClashDone: true, "cloudspire.hush": true, "chair.nan": true, "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1 }); l.goto(HT, 44, 28); g.scenes.top.changed(); }, HT);
  await page.waitForTimeout(800); await read(); await painted();
  const is = async (f, what) => ((await flags())[f] ? ok(what) : fail(`${what}: ${f} isn't set`));
  await talk("cloudspire-dema"); await pick("I'll go and knock"); await is("quest.csbell.1", "Dema asks"); await shot("b1-dema");
  await talk("cloudspire-flags"); await through(44, 33, MK, "down to the market"); await house("teahouse", async () => { await talk("cloudspire-teakeep"); }); await is("quest.csbell.1.0", "Tsomo's waiting for Nima");
  await talk("cloudspire-deck"); await through(47, 29, DK, "east to the docks"); await house("boatshed", async () => { await talk("cloudspire-nima"); }); await talk("cloudspire-wind"); await is("quest.csbell.1.2", "Nima's waiting for Penjor");
  await through(0, 25, WV, "over the rope bridge to the Weavers"); await house("toys", async () => { await talk("cloudspire-toys"); }); await is("quest.csbell.2", "Penjor's waiting for Tsomo: round and round");
  // the missing green, and the big pots
  await talk("cloudspire-dyer"); await pick("I'll get the petals"); await through(21, 0, MK, "up to the market"); await through(44, 0, HT, "up to the monastery"); await talk("cloudspire-nun"); await is("quest.csdye.2", "a pocketful of petals");
  await talk("cloudspire-dema"); await pick("Tell them there's cake"); if ((await flags())["quest.csbell.3"]) fail("a wrong answer moved on"); await talk("cloudspire-dema"); await pick("Make them all go first, at the very same moment"); await is("quest.csbell.3", "worked it out");
  await house("bell", async () => { await talk("q-csbell-3-find"); }); await is("quest.csbell.4", "BONNNNG"); if ((await flags())["cloudspire.hush"]) fail("the city is still hiding"); await talk("cloudspire-dema"); await is("cloudspire.done", "QUEST DONE: after you"); await is("met.dema", "Dema joins the lighthouse");
  await through(44, 33, MK, "down to the market again"); await shot("b2b-out"); await talk("cloudspire-out1"); if ((await flags())["cloudspire.out"]) fail("still going after you"); await house("teahouse", async () => { await talk("cloudspire-teakeep"); }); await is("told.cloudspire-teakeep", "Tsomo says thank you"); await through(21, 33, WV, "and the Weavers' Quarter");
  await talk("cloudspire-dyer"); await pick("The blue one"); await is("quest.csdye.end", "QUEST DONE: the missing green");
  await talk("cloudspire-dyer"); await pick("Yes, please!"); await is("city.dye.on", "a go in the big pots"); await shot("b2-pots");
  const dip = async (...v) => { for (const x of v) await talk(`cloudspire-vat${x}`); await talk("cloudspire-dyer"); };
  await dip("b", "y"); if ((await flags())["city.dye.2"]) fail("green counted as orange"); else ok("a muddle, kindly taken");
  await dip("w", "r", "y"); await is("city.dye.2", "orange"); await dip("r", "b"); await is("city.dye.3", "purple"); await dip("r", "y", "b"); await is("city.dye.done", "GAME DONE: brown takes all three");
  await through(21, 0, MK, "up past the new flags"); await shot("b3-flags");
}
