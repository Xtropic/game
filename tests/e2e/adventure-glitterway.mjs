// The Glitterway, over the back of Frostmoor's glacier (tools/godlee/adv_glitterway.py), played from the camp to the treasure and
// home again with real key presses. Build first: npx vite build --mode godlee. Pictures go to test-results/adventure-glitterway-*.jpg.
// PART=3 plays only that part, starting as the part before it ends.
import { adventure } from "./lib/adventure.mjs";

const FM = "gl-frostmoor", MO = "gl-gw-mouth", HA = "gl-gw-halls", DR = "gl-gw-drip", GA = "gl-gw-garden", GR = "gl-gw-grumble", OL = "gl-gw-old", q = (n) => `quest.glitterway.${n}`, f = (n) => `glitterway.${n}`;
const W = ["gap", "bend", "lake", "fern", "one", "two"].map((w) => f(`warm.${w}`));
const parts = [
  async (a) => { // the glacier's foot
    await a.shot("01-camp"); await a.use("tuya"); await a.through(22, 0, MO); await a.shot("02-foot"); await a.use("nergui"); await a.choose("We'll find out"); await a.use("cutter"); await a.has("Nergui has asked", q(1));
    for (const t of ["ger", "cores", "table", "stake", "berg", "micesign"]) await a.use(t);
    await a.to(22, 10); await a.shot("03-across"); await a.use("chutehole"); await a.through(22, 7, HA);
  },
  async (a) => { // the slides
    await a.to(22, 31); await a.has("Nergui shot past", f("whizz")); await a.shot("04-slides"); await a.use("stone-first"); await a.choose("The whole way, please"); await a.to(29, 22); await a.to(28, 18);
    await a.fight("gl-adv-glitterway-rimewings-late"); await a.has("the Rimewings settle", f("wings")); await a.shot("05-wings"); await a.use("cores2"); await a.use("find-teacup"); await a.use("find-page1"); await a.has("the first page", f("page1")); await a.through(36, 0, DR);
  },
  async (a) => { // the falls
    await a.to(12, 31); await a.shot("06-falls"); await a.wheel("v-gap1"); await a.to(12, 18); await a.shot("07-pillar"); await a.wheel("v-gap2"); await a.to(24, 17); await a.wheel("bend-1"); await a.shot("08-bend"); await a.to(40, 5);
    await a.fight("gl-adv-glitterway-beetles-late"); await a.has("the beetles bow", f("beetles")); await a.shot("09-bigfall"); await a.use("floe"); await a.wheel("v-lake1"); await a.use("nergui3"); await a.has("the paddle", f("paddle")); await a.use("find-page2"); await a.shot("10-island");
    await a.wheel("v-lake1"); await a.use("floe"); await a.choose("Row across"); await a.shot("11-floe"); await a.through(6, 0, GA);
  },
  async (a) => { // the flowers
    await a.use("rest-garden"); await a.use("nergui4"); await a.shot("12-camp"); await a.to(28, 31); await a.shot("13-sledge");
    for (const [d, n] of [[[0, 1], 1], [[-1, 0], 1]]) await pushes(a, "sledge", ...d, n);
    await a.has("the sledge is on its slab", "set.glitterway-sledge"); await a.to(37, 16); await a.has("the flowers", f("feathers")); await a.shot("14-flowers"); await a.use("queen"); await a.choose("Ready, Charlee?"); await a.fight("gl-adv-glitterway-moths-late"); await a.has("the Queen", f("moths"), "have.gl-slitgoggles");
    await a.use("moss"); await a.choose("Warm it with your breath"); await a.has("Roly joins", "kith.gl-mossroller"); await a.shot("15-roly"); await a.use("thinsign"); await a.use("find-bobble"); await a.has("a hat for Loughlan", "hat.bobble"); await a.shot("16-nook"); await a.to(41, 5); await a.page.keyboard.down("ArrowDown"); await a.page.waitForFunction(() => window.__lull.scene().feetTile()[1] >= 9 || window.__lull.scene().dialog.open, null, { timeout: 30000 }).catch(() => a.fail("no way down off the ledge")); await a.page.keyboard.up("ArrowDown"); await a.read(); await a.ready();
    await a.to(9, 16); await a.shot("17-pond"); await a.use("find-page3"); await a.use("fern-1"); await a.through(19, 0, GR);
  },
  async (a) => { // the spring and the sleeper
    await a.to(11, 38); await a.shot("18-green"); await a.use("nergui5"); await a.wheel("double-1"); await a.wheel("double-2"); await a.use("spring"); await a.shot("19-spring"); await a.use("hair"); await a.use("find-page4"); await a.to(37, 17); await a.shot("20-sleeper"); for (const h of ["c", "a", "b"]) await a.use(`hatch-${h}`); await a.has("all three hatches", f("hatch.a"), f("hatch.b"), f("hatch.c"), f("loose")); await a.use("grumble2"); await a.shot("21-awake"); await a.choose("Ready, Charlee?"); await a.fight("gl-adv-glitterway-grumble-late"); await a.has("Old Grumble is properly awake", f("beat")); await a.shot("22-gate"); await a.through(39, 0, OL);
  },
  async (a) => { // the Clear Hall, and home under the lights
    await a.to(9, 22); await a.shot("23-bank"); await a.to(17, 12); await a.has("he has seen her", f("her")); await a.shot("23-her"); for (const t of ["m-hair", "m-tummy", "m-ear", "m-tusk", "great"]) await a.use(t); await a.has("she is safe", f("cold")); await a.use("nergui6"); await a.shot("24-frost");
    await a.use("chest"); await a.has("the treasure", f("chest"), "have.gl-bluecoat"); await a.shot("25-chest"); await a.use("chute"); await a.choose("Hold on tight!"); await a.has("the end", f("done"), f("evening")); await a.read(); await a.shot("26-aurora"); await a.use("grumble6"); await a.shot("28-leaning");
    await a.use("nergui7"); const s = await a.state(); if (s.choosing) await a.choose("Come with us!"); await a.read(); await a.shot("27-joined"); await a.through(22, 27, FM); if ((await a.state()).stage !== "g64") a.fail("the story moved"); else console.log("ok: home, and the story hasn't moved");
  },
];
const had = [[f("been"), q(1), q(2), ...W], [f("whizz"), f("wings"), f("page1"), q(3)], [f("drip"), f("curtain"), f("beetles"), f("paddle"), f("page2"), f("vented"), q(4)], [f("feathers"), f("moths"), f("page3"), "set.glitterway-sledge", "hat.bobble", q(5)], [f("rock"), f("page4"), f("hatch.a"), f("hatch.b"), f("hatch.c"), f("seen"), f("loose"), f("beat"), q(6)]];
/** One push on the ice sends it all the way across, so count pushes here, not tiles as shove() does. */
const pushes = async (a, name, dx, dy, n) => {
  const key = dx ? (dx > 0 ? "ArrowRight" : "ArrowLeft") : dy > 0 ? "ArrowDown" : "ArrowUp";
  for (let k = 0; k < n; k++) {
    const [x, y] = await a.actor(name); await a.to(x - dx, y - dy); await a.frame(2); await a.page.keyboard.down(key);
    const went = await a.page.waitForFunction(([id, x, y]) => { const s = window.__lull.scene(), o = s.shown.find((q) => q.a.id === id)?.a; return s.runner.busy || s.dialog.open || (o && (o.x !== x || o.y !== y)); }, [`glitterway-${name}`, x, y], { timeout: 20000 }).catch(() => a.fail(`${name} wouldn't move from ${x},${y}`));
    await a.page.keyboard.up(key); if (!went) return;
    await a.page.waitForFunction(() => { const s = window.__lull.scene(); return s.dialog.open || (!s.glide && !s.runner.busy); }); await a.read();
  }
};
const from = [[FM, 22, 3], [HA, 22, 34], [DR, 12, 34], [GA, 8, 34], [GR, 10, 42], [OL, 8, 26]], only = Number(process.env.PART ?? 0), i = Math.max(0, only - 1);
const flags = { stage: "g64", glStar: true, glOyun: true, glKind: true, "chair.nan": true, glGodLee: false, ...(only > 1 ? Object.fromEntries(had.slice(0, i).flat().map((k) => [k, true])) : {}), ...(only > 4 ? { "at.glitterway-sledge": "24,28" } : {}) };
await adventure("glitterway", { map: from[i][0], x: from[i][1], y: from[i][2], flags, xp: 6000 }, async (a) => { for (const part of only ? [parts[i]] : parts) await part(a); });
