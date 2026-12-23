// Plays God Lee Part 9, Into the Gloam, in a real browser with real keys (npm run build:godlee first): the Hall of
// Doors, the cages, Skarra's bridge and Umbrax's keep.
import { LESSONS, play } from "./lib/godlee.mjs";

await play("godlee9", async ({ fail, flags, choose, go, expect, fight, army, setUp, hard }) => {
  // Part 8 is over: Lee refused Kade and walked alone. He saved Skarra's crew at Tidewhistle and told Nan the truth.
  await setUp({ flags: { glLight: 3, glBlaze: true, glSpark: true, glKind: "bugs", "chair.nan": true, glRefusedKade: true, glCompass: true, glSavedCrew: true, glToldNan: true, glThroughWall: true, ...LESSONS }, xp: 6500, start: "toGloam" });
  await expect("the Gloam", (s) => s.map === "gl-gloam" && s.stage === "g90");
  await go(10, 8, "up");
  await expect("the Hall of Doors", (s) => s.map === "gl-doors" && s.stage === "g91");
  await go(4, 2, "up");
  await go(13, 4, "right"); await choose(0); await choose(hard ? 1 : 0);
  await fight(hard ? "gl-cages" : "gl-cages-k"); // forgiven, Kade fights beside Lee here
  await expect("together again, over the bridge next", (s) => s.map === "gl-gloam" && s.stage === "g93");
  await go(18, 8, "right"); await choose(hard ? 1 : 0); if (hard) await fight("gl-skarra9"); await army("gl-greybridge"); if (hard) await choose("Leave him"); // Skye comes home, and her troopers help hold the bridges
  await expect("Skye goes home; the keep", (s) => s.stage === "g95");
  await go(29, 11, "up"); await choose(1); // the keep's door is where it is painted now
  await expect("end of Part 9, on to the last battle", (s) => s.stage === "g100");
  const f = await flags();
  if (f.glLight !== 4 || !f.glGodLee || !(hard ? f.glSkyeAsleep : f.glSkyeHome) || !f.glUmbraxSpark || !f.glForgaveKade !== !!hard || !f.glGaveAll) fail("Part 9 flags wrong: " + JSON.stringify({ light: f.glLight, god: f.glGodLee, skye: f.glSkyeHome, spark: f.glUmbraxSpark, kade: f.glForgaveKade, all: f.glGaveAll }));
});
