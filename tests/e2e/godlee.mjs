// Plays God Lee Part 1 in a real browser with real keys (npm run build:godlee first): the shed, Puddlebrook, Daddy's
// pillow-fight lesson, the gulls at the bun stall, the Lantern Night contest, the thornpups on the cliff path, the star
// in the quarry and bed; then the next day's jobs, the grey ship, Skarra, and off to Cloudspire.
// (Mrs Haddock's stall is off the story's path; tutorials.mjs plays her lesson.)
import { play } from "./lib/godlee.mjs";

await play("godlee", async ({ page, fail, wait, shot, state, flags, tap, read, choose, put, go, talk, expect, fight }) => {
  await expect("starts in Lee's shed with Charlee", (s) => s.map === "gl-shed" && s.stage === "g1" && s.followers.includes("ash"));
  await shot("shed");
  // the isopod tanks: the Derby opens, plays a few seconds, and Esc leaves it
  await talk(3, 2, "up"); await choose(0);
  if ((await state()).top !== "derby") fail("the Isopod Derby didn't open"); else console.log("ok: Isopod Derby opens");
  await tap("Enter"); await page.waitForFunction(() => window.__lull.game.scenes.top.phase === "run", null, { timeout: 60000 }); // "3, 2, 1" takes longer on a slow machine
  await tap("ArrowUp", 1500); await shot("derby");
  await tap("Escape", 400); await read();
  if ((await state()).top === "derby") fail("Esc didn't leave the Derby");
  // the notebook: tabs switch with left/right
  await tap("KeyJ", 200); await tap("ArrowRight"); await tap("ArrowRight", 200); await shot("notebook"); await tap("Escape", 200);
  await go(4, 5, "down");
  await expect("out into Puddlebrook", (s) => s.map === "gl-puddlebrook");
  await talk(7, 6, "left");
  await fight("gl-tut-pillow"); // Scarecrow Sid, with Daddy working his arms
  await expect("the pillow fight won, Orla sends Lee to the Mayor", (s) => s.stage === "g2");
  if (!(await flags())["tut.spar"]) fail("the pillow-fight lesson wasn't finished");
  await shot("town");
  await talk(14, 9, "up");
  await talk(17, 11, "up"); await fight("gl-gulls");
  if (!(await flags()).glGulls) fail("the gulls were not seen off");
  await expect("entered in the contest", (s) => s.stage === "g3");
  await talk(17, 11, "up"); await choose(0); await choose(1);
  await expect("the Launcher flies off east", (s) => s.stage === "g4");
  await shot("contest");
  await go(30, 12, "right");
  await expect("onto the cliff path", (s) => s.map === "gl-cliffpath");
  await go(11, 5, "right"); await fight("gl-thornpups");
  await expect("thornpups beaten", (s) => s.stage === "g5");
  await go(32, 4, "right");
  await expect("into the quarry", (s) => s.map === "gl-quarry");
  await go(1, 7, "right");
  await expect("the quarry", (s) => s.stage === "g6");
  await go(7, 8, "right"); await choose(0);
  await expect("home after the star", (s) => s.stage === "g7" && s.map === "gl-puddlebrook");
  await shot("night");
  await go(11, 6, "up");
  await go(3, 5, "left");
  await expect("the next morning", (s) => s.stage === "g8" && s.map === "gl-shed");
  // ---- the next day: jobs, then the grey ship ----
  await go(4, 5, "down");
  await talk(20, 8, "up");
  await talk(16, 16, "down");
  if (!(await flags()).glFlour) fail("the flour cart was not freed");
  await talk(20, 8, "up");
  await expect("jobs done", (s) => s.stage === "g9");
  await go(13, 11, "right"); await choose(1);
  await fight("gl-scouts");
  if (!(await fight("gl-skarra")).burst) fail("Lee never burst into God Lee against Skarra");
  await choose(0); await choose(0);
  await expect("Part 1 ends: on the sky-ferry to Cloudspire", (s) => s.map === "gl-ferry" && s.stage === "g20");
  const notes = Object.keys(await flags()).filter((k) => k.startsWith("learned."));
  console.log("field notes:", notes.join(", "));
  if (!notes.includes("learned.meteorite") || !notes.includes("learned.lever")) fail("field notes for the meteorite and the lever were not written");
});
