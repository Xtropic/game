// The Groaning Countess, the crooked ship past the Mangrove Walk (tools/godlee/adv_countess.py), played from the pier to the
// treasure and home again with real key presses. Build first: npx vite build --mode godlee. Pictures: test-results/adventure-countess-*.jpg.
// PART=3 plays only that part, starting as the one before it ends (several can be run at once).
import { adventure } from "./lib/adventure.mjs";

const LG = "gl-gc-lagoon", DK = "gl-gc-deck", RG = "gl-gc-rigging", GD = "gl-gc-garden", BL = "gl-gc-ballroom", MG = "gl-mangroves", f = (n) => `countess.${n}`, q = (n) => `quest.countess.${n}`;
const L = "Left", M = "Not at all: level", R = "Right";
const lean = async (a, id, to) => {
  await a.use(id); if (to) await a.choose(to); await a.read();
  await a.page.waitForFunction(() => { const s = window.__lull.scene(), to = s.map.file.leans ? (Number(s.flags["gc.lean"] ?? 0) - 1) * 0.04 : 0; return Math.abs(s.tilt - to) < 0.008; }, null, { timeout: 30000 }).catch(() => a.fail(`${id}: the picture doesn't tip with her`)); // once, a merge stopped it
}; // to: only where there are three settings
const again = async (a, what) => { await a.page.reload(); await a.page.waitForFunction(() => window.__lull?.explore); await a.wait(1500); await a.read(); await a.ready(); console.log("ok: saved, closed and opened again,", what); };
const parts = [
  async (a) => { // the lagoon: lean her over
    await a.use("piersign"); await a.shot("00-pier"); await a.through(33, 9, LG); await a.shot("01-lagoon"); await a.use("bootle-lagoon"); await a.shot("02-bootle"); await a.choose("We'll ask him"); await a.has("Bootle has asked", q(1)); await a.use("crew1"); await a.use("coral"); await a.use("find-bottle");
    const rock = a.page.waitForFunction(() => { const s = window.__lull.scene(); return s.flags["gc.lean"] === 2 && s.eye && !s.eye.back && s.eye.y < 200; }, null, { timeout: 60000, polling: 30 }).then(() => a.wait(700)).then(() => a.page.screenshot({ path: "test-results/adventure-countess-03-heeling.jpg", type: "jpeg", quality: 84 })).catch(() => a.fail("he never sees her lean")); await a.use("winch"); await rock; await a.shot("03b-leaning"); await a.use("find-sandchest"); await a.through(30, 12, DK);
  },
  async (a) => { // the deck: what slides
    await a.shot("04-deck"); await a.use("find-lifeboat"); await a.to(9, 11); await a.use("find-mastfoot"); await a.use("bell"); await lean(a, "cap2"); await a.shot("05a-deck-left"); await a.shot("05-deck-left"); await a.to(28, 8); await a.fight("gl-adv-countess-parrots"); await a.use("dparrot"); await a.use("box"); await lean(a, "cap4"); await a.shot("05b-deck-right"); await a.has("the parrots have gone off in a huff", f("parrots"));
    await a.through(37, 6, RG);
  },
  async (a) => { // the rigging: left, right, level
    await a.shot("06-rigging"); await a.use("find-nesthat"); await a.has("a hat for Loughlan", "hat.captainhat"); await a.shot("07-nest"); await a.to(7, 22); await lean(a, "sail1");
    await a.to(19, 22); await lean(a, "sail2"); await a.shot("08-yards"); await a.to(28, 19); await a.shot("08b-gull"); await a.to(30, 19); await a.fight("gl-adv-countess-gulls"); await a.has("the gull has gone", f("gulls")); await a.use("find-yardpurse"); await lean(a, "sail3", M); await a.shot("09-level"); await again(a, "still up the mast");
    await a.use("handle"); await a.has("the hatch handle", f("handle")); await a.use("spy"); await a.shot("10-crowsnest"); await a.use("zip"); await a.choose("Wheeee!"); await a.read(); if ((await a.state()).map !== LG) a.fail("the rope didn't go down to the beach");
    await lean(a, "winch"); await a.through(30, 12, DK); await a.shot("11-hatch"); await a.through(7, 7, GD);
  },
  async (a) => { // the garden: water lies on the low side
    await a.shot("12-garden"); const pole = a.page.waitForFunction(() => { const s = window.__lull.scene(); return s.map.file.id === "gl-gc-garden" && s.eye && s.eye.x > 30 * 16 && s.painted?.ready; }, null, { timeout: 90000, polling: 30 }).then(() => a.wait(1500)).then(() => a.page.screenshot({ path: "test-results/adventure-countess-11b-pole.jpg", type: "jpeg", quality: 84 })).catch(() => a.fail("he is never shown the pole")); await a.to(20, 24); await pole; await a.to(26, 17); await a.shot("12a-water-right"); await a.use("raftrope"); await a.use("cups"); await a.use("find-orangehat"); await lean(a, "ball1", L); await a.to(25, 16); await a.shot("12b-cargo-across"); await lean(a, "ball1", M); await a.to(28, 16); await a.shot("12c-newts"); await a.to(31, 16); await a.fight("gl-adv-countess-newts"); await a.has("the newts have gone", f("newts")); await a.shot("13-dry"); await a.use("hook"); await a.use("find-mudcoins"); await a.has("the boathook", f("hook"));
    await a.to(14, 21); await a.use("raftrope"); await a.has("the raft is loose", f("untied")); await a.to(18, 19); await lean(a, "ball1", L); await a.to(12, 16); await a.shot("14-raft"); await a.use("find-ledgesalve"); await a.to(4, 16); await a.shot("14b-door"); await a.through(1, 16, BL);
  },
  async (a) => { // the ballroom: the globe, the Captain, the knock
    await a.shot("15-ballroom"); await a.use("window"); await a.shot("15b-porthole"); await lean(a, "helm", M); if (await a.page.evaluate(() => window.__lull.scene().flags["countess.globe"])) a.fail("the globe moved the first time she came level"); await lean(a, "helm", R); await a.shot("16-globe1"); await again(a, "half way through"); await a.use("helm"); const rolls = a.page.waitForFunction(() => { const r = window.__lull.scene().rail; return r && r.at > 60; }, null, { timeout: 60000, polling: 30 }).then(() => a.page.screenshot({ path: "test-results/adventure-countess-16b-rolling.jpg", type: "jpeg", quality: 84 })).catch(() => a.fail("the globe never rolled")); await a.choose(M); await rolls; await a.read(); await lean(a, "helm", L); await a.shot("17-globe3"); await lean(a, "helm", R); await a.has("the globe is home", f("home")); await a.shot("18-home"); await a.use("find-goldtable"); await a.use("piano");
    await a.use("captain"); await a.fight("gl-adv-countess-captain"); await a.has("the Captain is out of puff", f("beat")); await a.use("captain"); await a.shot("19-knock"); await a.choose("Knock... knock, knock."); await a.read(); await a.use("captain"); await a.choose("Knock, knock... knock."); await a.has("he knows that knock", f("knocked")); await a.shot("20-gallery");
    const boots = a.page.waitForFunction(() => { const r = window.__lull.scene().rail; return r && r.who === "countess-march" && r.at > 130; }, null, { timeout: 90000, polling: 30 }).then(() => a.page.screenshot({ path: "test-results/adventure-countess-20b-march.jpg", type: "jpeg", quality: 84 })).catch(() => a.fail("nobody marched")); await a.use("bootle-ballroom"); await boots; await a.has("home, all of them", f("done"), q("end"), "have.gl-bosuncall"); await a.shot("21-party"); await a.use("captain2"); await a.use("bootle-ballroom"); await a.choose("\"Welcome aboard, Bosun!\""); await a.has("Bootle comes too", f("friend")); await lean(a, "helm", L); await a.shot("21b-party-left");
    await a.use("quick"); await a.choose("Wheeee!"); await a.read(); if ((await a.state()).map !== LG) a.fail("no quick way down"); await a.shot("22-beach"); await a.through(0, 17, MG); if ((await a.state()).stage !== "g41") a.fail("the story moved"); else console.log("ok: home, and the story hasn't moved");
  },
];
const had = [[f("been"), f("asked"), q(1), q(2), f("first.winch")], [f("first.cap2"), f("parrots"), q(3)], [f("first.sail1"), f("first.sail3"), f("gulls"), f("handle"), q(4)], [f("first.ball1"), f("newts"), f("hook"), f("untied"), q(5)]];
const from = [[MG, 30, 10, 0], [DK, 21, 19, 2], [RG, 8, 23, 2], [GD, 20, 26, 2], [BL, 40, 16, 0]], only = Number(process.env.PART ?? 0), i = Math.max(0, only - 1);
await adventure("countess", { map: from[i][0], x: from[i][1], y: from[i][2], flags: { stage: "g41", glStar: true, glKind: true, "chair.nan": true, ...Object.fromEntries(had.slice(0, i).flat().map((k) => [k, true])), "gc.lean": from[i][3] } }, async (a) => { for (const part of only ? [parts[i]] : parts) await part(a); });
