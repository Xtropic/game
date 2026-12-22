import { existsSync } from "node:fs";
import { describe, expect, it } from "vitest";
import index from "../../public-godlee/painted/index.json";

/** A place whose list names a picture that isn't there shows bare ground: easily done when two branches repaint one place. */
describe("the paintings", () => {
  it("has every file each place's entry names", () => {
    const missing: string[] = [];
    for (const [place, e] of Object.entries(index as unknown as Record<string, Record<string, unknown>>)) {
      if (typeof e?.dir !== "string") continue;
      for (const [what, f] of Object.entries(e)) if (typeof f === "string" && /\.(webp|png|json)$/.test(f) && !existsSync(new URL(`../../public-godlee/painted/${e.dir}${f}`, import.meta.url))) missing.push(`${place} ${what}: ${f}`);
    }
    expect(missing).toEqual([]);
  });
});
