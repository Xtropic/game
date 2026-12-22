import { describe, expect, it } from "vitest";
import index from "../../public-godlee/painted/index.json";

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
});
