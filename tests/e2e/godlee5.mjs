// Plays God Lee Part 5, Emberglen, in a real browser with real keys (npm run build:godlee first): the two chiefs, the
// spring cave, Dr Tansy Panic, Brakk as Steamrift's champion, the debate, the vent, and the last journal page.
import { LESSONS, play } from "./lib/godlee.mjs";

await play("godlee5", async ({ fail, shot, flags, choose, go, talk, expect, fight, army, setUp, whole }) => {
  // Part 4 is over: Tidewhistle floats. This run takes the "tricked Brakk" road, so he is Steamrift's champion.
  await setUp({ flags: { glLight: 2, glSpark: true, glBrakkTrick: true, glClue: true, glClashDone: true, glKind: "bugs", "chair.nan": true, "chair.snooze": true, "chair.marisol": true, "chair.clatter": true, glPageEyes: true, ...LESSONS }, xp: 1400, start: "toEmberglen" });
  await expect("Emberglen", (s) => s.map === "gl-emberglen" && s.stage === "g50");
  await shot("emberglen");
  await talk(7, 12, "up");
  await talk(25, 12, "up");
  await expect("both chiefs heard", (s) => s.stage === "g51");
  await go(6, 4, "up");
  await expect("in the spring cave", (s) => s.map === "gl-springcave");
  await go(7, 8, "up"); await choose(0);
  await expect("dye: one reservoir", (s) => s.map === "gl-emberglen" && s.stage === "g52");
  await talk(12, 18, "up"); await choose(0);
  if (!(await flags())["chair.panic"]) fail("Dr Tansy Panic didn't take the healer's chair");
  await talk(17, 5, "up");
  await expect("debate called", (s) => s.stage === "g53");
  await go(16, 7, "up"); if (!whole) await fight("gl-brakk2"); // in the whole story Lee beat Brakk fair, so Brakk is on his side
  await choose("heat come from"); await choose("go cold"); await choose("who did"); // by their words: the answers' places move about
  await expect("debate won, the spring goes cold", (s) => s.stage === "g54");
  if ((await flags()).glAsk !== 3) fail("three good questions not counted");
  await go(22, 7, "up"); await army("gl-lavafield"); await fight("gl-vent"); // the two clans march together, then Slag himself
  await expect("the feast", (s) => s.stage === "g55");
  await talk(23, 5, "right"); await choose(0);
  await expect("end of Part 5, on to Sunmarch", (s) => s.stage === "g60");
  const f = await flags();
  if (!f.glPageSon || !f.glToldNan || !f.glNanCourage || !f.glCapLava) fail("Part 5 flags missing: " + JSON.stringify({ son: f.glPageSon, told: f.glToldNan, courage: f.glNanCourage, cap: f.glCapLava }));
  await shot("end");
});
