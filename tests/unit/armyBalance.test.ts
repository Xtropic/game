// God Lee's army battles (def.simple): careless play can lose, thoughtful play wins, no one habit always works, and the
// last battle and the ending can be reached whatever friends Lee has broken with or won back.
import { afterEach, describe, expect, it } from "vitest";
import story from "../../data/godlee/story.json";
import { attrsAt, PEOPLE } from "../../src/cast/attributes";
import "../../src/edition/company"; // gives his recruits their attributes
import { seeded } from "../../src/battle/rules";
import { ARMY_BATTLES, createArmy, give, led, live, matchUp, playTrick, suggestOfficers, terrainAt, tick, withoutAbsent, type ArmyDef, type ArmyState, type Company } from "../../src/army/army";
import { regionBattle } from "../../src/army/fields";
import { LANDS, REALMS, spireArmy } from "../../src/edition/kingdom";
import { holds, type Flags, type Step, type Story } from "../../src/story/story";

const far = (a: Company, b: Company): number => Math.hypot(a.x - b.x, a.y - b.y);
type Way = (s: ArmyState, i: number) => void;
/** Sits and watches. */
const idle: Way = () => {};
/** Sends everybody at whoever is nearest. */
const charge: Way = (s, i) => { if (i % 10) return; for (const c of live(s, "ours")) { const t = live(s, "theirs").sort((a, b) => far(a, c) - far(b, c))[0]; if (t && !c.pending && !c.order.target) give(s, c.id, { kind: "attack", target: t.id }); } };
/** Follows the green arrows (`good` 7), whoever is nearest (0) or the red ones (-7), one order at a time every few seconds as a player would, and plays the trick when the fighting starts. */
const pick = (good: number, every = 20): Way => (s, i) => {
  if (i % every) return; const th = live(s, "theirs"); if (s.ready <= 0 && th.some((t) => t.engaged > 0)) playTrick(s);
  const val = (c: Company, t: Company): number => far(t, c) * 0.5 - good * matchUp(c.kind, t.kind) + 2 * live(s, "ours").filter((o) => o !== c && o.order.target === t.id).length;
  for (const c of live(s, "ours")) { if (c.pending) continue; const now = th.find((t) => t.id === c.order.target), t = [...th].sort((a, b) => val(c, a) - val(c, b))[0]; if (t && (!now || val(c, t) < val(c, now) - 4)) { give(s, c.id, { kind: "attack", target: t.id }); return; } }
};
/** Gives no orders at all, and only plays the trick. */
const watch: Way = (s) => { if (s.ready <= 0 && live(s, "theirs").some((t) => t.engaged > 0)) playTrick(s); };
const think = pick(7), nearest = pick(0), wrong = pick(-7);
/** Hundreds of battles in a row starve the test runner (it gives up after a minute of silence): a pause now and then lets it answer. */
const breathe = () => new Promise<void>((done) => setTimeout(done, 5));
afterEach(breathe);
const FEW: Flags = { "chair.brakk": true, "chair.marisol": true, "chair.snooze": true };
const MANY: Flags = { ...FEW, "chair.clatter": true, "recruited.hetty": true, "recruited.founder": true, "recruited.grimma": true, "recruited.azar": true, "recruited.tashi": true };
function play(d: ArmyDef, flags: Flags, level: number, way: Way, seed: number): { won: boolean; t: number } {
  const def = withoutAbsent(d, flags), off = Object.fromEntries(def.ours.filter((c, i) => !i || c.officer).map((c) => [c.id, { attrs: attrsAt("rhea", level) }]));
  const s = createArmy(def, off, def.stratagems[0].id, 10), rng = seeded(seed);
  for (let i = 0; !s.over && i < 4000; i++) { way(s, i); tick(s, 0.1, rng); }
  return { won: s.over === "won", t: s.t };
}
/** Every region, defended when it is Lee's or a friend's, attacked when it isn't, with few friends and with many. */
const FIELDS = REALMS.flatMap((r) => [[FEW, 9], [MANY, 16]].filter(([f]) => f === MANY || (r.fort ?? r.wild ?? 0) < 11).map(([flags, level]) => {
  const attack = !!(r.fort || r.wild), id = attack ? "gl-assault" : "gl-defend", lv = Math.max(6, Math.round(((r.fort ?? r.wild ?? 8) + 2) * 1.1) + 2);
  return { name: `${r.id} ${flags === FEW ? "few" : "many"}`, def: regionBattle(r, attack, attack && r.wild ? "bandits" : "armada", lv, ARMY_BATTLES[id], LANDS[r.land] ?? r.name), flags: flags as Flags, level: level as number };
}));

