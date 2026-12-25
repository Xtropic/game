// The Hurtlestone Mine, the mountain railway above Clanghammer (tools/godlee/adv_hurtle.py), played from the city to the treasure
// and home again with real key presses. Build first: npx vite build --mode godlee. Pictures: test-results/adventure-hurtle-*.jpg.
// PART=3 plays only that part, starting as the one before it ends (several can be run at once).
import { adventure } from "./lib/adventure.mjs";

const HA = "gl-hs-halt", LA = "gl-hs-lamps", GR = "gl-hs-green", WH = "gl-hs-wheel", GL = "gl-hs-glitter", WE = "gl-hs-weigh", CH = "gl-clanghammer", f = (n) => `hurtle.${n}`, q = (n) => `quest.hurtle.${n}`;
const ride = async (a, cart, answer) => { await a.use(cart); await a.choose(answer); await a.read(); };
const parts = [
  async (a) => { // the Halt: the wrong way first, then the right one
    await a.through(8, 0, HA); await a.shot("01-halt"); await a.use("winnie-halt"); await a.shot("02-winnie"); await a.choose("We'll stop that cart"); await a.has("Winnie has asked", q(1));
    await ride(a, "cart-0", "Off we go!"); await a.has("flump, into the hay", f("hayed")); await a.shot("03-hay"); await a.use("find-haycap"); await a.has("a cap for Lochlann", "hat.stationcap");
    await a.use("bell"); await a.use("lever"); await ride(a, "cart-0", "Off we go!"); await a.has("up the hill", f("rode")); await a.shot("04-minemouth"); await a.use("find-ledgecoins"); await a.through(31, 3, LA);
  },
  async (a) => { // the Red Canyon: two sets of points, moths, a jump
    await a.shot("05-canyon"); await a.use("winnie-lamps"); await a.to(8, 13); await a.has("Magnus goes by", f("zoom1")); await a.use("loose-joan"); await a.use("find-joanbox");
    await ride(a, "lcart-0", "Off we go!"); await a.fight("gl-adv-hurtle-moths"); await a.has("the moths are back in bed", f("moths")); await a.shot("06-lampstore");
    await a.page.reload(); await a.page.waitForFunction(() => window.__lull?.explore); await a.wait(1500); await a.read(); await a.ready(); if (!(await a.actor("lcart-1"))) a.fail("a saved game opens with the cart gone: Lee is stranded"); else console.log("ok: saved, closed, opened again, and the cart is still there");
    await ride(a, "lcart-1", "Climb in"); await a.use("lever1");
    await ride(a, "lcart-0", "Off we go!"); await a.shot("07-stables"); await a.use("find-helmet"); await a.has("a helmet for Lochlann", "hat.lamphelmet"); await ride(a, "lcart-2", "Climb in"); await a.use("lever1");
    await ride(a, "lcart-0", "Off we go!"); await a.use("lever2"); await ride(a, "lcart-1", "Climb in"); await a.use("lever1");
    await a.use("lcart-0"); await a.choosing?.(); const jump = a.page.waitForFunction(() => { const r = window.__lull.scene().rail; return r && r.jump && r.at > r.len[r.jump[0]] + 25; }, null, { timeout: 60000, polling: 30 }).then(() => a.page.screenshot({ path: "test-results/adventure-hurtle-08-jump.jpg", type: "jpeg", quality: 84 })).catch(() => a.fail("no jump over the river"));
    await a.choose("Off we go!"); await jump; await a.read(); await a.use("arch"); await a.shot("09-arch"); await a.through(39, 0, GR);
  },
  async (a) => { // the Copper Falls: a cart that is a bridge, then a weight
    await a.to(9, 16); await a.has("Magnus again", f("zoom2")); await a.shot("10-falls"); await a.use("bell-w"); await a.shot("11-empty-plate"); await a.use("bell-w"); await a.use("lever-w"); await a.use("bell-w"); await a.shot("12-bridge");
    await a.to(24, 16); await a.to(30, 20); await a.fight("gl-adv-hurtle-beetles"); await a.has("the beetles have gone", f("beetles")); await a.use("loose-wirehole"); await a.use("find-wire"); await a.use("find-greenback");
    await a.use("bell-e"); await a.use("chain"); await a.use("lever-e"); await a.use("bell-e"); await a.has("the gate is up", f("gate3")); await a.shot("13-gate"); await a.through(47, 18, WH);
  },
  async (a) => { // Wheelwater: share out the river
    await a.shot("14-meadow"); await a.use("sign4"); await a.use("find-lifttop"); await a.use("sluice"); await a.shot("15-tank"); await a.use("sluice"); await ride(a, "lift-0", "Going down!"); await a.to(9, 25); await a.fight("gl-adv-hurtle-sootwings"); await a.has("the birds have settled", f("birds")); await a.shot("16-wheel"); await a.use("find-nest");
    await a.to(26, 24); await a.use("rest-wheel"); await a.use("winnie-wheel"); await a.shot("17-teagarden"); await a.use("loose-tea"); await a.use("find-teatin");
    await a.shove("block", 1, 0, 3); await a.shove("block", 0, -1, 4); await a.has("the block is on the plate", "set.hurtle-block"); await a.shot("18-block"); await a.through(37, 1, GL);
  },
  async (a) => { // the Crystal Hollow: everything at once
    await a.shot("19-hollow"); await a.use("winnie-glitter"); await ride(a, "xcart-0", "Off we go!"); await a.use("lx2"); await a.shot("20-ledge"); await a.use("flicker"); await a.choose("\"Come home with us?\""); await a.has("Flicker", f("flicker")); await a.use("find-ledge5"); await ride(a, "xcart-1", "Climb in");
    await a.use("lx1"); await a.use("bx1"); await a.to(26, 22); await a.to(35, 24); await a.fight("gl-adv-hurtle-crabs"); await a.shot("21-crabs"); await a.use("find-queen"); await a.use("bx2"); await a.use("chain5"); await a.use("lx3"); await a.use("bx2"); await a.has("Magnus is in the hay", f("free")); await a.shot("22-hay");
    await a.use("magnus5"); await a.has("Magnus is out", f("magnus")); await a.use("zip"); await a.choose("Wheeee!"); await a.shot("23-slide");
    // the bridge has gone: round again, the long way, and on up to the Summit
    await a.use("bx1"); await a.use("lx1"); await ride(a, "xcart-0", "Off we go!"); await a.use("lx2"); await ride(a, "xcart-1", "Climb in"); await a.use("lx1"); await a.use("bx1"); await a.to(26, 22); console.log("ok: slid back, and round again"); await a.through(49, 22, WE);
  },
  async (a) => { // the Summit: exactly eight
    await a.shot("24-summit"); await a.use("weighm"); await a.shot("25-weighmaster"); await a.use("bx6"); await a.has("seven is too light", f("tried")); await a.use("la6"); await a.use("lb6"); await a.use("bx6"); await a.fight("gl-adv-hurtle-weighmaster"); await a.has("exactly right", f("beat")); await a.shot("26-happy");
    await a.use("prize"); await a.has("the treasure", f("prize"), "have.gl-goldneedle"); await a.shot("27-strongroom"); await a.page.reload(); await a.page.waitForFunction(() => window.__lull?.explore); await a.wait(1500); await a.read(); await a.ready(); await a.page.route("**/painted/hs-*/**", async (r) => { await new Promise((d) => setTimeout(d, 1200)); await r.continue(); }); /* the ride home with every picture arriving late: it once froze here */ const snaps = []; const film = (async () => { for (let i = 0; i < 1500; i++) { const r = await a.page.evaluate(() => { const s = window.__lull.scene(); return s.rail && s.rail.at > 60 && s.painted?.ready ? s.map.file.id : ""; }).catch(() => ""); if (r && !snaps.includes(r)) { snaps.push(r); await a.page.screenshot({ path: `test-results/adventure-hurtle-28-home${snaps.length}.jpg`, type: "jpeg", quality: 84 }); } if (snaps.length > 5) return; await new Promise((d) => setTimeout(d, 60)); } })();
    await a.use("winnie6"); await a.choose("\"We're ready to go!\""); await film; await a.read(); await a.has("the end", f("done"), q("end")); if (snaps.length < 6) a.fail(`the ride home only showed ${snaps}`); await a.shot("29-end");
    await a.use("magnus1"); await a.choose("\"Come with us!\""); await a.has("Magnus joins", "met.magnus"); await a.use("express"); await a.choose("All aboard!"); if ((await a.state()).map !== WE) a.fail("the Express didn't go up"); await a.use("express2"); await a.choose("All aboard!"); await a.read(); await a.through(0, 20, CH); if ((await a.state()).stage !== "g35") a.fail("the story moved"); else console.log("ok: home, and the story hasn't moved");
  },
];
const had = [[q(1), f("been"), f("hayed"), f("rode"), q(2), f("threw")], [f("zoom1"), f("moths"), f("w2"), q(3)], [f("zoom2"), f("beetles"), f("gate3"), f("bell3"), q(4)], [f("river"), f("birds"), "set.hurtle-block", q(5)], [f("free"), f("magnus"), f("crabs"), f("flicker"), q(6)]];
const from = [[CH, 8, 5], [LA, 5, 27], [LA, 39, 3], [WH, 3, 7], [WH, 37, 4], [WE, 3, 20]], only = Number(process.env.PART ?? 0), i = Math.max(0, only - 1), door = { 3: [39, 0, GR], 5: [37, 1, GL] }[only];
await adventure("hurtle", { map: from[i][0], x: from[i][1], y: from[i][2], flags: { stage: "g35", glStar: true, glEngine: true, glKind: true, "chair.nan": true, ...Object.fromEntries(had.slice(0, i).flat().map((k) => [k, true])), ...(i > 3 ? { "at.hurtle-block": "37,20" } : {}) } }, async (a) => { if (only === 6) await a.page.evaluate(() => { window.__lull.game.flags["hurtle.we.a"] = true; window.__lull.scene().refresh(); }); if (door) await a.through(...door); for (const part of only ? [parts[i]] : parts) await part(a); });
