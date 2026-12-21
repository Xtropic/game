// Mathew 2026-12-21: "not only is the land not shown on the map but Lee can't travel to regions that aren't part of
// the story yet as well." Every way between maps in God Lee is a story goto (a door, a map's edge, a boat, a kite...),
// so this walks every goto the player can set off (actors, steps, zones, looks, songs, through run, if and choose) and
// checks a goto into a land can only fire once the stage has reached the stage that land opens at (src/ui/mapFog.ts).
// A land is its town's map plus every map joined to it by gotos with no stage condition (doors, edges, hidden realms).
import { describe, expect, it } from "vitest";
import godlee from "../../data/godlee/story.json";
import { SECTIONS } from "../../src/ui/mapFog";
import type { Cond, Step, Story } from "../../src/story/story";

const story = godlee as unknown as Story;
const list = (v: string | string[] | undefined): string[] => (v === undefined ? [] : Array.isArray(v) ? v : [v]);
type Gate = { cond: Cond } | { notCond: Cond } | { set: string };
interface Route { from: string; to: string; gates: Gate[]; how: string }

function routes(): Route[] {
  const out: Route[] = [];
  const walk = (steps: Step[], from: string, gates: Gate[], how: string, seen: Set<string>): void => {
    for (const st of steps) {
      if ("goto" in st) out.push({ from, to: st.goto.map, gates: [...gates], how });
      if ("stage" in st && typeof st.stage === "string") gates = [...gates, { set: st.stage }];
      if ("run" in st && story.scripts[st.run] && !seen.has(st.run)) walk(story.scripts[st.run], from, gates, `${how}>${st.run}`, new Set([...seen, st.run]));
      if ("if" in st) { walk(st.then, from, [...gates, { cond: st.if }], how, seen); walk(st.else ?? [], from, [...gates, { notCond: st.if }], how, seen); }
      if ("choose" in st) for (const o of st.options) walk(o.do, from, o.when ? [...gates, { cond: o.when }] : gates, `${how}/${o.label}`, seen);
      for (const k of ["win", "lose"] as const) if (k in st) walk((st as Record<string, Step[]>)[k] ?? [], from, gates, how, seen);
      if ("pay" in st) { walk(st.then, from, gates, how, seen); walk(st.else ?? [], from, gates, how, seen); }
    }
  };
  const first = (c?: Cond): Gate[] => (c ? [{ cond: c }] : []);
  for (const a of story.actors) for (const k of ["talk", "touch"] as const) if (a[k]) walk(a[k]!, a.map, first(a.when), `${a.id} ${k}`, new Set());
  for (const s of story.steps) walk(s.do, s.map, first(s.when), `step ${s.map} ${s.at}`, new Set());
  for (const z of story.zones) walk(z.do, z.map, first(z.when), `zone ${z.map}`, new Set());
  for (const l of story.looks) walk(l.do, l.map ?? "?", first(l.when), `look ${l.tile}`, new Set());
  return out;
}

const staged = (c: Cond): boolean => c.stage !== undefined || c.stagePrefix !== undefined;
const stageOk = (c: Cond, stage: string): boolean => (c.stage === undefined || list(c.stage).includes(stage)) && (c.stagePrefix === undefined || stage.startsWith(c.stagePrefix));
/** The stage when the goto happens if the trigger fires at stage n, or undefined if it can't fire then. Flags are taken as possible. */
function stageAtGoto(r: Route, n: number): string | undefined {
  let stage = `g${n}`;
  for (const g of r.gates) {
    if ("set" in g) stage = g.set;
    else if ("cond" in g) { if (!stageOk(g.cond, stage)) return undefined; }
    else if (staged(g.notCond) && Object.keys(g.notCond).every((k) => k === "stage" || k === "stagePrefix") && stageOk(g.notCond, stage)) return undefined; // else-branch of a stage-only test
  }
  return stage;
}

describe("Lee can only travel to lands the story has reached", () => {
  const all = routes();
  // lands: each opening town's map, grown along gotos with no stage condition
  const land = new Map<string, string>(SECTIONS.map((s) => [`gl-${s.id}`, s.id]));
  for (let grew = true; grew;) {
    grew = false;
    for (const r of all) {
      if (r.gates.some((g) => "set" in g || ("cond" in g && staged(g.cond)) || ("notCond" in g && staged(g.notCond)))) continue;
      for (const [a, b] of [[r.from, r.to], [r.to, r.from]]) if (land.has(a) && !land.has(b)) { land.set(b, land.get(a)!); grew = true; }
    }
  }
  const opens = (m: string): number => SECTIONS.find((s) => s.id === land.get(m))?.from ?? 0;

  it("finds the ways between lands", () => {
    expect(all.length).toBeGreaterThan(100);
    expect(land.get("gl-skyreef")).toBe("frostmoor"); // a hidden realm belongs to the land it is found from
    expect(land.get("gl-lowerworks")).toBe("clanghammer");
    expect(all.some((r) => r.from === "gl-lighthouse" && r.to === "gl-clanghammer")).toBe(true); // Ami's boat, Kade's boat
  });
  it("never moves Lee into a land before its stage", () => {
    const leaks: string[] = [];
    for (const r of all) {
      if (!land.has(r.to) || land.get(r.to) === land.get(r.from)) continue;
      for (let n = 0; n <= 110; n++) {
        const at = stageAtGoto(r, n);
        if (at && (Number(at.slice(1)) || 0) < opens(r.to)) { leaks.push(`${r.how}: ${r.from} -> ${r.to} at ${at} (opens g${opens(r.to)})`); break; }
      }
    }
    expect(leaks).toEqual([]);
  });
});
