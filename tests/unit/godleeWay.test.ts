import { describe, expect, it } from "vitest";
import raw from "../../data/godlee/story.json";
import { goalFor, holds, type Flags, type Step, type Story } from "../../src/story/story";
import { MAPS } from "../../src/world/content";
import { WorldMap } from "../../src/world/map";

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
    expect(at("g52", "gl-emberglen", { glDye: true, "chair.panic": true })).toEqual([17, 4]);
    expect(at("g108", "gl-puddlebrook", { glBertramLit: true })).toEqual([15, 17]);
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
