// God Lee's adventure places (tools/godlee/adventures.py): played out in the data, every order of doing things. From each
// thing Lee could have done and each place he could be standing, he can still finish and he can still walk out. Uses the
// game's own collision, conditions and scripts; only the pictures and the fights (which can be tried again) are left out.
import { describe, expect, it } from "vitest";
import { StoryRunner, holds, type Cond, type Flags, type Actor, type Hazard, type Step, type StepTrigger, type Story, type StoryHost, type Value, type Zone } from "../../src/story/story";
import { aimNow, distances, placed, pushTo, resetPlace, slideFrom, slideTo, slippery, statesOn } from "../../src/world/adventure";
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

// ---- one map at a time: what can happen on it depends only on the flags that map ever asks about, so each combination of those
// is worked out once and remembered. (Trying every order of doing things meets the same few hundred over and over.)
/** Every flag some condition looks at, following the scripts it runs. */
function asked(x: unknown, out = new Set<string>(), ran = new Set<string>()): Set<string> {
  if (Array.isArray(x)) x.forEach((v) => asked(v, out, ran));
  else if (x && typeof x === "object") for (const [k, v] of Object.entries(x)) {
    if ((k === "when" || k === "if") && v) { const c = v as Cond; if (c.stage !== undefined || c.stagePrefix !== undefined) out.add("stage"); for (const f of [c.flag, c.not].flat()) if (f) out.add(f); for (const o of [c.eq, c.atLeast, c.below]) for (const f of Object.keys(o ?? {})) out.add(f); }
    if (k === "run" && typeof v === "string" && !ran.has(v)) { ran.add(v); asked(story.scripts[v], out, ran); }
    asked(v, out, ran);
  }
  return out;
}
interface Place { slip: Set<string>; map: WorldMap; actors: Actor[]; steps: Map<string, StepTrigger[]>; zones: Zone[]; hazards: Hazard[]; asks: string[] }
const places: Record<string, Place> = {};
const place = (id: string): Place => places[id] ??= (() => {
  const mine = <T extends { map: string }>(l: T[]): T[] => l.filter((t) => t.map === id), actors = mine(story.actors), steps = new Map<string, StepTrigger[]>(), zones = mine(story.zones), hazards = mine(story.hazards);
  for (const s of mine(story.steps)) { const k = key(...s.at); steps.set(k, [...(steps.get(k) ?? []), s]); }
  const asks = asked([actors, mine(story.steps), zones, hazards, MAPS[id].states, MAPS[id].aims]); for (const a of actors) { asks.add(`at.${a.id}`); if (a.push) asks.add(`set.${a.id}`); }
  const movers = new Set<string>(); for (const m of JSON.stringify([actors, zones]).matchAll(/"with":"([^"]+)"/g)) movers.add(m[1]); for (const a of actors) if (!a.push && !movers.has(a.id)) asks.delete(`at.${a.id}`);
  return { slip: slippery(MAPS[id]), map: new WorldMap(MAPS[id]), actors, steps, zones, hazards, asks: [...asks].sort() };
})();

type Writes = Record<string, Value | undefined>;
interface Next { map: string; x: number; y: number; set: Writes; why: string }
/** Runs a script with these answers to its questions, noting every flag it writes; asked: it wanted one more answer, out of so many. */
function run(steps: Step[], from: Now, answers: number[]): { to: Omit<Next, "why">; asked: number } {
  const set: Writes = {}, flags = new Proxy({ ...from.flags }, { set: (t, k: string, v) => { set[k] = v; t[k] = v; return true; }, deleteProperty: (t, k: string) => { set[k] = undefined; return delete t[k]; } });
  const to = { map: from.map, x: from.x, y: from.y, set }; let more = -1, i = 0;
  const host: StoryHost = {
    where: () => ({ flags, map: to.map }), line: (_w, _n, _t, done) => done(),
    choose: (_p, o, done) => { if (i < answers.length) done(answers[i++]); else more = o.length; },
    fade: (_c, done) => done(), goto: (map, x, y, _f, done) => { to.map = map; to.x = x; to.y = y; resetPlace(MAPS[map], story.actors, flags); done(); },
    hop: (x, y, _r, done) => { to.x = x; to.y = y; done(); }, battle: (_id, done) => done(), follow: () => {}, toast: () => {}, changed: () => {}, end: () => {}, pay: () => true, openPage: () => {},
  };
  new StoryRunner(story, host).run(steps); return { to, asked: more };
}
const remembered = new Map<Step[], { asks: string[]; was: Map<string, Omit<Next, "why">[]> }>(), pushers = story.actors.filter((a) => a.push).map((a) => `set.${a.id}`);
/** Everything a script could do, one result for each way of answering. Remembered by the flags it asks about. */
function outcomes(steps: Step[], from: Now): Omit<Next, "why">[] {
  let m = remembered.get(steps); if (!m) { m = { asks: [...asked(steps), ...(JSON.stringify(steps).includes('"goto"') ? pushers : [])], was: new Map() }; remembered.set(steps, m); }
  const k = `${from.flags.stage}|` + m.asks.map((f) => String(from.flags[f] ?? "")).join("|"); let was = m.was.get(k);
  if (!was) {
    was = []; const todo: number[][] = [[]], me: Now = { ...from, x: -1, y: -1 }; // -1: wherever he was
    while (todo.length) { const a = todo.pop()!, r = run(steps, me, a); if (r.asked >= 0) for (let i = 0; i < r.asked; i++) todo.push([...a, i]); else was.push(r.to); }
    m.was.set(k, was);
  }
  return was.map((r) => ({ ...r, x: r.x < 0 ? from.x : r.x, y: r.y < 0 ? from.y : r.y }));
}

