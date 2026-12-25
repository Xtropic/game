import { describe, expect, it } from "vitest";
import index from "../../public-godlee/battle/index.json";
import { flipToFace } from "../../src/battle/painted";

const figs = index as Record<string, { left?: boolean }>;

/** A painting that faces left and isn't marked so turns its back on the enemy. */
describe("facing in battle", () => {
  it("every battle painting says which way it was painted: look at the picture, then set left", () => {
    expect(Object.keys(figs).filter((k) => typeof figs[k].left !== "boolean")).toEqual([]);
  });
  it("marks the ones that were once drawn back to front", () => {
    for (const k of ["brakk", "umbrax", "skarra", "kade", "gloamguard", "slabguardian", "rc-crumb", "rc-snooze"]) expect(figs[k].left, k).toBe(true);
    for (const k of ["rhea", "godlee", "glspark", "glblaze", "ash"]) expect(figs[k].left, k).toBe(false);
  });
  it("turns every figure to the side asked for, though the drawn cat and gull face left to begin with", () => {
    for (const k of ["rhea", "ash", "loftbuck"]) { expect(flipToFace(k, true)).toBe(true); expect(flipToFace(k, false)).toBe(false); }
    for (const k of ["gull", "gull:#8a949e", "reedcat"]) { expect(flipToFace(k, true)).toBe(false); expect(flipToFace(k, false)).toBe(true); }
  });
});
