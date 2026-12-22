import { describe, expect, it } from "vitest";
import raw from "../../data/godlee/story.json";
import { goalFor, holds, type Flags, type Step, type Story } from "../../src/story/story";
import { MAPS } from "../../src/world/content";
import { WorldMap, blockedBy } from "../../src/world/map";

const story = raw as unknown as Story;
const at = (stage: string, map: string, flags: Flags = {}): [number, number] | null => goalFor(story, { flags: { stage, ...flags }, map });

/** Maps a plain walk through a door leads to (no scenes, no story). */
const doors = (map: string, flags: Flags): string[] => story.steps.filter((s) => s.map === map && holds(s.when, { flags, map }))
  .flatMap((s) => s.do.length === 1 && "goto" in s.do[0] ? [(s.do[0] as Extract<Step, { goto: unknown }>).goto.map] : []);

describe("the goal needle always knows the way", () => {
  it("points at the next job still to do when a stage has several", () => {
    expect(at("g22", "gl-teashop")).toEqual([2, 6]);
    expect(at("g22", "gl-teashop", { glChoreSweep: true })).toEqual([8, 3]);
    expect(at("g22", "gl-teashop", { glChoreSweep: true, glChorePour: true })).toEqual([5, 7]);
    expect(at("g22", "gl-cloudspire", { glChoreLeaves: true })).toEqual([8, 11]);
    expect(at("g8", "gl-puddlebrook", { glFlourAsked: true })).toEqual([16, 16]);
    expect(at("g8", "gl-puddlebrook", { glFlourAsked: true, glFlour: true })).toEqual([20, 7]);
    expect(at("g34", "gl-clanghammer", { glGears: true })).toEqual([26, 18]);
    expect(at("g41", "gl-tidewhistle", { glBallast: true, glTideClock: true })).toEqual([12, 12]);
    expect(at("g52", "gl-emberglen", { glDye: true })).toEqual([6, 3]); expect(at("g52", "gl-emberglen", { glDye: true, emTansy: true })).toEqual([12, 16]); expect(at("g52", "gl-emberglen", { glDye: true, emHorn: true })).toEqual([16, 5]); // Emberglen gives one job at a time (its second audit)
    expect(at("g108", "gl-puddlebrook", { glBertramLit: true })).toEqual([13, 17]);
  });
  it("has a goal at every stage that tells Lee to go somewhere", () => {
    const quiet = new Set(["g13", "g110"]); // packing, straight into the ferry; and after THE END
    for (const [stage, text] of Object.entries(story.objectives)) if (/^g\d+$/.test(stage) && text && !quiet.has(stage)) expect(story.goals?.[stage], `${stage}: ${text}`).toBeTruthy();
  });
  it("shows the way back from anywhere Lee can wander off to", () => {
    const lost: string[] = [];
    for (const [stage, goals] of Object.entries(story.goals ?? {})) {
      const flags: Flags = { stage, glKind: "bugs" }, seen = new Set(Object.keys(goals).map((k) => k.split("?")[0])), todo = [...seen];
      for (const m of todo) for (const to of doors(m, flags)) if (!seen.has(to)) { seen.add(to); todo.push(to); }
      for (const m of seen) if (!goalFor(story, { flags, map: m })) lost.push(`${stage} in ${m}`);
    }
    expect(lost).toEqual([]);
  });
  it("only ever points at places Lee can get next to", () => {
    const bad: string[] = [];
    for (const [stage, goals] of Object.entries(story.goals ?? {})) for (const [key, [x, y]] of Object.entries(goals)) {
      const m = new WorldMap(MAPS[key.split("?")[0]]), free = (a: number, b: number): boolean => !m.boxBlocked(a * 16 + 3, b * 16 + 9, 10, 6);
      if (![[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => free(x + a, y + b))) bad.push(`${stage} ${key} ${x},${y}`);
    }
    expect(bad).toEqual([]);
  });
});

describe("Lee can always get there", () => {
  const near: [number, number][] = [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]];
  /** Everything optional that puts someone or something on the maps: each on its own, and all at once. */
  const extras = ["dock", "kennel", "garden", "tower", "workshop", "hall", "yard"].map((b) => `hq.${b}1`).concat("chair.mayor", "chair.snooze", "chair.brakk", "chair.marisol", "chair.clatter", "chair.panic", "glSkyeHome", "glKadeWith");
  const lands: { map: string; x: number; y: number; from: string; step?: Story["steps"][number] }[] = [];
  const find = (o: unknown, from: string, step?: Story["steps"][number]): void => {
    // a landing on a ride's first tile is a seat in the cart, not a place to stand: the ride takes him on from there
    if (Array.isArray(o)) return o.forEach((v, i) => { const g = v?.goto, r = g && o.slice(i, i + 4).find((n) => n?.ride)?.ride; if (g && o[i + 1]?.hop?.fly) return; if (r?.path?.[0]?.[0] !== g?.x || r?.path?.[0]?.[1] !== g?.y || !r) find(v, from, step); }); // nor is one he flies straight on from
    if (!o || typeof o !== "object") return;
    const g = (o as { goto?: { map: string; x: number; y: number } }).goto; if (g) lands.push({ ...g, from, step });
    Object.values(o).forEach((v) => find(v, from, step));
  };
  for (const [n, s] of Object.entries(story.scripts)) find(s, n);
  for (const s of story.steps) find(s.do, `${s.map} ${s.at}`, s.do.length === 1 && "goto" in s.do[0] ? s : undefined);
  for (const a of story.actors) find(a.talk, a.id);
  const maps = Object.fromEntries([...new Set(lands.map((l) => l.map))].map((id) => [id, new WorldMap(MAPS[id])]));
  const solid = (id: string, x: number, y: number): boolean => maps[id].boxBlocked(x * 16 + 3, y * 16 + 9, 10, 6);
  const people = (id: string, flags: Flags) => story.actors.filter((a) => a.map === id && !a.pickup && holds(a.when, { flags, map: id }));

  it("never lands inside a wall, a pond or a crate", () => {
    expect(lands.filter((l) => solid(l.map, l.x, l.y)).map((l) => `${l.map} ${l.x},${l.y} from ${l.from}`)).toEqual([]);
  });
  it("never steps through a door onto somebody", () => {
    const on = new Set<string>();
    for (const stage of Object.keys(story.goals ?? {})) for (const l of lands) if (l.step && holds(l.step.when, { flags: { stage }, map: l.step.map }))
      for (const a of people(l.map, { stage, ...Object.fromEntries(extras.map((e) => [e, true])) })) if (a.x === l.x && a.y === l.y) on.add(`${a.id} at ${l.map} ${l.x},${l.y}, from ${l.from}, ${stage}`);
    expect([...on]).toEqual([]);
  });
  it("can walk to the goal from every way in, whatever has been built and whoever has joined", () => {
    const shut = new Set<string>();
    for (const stage of Object.keys(story.goals ?? {})) for (const some of [[], ...extras.map((e) => [e]), extras]) {
      const flags: Flags = { stage, ...Object.fromEntries(some.map((e) => [e, true])) };
      for (const id of new Set(Object.keys(story.goals![stage]).map((k) => k.split("?")[0]))) {
        const g = goalFor(story, { flags, map: id }), who = new Set(people(id, flags).map((a) => `${a.x},${a.y}`)); if (!g || !maps[id]) continue;
        const seen = new Set([g.join()]), todo = [g]; // outwards from the goal, once, then every way in must be among the tiles found
        for (const [a, b] of todo) for (const [dx, dy] of near) { const x = a + dx, y = b + dy, k = `${x},${y}`; if (!seen.has(k) && x >= 0 && y >= 0 && !solid(id, x, y) && !who.has(k)) { seen.add(k); todo.push([x, y]); } }
        for (const l of lands) if (l.map === id && !seen.has(`${l.x},${l.y}`) && !who.has(`${l.x},${l.y}`)) shut.add(`${stage} ${id}: goal ${g} from ${l.x},${l.y} (${l.from}) with ${some.length > 1 ? "everything" : some[0] ?? "nothing"}`);
      }
    }
    expect([...shut]).toEqual([]);
  });
  it("can walk out of somebody he is standing in, but not into them", () => {
    const orla = [{ x: 5, y: 5 }], [x, y] = [5 * 16 + 3, 5 * 16 + 9];
    expect(blockedBy(orla, x, y - 1, x, y)).toBe(false);
    expect(blockedBy(orla, x, y + 5, x, y + 6)).toBe(true);
    expect(blockedBy([{ x: 5, y: 5, pickup: true }], x, y + 5, x, y + 6)).toBe(false);
  });
});