interface Local { solid: Uint8Array; here: Actor[]; at: Map<number, Spot> }
/** A stretch of floor he can walk about on: low names it; next is everything that could happen from there; near, who he can talk to. */
interface Spot { low: number; next: Next[]; near: string[]; size: number }
const locals = new Map<string, Local>();
const localKey = (n: Now): string => n.map + "|" + place(n.map).asks.map((f) => String(n.flags[f] || "")).join("|");
function local(n: Now): Local {
  const k = localKey(n); let l = locals.get(k); if (l) return l;
  const p = place(n.map), W = p.map.width; p.map.apply(statesOn(MAPS[n.map], n));
  const solid = new Uint8Array(W * p.map.height), here = p.actors.filter((a) => holds(a.when, n)).map((a) => placed(a, n.flags));
  for (let y = 0; y < p.map.height; y++) for (let x = 0; x < W; x++) if (p.map.solidAt(x, y)) solid[y * W + x] = 1;
  for (const a of here) if (!a.pickup) solid[a.y * W + a.x] ||= 2;
  l = { solid, here, at: new Map() }; locals.set(k, l); return l;
}
/** If the water has come up under him (or a crate is back where he stands), the game moves him to the nearest free tile. */
function settle(n: Now): Now {
  const l = local(n), m = place(n.map).map, W = m.width; if (!l.solid[n.y * W + n.x]) return n;
  let best: [number, number] | null = null, bd = 1e9; for (let y = 0; y < m.height; y++) for (let x = 0; x < W; x++) { const d = Math.hypot(x - n.x, y - n.y); if (d < bd && m.kindAt(x, y) !== "exit" && !l.solid[y * W + x]) { bd = d; best = [x, y]; } }
  return best ? { ...n, x: best[0], y: best[1] } : n;
}
const oneWay = new Set<string>();
const DIRS = [[0, 1], [0, -1], [1, 0], [-1, 0]] as const;
/** Everywhere he can walk from here without anything happening, and everything that could happen next. */
function spot(n: Now): Spot {
  const l = local(n), p = place(n.map), W = p.map.width, H = p.map.height, me0 = n.y * W + n.x, known = l.at.get(me0); if (known) return known;
  p.map.apply(statesOn(MAPS[n.map], n)); const into = new Map<number, number[]>(), icy = (x: number, y: number): boolean => p.map.kindAt(x, y) === "ice", full = (x: number, y: number): boolean => !!l.solid[y * W + x]; let ice = false;
  const seen = new Uint8Array(W * H), todo = [me0], next: Next[] = [], quiet: number[] = [], links: [number, number][] = []; let low = 1e9, size = 0;
  const changes = (r: Omit<Next, "why">, x: number, y: number): boolean => r.map !== n.map || r.x !== x || r.y !== y || Object.entries(r.set).some(([f, v]) => (n.flags[f] || undefined) !== (v || undefined));
  const could = (steps: Step[], x: number, y: number, why: string, over?: Flags): boolean => { let any = false; for (const r of outcomes(steps, { ...n, x, y, flags: over ? { ...n.flags, ...over } : n.flags })) { if (over) r.set = { ...over, ...r.set }; if (changes(r, x, y)) { any = true; next.push({ ...r, why }); } } return any; };
  while (todo.length) {
    const t = todo.pop()!, x = t % W, y = (t / W) | 0; if (seen[t] || (l.solid[t] && t !== me0)) continue; seen[t] = 1; size++;
    const st = t === me0 ? undefined : p.steps.get(key(x, y))?.find((s) => holds(s.when, n)); let went = !!st && could(st.do, x, y, `step ${key(x, y)}`);
    if (!went) for (const z of p.zones) if (x >= z.area[0] && y >= z.area[1] && x <= z.area[2] && y <= z.area[3] && holds(z.when, n) && could(z.do, x, y, `zone ${z.area}`)) went = true;
    if (went) continue;
    quiet.push(t); if (t < low) low = t;
    for (const [dx, dy] of DIRS) {
      if (!p.slip.size) { // tiles of ice (and none of the slippery ground below)
        const slides = icy(x, y) || icy(x + dx, y + dy), to = slides ? slideTo(p.map, full, x, y, dx, dy) : [x + dx, y + dy], u = to[1] * W + to[0]; ice ||= slides;
        if (to[0] < 0 || to[1] < 0 || to[0] >= W || to[1] >= H || u === t) continue; todo.push(u); if (!into.get(u)?.push(t)) into.set(u, [t]); continue;
      }
      let a = x + dx, b = y + dy; if (a < 0 || b < 0 || a >= W || b >= H || l.solid[b * W + a]) continue;
      if (p.slip.size) [a, b] = slideFrom(p.slip, (q, r) => q >= 0 && r >= 0 && q < W && r < H && !l.solid[r * W + q], (q, r) => ["exit", "door"].includes(p.map.kindAt(q, r) ?? "") || !!p.steps.get(key(q, r))?.some((s) => holds(s.when, n)), a, b, dx, dy);
      if (p.slip.size) links.push([t, b * W + a]); todo.push(b * W + a);
    }
  }
  if (p.slip.size) { // on ice the way there isn't always the way back: wherever he can slide to, he must be able to get back to where he was
    const back = new Map<number, number[]>(); for (const [a, b] of links) back.set(b, [...(back.get(b) ?? []), a]); const home = new Set([me0]), q = [me0]; while (q.length) for (const a of back.get(q.pop()!) ?? []) if (!home.has(a)) { home.add(a); q.push(a); }
    for (const t of quiet) if (!home.has(t)) oneWay.add(`${n.map} ${t % W},${(t / W) | 0}`);
  }
  // sliding is one way: this spot is only the tiles he can get back here from; anywhere else he slides to is a spot of its own
  let home = quiet; if (ice) { const back = new Set([me0]), q = [me0], still = new Set(quiet); while (q.length) for (const u of into.get(q.pop()!) ?? []) if (still.has(u) && !back.has(u)) { back.add(u); q.push(u); }
    home = quiet.filter((t) => back.has(t)); low = Math.min(me0, ...home); for (const t of quiet) if (!back.has(t)) next.push({ map: n.map, x: t % W, y: (t / W) | 0, set: {}, why: `slide ${t % W},${(t / W) | 0}` }); }
  const near: string[] = [];
  for (const h of p.hazards) if (h.fail && holds(h.when, n)) could(h.fail, n.x, n.y, "caught by the water");
  for (const a of l.here) {
    const by = DIRS.map(([dx, dy]) => [a.x + dx, a.y + dy, -dx, -dy]).filter(([x, y]) => x >= 0 && y >= 0 && x < W && y < H && seen[y * W + x]); if (!by.length) continue;
    near.push(a.id); if (a.talk) could(a.talk, by[0][0], by[0][1], a.id);
    if (a.push && !n.flags[`set.${a.id}`]) for (const [x, y, dx, dy] of by) {
      p.map.apply(statesOn(MAPS[n.map], n)); const to = pushTo(p.map, (q, r) => l.here.some((b) => b.id !== a.id && b.x === q && b.y === r), a.x, a.y, dx, dy);
      const alone = icy(a.x + dx, a.y + dy); if (to) could(a.push, alone ? x : x + dx, alone ? y : y + dy, `push ${a.id} ${dx},${dy}`, { [`at.${a.id}`]: to.join() });
    }
  }
  const out: Spot = { low: low === 1e9 ? me0 : low, next, near, size }; for (const t of home) l.at.set(t, out); l.at.set(me0, out); return out;
}