describe("God Lee's army battles", () => {
  it("sitting still loses, charging blindly often does, and thinking wins, in a few minutes", async () => {
    const n = { idle: 0, charge: 0, think: 0 }, lost: string[] = []; let time = 0;
    for (const f of FIELDS) {
      await breathe();
      if (play(f.def, f.flags, f.level, idle, 1).won) n.idle++; if (play(f.def, f.flags, f.level, charge, 1).won) n.charge++;
      const r = play(f.def, f.flags, f.level, think, 1); time += r.t; if (r.won) n.think++; else lost.push(f.name);
    }
    console.log(`of ${FIELDS.length}: idle ${n.idle}, charge ${n.charge}, think ${n.think} (${Math.round(time / FIELDS.length)} s); lost: ${lost.join(", ")}`);
    expect(n.idle / FIELDS.length).toBeLessThan(0.2); expect(n.charge / FIELDS.length).toBeLessThan(0.85); expect(n.think / FIELDS.length).toBeGreaterThan(0.85);
    expect(time / FIELDS.length).toBeGreaterThan(60); expect(time / FIELDS.length).toBeLessThan(240);
  });
  it("who fights whom matters, even with the trick: the right match-ups win far more than the wrong ones", { timeout: 120000 }, async () => {
    for (const attack of [true, false]) {
      await breathe();
      const fs = FIELDS.filter((f) => !!f.def.attack === attack), share = (way: Way) => fs.filter((f) => play(f.def, f.flags, f.level, way, 2).won).length / fs.length, r = share(think), n = share(nearest), w = share(wrong);
      console.log(`${attack ? "marching" : "defending"}: right match-ups ${r.toFixed(2)}, whoever is nearest ${n.toFixed(2)}, wrong match-ups ${w.toFixed(2)}`);
      expect(fs.filter((f) => play(f.def, f.flags, f.level, watch, 2).won).length / fs.length, "only pressing the trick").toBeLessThan(0.1);
      expect(r).toBeGreaterThan(0.88); expect(n).toBeLessThan(r); expect(w).toBeLessThan(r - 0.25);
    }
    for (const id of ["gl-pass", "gl-headland", "gl-spire"]) for (const lv of [8, 14, 20, 30]) for (const who of [FEW, MANY]) expect(play(ARMY_BATTLES[id], who, lv, watch, 1).won, `${id} at level ${lv} by only pressing the trick`).toBe(false);
    for (const lv of [5, 8, 11, 17]) { const w = [1, 2, 3, 4].filter((seed) => play(ARMY_BATTLES["gl-pass"], FEW, lv, wrong, seed).won).length; expect(w, `the pass by the wrong match-ups, level ${lv}`).toBeLessThan(2); expect(play(ARMY_BATTLES["gl-pass"], FEW, lv, idle, 1).won, "sitting still at the pass").toBe(false); }
  });
  it("the story's own battles can be won by thinking, however strong Lee has grown", async () => {
    const rate: string[] = []; // each a good way either side of the level Lee really is by then (the pass comes at about 10)
    for (const [id, from, to, flags] of [["gl-drill", 3, 24, {}], ["gl-pass", 5, 23, FEW], ["gl-pass", 5, 23, { ...FEW, glCrayonTrick: true }], ["gl-headland", 8, 32, MANY], ["gl-spire", 14, 44, MANY], ["gl-spire", 14, 44, {}]] as [string, number, number, Flags][])
      for (let lv = from; lv <= to; lv += 3) { await breathe(); const w = [1, 2, 3, 4].filter((seed) => play(ARMY_BATTLES[id], flags, lv, think, seed).won).length, i = [1, 2, 3, 4].filter((seed) => play(ARMY_BATTLES[id], flags, lv, idle, seed).won).length; rate.push(`${id} L${lv}: ${w}/4 idle ${i}`); expect(w, `${id} at level ${lv}`).toBeGreaterThanOrEqual(3); }
    console.log(rate.join("; "));
  }, 120000);
  it("so can the clans' march on the lava field and the stand at the grey bridges, with few friends or many", async () => {
    const rate: string[] = [];
    for (const [id, from, to, flags] of [["gl-lavafield", 8, 32, {}], ["gl-lavafield", 8, 32, MANY], ["gl-greybridge", 14, 41, FEW], ["gl-greybridge", 14, 41, { ...FEW, glSkyeHome: true }], ["gl-greybridge", 14, 41, { ...MANY, glSkyeHome: true }]] as [string, number, number, Flags][])
      for (let lv = from; lv <= to; lv += 3) { await breathe(); const w = [1, 2, 3, 4].filter((seed) => play(ARMY_BATTLES[id], flags, lv, think, seed).won).length, i = [1, 2, 3, 4].filter((seed) => play(ARMY_BATTLES[id], flags, lv, idle, seed).won).length; rate.push(`${id} L${lv}: ${w}/4 idle ${i}`); expect(w, `${id} at level ${lv}`).toBeGreaterThanOrEqual(3); expect(i, `sitting still at ${id}, level ${lv}`).toBeLessThan(2); const x = [1, 2, 3, 4].filter((seed) => play(ARMY_BATTLES[id], flags, lv, wrong, seed).won).length; rate.push(`wrong ${x}`); }
    console.log(rate.join("; "));
  }, 120000);
  it("the kingdom's battles stay winnable, and losable, as Lee grows", async () => {
    for (const [flags, levels] of [[FEW, [6, 14, 22]], [MANY, [14, 22, 32]]] as [Flags, number[]][]) for (const lv of levels) {
      await breathe();
      const fs = FIELDS.filter((f) => f.flags === flags), share = (way: Way) => fs.filter((f) => play(f.def, flags, lv, way, 2).won).length / fs.length, t = share(think), c = share(charge), i = share(idle);
      console.log(`${flags === FEW ? "few" : "many"} L${lv}: think ${t.toFixed(2)} charge ${c.toFixed(2)} idle ${i.toFixed(2)}`); expect(t).toBeGreaterThan(0.85); expect(c, "charging blindly").toBeLessThan(0.95); expect(i, "sitting still").toBeLessThan(0.3);
    }
  }, 120000);
  it("a boy giving one order every seven seconds wins most marches by the green arrows, forts and all", { timeout: 120000 }, async () => {
    const lost: string[] = []; let n = 0, won = 0;
    for (const r of REALMS) { await breathe(); const wild = !!r.wild, d = regionBattle(r, true, wild ? "bandits" : "armada", Math.max(6, Math.round(((r.fort ?? r.wild ?? 8) + 2) * 1.1) + 2), ARMY_BATTLES["gl-assault"], LANDS[r.land] ?? r.name);
      const w = [[FEW, 11], [MANY, 11], [MANY, 18]].filter(([f, lv]) => play(d, f as Flags, lv as number, pick(7, 70), 1).won).length; n += 3; won += w; if (!w) lost.push(r.id); }
    console.log(`one order every 7 s: ${won} of ${n} marches`); expect(lost).toEqual([]); expect(won / n).toBeGreaterThan(0.85);
  });
  it("a company doing what Lee told it is never said to need an order", () => {
    const s = createArmy(ARMY_BATTLES["gl-pass"], Object.fromEntries(ARMY_BATTLES["gl-pass"].ours.map((c) => [c.id, { attrs: attrsAt("rhea", 11) }])), [], 10), rng = seeded(1), [a, b] = s.cos.filter((c) => c.side === "ours");
    give(s, a.id, { kind: "hold", dig: true });
    for (let i = 0; !s.over && i < 700; i++) { tick(s, 0.1, rng); if (a.state === "ok") expect(led(s, a)).toBe(true); if (i > 460 && b.state === "ok") expect(led(s, b)).toBe(false); }
  });
  it("a slow boy wins about two in three defences or more on a first try, and the wrong match-ups still lose", { timeout: 120000 }, async () => {
    // his real friends lead the companies here, as in the game (they aren't all as strong as Lee)
    const real = (d: ArmyDef, flags: Flags, lv: number, way: Way, seed: number): boolean => {
      const def = withoutAbsent(d, flags), pool = Object.keys(flags).filter((k) => PEOPLE[k.split(".")[1]]).map((k) => ({ id: k.split(".")[1], attrs: attrsAt(k.split(".")[1], lv) })), lee = attrsAt("rhea", lv), by = new Map([["rhea", lee], ...pool.map((q) => [q.id, q.attrs] as const)]);
      const s = createArmy(def, Object.fromEntries(Object.entries(suggestOfficers(def, pool, "rhea")).map(([c, id]) => [c, { attrs: by.get(id)! }])), def.stratagems[0].id, lee.wits), rng = seeded(seed);
      for (let i = 0; !s.over && i < 4500; i++) { way(s, i); tick(s, 0.1, rng); } return s.over === "won"; };
    const said: string[] = [];
    for (const id of ["sunmarch", "emberglen", "greyford", "lower-works", "cloudspire", "clanghammer", "tidewhistle", "frostmoor"]) {
      const r = REALMS.find((q) => q.id === id)!, L = Math.round(6 + Math.max(0, Math.max(30, r.from ?? 0) - 28) * 0.3), forts = REALMS.filter((q) => q.fort && q.next.includes(id)).map((q) => q.fort!); let won = 0, bad = 0, n = 0;
      for (const fort of forts.length ? forts : [8]) for (const flags of [FEW, MANY]) for (const trick of [0, 1]) for (const every of [50, 70, 90]) for (const lv of [L, L + 4]) { await breathe();
        const d0 = regionBattle(r, false, "armada", Math.max(6, Math.round((fort + Math.floor((Math.max(30, r.from ?? 0) - 30) / 6)) * 1.1) + 2) /* the forts grow as days pass */, ARMY_BATTLES["gl-defend"], LANDS[r.land] ?? r.name), d = { ...d0, stratagems: [d0.stratagems[trick]] };
        n++; if (real(d, flags, lv, pick(7, every), 1)) won++; if (real(d, flags, lv, pick(-7, every), 1)) bad++; }
      said.push(`${id} ${Math.round((100 * won) / n)}% (wrong ${Math.round((100 * bad) / n)}%)`); expect(won / n, `${id}, slowly`).toBeGreaterThan(0.6); expect(bad / n, `${id}, wrong match-ups`).toBeLessThan(0.34);
    }
    console.log(`slow defences: ${said.join(", ")}`);
  });
  it("whoever marches on late comes onto dry land, in reach", async () => {
    for (const d of [...FIELDS.map((f) => f.def), ...["gl-pass", "gl-headland", "gl-spire"].map((id) => ARMY_BATTLES[id])]) {
      const def = withoutAbsent(d, MANY), s = createArmy(def, Object.fromEntries(def.ours.filter((c, i) => !i || c.officer).map((c) => [c.id, { attrs: attrsAt("rhea", 16) }])), def.stratagems[0].id, 10), rng = seeded(3), was = new Set(s.cos.map((c) => c.id));
      for (let i = 0; !s.over && i < 1500; i++) { think(s, i); tick(s, 0.1, rng); for (const c of s.cos) if (!was.has(c.id)) { was.add(c.id); expect(["water", "wall"], `${c.name} in ${d.name}`).not.toContain(terrainAt(s, c.x, c.y)); expect(c.x, `${c.name} in ${d.name}`).toBeLessThan(d.terrain[0].length); } }
    }
  });
  it("doing what Snooze says wins the drill, and Lee's own company stands", () => {
    for (let lv = 3; lv <= 15; lv += 3) for (const seed of [1, 2, 3]) {
      const d = ARMY_BATTLES["gl-drill"], s = createArmy(d, { hq: { attrs: attrsAt("rhea", lv) }, riveters: { attrs: attrsAt("rhea", lv) } }, d.stratagems[0].id, 10), rng = seeded(seed), foe = (k: string) => s.cos.find((c) => c.side === "theirs" && c.kind === k)!.id;
      give(s, "hq", { kind: "attack", target: foe("pike") }); give(s, s.cos.find((c) => c.side === "ours" && c.kind === "pike")!.id, { kind: "attack", target: foe("horse") });
      for (let i = 0; !s.over && i < 2400; i++) { if (i === 150) playTrick(s); tick(s, 0.1, rng); }
      expect(s.over, `level ${lv}`).toBe("won"); expect(s.t).toBeLessThan(120); expect(s.cos.find((c) => c.id === "hq")?.state, `Lee at level ${lv}`).toBe("ok");
    }
  });
});

