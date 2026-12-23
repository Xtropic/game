// Plays God Lee Part 6, Sunmarch and Frostmoor, in a real browser with real keys (npm run build:godlee first): Chief
// Grimma the envoy, the solar still, the qanat, the desert crossing, the gers, the ice gorge, and Kade hurt.
import { LESSONS, play } from "./lib/godlee.mjs";

await play("godlee6", async ({ fail, shot, flags, choose, go, talk, expect, fight, setUp, hard, march }) => {
  // Part 5 is over. This run seals the Light with Nan's bracelet.
  await setUp({ flags: { glLight: 2, glSpark: true, glBrakkFair: true, glClashDone: true, glKind: "bugs", "chair.nan": true, "chair.clatter": true, "chair.panic": true, glPageSon: true, glToldNan: true, ...LESSONS }, xp: 2400, start: "toSunmarch" });
  await expect("at the lighthouse", (s) => s.map === "gl-lighthouse" && s.stage === "g60");
  await talk(11, 12, "up"); await choose(hard ? "not friends" : "Talk her round"); // the rift envoy from Emberglen (she waits clear of the workshop crate)
  if ((await flags())["riftScene.emberglen"] !== (hard ? "rift" : "talked")) fail("Chief Grimma wasn't talked round");
  if (hard) await march("emberglen", "emberglen");
  await talk(10, 12, "left"); await choose(0); // Lee's workshop crate
  await go(16, 16, "down");
  await expect("Sunmarch", (s) => s.map === "gl-sunmarch" && s.stage === "g61");
  await shot("sunmarch");
  await go(15, 17, "down");
  await expect("in the qanat", (s) => s.map === "gl-qanat");
  await go(9, 3, "right"); await fight("gl-qanat");
  await expect("water back", (s) => s.map === "gl-sunmarch" && s.stage === "g62");
  await talk(15, 8, "up"); await choose("Ride tonight"); await choose("doesn't move"); await choose("mirage"); // Azar; which star is north; the lake that isn't there
  await fight("gl-raiders");
  await expect("Frostmoor", (s) => s.map === "gl-frostmoor" && s.stage === "g64");
  await shot("frostmoor");
  await talk(16, 9, "up");
  await go(5, 6, "up"); await choose(0);
  await expect("the doors point south", (s) => s.stage === "g65");
  await go(30, 12, "right");
  await expect("the ice gorge", (s) => s.map === "gl-icegorge");
  await go(8, 6, "right"); await fight("gl-gorge");
  await expect("back at camp", (s) => s.map === "gl-frostmoor" && s.stage === "g67");
  await talk(9, 13, "up"); await choose(0);
  await expect("end of Part 6, on to visiting day", (s) => s.stage === "g70");
  const f = await flags();
  if (!f.glSealed || !f.glCapDune || !f.glCapYak || !f.glBurstAccident) fail("Part 6 flags missing: " + JSON.stringify({ sealed: f.glSealed, dune: f.glCapDune, yak: f.glCapYak, burst: f.glBurstAccident }));
});
