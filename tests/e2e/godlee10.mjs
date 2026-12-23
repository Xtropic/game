// Plays God Lee Part 10, The Last Light, to THE END, in a real browser with real keys (npm run build:godlee first): the
// camp, the battle of the Spire, Umbrax, the second Lantern Night, the end card, and carrying on after it.
import { LESSONS, play } from "./lib/godlee.mjs";

await play("godlee10", async ({ fail, shot, state, flags, tap, read, choose, go, talk, expect, fight, army, setUp, hard }) => {
  // Part 9 is over: Lee is God Lee, Kade forgiven, Skye home.
  await setUp({ flags: { glLight: 4, glGodLee: true, glSpark: true, glKind: "bugs", "chair.nan": true, glForgaveKade: true, glSkyeHome: true, glUmbraxSpark: true, glToldNan: true, ...LESSONS }, xp: 9000, start: "toSpire" });
  await expect("the realms' camp", (s) => s.map === "gl-spirecamp" && s.stage === "g100");
  if (hard) { await talk(4, 7, "up"); await choose("No"); } // Foreman Bodge's last chance to make amends
  await talk(9, 8, "down");
  await talk(13, 7, "up"); await army("gl-spire");
  await expect("the top of the Spire", (s) => s.map === "gl-spiretop" && s.stage === "g103");
  await go(7, 7, "up"); await fight(hard ? "gl-umbrax" : "gl-umbrax-k"); await choose(hard ? 2 : 0);
  await expect("the second Lantern Night", (s) => s.map === "gl-puddlebrook" && s.stage === "g108");
  await shot("lanterns");
  await talk(17, 13, "right"); // Bertram, out in front of the rebuilt well
  await talk(13, 16, "down");
  const f = await flags();
  if (!f.glFinale || !(hard ? f.glEndGrey : f.glEndSpark && f.glKadeWith)) fail("finale flags missing: " + JSON.stringify({ finale: f.glFinale, spark: f.glEndSpark, kade: f.glKadeWith }));
  await expect("THE END", (s) => s.ended);
  await shot("end");
  await tap("Enter"); await read();
  await expect("the game carries on after THE END", (s) => !s.ended && s.map === "gl-puddlebrook" && s.stage === "g110");
});