describe("broken and mended alliances", () => {
  const S = (story as unknown as Story).scripts, lands = Object.keys(LANDS).filter((l) => S.riftEnding.some((st) => "if" in st && JSON.stringify(st.if).includes(`kd.broken.${l}`)));
  /** Plays scripts with the first choice every time, and says whether THE END's scene came. */
  function ends(f: Flags): { end: boolean; said: string } {
    let end = false, said = "", n = 0;
    const go = (steps: Step[]): void => { for (const st of steps) {
      if (++n > 20000) throw new Error("the ending goes round in circles");
      if ("stage" in st) f.stage = st.stage; if ("text" in st) said += st.text; if ("set" in st) Object.assign(f, st.set); if ("add" in st) for (const [k, v] of Object.entries(st.add ?? {})) f[k] = Number(f[k] ?? 0) + v;
      if ("run" in st) go(S[st.run]); if ("if" in st) go(holds(st.if, { flags: f, map: "" } as never) ? st.then : st.else ?? []);
      if ("choose" in st) go(st.options[0].do); if ("win" in st) go(st.win ?? []); if ("end" in st) end = true;
    } };
    for (const id of ["toSpire", "council10", "umbraxLast", "bertram2", "orlaWall", "hatch"]) go(S[id]);
    return { end, said };
  }
  it("every mix of kept, broken and mended friends reaches the ending", () => {
    expect(lands.length).toBe(4);
    for (let m = 0; m < 81; m++) {
      const f: Flags = { stage: "g99" }, how = lands.map((_, i) => Math.floor(m / 3 ** i) % 3);
      lands.forEach((l, i) => { if (how[i] === 1) f[`kd.broken.${l}`] = true; if (how[i] === 2) { f[`kd.broken.${l}`] = false; f[`kd.mended.${l}`] = true; } });
      const r = ends(f); expect(r.end, JSON.stringify(f)).toBe(true); expect(f["kd.endBroken"]).toBe(how.filter((h) => h === 1).length);
    }
  });
  it("the last battle is harder with every friend lost, and can still be won without any of them", { timeout: 120000 }, async () => {
    const at = (n: number): { won: boolean; t: number }[] => [1, 2, 3].map((seed) => play(spireArmy(withoutAbsent(ARMY_BATTLES["gl-spire"], {}), Object.fromEntries(lands.slice(0, n).map((l) => [`kd.broken.${l}`, true]))), {}, 20, think, seed));
    for (const friends of [{}, MANY] as Flags[]) {
      await breathe();
      const rate: number[] = []; for (let m = 0; m < 16; m++) { await breathe(); const d = spireArmy(withoutAbsent(ARMY_BATTLES["gl-spire"], friends), Object.fromEntries(lands.filter((_, i) => m & (1 << i)).map((l) => [`kd.broken.${l}`, true]))); rate.push([16, 22, 30, 40].flatMap((lv) => [1, 2, 3].map((seed) => play(d, friends, lv, think, seed).won)).filter(Boolean).length); }
      console.log(`the Spire with ${friends === MANY ? "many" : "no"} recruits, wins of 12 by which friends are lost: ${rate.map((r, m) => `${m.toString(2)}:${r}`).join(" ")}`); rate.forEach((r, m) => expect(r, `broken ${m.toString(2)}`).toBeGreaterThanOrEqual(9));
    }
    expect(at(0).every((r) => r.won)).toBe(true);
    // every mix of lost friends, played well, slowly, and by sending everybody at whoever is nearest
    for (const friends of [{}, MANY] as Flags[]) {
      const by: number[][] = [[], [], [], [], []];
      for (let m = 0; m < 16; m++) { const lost = lands.filter((_, i) => m & (1 << i)), d = spireArmy(withoutAbsent(ARMY_BATTLES["gl-spire"], friends), Object.fromEntries(lost.map((l) => [`kd.broken.${l}`, true]))); let won = 0;
        for (const way of [think, pick(7, 70), nearest]) { await breathe(); for (const lv of [16, 22, 30, 40]) for (const seed of [1, 2]) if (play(d, friends, lv, way, seed).won) won++; }
        by[lost.length].push(won); }
      const avg = by.map((b) => b.reduce((x, y) => x + y, 0) / b.length); console.log(`the Spire, wins of 24 with 0 to 4 lands lost: ${avg.map((a) => a.toFixed(1)).join(" ")}`);
      avg.slice(1).forEach((a, i) => expect(a, `losing ${i + 1} is no easier than losing ${i}`).toBeLessThanOrEqual(avg[i] + 0.5)); expect(avg[4]).toBeLessThan(avg[0] - 4);
    }
  });
});
