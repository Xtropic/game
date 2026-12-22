// Plays God Lee Part 4, Tidewhistle, in a real browser with real keys (npm run build:godlee first): Marisol's ship, the
// floating house, the tide clock, Clatter, the bell and the flood.
import { LESSONS, play } from "./lib/godlee.mjs";

await play("godlee4", async ({ fail, shot, flags, choose, go, talk, expect, fight, setUp }) => {
  // Part 3 is over: the council has met
  await setUp({ flags: { glLight: 2, glSpark: true, glBrakkFair: true, glClue: true, glClashDone: true, glKind: "bugs", "chair.nan": true, "chair.snooze": true, "chair.marisol": true, ...LESSONS }, xp: 900, start: "toTidewhistle" });
  await expect("on Marisol's ship", (s) => s.map === "gl-ship" && s.stage === "g40");
  await talk(9, 5, "up"); await choose(0);
  await go(16, 4, "right");
  await expect("Tidewhistle", (s) => s.map === "gl-tidewhistle" && s.stage === "g41");
  await shot("tidewhistle");
  await go(12, 20, "up"); await choose(0);
  await talk(16, 11, "up");
  await talk(12, 13, "up"); await choose(0);
  await expect("ballast, tide clock, Clatter: the bell", (s) => s.stage === "g43");
  if (!(await flags())["chair.clatter"]) fail("Clatter didn't take the spymaster's chair");
  await go(16, 7, "up");
  await expect("in the bell tower", (s) => s.map === "gl-bellhall");
  await go(6, 7, "up"); await fight("gl-bell"); await choose(0);
  await fight("gl-flood");
  await expect("end of Part 4, on to Emberglen", (s) => s.stage === "g50" && s.map === "gl-emberglen");
  if (!(await flags()).glSavedCrew) fail("crew not saved");
  await shot("end");
});
