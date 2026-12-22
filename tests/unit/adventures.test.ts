// God Lee's adventure places (tools/godlee/adventures.py): played out in the data, every order of doing things. From each
// thing Lee could have done and each place he could be standing, he can still finish and he can still walk out. Uses the
// game's own collision, conditions and scripts; only the pictures and the fights (which can be tried again) are left out.
import { describe, expect, it } from "vitest";
import { StoryRunner, holds, type Cond, type Flags, type Step, type Story, type StoryHost } from "../../src/story/story";
import { aimNow, distances, placed, pushTo, resetPushed, statesOn } from "../../src/world/adventure";
import { MAPS } from "../../src/world/content";
import { WorldMap } from "../../src/world/map";
import { ADVENTURES } from "../../src/edition/cities";
import { HATS } from "../../src/edition/hats";
import { TRACKS, placeTheme } from "../../src/audio/music";
import godlee from "../../data/godlee/story.json";
import painted from "../../public-godlee/painted/index.json";
import skills from "../../data/battle/skills.json";
import { act, acting, autoChoice, createBattle, endRound, foeAct, foeQueue, seeded, setDifficulty, type BattleDef, type SkillBook } from "../../src/battle/rules";

const story = godlee as unknown as Story;
const battles = import.meta.glob<BattleDef>("../../data/battle/gl-adv-*.json", { eager: true, import: "default" });
interface At { map: string; x: number; y: number }
interface Now extends At { flags: Flags }
const key = (x: number, y: number): string => `${x},${y}`;

/** Runs a script with these answers to its questions; says so if it asked more than were given. */
function run(steps: Step[], from: Now, answers: number[]): { now: Now; asked: number } {
  const now: Now = { ...from, flags: { ...from.flags } }; let asked = -1, i = 0;
  const host: StoryHost = {
    where: () => ({ flags: now.flags, map: now.map }), line: (_w, _n, _t, done) => done(),
    choose: (_p, o, done) => { if (i < answers.length) done(answers[i++]); else asked = o.length; },
    fade: (_c, done) => done(), goto: (map, x, y, _f, done) => { now.map = map; now.x = x; now.y = y; resetPushed(story.actors, map, now.flags); done(); },
    hop: (x, y, _r, done) => { now.x = x; now.y = y; done(); }, battle: (_id, done) => done(), follow: () => {}, toast: () => {}, changed: () => {}, end: () => {}, pay: () => true, openPage: () => {},
  };
  new StoryRunner(story, host).run(steps); return { now, asked };
}
/** Everything a script could do, one result for each way of answering. */
function* outcomes(steps: Step[], from: Now): Generator<Now> {
  const todo: number[][] = [[]];
  while (todo.length) { const a = todo.pop()!, r = run(steps, from, a); if (r.asked >= 0) for (let i = 0; i < r.asked; i++) todo.push([...a, i]); else yield r.now; }
}

