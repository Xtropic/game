// The Gurgles, the sea caves under Puddlebrook (tools/godlee/adv_gurgle.py), played from the harbour to the treasure and out
// again with real key presses. Build first: npx vite build --mode godlee. Pictures go to test-results/adventure-gurgle-*.jpg.
import { adventure } from "./lib/adventure.mjs";

const SH = "gl-gg-shore", GU = "gl-gg-gullet", LK = "gl-gg-lake", GR = "gl-gg-grotto", ST = "gl-gg-store", CK = "gl-gg-clock", HB = "gl-harbour", q = (n) => `quest.gurgle.${n}`, f = (n) => `gurgle.${n}`;
// The whole place in one go; PART=3 plays only that part, starting as the part before it ends (several can be run at once).
const parts = [
  async (a) => { // the shore: who is lost, the first wheel, the raft
    await a.use("=hb-salt"); await a.has("Old Salt sends him", f("sent")); await a.through(33, 8, SH); await a.shot("01-shore"); await a.use("pearl"); await a.choose("We'll find him"); await a.has("Pearl has asked", q(1));
    await a.use("find-raftbox"); await a.has("a box only the raft can reach", "found.gurgle.raftbox"); await a.shot("02-raft");
    await a.wheel("w-shore1"); if ((await a.flags())["gg.tide"] !== 0) a.fail("the wheel didn't let the sea out"); await a.shot("03-gully");
    await a.use("find-gullybed"); await a.through(36, 6, GU);
  },
  async (a) => { // the Gullet: a cork in a bottle, a crab in a hat
    await a.use("stuck"); await a.shot("04-stuck"); await a.wheel("w-gullet2"); await a.has("the Professor popped out", f("prof")); await a.shot("05-plunge");
    await a.wheel("w-gullet1"); await a.use("find-raftbed"); await a.use("find-sumpjar"); await a.to(8, 17); await a.shot("05-fight"); await a.fight("gl-adv-gurgle-keycrabs"); await a.has("the key", f("key")); await a.shot("06-crabs");
    await a.use("loose-gullnook"); await a.use("find-souwester"); await a.has("a hat for Lochlann", "hat.souwester");
    await a.wheel("w-gullet1"); await a.use("gate-gullet"); await a.shot("07-gate"); await a.through(20, 0, LK);
  },
  async (a) => { // the lake: three settings
    await a.use("rest-lake"); await a.shot("08-lake"); await a.wheel("w-lake1", "Low tide"); await a.shot("09-lakebed"); await a.use("wreckbox"); await a.shot("09-fight"); await a.fight("gl-adv-gurgle-wreck"); await a.has("the bung", f("bung"));
    await a.use("find-lakebed1"); await a.use("find-lakebed2"); await a.wheel("w-lake1", "Half tide"); await a.shot("10-stones"); if (await a.route(26, 14, true) === null) a.fail("no way to the island at half tide"); await a.use("find-oars"); await a.has("the oars", f("oars"));
    await a.wheel("w-lake1", "High tide"); await a.use("boat"); await a.choose("Row across"); await a.shot("11-rowed"); await a.through(49, 14, GR);
  },
  async (a) => { // the grotto: the Moon grows
    await a.shot("12-grotto"); await a.use("mural"); await a.wheel("w-grotto"); if ((await a.flags())["gg.tide"]) await a.wheel("w-grotto");
    await a.use("moons-0"); await a.use("moons-1"); await a.use("find-grottobed"); await a.wheel("w-grotto"); await a.use("moons-2"); await a.has("three Moons, in order", f("moons")); await a.shot("13-moons");
    await a.use("moon"); await a.has("the brass Moon", f("moon")); await a.use("wick"); await a.choose("Hold out a hand"); await a.shot("14-wick"); await a.through(35, 0, ST);
  },
  async (a) => { // the Soap Store: a crate floats, a crate slides
    await a.to(33, 15); await a.shot("15-fight"); await a.fight("gl-adv-gurgle-suds"); await a.shot("15-store"); if ((await a.flags())["gg.tide"]) await a.wheel("w-store"); await a.use("log");
    await a.shove("crate", 0, 1, 1); await a.shove("crate", 1, 0, 5); await a.shove("crate", 0, -1, 2); await a.shove("crate", 1, 0, 3); await a.has("the crate is on the slab", "set.gurgle-crate"); await a.shot("16-crate");
    await a.to(12, 20); await a.to(6, 20); await a.use("find-suds"); await a.use("find-sudsbox"); await a.has("over the rotten planks", "hat.suds", "found.gurgle.sudsbox"); await a.shot("17-nook"); await a.to(3, 16);
    await a.use("find-shelf"); await a.through(0, 14, LK); await a.has("the short cut", f("latch")); await a.through(6, 0, ST); await a.through(16, 0, CK);
  },
  async (a) => { // the Tide Clock
    await a.shot("18-clock"); await a.to(22, 23); await a.has("met Old Clonk", f("clonkmet")); await a.shot("19-clonk"); await a.use("clock"); await a.has("it's ticking", f("running")); await a.shot("20-ticking");
    if ((await a.flags())["gg.tide"]) await a.wheel("w-clock", "Low tide"); await a.use("clonk"); await a.choose("Ready"); await a.shot("21-fight"); await a.fight("gl-adv-gurgle-clonk"); await a.has("Clonk gives up", f("beat"));
    await a.wheel("w-clock", "High tide"); await a.has("Clonk has a new home and Button is free", f("housed")); await a.shot("22-housed");
    // caught by the wave on purpose the first time, then away
    await a.use("chest"); await a.has("the treasure", f("rush")); await a.page.waitForFunction(() => window.__lull.scene().front && window.__lull.scene().steamT > 2.2, null, { timeout: 60000 }); await a.shot("23-wave");
    await a.page.waitForFunction(() => window.__lull.scene().dialog.open, null, { timeout: 60000 }).catch(() => a.fail("the wave never caught him standing still")); await a.read(); await a.ready(); await a.shot("24-washed");
    // this time he runs: the wave has to be close enough to see all the way, and never quite catch him
    await a.page.evaluate(() => { const s = window.__lull.scene(), g = (window.__gaps = []); const t = setInterval(() => { if (s.map.file.id !== "gl-gg-clock") return clearInterval(t); const hz = s.story.hazards.find((h) => h.map === "gl-gg-clock" && h.when.flag.includes?.("gurgle.washed")); if (s.front && hz) g.push([s.steamT, s.front.get(s.feetTile().join()) - (s.steamT - hz.wait) / hz.spreadEvery]); }, 100); });
    // the ledge he hops down, then the way out: caught on either stretch, he is washed back up and tries again, but he has to get away in five tries
    let out = await a.state(); for (let i = 0; i < 5 && out.map !== SH; i++) { if (i) console.log("  caught again, and tries again"); out = await a.to(39, 20); if (out.tile[1] >= 22) out = await a.to(34, 31, false, false, true); }
    if (out.map !== SH) { a.fail(`the wave can't be outrun: he is at ${out.map} ${out.tile}`); throw new Error("the wave"); } console.log("ok: through to shore"); const gaps = (await a.page.evaluate(() => window.__gaps)).filter(([t]) => t > 5.5).map(([, g]) => g); console.log(`ok: ran for it, the wave ${Math.min(...gaps).toFixed(1)} to ${Math.max(...gaps).toFixed(1)} tiles behind`); await a.has("the end", f("done"), q("end")); await a.shot("25-end");
    for (const k of [1, 2, 3]) { await a.use("button2"); await a.choose("Throw it"); } await a.has("Button fetched all three", f("present3")); await a.shot("26-button");
    await a.through(41, 6, CK); await a.through(21, 31, ST); await a.through(16, 0, CK); await a.through(34, 31, SH); await a.through(0, 12, HB); if ((await a.state()).stage !== "g11") a.fail("the story moved"); else console.log("ok: home, and the story hasn't moved");
  },
];
const had = [["quest.gurgle.1", "gurgle.been", q(2)], [f("met"), f("prof"), f("key"), f("open.gullet"), f("lake"), q(3)], [f("bung"), f("oars"), f("grotto"), q(4)], [f("moons.0"), f("moons.1"), f("moons.2"), f("moons"), f("moon"), q(5)], [f("suds"), "set.gurgle-crate", f("latch")]];
const from = [[HB, 28, 7, 0], [GU, 20, 31, 0], [LK, 8, 31, 2], [GR, 2, 15, 2], [ST, 34, 21, 2], [CK, 21, 29, 0]], only = Number(process.env.PART ?? 0), i = Math.max(0, only - 1);
const flags = { stage: "g11", glStar: true, ...(only > 1 ? { "gg.tide": from[i][3], ...Object.fromEntries(had.slice(0, i).flat().map((k) => [k, true])), "at.gurgle-crate": "20,14", "at.gurgle-boat": i > 2 ? "39,15" : undefined } : {}) };
for (const k of Object.keys(flags)) if (flags[k] === undefined || (k.startsWith("at.gurgle-crate") && only !== 6)) delete flags[k];
await adventure("gurgle", { map: from[i][0], x: from[i][1], y: from[i][2], flags }, async (a) => { for (const part of only ? [parts[i]] : parts) await part(a); });
