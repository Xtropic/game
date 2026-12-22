// The House of a Thousand Mornings, beyond Sunmarch's garden (tools/godlee/adv_morning.py), played from the garden to the Simurgh
// and back with real key presses. Build first: npm run build:godlee. Pictures go to test-results/adventure-morning-*.jpg.
import { adventure } from "./lib/adventure.mjs";

const RF = "gl-mm-roofs", CO = "gl-mm-oranges", PO = "gl-mm-pools", WI = "gl-mm-windows", MI = "gl-mm-mirrors", DA = "gl-mm-dawn", GD = "gl-garden", q = (n) => `quest.morning.${n}`, f = (n) => `morning.${n}`;
/** Turns a mirror until its flag is as wanted. */
const turn = async (a, name, flag, want = true) => { for (let k = 0; k < 3 && !!(await a.flags())[flag] !== want; k++) await a.use(name); if (!!(await a.flags())[flag] !== want) a.fail(`${name} wouldn't turn`); };
// The whole place in one go; PART=3 plays only that part, starting as the part before it ends (several can be run at once).
const parts = [
  async (a) => { // the Rooftops: one mirror, then two
    await a.use("note"); await a.has("Azar's note", f("sent")); await a.shot("00-garden"); await a.to(27, 11); await a.shot("00-gate"); await a.through(31, 8, RF); await a.shot("01-roofs"); await a.use("mahin"); await a.choose("Let's turn"); await a.has("Mahin has asked", q(1)); await a.shot("02-beam"); await turn(a, "r-one", f("r.one")); await a.has("the first stone sun", f("r.gate")); await a.shot("03-lit");
    await a.use("awning"); await a.use("find-turban"); await a.has("a hat for Loughlan", "hat.turban"); await a.shot("04-high"); await a.to(7, 6);
    await turn(a, "s-two", f("s.two")); await a.has("the stairs are open", f("s.stair")); await a.shot("05-square"); await a.use("find-roofcoins"); await a.use("hodhod-roofs"); await a.through(34, 29, CO);
  },
  async (a) => { // the Court of Oranges: a mirror on wheels, a fountain in the way
    await a.shot("06-oranges"); await a.use("golnar"); await a.shot("07-golnar"); await turn(a, "o-one", f("o.one")); await a.to(30, 27); await a.fight("gl-adv-morning-glintcats"); await a.shove("cart", 0, -1, 2); await a.shove("cart", 1, 0, 5); await a.has("the mirror is in its place", "set.morning-cart"); await a.shot("08-cart");
    await a.use("tap"); await a.has("the fountain is off", f("quiet")); await turn(a, "o-low", f("o.low")); await a.has("light all round the garden", f("o.court")); await a.shot("09-garden"); await a.use("find-orangebox"); await a.through(38, 35, PO);
  },
  async (a) => { // the Still Pools: still water is a mirror
    await a.shot("10-pools"); await a.use("rest-pools"); await a.use("jets"); await a.has("the west pool is still", f("jet")); await a.shot("11-still"); await a.to(13, 23); await a.to(10, 25); await a.fight("gl-adv-morning-beetles"); await a.has("the west sun", f("p.left")); await a.shot("12-west");
    await a.use("jets"); await turn(a, "p-b", f("p.b")); await a.has("both suns", f("p.both")); await a.shot("13-both"); await a.use("find-poolpurse"); await a.through(22, 33, WI);
  },
  async (a) => { // the Hall of Windows: the right colour for each
    await a.shot("14-windows"); await a.use("parvaneh"); await a.shot("15-parvaneh"); await a.use("w-pane"); await a.has("the blue sun", f("w.blue")); await a.shot("16-blue");
    await turn(a, "w-up", f("w.up")); for (let k = 0; k < 4 && (await a.flags())[f("w.pane")]; k++) await a.use("w-pane"); await a.has("the red sun", f("w.red")); await a.shot("17-red"); await a.use("w-pane"); await a.use("w-pane"); await turn(a, "w-side", f("w.side")); await a.has("the gold sun", f("w.gold"), f("w.all")); await a.shot("18-gold");
    await a.to(38, 24, true); await a.fight("gl-adv-morning-mixed").catch(() => {}); await a.use("window"); await a.through(45, 15, MI);
  },
  async (a) => { // the Mirror Hall: one beam in two
    await a.shot("19-mirrors"); await a.use("prism"); await a.use("hodhod-mirrors"); await turn(a, "m-a", f("m.a")); await turn(a, "m-c", f("m.c")); await a.shot("20-top"); await a.to(26, 18); await a.fight("gl-adv-morning-reflections"); await turn(a, "m-s", f("m.s")); await a.has("both at once", f("m.twins")); await a.shot("21-star");
    await a.use("loose-mirrornook"); await a.use("find-mirrorhat"); await a.has("another hat", "hat.teacosy2"); await a.through(38, 33, DA);
  },
  async (a) => { // the Hall of Mornings
    await a.to(26, 9); await a.has("she rises", f("met")); await a.shot("22-rises"); await a.use("simurghlit"); await a.shot("23-bright"); await turn(a, "d-one", f("d.one")); await a.use("hush"); await turn(a, "d-three", f("d.three")); await a.has("her own light comes back", f("d.back")); await a.shot("24-back");
    await a.use("kitten"); await a.choose("Hold still"); await a.has("Shisheh", f("kitten")); await a.use("simurgh"); await a.choose("Bow back"); await a.shot("25-fight"); await a.fight("gl-adv-morning-simurgh"); await a.has("morning", f("dawn"), f("done"), q("end"), "met.parvaneh"); await a.ready(); await a.shot("26-dawn"); if ((await a.state()).map !== RF) a.fail("the Simurgh didn't bring him up"); await a.use("mahin"); await a.use("lift-top"); await a.choose("Going down"); await a.ready(); if ((await a.state()).map !== DA) a.fail("the lift didn't go down"); await a.shot("27-after"); await a.use("lift"); await a.choose("Going up"); await a.ready(); if ((await a.state()).map !== RF) a.fail("the lift didn't go up"); if ((await a.state()).stage !== "g61") a.fail("the story moved"); else console.log("ok: the story hasn't moved");
  },
];
const on = (...k) => Object.fromEntries(k.map((x) => [x, true]));
const had = [on(q(1), q(2), f("r.one"), f("r.gate"), f("s.two"), f("s.stair"), f("mirror")), on(q(3), f("cats"), f("quiet"), f("o.one"), f("o.low"), f("o.court"), "set.morning-cart"), on(q(4), f("bugs"), f("still"), f("p.b"), f("p.left"), f("p.right"), f("p.both")), on(q(5), f("w.up"), f("w.side"), f("w.red"), f("w.blue"), f("w.gold"), f("w.all"), f("riders")), on(q(6), f("m.a"), f("m.c"), f("m.s"), f("m.north"), f("m.south"), f("m.twins"), f("lees"))];
const from = [[GD, 14, 20], [CO, 8, 2], [PO, 22, 2], [WI, 3, 15], [MI, 3, 15], [DA, 25, 2]], only = Number(process.env.PART ?? 0), i = Math.max(0, only - 1);
await adventure("morning", { map: from[i][0], x: from[i][1], y: from[i][2], flags: { stage: "g61", glStar: true, glKind: true, "chair.nan": true, ...Object.assign({}, ...had.slice(0, i)), ...(i > 1 ? { "at.morning-cart": "41,26" } : {}) }, xp: 1500 }, async (a) => { for (const part of only ? [parts[i]] : parts) await part(a); });
