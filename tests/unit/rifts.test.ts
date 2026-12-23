// Round 6 audit: three rift envoys stood in stage windows the story never holds (a stage set and left in the same
// script, or never set at all), so Lee could never meet them. This collects every stage the story sets and keeps the
// ones a script ends on (nothing after it in that script, or in a script it runs, moves the stage on), then checks each
// rift envoy and each amends chance (tools/godlee/rifts.py) stands in a window holding at least one of those stages,
// on its own map when the story says where Lee is then.
import { describe, expect, it } from "vitest";
import godlee from "../../data/godlee/story.json";
import type { Step, Story } from "../../src/story/story";

const story = godlee as unknown as Story;
const list = (v: string | string[] | undefined): string[] => (v === undefined ? [] : Array.isArray(v) ? v : [v]);

/** Does running this script always move the stage on (a stage step at its top level, or in a script it runs there)? */
const movesOn = (name: string, seen = new Set<string>()): boolean => {
  if (seen.has(name) || !story.scripts[name]) return false;
  seen.add(name);
  return story.scripts[name].some((st) => ("stage" in st && typeof st.stage === "string") || ("run" in st && movesOn(st.run, seen)));
};

/** Every held stage, with the map a goto just before it put Lee on (undefined when the script doesn't say). */
function held(): { stage: string; map?: string }[] {
  const out: { stage: string; map?: string }[] = [{ stage: story.start.stage, map: story.start.map }];
  const walk = (steps: Step[], map?: string): void => {
    steps.forEach((st, i) => {
      if ("goto" in st) map = st.goto.map;
      if ("stage" in st && typeof st.stage === "string") {
        const rest = steps.slice(i + 1);
        if (!rest.some((r) => ("stage" in r && typeof r.stage === "string") || ("run" in r && movesOn(r.run)))) out.push({ stage: st.stage, map });
      }
      if ("if" in st) { walk(st.then, map); walk(st.else ?? [], map); }
      if ("choose" in st) for (const o of st.options) walk(o.do, map);
      for (const k of ["win", "lose"] as const) if (k in st) walk((st as Record<string, Step[]>)[k] ?? [], map);
      if ("pay" in st) { walk(st.then, map); walk(st.else ?? [], map); }
    });
  };
  for (const s of Object.values(story.scripts)) walk(s);
  for (const a of story.actors) walk(a.talk ?? [], a.map);
  for (const z of story.zones) walk(z.do, z.map);
  for (const s of story.steps) walk(s.do, s.map);
  return out;
}

describe("rift envoys and amends chances can be met", () => {
  const stands = held();
  const mine = story.actors.filter((a) => /^(rift|amends)-/.test(a.id));

  it("finds the held stages and the actors", () => {
    expect(stands.map((h) => h.stage)).toEqual(expect.arrayContaining(["g35", "g36", "g60", "g70", "g100"]));
    for (const s of ["g37", "g39", "g57", "g59", "g69"]) expect(stands.some((h) => h.stage === s), s).toBe(false); // set and left at once
    expect(mine.length).toBe(4 + 4 * 3);
  });
  it("every envoy and amends chance stands in a stage Lee can be there in", () => {
    const bad = mine.filter((a) => !stands.some((h) => list(a.when?.stage).includes(h.stage) && (h.map === undefined || h.map === a.map)));
    expect(bad.map((a) => `${a.id} ${a.map} ${JSON.stringify(a.when?.stage)}`)).toEqual([]);
  });
  it("nobody else can be standing on their tile", () => { // Chief Grimma, back to make amends on visiting day, once stood inside Farrokh
    const who = (a: (typeof mine)[number]) => a.id.replace(/^(norbu-)?(rift|amends)-/, "").replace(/-\d$/, "").replace("bodge", "clanghammer").replace("grimma", "emberglen").replace("farrokh", "sunmarch").replace("pasang", "cloudspire");
    const both = (a: (typeof mine)[number], b: (typeof mine)[number]) => !a.when?.stage || !b.when?.stage || list(a.when.stage).some((s) => list(b.when?.stage).includes(s) && stands.some((h) => h.stage === s));
    const bad = mine.flatMap((a) => story.actors.filter((b) => b !== a && b.map === a.map && b.x === a.x && b.y === a.y && who(a) !== who(b) && both(a, b)).map((b) => `${a.id} and ${b.id} at ${a.map} ${a.x},${a.y}`));
    expect(bad).toEqual([]);
  });
});
