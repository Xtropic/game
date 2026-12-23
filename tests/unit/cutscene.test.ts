import { describe, expect, it } from "vitest";
import { STORY } from "../../src/world/content";
import godleeStory from "../../data/godlee/story.json";
import { GODLEE_HOOKS, HOOKS, weaveCutscenes } from "../../src/cutscene/hooks";
import type { Step, Story } from "../../src/story/story";

// the scenes' paint box pulls in battle art, which makes canvases as it loads: give it a stand-in
const g = globalThis as unknown as { document?: unknown };
g.document ??= { createElement: () => ({ getContext: () => ({ imageSmoothingEnabled: false }), width: 0, height: 0 }) };
const { MADE } = await import("../../src/cutscene/moments");
const { ENDING } = await import("../../src/cutscene/ending");
const { CUTSCENES } = await import("../../src/cutscene/scenes");

/** Every { cut } step anywhere in the story. */
function cuts(story: Story = STORY): string[] {
  const out: string[] = [];
  const walk = (steps: Step[] | undefined): void => {
    for (const st of steps ?? []) {
      if ("cut" in st) out.push(st.cut);
      if ("if" in st || "pay" in st) { walk(st.then); walk(st.else); }
      if ("choose" in st) for (const o of st.options) walk(o.do);
      if ("battle" in st) walk(st.win);
      if ("duel" in st || "army" in st) { walk(st.win); walk(st.lose); }
    }
  };
  for (const sc of Object.values(story.scripts)) walk(sc);
  return out;
}

describe("cut scenes", () => {
  it("every hook finds its script and line (a rewrite that drops one fails here)", () => {
    expect(weaveCutscenes(STORY)).toEqual([]);
  });
  it("each hooked scene exists, and plays at exactly one place", () => {
    for (const h of HOOKS) expect(CUTSCENES[h.scene], h.scene).toBeDefined();
    const all = cuts();
    for (const h of HOOKS) expect(all.filter((c) => c === h.scene).length, h.scene).toBe(1);
    for (const c of all) expect(CUTSCENES[c], c).toBeDefined();
  });
  it("weaving twice adds nothing", () => {
    const before = cuts().length;
    weaveCutscenes(STORY);
    expect(cuts().length).toBe(before);
  });
  it("God Lee's big moments find their lines too, and each has its scene", () => {
    const story = structuredClone(godleeStory) as unknown as Story;
    expect(weaveCutscenes(story, GODLEE_HOOKS)).toEqual([]);
    const all = cuts(story);
    for (const h of GODLEE_HOOKS) { expect(all.filter((c) => c === h.scene).length, h.scene).toBe(1); expect(ENDING[h.scene] ?? MADE[h.scene] ?? CUTSCENES[h.scene], h.scene).toBeDefined(); }
  });
  it("the ending can be made from any save: a bare one, and one where everything went wrong", () => {
    const bad = Object.fromEntries(["glEndGrey", "glTurnedKade", "glSkyeAsleep", "kd.broken.cloudspire", "kd.broken.clanghammer", "kd.broken.emberglen", "kd.broken.sunmarch"].map((k) => [k, true]));
    for (const f of [{}, bad, { glEndSeal: true, glSkyeHome: true, glForgaveKade: true, "recruited.fen": true }]) for (const make of Object.values(ENDING)) {
      const d = make(f, [{ id: "x", name: "Nibbles", species: "reedcat" }]);
      expect(d.shots.length).toBeGreaterThan(8);
      expect(d.shots.reduce((a, s) => a + s.dur, 0), d.id).toBeLessThan(75);
    }
  });
  it("scenes are short: each under 16 seconds, every shot at least a second", () => {
    for (const d of [...Object.values(CUTSCENES), ...Object.values(MADE).map((m) => m({}))]) {
      const total = d.shots.reduce((a, s) => a + s.dur, 0);
      expect(total, d.id).toBeLessThan(16);
      for (const s of d.shots) expect(s.dur, d.id).toBeGreaterThanOrEqual(1);
    }
  });
});

it("the Starwing looks like the dragon that hatched, wherever it is drawn", async () => {
  const { critterLook } = await import("../../src/edition/company");
  expect(critterLook("gl-starwing", "mistwing")).toBe("starwing"); expect(critterLook("wild1", "mistwing")).toBe("mistwing");
});
