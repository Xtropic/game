// Plays God Lee Part 7, The Friend Who Lied, in a real browser with real keys (npm run build:godlee first): visiting day,
// Caravan Boss Farrokh the envoy, the raid on the lighthouse, and Kade's offer refused.
import { LESSONS, play } from "./lib/godlee.mjs";

await play("godlee7", async ({ fail, shot, flags, choose, go, talk, expect, fight, army, setUp, whole, hard, march }) => {
  // Part 6 is over; the Light was sealed with Nan's bracelet. This run refuses Kade.
  await setUp({ flags: { glLight: 2, glSpark: true, glSealed: true, glBracelet: true, glKind: "bugs", "chair.nan": true, "chair.clatter": true, "chair.panic": true, glToldNan: true, glBurstAccident: true, ...LESSONS }, xp: 3600, start: "toVisit" });
  await expect("visiting day", (s) => s.map === "gl-lighthouse" && s.stage === "g70");
  await talk(9, 12, "up"); await choose(hard ? "Frostmoor needs it" : "Find a way to share"); // the rift envoy from Sunmarch
  if ((await flags())["riftScene.sunmarch"] !== (hard ? "rift" : "talked")) fail("Caravan Boss Farrokh wasn't talked round");
  if (hard) { // two leaders come back to ask why, each on a tile of their own, and Lee isn't sorry
    await talk(5, 10, "up"); await choose("Not yet"); await talk(11, 12, "up"); await choose("Not yet");
    await march("sunmarch", "sunmarch");
  }
  await talk(20, 12, "up"); await choose(0); await choose(0); await choose(0);
  await talk(17, 13, "up");
  await talk(9, 9, "up");
  await army("gl-headland"); // the raid opens with an army battle on the headland
  await expect("the raid", (s) => s.stage === "g72");
  await go(12, 9, "left"); await fight("gl-lhraid"); await choose(whole && !hard ? "Go with Kade" : "Refuse"); // Part 8 is played as Charlee, so in the whole story Lee goes; on the hard road he refuses
  await expect("end of Part 7, the lonely road begins", (s) => s.stage === "g80");
  const f = await flags();
  if (f.glLight !== 3 || f.glSealed || !(whole && !hard ? f.glWentWithKade : f.glRefusedKade) || !f.glCompass) fail("Part 7 flags wrong: " + JSON.stringify({ light: f.glLight, sealed: f.glSealed, refused: f.glRefusedKade, compass: f.glCompass }));
  await shot("end");
});