/** Everything he can do on a map that only matters while he is there (shoving a crate about, turning the wheel, losing a plank),
 *  worked out once for each way the rest can be. leads: what it can all lead to; ends: for each corner of it he could work himself
 *  into and not get back from, which of those are still open to him (so he must be able to finish from one of them). */
interface Room { leads: Next[]; ends: { open: number[]; how: string }[]; plan: Plan }
interface Node { n: Now; to: number[]; leads: number[]; from: number; why: string; /** where he is if he saves here and loads: what is put right on the way in is put right round him */ loaded: number }
interface Plan { ids: Map<string, number>; nodes: Node[]; leads: Next[]; leadIds: Map<string, number>; near: Set<string>; got: Set<string>; nohint: string[] }
/** What is put right each time he comes in: pushed things, fallen planks. */
const mended = (m: string): string[] => [...(MAPS[m].resets ?? []), ...place(m).actors.filter((a) => a.push).map((a) => `at.${a.id}`)];
const plans = new Map<string, Plan>(), rooms = new Map<string, Room>();
function room(n0: Now, mild: (f: string) => boolean, care: Set<string>): Room {
  const asks = place(n0.map).asks, name = (m: Now): string => `${localKey(m)}|${spot(m).low}`, k0 = name(n0), known = rooms.get(k0); if (known) return known;
  const steady = n0.map + "|" + asks.filter((f) => !mild(f)).map((f) => String(n0.flags[f] || "")).join("|"), loose = asks.filter((f) => mild(f) && care.has(f));
  let P = plans.get(steady); if (!P) { P = { ids: new Map(), nodes: [], leads: [], leadIds: new Map(), near: new Set(), got: new Set(), nohint: [] }; plans.set(steady, P); }
  const { ids, nodes, leads, leadIds, near, got, nohint } = P, add = (m: Now, from: number, why: string): number => { const k = name(m); let j = ids.get(k); if (j === undefined) { j = nodes.length; ids.set(k, j); nodes.push({ n: m, to: [], leads: [], from, why, loaded: -1 }); } return j; };
  const first = nodes.length, root = add(n0, -1, "");
  for (let i = first; i < nodes.length; i++) {
    if (nodes.length > 60000) throw new Error(`${n0.map}: too many ways to push things about; make the space smaller`);
    const me = nodes[i], s = spot(me.n), tos = new Set<number>(), outs = new Set<number>(); for (const a of s.near) near.add(a);
    if (nohint.length < 3 && !aimNow(MAPS[n0.map], me.n)?.text) nohint.push(`${n0.map} ${me.n.x},${me.n.y}`);
    for (const t of s.next) {
      for (const f of Object.keys(t.set)) if (t.set[f]) got.add(f);
      const set = Object.entries(t.set).filter(([f]) => care.has(f)); // finds and friends are noted, and left where they are: one still lying there can only be more in the way
      if (t.map === n0.map && set.every(([f, v]) => mild(f) || (me.n.flags[f] || undefined) === (v || undefined))) {
        const flags = { ...me.n.flags }; for (const [f, v] of set) if (v === undefined) delete flags[f]; else flags[f] = v;
        const j = add(settle({ map: t.map, x: t.x, y: t.y, flags }), i, t.why); if (j !== i) tos.add(j);
      } else {
        const all: Writes = {}; for (const f of loose) all[f] = me.n.flags[f]; for (const [f, v] of set) all[f] = v; if (t.map !== n0.map) for (const f of mended(n0.map)) if (!(f.startsWith("at.") && all[f.replace("at.", "set.")] === true)) delete all[f]; // put right when he comes back
        const k = `${t.map},${t.x},${t.y},${Object.keys(all).sort().map((f) => `${f}=${all[f] ?? ""}`).join()}`; let j = leadIds.get(k); if (j === undefined) { j = leads.length; leadIds.set(k, j); leads.push({ ...t, set: all }); } outs.add(j);
      }
    }
    me.to = [...tos]; me.leads = [...outs];
  }
  // the corners he can't come back from: groups of situations that lead only to one another (Tarjan's way of finding them)
  const num = new Int32Array(nodes.length).fill(-1), low = new Int32Array(nodes.length), group = new Int32Array(nodes.length).fill(-1), stack: number[] = [], ends: Room["ends"] = [], open = new Set<number>(), work: [number, number][] = [[root, 0]], loads: number[] = []; let count = 0, groups = 0;
  while (work.length || loads.length) { // loading is somewhere he can end up, but never counts as a way out of trouble
    if (!work.length) { const v = loads.pop()!; if (num[v] < 0) work.push([v, 0]); continue; }
    const w = work[work.length - 1], v = w[0], to = nodes[v].to; if (num[v] < 0) { num[v] = low[v] = count++; stack.push(v); for (const l of nodes[v].leads) open.add(l); if (nodes[v].loaded >= 0) loads.push(nodes[v].loaded); }
    if (w[1] < to.length) { const u = to[w[1]++]; if (num[u] < 0) work.push([u, 0]); else if (group[u] < 0) low[v] = Math.min(low[v], num[u]); continue; }
    work.pop(); if (work.length) { const u = work[work.length - 1][0]; low[u] = Math.min(low[u], low[v]); }
    if (low[v] !== num[v]) continue;
    const mine: number[] = []; let u: number; do { u = stack.pop()!; group[u] = groups; mine.push(u); } while (u !== v);
    if (mine.every((q) => nodes[q].to.every((t) => group[t] === groups))) { const how: string[] = []; let q = Math.min(...mine.slice(0, 5000)); for (; q >= 0 && nodes[q].why; q = nodes[q].from) how.unshift(nodes[q].why); ends.push({ open: [...new Set(mine.flatMap((q) => nodes[q].leads))], how: how.slice(-12).join(" > ") }); }
    groups++;
  }
  const at = new Map([...open].map((l, i) => [l, i])), out: Room = { leads: [...open].map((l) => leads[l]), ends: ends.map((e) => ({ open: e.open.map((l) => at.get(l)!), how: e.how })), plan: P }; rooms.set(k0, out); return out;
}

