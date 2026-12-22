// The Humdrums, the top of the hollow mountain (tools/godlee/adv_humdrum.py), played from the Kite Meadow to the treasure and
// home again with real key presses. Build first: npx vite build --mode godlee. Pictures: test-results/adventure-humdrum-*.jpg.
// The whole place in one go; PART=3 plays only that part, starting as the part before it ends (several can run at once).
import { adventure } from "./lib/adventure.mjs";

const LD = "gl-hd-step", PP = "gl-hd-pipes", EC = "gl-hd-echo", MO = "gl-hd-green", WO = "gl-hd-wool", HO = "gl-hd-hollow", KM = "gl-kitemeadow", q = (n) => `quest.humdrum.${n}`, f = (n) => `humdrum.${n}`;
/** Walks up to a tile that carries him off (the wind, a slide), steps onto it, and says where Lee came down. */
const fly = async (a, x, y, tx, ty) => {
  let from = null; for (const [dx, dy] of [[0, 1], [1, 0], [-1, 0], [0, -1]]) if (!from && !(await a.page.evaluate(([x, y]) => { const s = window.__lull.scene(); return s.story.steps.some((t) => t.map === s.map.file.id && t.at[0] === x && t.at[1] === y); }, [x + dx, y + dy])) && (await a.route(x + dx, y + dy, false))) from = [dx, dy];
  if (!from) { a.fail(`no way to the wind at ${x},${y}`); throw new Error("no way"); } const [dx, dy] = from, key = dx > 0 ? "ArrowLeft" : dx < 0 ? "ArrowRight" : dy > 0 ? "ArrowUp" : "ArrowDown";
  await a.to(x + dx, y + dy); await a.page.keyboard.down(key); await a.page.waitForFunction(() => { const s = window.__lull.scene(); return s.glide || s.runner.busy || s.dialog.open; }, null, { timeout: 20000 }).catch(() => a.fail(`no wind at ${x},${y}`)); await a.page.keyboard.up(key);
  for (let i = 0; i < 6; i++) { await a.read(); await a.page.waitForFunction(() => !window.__lull.scene().glide, null, { timeout: 20000 }); await a.frame(2); } const s = await a.state(), t = s.tile;
  if (Math.abs(t[0] - tx) + Math.abs(t[1] - ty) > 1) a.fail(`carried from ${x},${y} to ${t}, not ${tx},${ty}`); else console.log(`ok: carried over to ${tx},${ty}`);
};
const ladder = async (a, id, want = "Yes") => { await a.use(id); await a.choose(want); };
const parts = [
  async (a) => { // the ledge: a shouting woman, and a wind that won't let him in
    await a.shot("00-meadow"); await a.through(0, 7, LD); await a.shot("01-ledge"); await a.use("zimba"); await a.choose("We'll find out"); await a.has("Zimba has asked, and given him the Flapper", q(1));
    await a.to(8, 12); await a.shot("02-wind"); await a.use("stone0"); await a.use("sock"); await a.use("loose-stepnookway"); await a.use("find-stepnook"); await ladder(a, "lowdown"); await a.use("find-lowstep"); await ladder(a, "lowup"); await a.has("two things hidden on the ledge", "found.humdrum.stepnook", "found.humdrum.lowstep");
    await a.use("vent"); await a.shot("03-vent"); await a.through(8, 6, PP);
  },
  async (a) => { // the peaks: two arrows and a windmill
    await a.shot("04-peaks"); await a.use("v1"); await a.shot("05-arrow"); await fly(a, 33, 17, 33, 11); await a.shot("06-wrong-side"); await a.use("mill"); await ladder(a, "neback"); await a.use("v1");
    await fly(a, 9, 17, 9, 11).catch(() => {}); await a.fight("gl-adv-humdrum-hushwings"); await a.read(); await a.has("the hushwings are back in bed", f("nw")); await a.shot("07-hushwings"); await a.use("v2"); await a.has("the windmill turns", f("mill")); await a.shot("08-mill");
    await fly(a, 18, 9, 26, 9); await a.use("find-eastend"); await fly(a, 26, 11, 23, 13); await a.shot("09-kites"); await a.use("find-islet"); await a.use("kites"); await ladder(a, "isletback"); await a.use("loose-pipenookway"); await a.use("find-pipenook");
    await fly(a, 9, 17, 9, 11); await fly(a, 18, 9, 26, 9); await a.to(36, 4); await a.has("the gate is wedged open", f("wedge")); await a.through(36, 0, EC);
  },
  async (a) => { // the caves: listen
    await a.shot("10-caves"); await a.use("stone1"); await a.choose("Along the passage on the right"); await a.shot("11-shout"); await a.use("find-deadend1"); await a.to(20, 25); await a.use("stone2"); await a.choose("Down"); await a.use("find-teapot"); await a.has("a hat for Loughlan", "hat.hd-teapot"); await a.shot("12-moss");
    await a.use("stone2"); await a.choose("Right"); await a.to(36, 20); await a.fight("gl-adv-humdrum-rattlers"); await a.read(); await a.has("the rattle beetles have gone to be cross somewhere else", f("rattled")); await a.use("stone3"); await a.choose("Left"); await a.shot("13-stone3");
    await a.to(30, 13); await a.has("somebody small", f("seen")); await a.shot("14-seen"); await a.use("find-longway"); await fly(a, 9, 21, 9, 23); await a.to(15, 12); await a.through(14, 10, MO);
  },
  async (a) => { // the cup: a cork for a draught
    await a.shot("15-cup"); await a.to(17, 9); await a.shot("16-draught"); await a.use("windhole"); await a.use("zimba2"); await a.shove("boulder", 0, -1, 3); await a.shove("boulder", -1, 0, 9); await a.shot("17-boulder"); await a.shove("boulder", 0, -1, 3); await a.has("the wind hole is corked", f("plug"));
    await a.use("rest-green"); await a.shot("18-fire"); await fly(a, 29, 10, 34, 7); await a.use("find-nightcap"); await a.use("find-ledgetin"); await a.shot("19-ledge"); await ladder(a, "ledgeback"); await a.has("a nightcap", "hat.hd-nightcap");
    await a.through(39, 16, LD); await a.has("the short cut", f("latch")); await a.through(32, 6, MO); await a.through(19, 0, WO);
  },
  async (a) => { // the meadow: low, middle, high
    await a.shot("20-wool"); await a.to(20, 18); await a.fight("gl-adv-humdrum-nibblers"); await a.read(); await a.has("the nibblers are full", f("nibbled")); await a.use("sampler"); await a.shot("21-sampler"); await a.use("zimba3"); await a.use("pipe1"); if ((await a.flags())[f("pipe.1")]) a.fail("the middle pipe played first");
    await a.use("wv"); await a.shot("22-curtain"); await a.use("pipe0"); await a.use("pardon"); await a.choose("Let him stay there"); await a.shot("23-pardon"); await a.use("pipe1"); await a.use("wv"); await a.use("pipe2"); await a.has("DOOOM, DAAA, DEEE", f("tune")); await a.shot("24-tune"); await a.use("loose-woolnookway"); await a.use("find-woolnook"); await a.through(20, 0, HO);
  },
  async (a) => { // the hollow: Thrum
    await a.to(22, 27); await a.has("he's calling somebody", f("met")); await a.shot("25-hollow"); await a.to(9, 16); await a.has("two winds, nose to nose", f("clash")); await a.shot("26-clash"); await a.use("se"); await fly(a, 10, 15, 18, 15); await a.shot("27-island");
    await a.use("thrum"); await a.choose("Ready, Charlee?"); await a.shot("28-fight"); await a.fight("gl-adv-humdrum-thrum"); await a.read(); await a.has("Thrum sits down", f("beat")); await a.shot("29-sad"); await a.use("sw"); await a.use("se"); await fly(a, 22, 12, 22, 3); await a.shot("30-shutter");
    await a.use("great"); await a.has("the mountain hums", f("hum")); await a.shot("31-hum"); await a.use("hullo2"); await a.use("treasure"); await a.has("the treasure", f("treasure")); await a.shot("32-treasure"); await a.use("ride"); await a.choose("Hold on tight, Charlee!");
    if ((await a.state()).map !== LD) a.fail("the ride didn't land on the ledge"); if (!(await a.flags())[f("done")]) await a.to(32, 10); await a.has("the end", f("done"), q("end")); await a.shot("33-end"); await a.through(41, 12, KM); await a.shot("34-home"); if ((await a.state()).stage !== "g21") a.fail("the story moved"); else console.log("ok: home, and the story hasn't moved");
  },
];
const had = [[q(1), q(2), f("vent"), f("vented")], [f("nw"), f("wedge"), f("flown"), q(3)], [f("seen"), f("rattled"), f("ec2"), f("ec3"), q(4)], [f("plug"), "set.humdrum-boulder", f("latch"), q(5)], [f("nibbled"), f("tune"), f("pipe.0"), f("pipe.1"), f("pipe.2"), q(6)]];
const from = [[KM, 6, 8], [PP, 21, 27], [EC, 6, 29], [MO, 9, 28], [WO, 20, 22], [HO, 22, 30]], only = Number(process.env.PART ?? 0), i = Math.max(0, only - 1);
await adventure("humdrum", { map: from[i][0], x: from[i][1], y: from[i][2], flags: { stage: "g21", glStar: true, ...Object.fromEntries(had.slice(0, i).flat().map((k) => [k, true])), ...(i > 3 ? { "at.humdrum-boulder": "12,12" } : {}) } }, async (a) => { for (const part of only ? [parts[i]] : parts) await part(a); });
