// Plays God Lee Part 3, the lighthouse, in a real browser with real keys (npm run build:godlee first): the lamp, Nan's
// ledger lesson, home to Puddlebrook, Greyford, Clanghammer with Snooze's army drill and the pass, Foreman Bodge the
// envoy, the fog, and the first council.
import { play } from "./lib/godlee.mjs";

await play("godlee3", async ({ fail, shot, flags, choose, go, talk, expect, fight, army, setUp, hard, march }) => {
  // Part 2 is over: Lee has Spark, beat Brakk fair, grabbed Skarra's map scrap
  await setUp({ flags: { glLight: 2, glSpark: true, glBrakkFair: true, glClue: true, glFamilyCome: true, glClashDone: true, "tut.spar": true }, start: "part2End" });
  await expect("at the lighthouse", (s) => s.map === "gl-lighthouse" && s.stage === "g30");
  await shot("lighthouse");
  await go(6, 7, "up");
  await expect("in the lamp room", (s) => s.map === "gl-lamproom");
  await talk(8, 2, "up"); await choose(0);
  await expect("lamp lit: go home", (s) => s.stage === "g31");
  if (!(await flags())["chair.nan"]) fail("Nan didn't take the keeper's chair");
  await go(6, 8, "down");
  await go(16, 14, "down"); // Lee's first steps on the headland: Nan calls him over for her ledger lesson
  if (!(await flags())["tut.ledger"]) fail("Nan's ledger lesson didn't play"); else console.log("ok: Nan's ledger lesson");
  await talk(16, 19, "right"); await choose(0);
  await expect("home in Puddlebrook", (s) => s.map === "gl-puddlebrook");
  await shot("home");
  await talk(17, 11, "up"); await choose(0);
  if (!(await flags())["chair.mayor"]) fail("the Mayor didn't become herald");
  await go(30, 12, "right");
  await expect("Greyford", (s) => s.map === "gl-greyvillage" && s.stage === "g32");
  await talk(11, 8, "up"); await fight("gl-greyford");
  await talk(13, 12, "right"); await choose(0);
  await expect("Hetty: back to the lighthouse", (s) => s.stage === "g33");
  await go(22, 8, "right");
  await expect("back at the lighthouse", (s) => s.map === "gl-lighthouse");
  await go(6, 7, "up");
  await talk(2, 2, "up");
  await expect("map room: Clanghammer", (s) => s.stage === "g34");
  await go(6, 8, "down");
  await talk(16, 19, "right"); await choose(0);
  await expect("Clanghammer", (s) => s.map === "gl-clanghammer");
  await go(15, 8, "up"); await choose(0);
  await talk(25, 18, "right"); // the pool by the south houses
  await go(15, 8, "up"); await choose(0); await choose(0);
  await army("gl-drill"); // Snooze's scarecrows, before the real thing
  await army("gl-pass");
  if (!(await flags())["tut.drill"]) fail("Snooze's drill wasn't finished");
  await expect("pass held: Snooze joins", (s) => s.stage === "g35");
  await go(1, 11, "left");
  await expect("back at the lighthouse again", (s) => s.map === "gl-lighthouse");
  await talk(5, 10, "up"); await choose(hard ? "not friends" : "Talk him out of it"); // the first rift envoy, Foreman Bodge
  if ((await flags())["riftScene.clanghammer"] !== (hard ? "rift" : "talked")) fail("Foreman Bodge wasn't talked round");
  if (hard) await march("clanghammer", "clanghammer");
  await talk(21, 10, "up"); await choose(0); await choose(0);
  if (!(await flags())["chair.brakk"]) fail("Brakk didn't take the guard captain's chair");
  await go(16, 15, "down"); await choose(0);
  await expect("Marisol joins", (s) => s.stage === "g36");
  await go(6, 7, "up");
  await go(6, 7, "up");
  await expect("council: end of Part 3, on to Tidewhistle", (s) => s.stage === "g40" && s.map === "gl-ship");
  await shot("council");
});
