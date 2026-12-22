// Sunmarch's walk, played by city.mjs (CITY=sunmarch node tests/e2e/city.mjs): Lee starts in the old square in the middle of
// the dry-well story, goes right round the city's four districts and the garden with real key presses, in and out of houses,
// finishes all five quests and the shadow-stone puzzle, and comes home with the story where he left it.
const SM = "gl-sunmarch", GD = "gl-garden", BZ = "gl-sm-bazaar", LN = "gl-sm-lanes", OB = "gl-sm-stars", CG = "gl-sm-gate";
export default async function sunmarch({ page, ex, flags, shot, read, pick, painted, walk, through, talk, house, tour, ok, fail }) {
  const has = async (f, good) => { if ((await flags())[f]) ok(good); else fail(`${good}: ${f} isn't set`); };
  const ask = async (id, yes) => { await talk(id); await pick(yes); };
  await page.evaluate((SM) => { const l = window.__lull, g = l.game; Object.assign(g.flags, { opened: true, light: "day", stage: "g61", glKind: true, glWild6: true, "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1 }); l.goto(SM, 16, 14); g.scenes.top.changed(); }, SM);
  await page.waitForTimeout(800); await read(); await painted();
  if (/qanat/i.test(await page.evaluate(() => window.__lull.scene().objective.text))) ok("the story's next step still shows"); else fail("the story's own objective is gone");
  await shot("sm-0-square"); await walk(24, 18); await shot("sm-1-southgate");

  await through(24, 21, BZ, "south to the Grand Bazaar"); await walk(24, 11); await shot("sm-2-bazaar"); await talk("sunmarch-gatekid"); await talk("sunmarch-pouri"); if ((await flags())["quest.smjars.1"]) fail("Pouri asks for help while the well is still dry"); else ok("Pouri waits for the water");
  await house("teahouse", async () => { await talk("sunmarch-teapourer"); }); await house("carpets"); await talk("sunmarch-find-bzwall"); await has("found.sunmarch.bzwall", "a chest by the tower"); await walk(23, 18); await shot("sm-3-crossing"); await tour("sm-bazaar"); await walk(10, 29); await shot("sm-4-yards");

  await through(47, 17, CG, "east to the Caravan Gate"); await walk(16, 20); await shot("sm-5-gate"); await talk("sunmarch-zari"); await pick("Not now");
  await ask("sunmarch-darya", "I'll find the thief"); await house("cistern", async () => { await talk("q-smwater-1-find"); }); await has("quest.smwater.2", "the clues on the jar"); await house("stables", async () => { await talk("sunmarch-stablegirl"); }); await house("inn");
  await ask("sunmarch-hamid", "Anything for Pudding"); await walk(36, 9); await shot("sm-6-wall"); await talk("sunmarch-view"); await walk(43, 18); await shot("sm-7-dunes"); await talk("sunmarch-find-cgdune"); await has("have.gl-desertrose", "a desert rose in the first dune"); await tour("sm-gate");

  await through(30, 0, OB, "north to the Observatory Quarter"); await walk(24, 24); await shot("sm-8-stars"); await house("paper", async () => { await talk("sunmarch-yahya"); await pick("Not now"); });
  for (const w of ["stonew", "stonen", "stonee"]) await talk(`sunmarch-${w}`); await has("city.shadow.done", "PUZZLE DONE: the three shadow stones");
  await house("observatory", async () => { await ask("sunmarch-mahvash", "I love riddles"); }); await talk("q-smshadow-1-find"); await pick("At noon, when the sun is highest"); await has("quest.smshadow.2", "the riddle on the sundial");
  await house("school", async () => { await ask("sunmarch-teacher", "Hide and seek!"); }); await house("library"); await walk(38, 6); await shot("sm-9-terrace"); await tour("sm-stars");

  await through(0, 8, LN, "west to the Lanes of the Wind Towers"); await walk(24, 13); await shot("sm-10-court"); await talk("sunmarch-shade"); await pick("North, away from the sun"); await has("quest.smshadow.3", "where the noon shadow points");
  await house("badgir", async () => { await talk("sunmarch-badgir"); }); await house("rose", async () => { await talk("sunmarch-rosemaker"); }); await house("poet", async () => { await talk("sunmarch-poet"); });
  await house("music", async () => { await talk("sunmarch-lute"); }); await house("chess", async () => { await talk("sunmarch-chessman"); await pick("4"); }); await walk(23, 24); await shot("sm-11-lanes"); await tour("sm-lanes");

  await through(0, 20, BZ, "round by the west road to the bazaar"); await talk("q-smshadow-3-find"); await has("quest.smshadow.4", "the brick with a sun on it"); await talk("sunmarch-knots"); await has("quest.smcamel.2", "tassels, roses and a song");
  await house("potter", async () => { await talk("sunmarch-potter"); }); await has("quest.smwater.3", "three experts asked"); await house("scales", async () => { await talk("sunmarch-weigher"); await pick("5"); });
  await through(47, 18, CG, "back to the Caravan Gate"); await talk("sunmarch-rostam"); await house("cistern", async () => { await talk("q-smwater-3-find"); await pick("The air! It soaks through the clay and dries up"); }); await talk("sunmarch-darya"); await has("quest.smwater.end", "QUEST DONE: who's drinking the water?");
  await talk("sunmarch-pudding"); await talk("q-smcamel-3-find"); await shot("sm-12-contest"); await pick("To keep the sand out of her eyes"); await talk("sunmarch-hamid"); await has("hat.sm-bonnet", "QUEST DONE: the most beautiful camel in the world"); await house("letters", async () => { await talk("sunmarch-writer"); await pick("6"); }); await has("quest.smthing.2", "all three Things found");
  await through(31, 0, OB, "up to the Observatory again"); await talk("q-smshadow-4-find"); await pick("Find the Plough, and follow the line its last two stars make"); await house("observatory", async () => { await talk("sunmarch-mahvash"); }); await has("quest.smshadow.end", "QUEST DONE: follow the shortest shadow");
  await house("school", async () => { await talk("sunmarch-teacher"); await pick("15"); }); await has("quest.smthing.end", "QUEST DONE: the missing Thing");
  await through(23, 33, GD, "south into the Garden of Four Streams"); await shot("sm-13-garden"); await through(0, 14, LN, "west out of the garden to the Lanes"); await through(23, 33, SM, "through the arches to the old square"); await shot("sm-14-northgate");
  await through(25, 21, BZ, "down to the bazaar"); await house("coppers");
  // the water comes back, and has to be shared: the story's own thread (docs/threads/sunmarch.md)
  await page.evaluate(() => { const g = window.__lull.game; g.flags.glQanat = true; g.scenes.top.changed(); }); await page.waitForTimeout(600); await read(); /* Azar joins, with a card to press past */ await walk(24, 26); await shot("sm-15-fountain");
  await ask("sunmarch-pouri", "I'll find him"); await through(47, 17, CG, "to find the old water-master"); await talk("sunmarch-mirab"); await has("quest.smjars.2", "Behrooz wants to taste it"); await through(0, 24, BZ, "to the fountain"); await talk("q-smjars-2-find");
  await through(47, 17, CG, "back with a full cup"); await talk("sunmarch-mirab"); await pick("4"); await has("quest.smjars.4", "twelve bloops between three streets");
  await through(30, 0, OB, "to the gardener"); await shot("sm-16-channels"); await talk("sunmarch-gardener2"); await through(0, 8, LN, "to Bibi Gol"); await house("granny", async () => { await talk("sunmarch-bibigol"); }); await through(0, 20, BZ, "to the baker"); await house("bread", async () => { await talk("sunmarch-baker"); }); await has("quest.smjars.5", "three streets told");
  await through(47, 17, CG, "up to Behrooz again"); await talk("sunmarch-mirab"); await through(0, 24, BZ, "back to Pouri"); await talk("sunmarch-pouri"); await has("sunmarch.done", "QUEST DONE: every jar in the city");
  await through(47, 17, CG, "to the gate"); await through(0, 10, SM, "home to the old square by the south-east path"); await walk(16, 14); ok("home in the old square");
  // a scene may send Lee to the very map he's on (the desert crossing does): the painting must still be there after it
  await page.evaluate(() => window.__lull.goto("gl-sunmarch", 30, 10)); await page.waitForTimeout(600); await painted(); if (await page.evaluate(() => !!window.__lull.scene().painted?.ready)) ok("the painting survives a scene on the same map"); else fail("the old pixel tiles are back");
  const st = (await ex()).stage; if (st !== "g61") fail(`the story moved to ${st}`); else ok("the story hasn't moved");
}