// looked up by map (and tile), so a long story doesn't slow every step down
const group = <T extends { map: string }>(list: T[]): Record<string, T[]> => { const out: Record<string, T[]> = {}; for (const a of list) (out[a.map] ??= []).push(a); return out; };
const ACTORS = group(story.actors), ZONES = group(story.zones), STEPS = new Map<string, typeof story.steps>(); for (const s of story.steps) { const k = `${s.map}|${key(...s.at)}`; STEPS.set(k, [...(STEPS.get(k) ?? []), s]); }
const maps: Record<string, WorldMap> = {};
function scene(n: Now) {
  const map = (maps[n.map] ??= new WorldMap(MAPS[n.map])); map.apply(statesOn(MAPS[n.map], n));
  const here = (ACTORS[n.map] ?? []).filter((a) => holds(a.when, n)).map((a) => placed(a, n.flags)), full = new Set(here.filter((a) => !a.pickup).map((a) => key(a.x, a.y)));
  return { map, here, full, free: (x: number, y: number) => !map.solidAt(x, y) && !full.has(key(x, y)) };
}
/** If the water has come up under him (or a crate is back where he stands), the game moves him to the nearest free tile. */
function settle(n: Now): Now {
  const s = scene(n); if (s.free(n.x, n.y)) return n;
  let best: [number, number] | null = null, bd = 1e9; for (let y = 0; y < s.map.height; y++) for (let x = 0; x < s.map.width; x++) { const d = Math.hypot(x - n.x, y - n.y); if (d < bd && s.map.kindAt(x, y) !== "exit" && s.free(x, y)) { bd = d; best = [x, y]; } }
  return best ? { ...n, x: best[0], y: best[1] } : n;
}
const sameFlags = (a: Flags, b: Flags): boolean => { for (const k in a) if (a[k] !== b[k]) return false; for (const k in b) if (!(k in a)) return false; return true; };
/** Everywhere he can walk from here without anything happening, and everything that could happen next. */
function* moves(n: Now): Generator<{ to: Now; why: string }> {
  const s = scene(n), seen = new Set<string>(), todo: [number, number][] = [[n.x, n.y]], same = (a: Now, x: number, y: number) => a.map === n.map && a.x === x && a.y === y && sameFlags(a.flags, n.flags); let low = "~";
  while (todo.length) {
    const [x, y] = todo.pop()!, k = key(x, y); if (seen.has(k) || !(s.free(x, y) || (x === n.x && y === n.y))) continue; seen.add(k);
    const me: Now = { ...n, x, y }; let went = false;
    const st = x === n.x && y === n.y ? undefined : STEPS.get(`${n.map}|${k}`)?.find((t) => holds(t.when, n));
    if (st) for (const r of outcomes(st.do, me)) if (!same(r, x, y)) { went = true; yield { to: r, why: `step ${k}` }; }
    if (!went) for (const z of ZONES[n.map] ?? []) if (x >= z.area[0] && y >= z.area[1] && x <= z.area[2] && y <= z.area[3] && holds(z.when, n)) for (const r of outcomes(z.do, me)) if (!same(r, x, y)) { went = true; yield { to: r, why: `zone ${z.area}` }; }
    if (went) continue;
    if (k < low) low = k;
    todo.push([x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]);
  }
  reach = { seen, low };
  for (const a of s.here) {
    const by = [[0, 1], [0, -1], [1, 0], [-1, 0]].map(([dx, dy]) => [a.x + dx, a.y + dy, -dx, -dy]).filter(([x, y]) => seen.has(key(x, y))); if (!by.length) continue;
    near.add(a.id);
    const me: Now = { ...n, x: by[0][0], y: by[0][1] };
    if (a.talk) for (const r of outcomes(a.talk, me)) if (!same(r, me.x, me.y)) yield { to: r, why: a.id };
    if (a.push && !n.flags[`set.${a.id}`]) for (const [x, y, dx, dy] of by) {
      if (!pushing) { yield* shoved(n, a.id); break; }
      const to = pushTo(s.map, (p, q) => s.here.some((b) => b.id !== a.id && b.x === p && b.y === q), a.x, a.y, dx, dy); if (!to) continue;
      const m: Now = { ...n, x: x + dx, y: y + dy, flags: { ...n.flags, [`at.${a.id}`]: to.join() } }; for (const r of outcomes(a.push, m)) yield { to: r, why: `push ${a.id} ${dx},${dy}` };
    }
  }
}
/** Pushing a block about, worked out once for each way its own map can be (nothing on other maps matters to it, and it goes back when he leaves).
 *  Every place it can be left in must still let him put it right, or walk out of the map. Gives each way of getting it onto its plate. */
let pushing = false, trapped: string[] = [], mapFlags: (m: string) => string[] = () => []; const pushes = new Map<string, Flags[]>();
function* shoved(n: Now, id: string): Generator<{ to: Now; why: string }> {
  const fs = mapFlags(n.map), at = `at.${id}`, sig = (m: Now) => fs.map((f) => String(m.flags[f] || "")).join("|"), home = { ...n, flags: Object.fromEntries(Object.entries(n.flags).filter(([k]) => k !== at)) }, key0 = `${n.map}|${id}|${sig(home)}`;
  let ends = pushes.get(key0);
  if (!ends) {
    pushing = true; const all: Now[] = [], ids = new Map<string, number>(), back: number[][] = [], fine: number[] = [], seenEnds = new Map<string, Flags>(), keep = { reach, near: new Set(near) };
    const add = (m0: Now): number => { const m = settle(m0), raw = `${sig(m)}|${m.flags[at] ?? ""}|${m.x},${m.y}`; let i = ids.get(raw); if (i !== undefined) return i; const list = [...moves(m)], k = `${sig(m)}|${m.flags[at] ?? ""}|${reach.low}`; i = ids.get(k); if (i === undefined) { i = all.length; ids.set(k, i); all.push(m); back.push([]); lists.push(list); } ids.set(raw, i); return i; };
    const lists: { to: Now; why: string }[][] = []; add(home);
    for (let i = 0; i < all.length; i++) for (const { to } of lists[i]) {
      if (to.map !== n.map) { fine.push(i); continue; }
      if (to.flags[`set.${id}`]) { fine.push(i); const d: Flags = {}; for (const f of [...fs, at, `set.${id}`]) if (to.flags[f] !== undefined) d[f] = to.flags[f]; d.__x = to.x; d.__y = to.y; seenEnds.set(sig(to), d); continue; }
      const j = add(to); if (j !== i) back[j].push(i);
    }
    const ok = new Set(fine), todo = [...fine]; while (todo.length) for (const p of back[todo.pop()!]) if (!ok.has(p)) { ok.add(p); todo.push(p); }
    all.forEach((m, i) => { if (!ok.has(i)) trapped.push(`${id} at ${m.flags[at]} on ${m.map}, Lee at ${m.x},${m.y}`); });
    ends = [...seenEnds.values()]; pushes.set(key0, ends); reach = keep.reach; for (const q of [...near]) if (!keep.near.has(q)) near.delete(q); pushing = false;
  }
  for (const e of ends) { const { __x, __y, ...d } = e; yield { to: { ...n, x: Number(__x), y: Number(__y), flags: { ...n.flags, ...d } }, why: `push ${id} into place` }; }
}
let reach: { seen: Set<string>; low: string } = { seen: new Set(), low: "" }; const near = new Set<string>();
/** Every flag some condition looks at. */
function asked(x: unknown, out = new Set<string>()): Set<string> {
  if (Array.isArray(x)) x.forEach((v) => asked(v, out));
  else if (x && typeof x === "object") for (const [k, v] of Object.entries(x)) {
    if ((k === "when" || k === "if") && v) { const c = v as Cond; for (const f of [c.flag, c.not].flat()) if (f) out.add(f); for (const o of [c.eq, c.atLeast, c.below]) for (const f of Object.keys(o ?? {})) out.add(f); }
    asked(v, out);
  }
  return out;
}

