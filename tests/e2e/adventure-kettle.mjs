// The Rainbow Kettle, the volcano over Emberglen (tools/godlee/adv_kettle.py), played from the Black Sand Beach to the bell and
// back with real key presses. Build first: npx vite build --mode godlee. Pictures go to test-results/adventure-kettle-*.jpg.
import { adventure } from "./lib/adventure.mjs";

const ST = "gl-uk-stair", TH = "gl-uk-throat", OR = "gl-uk-organ", FR = "gl-uk-frost", GL = "gl-uk-glass", HE = "gl-uk-heart", BB = "gl-blacksand", q = (n) => `quest.kettle.${n}`, f = (n) => `kettle.${n}`;
/** Walks on to a geyser from the tile before it, and waits to come down again. */
const ride = async (a, x, y, key, tx, ty) => { const d = { ArrowDown: [0, 1], ArrowUp: [0, -1], ArrowLeft: [-1, 0], ArrowRight: [1, 0] }[key]; await a.to(x - d[0], y - d[1]); await a.page.keyboard.down(key); await a.page.waitForFunction(() => window.__lull.scene().glide || window.__lull.scene().dialog.open, null, { timeout: 20000 }).catch(() => a.fail(`the geyser at ${x},${y} never went off`)); await a.page.keyboard.up(key); await a.read(); await a.page.waitForFunction(() => { const s = window.__lull.scene(); return !s.glide && !s.runner.busy; }, null, { timeout: 20000 }); const t = (await a.state()).tile; if (Math.abs(t[0] - tx) + Math.abs(t[1] - ty) > 1) a.fail(`the geyser at ${x},${y} threw him to ${t}`); };
// The whole place in one go; PART=3 plays only that part, starting as the part before it ends (several can be run at once).
const parts = [
  async (a) => { // the Rainbow Steps: who is waiting, the first wheel, the wheel with a choice
    await a.through(29, 4, ST); await a.shot("01-steps"); await a.use("ketil-stair"); await a.choose("Let's go"); await a.has("Ketil has asked", q(1)); await a.use("colours"); await a.shot("02-pool");
    await a.wheel("w1"); await a.has("water on the lava", f("w1")); await a.shot("03-crust"); await a.use("loose-stairnook"); await a.use("find-stairbox"); await a.to(30, 22); await a.has("over the first stream", f("s0"));
    await a.wheel("w2", "The old bath"); await a.shot("04-bath"); await a.use("find-caddy"); await a.has("the tea caddy", "found.kettle.caddy"); await a.wheel("w2", "The lava"); await a.to(8, 25); await a.has("over the second stream", f("s1")); await a.shot("05-over"); await a.through(7, 31, TH);
  },
  async (a) => { // the Geyser Field: one spring, two streams; up in the air
    await a.shot("06-field"); await ride(a, 8, 11, "ArrowDown", 9, 16); await a.shot("07-nook"); await a.use("find-throatbox"); await a.has("the nook up the geyser", "found.kettle.throatbox"); await ride(a, 11, 16, "ArrowRight", 10, 11);
    await a.use("shutter"); await a.wheel("w3", "The west"); await a.shot("08-west"); await a.to(13, 25); await a.fight("gl-adv-kettle-clinkers"); await a.use("crank"); await a.has("the crank", f("crank"));
    await a.use("shutter"); await a.has("the shutter is up", f("crankon")); await a.wheel("w3", "The east"); await a.to(43, 9); await a.has("over the great stream", f("s2")); await a.shot("09-east"); await ride(a, 45, 17, "ArrowDown", 45, 23); await a.shot("10-thrown"); await a.through(44, 31, OR);
  },
  async (a) => { // the Organ Cliffs: long to short, then a leak
    await a.shot("11-cliffs"); await a.use("song-1"); await a.use("song-0"); if ((await a.flags())[f("song.1")]) a.fail("a wrong note didn't start the tune again");
    for (const i of [0, 1, 2, 3, 4]) for (let k = 0; k < 4 && !(await a.flags())[f(`song.${i}`)]; k++) await a.use(`song-${i}`); await a.has("the cliffs sing", f("song")); await a.shot("12-song"); await a.to(22, 16); await a.fight("gl-adv-kettle-moths"); await a.wheel("w4", "Running"); await a.shot("13-leak");
    await a.to(18, 27); await a.use("find-organchest"); await a.wheel("w4", "Shut"); await a.shove("drum", -1, 0, 7); await a.shove("drum", 0, 1, 3); await a.has("the leak is mended", "set.kettle-drum"); await a.wheel("w4", "Running"); await a.shot("14-mended"); await a.to(36, 28); await a.has("over the cliffs' stream", f("s3")); await a.through(36, 31, FR);
  },
  async (a) => { // the Glacier's Toe: heat, then water
    await a.shot("15-ice"); await a.wheel("w-cool"); await a.wheel("w-heat"); await a.has("the ice wall has melted", f("heat")); await a.shot("16-heat"); await a.wheel("w-cool"); await a.has("the melt cooled the lava", f("cool")); await a.shot("17-cool");
    await a.shove("hotstone", -1, 0, 7); await a.shove("hotstone", 0, -1, 3); await a.has("the warm stone is under the ice", "set.kettle-hotstone"); await a.use("find-woolly"); await a.has("a hat for Loughlan", "hat.woollykettle"); await a.use("clinker"); await a.choose("Pick it up"); await a.has("Clinker", f("clinker"));
    await a.use("rest-frost"); await a.shot("18-spring"); await a.to(33, 18); await a.fight("gl-adv-kettle-quarrel"); await a.shot("19-fall"); await a.wheel("w-fall"); await a.has("the waterfall runs", f("fall")); await a.shot("20-fell"); await a.to(20, 28); await a.has("over the ice stream", f("s4")); await a.through(12, 33, GL);
  },
  async (a) => { // the Painted Hills: three flags, thin crust
    await a.shot("21-hills"); await a.use("lamps-0"); await a.use("stripes"); await a.shot("22-flag"); await a.use("lamps-1"); await a.to(36, 31); await a.shot("23-crust"); await a.to(28, 31); await a.use("find-watcher"); await a.use("find-glassbox"); await a.has("over the thin crust", "hat.watcher", "found.kettle.glassbox"); await a.use("unbar");
    await a.use("lamps-2"); await a.has("three flags up", f("lamps")); await a.shot("24-flags"); await a.through(14, 35, HE);
  },
  async (a) => { // the Kettle's Heart: heat, water, rock, and somebody enormous
    await a.shot("25-heart"); await a.wheel("w6", "The west"); await a.wheel("w-plug"); await a.has("the plug has melted", f("plug")); await a.shot("26-plug"); await a.wheel("w6", "The east"); await a.wheel("w-tank"); await a.has("a road down the middle", f("ice")); await a.shot("27-road");
    await a.use("grumhot"); await a.shot("28-hot"); await a.wheel("w-spray"); await a.shot("29-cooled"); await a.use("grum"); await a.choose("Ready"); await a.shot("30-fight"); await a.fight("gl-adv-kettle-grumblecrust"); await a.has("Grumblecrust is a bridge", f("calm")); await a.shot("31-bridge");
    await a.use("hrefna"); await a.has("a new rope", f("rope")); await a.shot("32-hut"); await a.use("bell"); await a.has("ALL'S WELL", f("done"), q("end"), "met.hrefna"); await a.shot("33-bell");
    await a.use("lift"); await a.choose("Going up"); await a.ready(); if ((await a.state()).map !== BB) a.fail("the lift didn't go up"); await a.shot("34-beach"); await a.use("lift-top"); await a.choose("Going down"); await a.ready(); if ((await a.state()).map !== HE) a.fail("the lift didn't go down");
    if ((await a.state()).stage !== "g51") a.fail("the story moved"); else console.log("ok: the story hasn't moved");
  },
];
const had = [[q(1), f("s0"), f("s1"), f("w1"), f("caddy"), q(2)], [f("crank"), f("crankon"), f("clink"), f("s2"), f("geyser"), q(3)], [...[0, 1, 2, 3, 4].map((i) => f(`song.${i}`)), f("song"), f("moths"), "set.kettle-drum", f("s3"), q(4)], [f("heat"), f("cool"), f("quarrel"), f("fall"), f("s4"), q(5)], [f("lamps.0"), f("lamps.1"), f("lamps.2"), f("lamps"), f("s5"), q(6)]];
const from = [[BB, 27, 6], [TH, 5, 2], [OR, 22, 2], [FR, 5, 2], [GL, 6, 2], [HE, 25, 2]], only = Number(process.env.PART ?? 0), i = Math.max(0, only - 1);
const flags = { stage: "g51", glStar: true, glKind: true, "chair.nan": true, ...Object.fromEntries(had.slice(0, i).flat().map((k) => [k, true])), ...(i > 0 ? { [f("w2")]: 2 } : {}), ...(i > 1 ? { [f("w3")]: 2 } : {}), ...(i > 2 ? { [f("w4")]: 1, "at.kettle-drum": "18,22" } : {}) };
await adventure("kettle", { map: from[i][0], x: from[i][1], y: from[i][2], flags, xp: 1200 }, async (a) => { for (const part of only ? [parts[i]] : parts) await part(a); });
