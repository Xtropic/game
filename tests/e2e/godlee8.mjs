// Plays God Lee Part 8, The Lonely Road, as Charlee, in a real browser with real keys (npm run build:godlee first): the
// eastern road, the patrol, Underroot, and through the grey wall.
import { LESSONS, play } from "./lib/godlee.mjs";

await play("godlee8", async ({ fail, shot, flags, choose, put, walk, go, talk, expect, fight, setUp, hard }) => {
  // Part 7 is over: Lee went with Kade, so this part is played as Charlee, with Brakk.
  await setUp({ flags: { glLight: 3, glBlaze: true, glSpark: true, glKind: "bugs", "chair.nan": true, "chair.brakk": true, glBrakkFair: true, glWentWithKade: true, glCompass: true, ...LESSONS }, xp: 4800, start: "toLonely" });
  await expect(hard ? "Lee alone" : "playing as Charlee", (s) => s.map === "gl-lighthouse" && s.stage === "g80");
  if ((await flags()).hero !== (hard ? "rhea" : "ash")) fail("the wrong hero");
  await shot("charlee");
  await go(28, 10, "right"); if (!hard) { await choose(0); await choose(0); await choose(0); } // Charlee's three scents
  await expect("the eastern road", (s) => s.map === "gl-eastroad" && s.stage === "g81");
  await shot("road");
  await go(15, 6, "right"); await fight(hard ? "gl-road8" : "gl-road8c");
  await expect("Kade's side, then back on the road", (s) => s.map === "gl-eastroad" && s.stage === "g82");
  await go(30, 6, "up");
  await expect("Underroot", (s) => s.map === "gl-underroot" && s.stage === "g83");
  await go(7, 8, "down");
  await go(38, 6, "right");
  await expect("the grey wall", (s) => s.map === "gl-greywall" && s.stage === "g85");
  await go(11, 6, "right"); await fight(hard ? "gl-wall" : "gl-wallc");
  await expect("end of Part 8, into the Gloam", (s) => s.stage === "g90");
  const f = await flags();
  if (!f["realm.underroot"] || !f.glThroughWall) fail("Part 8 flags missing");
});
