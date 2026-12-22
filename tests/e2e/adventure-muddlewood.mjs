// The Muddlewood (tools/godlee/adv_muddlewood.py), played from Greyford's orchards to the treasure and home again with real key
// presses. Build first: npx vite build --mode godlee. Pictures: test-results/adventure-muddlewood-*.jpg. PART=3 plays only that part.
import { adventure } from "./lib/adventure.mjs"; import { fly, ladder } from "./lib/fly.mjs";

const MA = "gl-mw-gate", MB = "gl-mw-signs", MC = "gl-mw-dell", MD = "gl-mw-ropes", ME = "gl-mw-glade", MF = "gl-mw-oak", OR = "gl-orchard", q = (n) => `quest.muddlewood.${n}`, f = (n) => `muddlewood.${n}`;
const landed = async (a, x, y, what) => { await a.page.waitForFunction(() => !window.__lull.scene().glide && !window.__lull.scene().runner.busy, null, { timeout: 20000 }).catch(() => {}); await a.read(); const t = (await a.state()).tile; if (Math.abs(t[0] - x) + Math.abs(t[1] - y) > 1) a.fail(`${what}: landed at ${t}, not ${x},${y}`); else console.log("ok:", what); };
const bounce = async (a, id, x, y) => { await a.use(id); await landed(a, x, y, `boing: ${id}`); };
const parts = [
  async (a) => { // tracks
    await a.shot("00-orchard"); await a.through(31, 10, MA); await a.shot("01-gate"); await a.use("twig"); await a.choose("We'll find out"); await a.has("Twig has asked", q(1)); await a.use("nutter"); await a.use("greybark"); await a.use("leaves"); await a.use("find-foxend"); await a.shot("02-fox"); await a.use("boy"); await a.use("find-deerend"); await a.to(9, 18); await a.shot("03-tracks"); await a.use("find-badgerend"); await a.shot("04-badger"); await a.through(39, 6, MB);
  },
  async (a) => { // signs
    await a.use("twig2"); await a.has("always wrong the same way", f("knows")); await a.use("sign1"); await a.shot("05-sign"); await a.use("find-wrong1"); await a.has("a hat up a wrong path", "hat.mw-acorn"); await a.to(35, 20); await a.fight("gl-adv-muddlewood-hogs"); await a.read(); await a.has("the bramble pups bow", f("hogs")); await a.use("sign2"); await a.shot("06-sign2"); await a.use("find-wrong2"); await a.use("sign3"); await a.use("find-wrong3"); await a.use("sign4"); await a.use("find-wrong4"); await fly(a, 36, 7, 37, 14); await a.shot("07-slide"); await a.through(0, 5, MC);
  },
  async (a) => { // toadstools
    await a.shot("08-dell"); await a.use("ear0"); await bounce(a, "b0", 33, 17); await a.shot("09-island"); await a.use("ear1"); await bounce(a, "b1down", 24, 21); await a.use("ear2"); await a.use("find-frogs"); await a.shot("10-frogs"); await bounce(a, "b2home", 32, 16); await bounce(a, "b1up", 23, 8); await a.use("ear3"); await a.use("find-dellpurse"); await bounce(a, "b3left", 13, 14); await a.use("ear4"); await a.use("find-dellnook"); await bounce(a, "b4up", 8, 8); await a.use("mossfact"); await a.shot("11-bigcap"); await a.use("bigcap"); if ((await a.state()).map !== MD) a.fail("the biggest toadstool didn't reach the treetops"); else console.log("ok: up into the treetops");
  },
  async (a) => { // treetops
    await a.shot("12-ropes"); await a.to(20, 13); await a.shot("13-treehouse"); await a.use("owler"); await a.use("handle"); await a.has("the handle", f("handle")); await a.use("find-owlhat"); await a.use("rest-ropes"); await a.use("crank2"); await a.has("the bridge has swung", f("bridge")); await a.use("crank2"); await a.to(18, 21); await a.use("crank"); await a.shot("14-bridge"); await a.to(29, 21); await a.fight("gl-adv-muddlewood-loopers"); await a.read(); await a.shot("15-loopers"); await a.use("find-trombone"); await a.use("pulley"); await a.choose("Up we go!"); await landed(a, 37, 9, "the basket"); await a.shot("16-deck"); await a.use("slide"); await a.choose("WHEEEE!"); if ((await a.state()).map !== MA) a.fail("the slide didn't reach the gate"); else console.log("ok: all the way down the slide");
  },
  async (a) => { // hide and seek
    await a.shot("17-glade"); await a.to(19, 14); await a.fight("gl-adv-muddlewood-moths"); await a.read(); await a.use("roots"); await a.use("pile1"); await a.shot("18-pile"); for (const n of [0, 2, 4]) for (let t = 0; t < 3 && !(await a.flags())[f(`hid${n}`)]; t++) await a.use(`pile${n}`); await a.has("all three whisperlings", f("specs")); await a.shot("19-found"); await a.use("psst"); await a.choose("Come with us"); await a.has("Psst comes too", f("psst")); await a.use("find-gladejar"); await a.through(19, 0, MF);
  },
  async (a) => { // the oak
    await a.to(21, 25); await a.has("met him", f("met")); await a.shot("20-oak"); await a.use("badger0"); await a.use("log1"); await a.shot("21-knock"); await a.use("spring"); await a.has("clean spectacles", f("clean")); await a.shot("22-spring"); await a.use("log2"); await a.shot("23-face"); await a.use("badger2"); await a.choose("Stand our ground"); await a.shot("24-fight"); await a.fight("gl-adv-muddlewood-bramblebeard"); await a.read(); await a.has("he can see", f("friend")); await a.shot("25-friend"); await a.use("oakdoor"); await a.has("the treasure", f("treasure")); await a.use("badgerfriend"); await a.use("lastcap"); await a.choose("BOING!");
    if ((await a.state()).map !== MA) a.fail("the last bounce went somewhere else"); if (!(await a.flags())[f("done")]) await a.to(9, 11); await a.has("the end", f("done"), q("end")); await a.shot("26-end"); await a.through(0, 12, OR); if ((await a.state()).stage !== "g33") a.fail("the story moved"); else console.log("ok: home, and the story hasn't moved");
  },
];
const had = [[q(1), q(2)], [f("knows"), f("hogs"), q(3)], [f("up"), q(4)], [f("handle"), f("bridge"), f("pulley"), f("loopers"), q(5)], [f("hid0"), f("hid2"), f("hid4"), f("specs"), f("moths"), q(6)]];
const from = [[OR, 28, 10], [MB, 22, 27], [MC, 41, 24], [MD, 6, 23], [ME, 1, 14], [MF, 21, 29]], only = Number(process.env.PART ?? 0), i = Math.max(0, only - 1);
await adventure("muddlewood", { map: from[i][0], x: from[i][1], y: from[i][2], flags: { stage: "g33", glStar: true, glKind: true, glNeedle: true, ...Object.fromEntries(had.slice(0, i).flat().map((k) => [k, true])) } }, async (a) => { for (const part of only ? [parts[i]] : parts) await part(a); });