const only = (globalThis as unknown as { process?: { env: Record<string, string | undefined> } }).process?.env.ADV; // ADV=gurgle npx vitest run tests/unit/adventures.test.ts tries just that place
describe.each(ADVENTURES.filter((a) => !only || a.id === only).map((a) => [a.name, a] as const))("%s", (_n, A) => {
  const mine = (m: string) => A.maps.includes(m), parts = { actors: story.actors.filter((a) => mine(a.map)), steps: story.steps.filter((s) => mine(s.map)), zones: story.zones.filter((z) => mine(z.map)), states: A.maps.map((m) => MAPS[m].states) };
  const ways = story.steps.filter((s) => !mine(s.map) && JSON.stringify(s.do).match(new RegExp(`"map":"(${A.maps.join("|")})"`)));
  const near = new Set<string>(); // everyone he has been able to walk up to, early or late in the story
  it("is painted, has its own music, and is big enough to be an adventure", () => {
    for (const m of [...A.maps, ...A.rooms]) { expect((painted as Record<string, unknown>)[m], m).toBeTruthy(); expect(TRACKS[placeTheme(m)!], m).toBeTruthy(); }
    expect(A.maps.reduce((n, m) => n + MAPS[m].rows.length * MAPS[m].rows[0].length, 0) / 144).toBeGreaterThanOrEqual(25);
    for (const h of A.hats) expect(HATS.some((x) => x.id === h.id)).toBe(true); expect(ways.length).toBeGreaterThan(0);
  });
  it("is shut until the story gets there", () => { for (const w of A.opens ? ways : []) for (const stage of [`g${Number(A.opens!.slice(1)) - 1}`, "g21"]) for (const r of outcomes(w.do, { map: w.map, x: w.at[0], y: w.at[1], flags: { ...A.first, stage } })) expect(mine(r.map), `open at ${stage}`).toBe(false); });
  it.each([["the day it opens", A.first], ["years later, with a lighthouse of his own", { ...A.first, stage: "g110", glStar: true, glKind: true, "chair.nan": true }]] as [string, Flags][])("can be finished, and can never trap him, whatever he does (%s)", async (_w, first) => {
    const inStates = asked(parts.states), quiet = new Set(A.quiet), care = new Set<string>();
    for (const m of A.maps) for (const f of place(m).asks) if (!quiet.has(f) && (!/^(found|hat)\./.test(f) || inStates.has(f))) care.add(f);
    const keys = [...care].sort(), resets = new Map<string, string>(); // what is put right each time he comes in only matters while he is there
    for (const m of A.maps) for (const f of mended(m)) resets.set(f, m);
    care.add(A.goal); for (const f of [...resets.keys(), A.level]) care.add(f);
    const mild = (f: string): boolean => resets.has(f) || f === A.level || !care.has(f);
    const ids = new Map<string, number>(), all: Now[] = [], next: number[][] = [], ends: { open: number[]; how: string }[][] = [], out = new Set<number>(), done = new Set<number>(), got = new Set<string>(), why: string[] = [], from: number[] = [], hints: string[] = []; rooms.clear(); plans.clear(); oneWay.clear();
    const id = (n0: Now, w: string, p: number): number => {
      const n = settle(n0), k = `${n.map}|${spot(n).low}|${keys.map((f) => (resets.has(f) && (resets.get(f) !== n.map || (f.startsWith("at.") && n.flags[f.replace("at.", "set.")])) ? "" : String(n.flags[f] || ""))).join("|")}`;
      let i = ids.get(k); if (i === undefined) { i = all.length; ids.set(k, i); all.push(n); why.push(w); from.push(p); } return i;
    };
    const way = ways[0], start = outcomes(way.do, { map: way.map, x: way.at[0], y: way.at[1], flags: first })[0]; id({ ...start, flags: { ...first, ...start.set } as Flags }, "in", -1);
    const OUT = -1; // out of the place altogether, by one of its ways out
    for (let i = 0; i < all.length && i < 60000; i++) {
      if (i % 200 === 0) await new Promise((r) => setTimeout(r)); // lets the test runner hear from us: a minute of silence counts as an error
      const n = all[i], r = room(n, mild, care); if (n.flags[A.goal]) done.add(i);
      if (r.plan.nodes.length) { for (const a of r.plan.near) near.add(a); for (const f of r.plan.got) got.add(f); } // the finds and the friends are picked up whenever he likes: noted, not waited for
      const js = r.leads.map((t) => { if (!mine(t.map)) { out.add(i); return OUT; } const flags = { ...n.flags }; for (const [f, v] of Object.entries(t.set)) if (!care.has(f)) continue; else if (v === undefined) delete flags[f]; else flags[f] = v; return id({ map: t.map, x: t.x, y: t.y, flags }, t.why, i); });
      next[i] = [...new Set(js.filter((j) => j !== OUT && j !== i))]; ends[i] = r.ends.map((e) => ({ open: e.open.map((q) => js[q]), how: e.how }));
      if (n.flags[`quest.${A.id}.1`] && !n.flags[A.goal]) hints.push(...r.plan.nohint);
    }
    const spread = keys.map((f) => [f, new Set(all.map((n) => String(n.flags[f] || ""))).size] as const).filter(([, c]) => c > 1).map(([f, c]) => `${f}:${c}`).join(" ");
    console.log(`${A.name}: ${[...plans.values()].reduce((q, p) => q + p.nodes.length, 0)} situations inside its rooms, ${all.length} of the whole place`);
    expect(all.length, `too many ways to play it: name more quiet flags. ${spread}`).toBeLessThan(60000);
    const story_ = (i: number): string => { const p: string[] = []; for (let k = i; k >= 0; k = from[k]) p.unshift(`${why[k]} @${all[k].map.slice(6)}`); return p.slice(-20).join(" > ") + ` (Lee at ${all[i].x},${all[i].y}; ${A.level} ${all[i].flags[A.level] ?? 0})`; };
    const back: number[][] = all.map(() => []); next.forEach((js, i) => js.forEach((j) => back[j].push(i)));
    const from_ = (goal: Set<number>): Set<number> => { const s = new Set(goal), t = [...goal]; while (t.length) for (const p of back[t.pop()!]) if (!s.has(p)) { s.add(p); t.push(p); } return s; };
    expect(done.size, `it can be finished: got as far as ${story_(all.length - 1)}; has ${[...got].join()}`).toBeGreaterThan(0); expect(out.size, "there is a way out").toBeGreaterThan(0);
    // from every corner of every room he must still be able to finish, and to walk out
    const can = from_(done), leave = from_(out), trapped = (good: Set<number>, isOut: boolean): string => {
      for (let i = 0; i < all.length; i++) { if (!isOut && done.has(i)) continue; for (const e of ends[i]) if (!e.open.some((j) => (j === OUT ? isOut || good.has(i) : good.has(j)))) return `${story_(i)}${e.how ? `, then ${e.how}` : ""}`; }
      return "";
    };
    expect(trapped(can, false), "he can't finish after this").toBe(""); expect(trapped(leave, true), "he can't get out after this").toBe("");
    expect([...oneWay].slice(0, 5), "he can slide to here, and never get back").toEqual([]);
    for (const f of A.finds) expect(got.has(f), `${f} can be found`).toBe(true);
    for (const h of A.hats) expect(got.has(`hat.${h.id}`), h.id).toBe(true);
    const never = parts.actors.filter((a) => a.talk && !near.has(a.id) && !(A.apart ?? []).includes(a.id)).map((a) => a.id); if (_w.startsWith("years")) expect(never, "can't be walked up to").toEqual([]);
    expect([...new Set(hints)].slice(0, 5), "no goal line here").toEqual([]); // the goal line always says what to do next
  }, 120000);
  it("a chasing flood reaches everywhere, slower than a run but not than a stroll", () => {
    for (const h of story.hazards.filter((h) => mine(h.map) && h.kind === "flood")) { const map = new WorldMap(MAPS[h.map]); expect(distances(map, h.sources).size).toBeGreaterThan(50); expect(1 / h.spreadEvery).toBeLessThan((104 / 16) * 0.85); expect(h.wait).toBeGreaterThan(2); }
  });
  it("every fight can be won early on with poor timing on Story, and with good timing on Normal", () => {
    const mineB = Object.values(battles).filter((b) => b.id.startsWith(`gl-adv-${A.id}-`)); expect(mineB.length).toBeGreaterThanOrEqual(8); expect(mineB.length).toBeLessThanOrEqual(12);
    for (const def of mineB.filter((b) => !b.id.endsWith("-late"))) for (const seed of [1, 2, 3, 4, 5, 6]) for (const [grade, diff] of [["none", 0], ["good", 1]] as const) {
      const rng = seeded(seed), s = createBattle(def, skills as unknown as SkillBook, rng, A.opens ? { rhea: 6 } : {}); s.spark = { stage: 0, meter: 0, burst: 0, dizzy: false, hero: "rhea" }; setDifficulty(s, diff);
      for (let i = 0; i < 500 && s.phase !== "won" && s.phase !== "lost"; i++) {
        if (s.phase === "ally") { const u = acting(s)!, c = autoChoice(s, skills as unknown as SkillBook, u)!; act(s, skills as unknown as SkillBook, u.id, c.skill, c.target, [grade, grade, grade], rng); }
        else if (s.phase === "foe") { for (const f of foeQueue(s)) { if (s.phase !== "foe") break; foeAct(s, skills as unknown as SkillBook, f.id, "none", rng); } endRound(s, skills as unknown as SkillBook, rng); }
      }
      expect(s.phase, `${def.id} ${grade} seed ${seed} (round ${s.round})`).toBe("won");
    }
  });
});

