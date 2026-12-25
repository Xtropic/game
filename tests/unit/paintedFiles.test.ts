import { describe, expect, it } from "vitest";
import index from "../../public-godlee/painted/index.json";
import story from "../../data/godlee/story.json";

const there = new Set(Object.keys(import.meta.glob("../../public-godlee/painted/**/*.{webp,png,json}")).map((p) => p.slice("../../public-godlee/painted/".length)));

/** A place whose list names a picture that isn't there shows bare ground: easily done when two branches repaint one place. */
describe("the paintings", () => {
  it("has every file each place's entry names", () => {
    expect(there.size).toBeGreaterThan(500);
    const missing: string[] = [];
    for (const [place, e] of Object.entries(index as unknown as Record<string, Record<string, unknown>>)) {
      if (typeof e?.dir !== "string") continue;
      for (const [what, f] of Object.entries(e)) if (typeof f === "string" && /\.(webp|png|json)$/.test(f) && !there.has(e.dir + f)) missing.push(`${place} ${what}: ${f}`);
    }
    expect(missing).toEqual([]);
  });
  it("has a painted figure for everybody, so nobody turns up as an old pixel person", () => {
    const figs = (index as unknown as { _people: { figs: Record<string, unknown> } })._people.figs;
    const bare = (story.actors as { id: string; map: string; look: string }[]).filter((a) => a.map.startsWith("gl-") && a.look !== "glint" && a.look !== "note" && a.look !== "bertram-hat" /* his own painting, with the hat drawn on (world/painted.ts) */ && !figs[a.look]).map((a) => `${a.id}: ${a.look}`);
    expect(bare).toEqual([]);
  });
});