const only = (globalThis as unknown as { process?: { env: Record<string, string | undefined> } }).process?.env.ADV; // ADV=kettle npx vitest run tests/unit/adventures.test.ts tries just that place
describe.each(ADVENTURES.filter((a) => !only || a.id === only).map((a) => [a.name, a] as const))("%s", (_n, A) => {
  const mine = (m: string) => A.maps.includes(m), parts = { actors: story.actors.filter((a) => mine(a.map)), steps: story.steps.filter((s) => mine(s.map)), zones: story.zones.filter((z) => mine(z.map)), states: A.maps.map((m) => MAPS[m].states) };
  const ways = story.steps.filter((s) => !mine(s.map) && JSON.stringify(s.do).match(new RegExp(`"map":"(${A.maps.join("|")})"`)));
  it("is painted, has its own music, and is big enough to be an adventure", () => {
    for (const m of [...A.maps, ...A.rooms]) { expect((painted as Record<string, unknown>)[m], m).toBeTruthy(); expect(TRACKS[placeTheme(m)!], m).toBeTruthy(); }
    expect(A.maps.reduce((n, m) => n + MAPS[m].rows.length * MAPS[m].rows[0].length, 0) / 144).toBeGreaterThanOrEqual(25);
    for (const h of A.hats) expect(HATS.some((x) => x.id === h.id)).toBe(true); expect(ways.length).toBeGreaterThan(0);
  });
  it.each([["the day it opens", A.first], ["years later, with a lighthouse of his own", { ...A.first, stage: "g110", glStar: true, glKind: true, "chair.nan": true }]] as [string, Flags][])("can be finished, and can never trap him, whatever he does (%s)", (_w, first) => {
    const looks = asked(parts), quiet = new Set(A.quiet), inStates = asked(parts.states), care = [...looks].filter((f) => !quiet.has(f) && (!/^(found|hat)\./.test(f) || inStates.has(f))).sort();
    for (const a of parts.actors) if (a.push || JSON.stringify(parts).includes(`"with":"${a.id}"`)) care.push(`at.${a.id}`);
    trapped = []; pushes.clear(); mapFlags = (m) => { const mineToo = asked({ a: parts.actors.filter((a) => a.map === m), s: parts.steps.filter((q) => q.map === m), z: parts.zones.filter((q) => q.map === m), t: MAPS[m].states }); return care.filter((f) => mineToo.has(f) && !f.startsWith("at.")); };
    const ids = new Map<string, number>(), all: Now[] = [], next: number[][] = [], out = new Set<number>(), done = new Set<number>(), got = new Set<string>(), why: string[] = [], from: number[] = [], could: { to: Now; why: string }[][] = []; near.clear();
    const name = (n: Now, low: string) => `${n.map}|${low}|${care.map((f) => String(n.flags[f] || "")).join("|")}`;
    const quick = new Map<string, number>(); // by exact tile first, so a region is only walked once for each place it is entered
    const id = (n0: Now, w: string, p: number): number => {
      const n = settle(n0), q = name(n, key(n.x, n.y)); let i = quick.get(q); if (i !== undefined) return i;
      for (const f of Object.keys(n.flags)) if (n.flags[f]) got.add(f);
      const list = [...moves(n)], k = name(n, reach.low);
      i = ids.get(k); if (i === undefined) { i = all.length; ids.set(k, i); all.push(n); could.push(list); why.push(w); from.push(p); } quick.set(q, i); return i;
    };
    const way = ways[0], start = [...outcomes(way.do, { map: way.map, x: way.at[0], y: way.at[1], flags: first })][0]; id(start, "in", -1);
    for (let i = 0; i < all.length; i++) {
      next[i] = []; if (all[i].flags[A.goal]) done.add(i); expect(all.length, "too many ways to play it: name more quiet flags").toBeLessThan(150000);
      const list = could[i]; could[i] = []; // the finds and the friends are picked up whenever he likes: noted, not waited for
      for (const { to, why: w } of list) { for (const f of Object.keys(to.flags)) if (to.flags[f]) got.add(f); if (!mine(to.map)) { out.add(i); continue; } const j = id(to, w, i); if (j !== i) next[i].push(j); }
    }
    console.log(`${A.name}: ${all.length} situations`);
    const story_ = (i: number): string => { const p: string[] = []; for (let k = i; k >= 0; k = from[k]) p.unshift(`${why[k]} @${all[k].map.slice(6)}`); return p.slice(-14).join(" > "); };
    const back: number[][] = all.map(() => []); next.forEach((js, i) => js.forEach((j) => back[j].push(i)));
    const from_ = (goal: Set<number>): Set<number> => { const s = new Set(goal), t = [...goal]; while (t.length) for (const p of back[t.pop()!]) if (!s.has(p)) { s.add(p); t.push(p); } return s; };
    expect(done.size, `it can be finished: got as far as ${story_(all.length - 1)}; has ${[...got].join()}`).toBeGreaterThan(0); expect(out.size, "there is a way out").toBeGreaterThan(0);
    expect(trapped.slice(0, 5), "a block pushed somewhere it can't be put right from").toEqual([]);
    const can = from_(done), leave = from_(out);
    const stuck = all.findIndex((_, i) => !can.has(i)); expect(stuck < 0 ? "" : `can't finish after: ${story_(stuck)}`).toBe("");
    const shut = all.findIndex((_, i) => !leave.has(i)); expect(shut < 0 ? "" : `can't get out after: ${story_(shut)}`).toBe("");
    for (const f of A.finds) expect(got.has(f), `${f} can be found`).toBe(true);
    for (const h of A.hats) expect(got.has(`hat.${h.id}`), h.id).toBe(true);
    for (const a of parts.actors) if (a.talk && !/clonk2|crab\d|prof6|button2|-pup$|^wild-/.test(a.id)) expect(near.has(a.id), `${a.id} can be walked up to`).toBe(true);
    // the goal line always says what to do next, and its needle points at floor
    for (const n of all) { if (!n.flags["quest." + A.id + ".1"] || n.flags[A.goal]) continue; expect(aimNow(MAPS[n.map], n)?.text, `no hint at ${n.map}`).toBeTruthy(); }
  }, 240000);
  it("a chasing flood reaches everywhere, but never faster than a walk", () => {
    for (const h of story.hazards.filter((h) => mine(h.map) && h.kind === "flood")) { const map = new WorldMap(MAPS[h.map]); expect(distances(map, h.sources).size).toBeGreaterThan(50); expect(1 / h.spreadEvery).toBeLessThan(60 / 16); expect(h.wait).toBeGreaterThan(1); }
  });
  it("every fight can be won early on with poor timing on Story, and with good timing on Normal", () => {
    const mineB = Object.values(battles).filter((b) => b.id.startsWith(`gl-adv-${A.id}-`)); expect(mineB.length).toBeGreaterThanOrEqual(8); expect(mineB.length).toBeLessThanOrEqual(12);
    for (const def of mineB.filter((b) => !b.id.endsWith("-late"))) for (const seed of [1, 2, 3, 4, 5, 6]) for (const [grade, diff] of [["none", 0], ["good", 1]] as const) {
      const rng = seeded(seed), s = createBattle(def, skills as unknown as SkillBook, rng); s.spark = { stage: 0, meter: 0, burst: 0, dizzy: false, hero: "rhea" }; setDifficulty(s, diff);
      for (let i = 0; i < 500 && s.phase !== "won" && s.phase !== "lost"; i++) {
        if (s.phase === "ally") { const u = acting(s)!, c = autoChoice(s, skills as unknown as SkillBook, u)!; act(s, skills as unknown as SkillBook, u.id, c.skill, c.target, [grade, grade, grade], rng); }
        else if (s.phase === "foe") { for (const f of foeQueue(s)) { if (s.phase !== "foe") break; foeAct(s, skills as unknown as SkillBook, f.id, "none", rng); } endRound(s, skills as unknown as SkillBook, rng); }
      }
      expect(s.phase, `${def.id} ${grade} seed ${seed} (round ${s.round})`).toBe("won");
    }
  });
});