describe("the Groaning Countess asks for some thinking", () => {
  /** The fewest times she has to be leaned to walk from one tile to beside each of the others in turn. */
  const turns = (id: string, from: [number, number], lean: number, wheels: Record<string, number[]>, stops: { to: [number, number]; then?: string }[], had: Flags): number => {
    const f = MAPS[id], flags: Flags = { stage: "g41", ...had }; let cost = new Map<string, number>([[`${from},${lean}`, 0]]);
    const all = story.actors.filter((a) => a.map === id && wheels[a.id]);
    for (const stop of stops) {
      const maps = [0, 1, 2].map((l) => { const m = new WorldMap(f); m.apply(statesOn(f, { map: id, flags: { ...flags, "gc.lean": l } })); return m; });
      const best = new Map(cost); let ring = [...cost.keys()];
      for (let again = true; again;) { // until nothing gets any cheaper
        again = false; const next: string[] = [];
        for (const k of ring) {
          const c = best.get(k)!, [x, y, l] = k.split(",").map(Number), go = (n: string, d: number): void => { if (d < (best.get(n) ?? 99)) { best.set(n, d); next.push(n); again = true; } };
          for (const [dx, dy] of [[0, 1], [1, 0], [0, -1], [-1, 0]]) if (!maps[l].solidAt(x + dx, y + dy)) go(`${x + dx},${y + dy},${l}`, c);
          for (const a of all) if (Math.abs(a.x - x) + Math.abs(a.y - y) === 1) for (const n of wheels[a.id]) if (n !== l) go(`${x},${y},${n}`, c + 1);
        }
        ring = next;
      }
      cost = new Map([...best].filter(([k]) => { const [x, y] = k.split(",").map(Number); return Math.abs(x - stop.to[0]) + Math.abs(y - stop.to[1]) <= 1; }));
      expect(cost.size, `${stop.to} can be reached`).toBeGreaterThan(0); if (stop.then) flags[stop.then] = true;
    }
    return Math.min(...cost.values());
  };
  it("the deck takes two turns of the right capstans", () => {
    const caps = Object.fromEntries([2, 3, 4, 5].map((n) => [`countess-cap${n}`, [0, 2]])); expect(turns("gl-gc-deck", [21, 19], 2, caps, [{ to: [37, 7] }], { "quest.countess.1": true })).toBe(2);
  });
  it("the garden takes two different leans, however he comes in", () => {
    const wheels = { "countess-ball1": [0, 1, 2], "countess-ball2": [0, 1, 2] }, stops = [{ to: [37, 18] as [number, number], then: "countess.hook" }, { to: [12, 21] as [number, number], then: "countess.untied" }, { to: [2, 16] as [number, number] }];
    for (const l of [0, 2]) expect(turns("gl-gc-garden", [20, 26], l, wheels, stops, { "quest.countess.1": true }), `leaning ${l}`).toBe(2);
  });
});

