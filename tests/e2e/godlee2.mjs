// Plays God Lee Part 2, Cloudspire, in a real browser with real keys (npm run build:godlee first): the sky-ferry, Nan's
// tea-shop chores, Wren and Lee's first critter, the race with Kade, the glide and the Clash.
import { play } from "./lib/godlee.mjs";

await play("godlee2", async ({ page, fail, wait, shot, state, flags, tap, read, choose, go, talk, expect, fight, setUp }) => {
  // Part 1 is over (godlee.mjs plays it)
  await setUp({ flags: { glLight: 1, "tut.spar": true }, start: "toFerry" });
  await expect("on the sky-ferry", (s) => s.map === "gl-ferry" && s.stage === "g20");
  await talk(11, 4, "right"); await fight("gl-tut-gear"); // Daddy's lesson first: a magnet head for the wrench, tried on Sid
  if (!(await flags())["tut.gear"]) fail("Daddy's gear lesson wasn't finished"); else console.log("ok: Daddy's gear lesson");
  await talk(11, 4, "right"); // and back to him, as the goal says, for his two big dreams
  await go(14, 4, "right"); await choose(0);
  await expect("Cloudspire, find the tea shop", (s) => s.map === "gl-cloudspire" && s.stage === "g21");
  await shot("cloudspire");
  await go(8, 12, "up");
  await expect("in the tea shop", (s) => s.map === "gl-teashop");
  await talk(5, 4, "up");
  await expect("chores", (s) => s.stage === "g22");
  await talk(2, 5, "down");
  await talk(8, 4, "up"); await choose(1);
  if (!(await flags()).glChoreSweep || !(await flags()).glChorePour) fail("the sweeping or the pouring didn't count"); else console.log("ok: swept and poured");
  await go(5, 6, "down");
  await go(3, 20, "down");
  await expect("sky trail", (s) => s.map === "gl-skytrail");
  await go(12, 6, "right"); await choose(0);
  // the leaf-catch minigame: start it, run the clock out, carry on
  if ((await state()).top !== "mini-leaves") fail("the leaf-catching game didn't open");
  await tap("Enter", 300); await page.evaluate(() => { window.__lull.game.scenes.top.left = 0.2; }); await wait(800); await tap("Enter", 300);
  await read();
  await expect("chores done: see Wren", (s) => s.stage === "g23");
  await go(1, 6, "left");
  await talk(4, 14, "left"); await choose(0);
  await expect("a creature kind chosen, and named", (s) => s.stage === "g24");
  if (!(await page.evaluate(() => !!window.__lull.game.kith["gl-starter"]))) fail("no starter creature");
  await talk(29, 12, "right"); await choose(0);
  await expect("raced Kade", (s) => s.stage === "g25");
  await go(3, 20, "down");
  await go(20, 6, "right"); await fight("gl-wild-cloud");
  await letItGo();
  await go(27, 6, "right");
  await expect("glide done", (s) => s.stage === "g26");
  await go(1, 6, "left");
  await go(8, 12, "up");
  await go(3, 5, "left"); await choose(0);
  await expect("the Clash is next", (s) => s.stage === "g27");
  await go(5, 6, "down");
  await talk(16, 8, "up");
  await expect("in the arena", (s) => s.map === "gl-arena");
  await go(10, 12, "up");
  await fight("gl-clash1"); await choose(0);
  await fight("gl-brakk"); await choose(0);
  await fight("gl-armada");
  await expect("Spark", (s) => s.stage === "g29");
  if ((await flags()).glLight !== 2) fail("Lee did not reach Spark");
  await shot("spark");
  // out of the ruined arena, down to the tea shop and to bed: morning comes at the lighthouse
  await go(10, 14, "down");
  await expect("out of the arena", (s) => s.map === "gl-cloudspire" && s.stage === "g29");
  await go(8, 12, "up");
  await go(3, 5, "left");
  await expect("end of Part 2, at the lighthouse", (s) => s.map === "gl-lighthouse" && s.stage === "g30");
  /** A wild critter Lee calmed may wait to be offered a treat: say goodbye to it. */
  async function letItGo() { if ((await state()).choosing) await choose("Let it go"); }
});