describe("secrets that must be earned", () => {
  // where he could walk with everything else in the place done, but not this
  it.each([["the kettle's hat", "gl-uk-frost", [5, 2], [30, 2], "set.kettle-hotstone", ["kettle.heat", "kettle.cool", "kettle.fall", "kettle.s4", "kettle.quarrel"]]] as [string, string, [number, number], [number, number], string, string[]][])("%s can't be reached any other way", (_n, id, from, prize, needs, done) => {
    const reach = (extra: string[]): boolean => {
      const flags = Object.fromEntries([...done, ...extra].map((f) => [f, true])), m = new WorldMap(MAPS[id]); m.apply(statesOn(MAPS[id], { flags, map: id }));
      const seen = new Set<string>(), todo = [from]; while (todo.length) { const [x, y] = todo.pop()!; if (seen.has(key(x, y)) || m.solidAt(x, y)) continue; seen.add(key(x, y)); todo.push([x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]); }
      return [[0, 1], [0, -1], [1, 0], [-1, 0]].some(([a, b]) => seen.has(key(prize[0] + a, prize[1] + b)));
    };
    expect(reach([])).toBe(false); expect(reach([needs])).toBe(true);
  });
});

describe("the kit's own steps", () => {
  it("no picture runs off the edge of its sheet", async () => { // a ship once lost her stern this way
    const { readFileSync } = await import("node:fs" as string) as { readFileSync: (f: string) => { toString(e: string, a: number, b: number): string; readUIntLE(at: number, n: number): number } };
    for (const [id, m] of Object.entries(painted as unknown as Record<string, { dir: string; sheet?: string; fronts?: { r: number[] }[] }>)) {
      if (!m.sheet || !Array.isArray(m.fronts)) continue;
      const b = readFileSync(`public-godlee/painted/${m.dir}${m.sheet}`); if (b.toString("latin1", 12, 16) !== "VP8X") continue;
      const w = 1 + b.readUIntLE(24, 3), h = 1 + b.readUIntLE(27, 3); for (const { r } of m.fronts) { expect(r[0] + r[2], id).toBeLessThanOrEqual(w); expect(r[1] + r[3], id).toBeLessThanOrEqual(h); }
    }
  });
  it("Lee slides over ice until something stops him, it ends, or there's a way out", () => {
    const ice = slippery({ slippery: [[2, 0, 8, 0]] } as never), all = () => true, no = () => false;
    expect(slideFrom(ice, all, no, 2, 0, 1, 0)).toEqual([9, 0]); expect(slideFrom(ice, (x) => x < 6, no, 2, 0, 1, 0)).toEqual([5, 0]);
    expect(slideFrom(ice, all, (x) => x === 4, 2, 0, 1, 0)).toEqual([4, 0]); expect(slideFrom(ice, all, no, 9, 0, 1, 0)).toEqual([9, 0]); expect(slideFrom(ice, all, no, 5, 0, 0, 1)).toEqual([5, 1]);
  });
});
