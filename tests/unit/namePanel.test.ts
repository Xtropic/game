import { describe, expect, it } from "vitest";
import { NAME_MOST, moveKey, typeKey } from "../../src/ui/namePanel";
const spell = (keys: string[]) => keys.reduce(typeKey, "");
describe("naming a critter on the letter pad", () => {
  it("capitals start each word, gaps never double, and it stops at the longest name", () => {
    expect(spell([..."MR", "Space", "Space", ..."FLUFF"])).toBe("Mr Fluff"); expect(spell(["Space", "-", "B", "O", "Delete", "'"])).toBe("B'");
    expect(spell(Array(40).fill("A")).length).toBe(NAME_MOST);
  });
  it("every key can be reached with the direction pad", () => {
    const seen = new Set([0]), q = [0]; while (q.length) { const i = q.pop()!; for (const d of ["up", "down", "left", "right"] as const) { const n = moveKey(i, d); if (!seen.has(n)) { seen.add(n); q.push(n); } } }
    expect([...seen].sort((a, b) => a - b)).toEqual(Array.from({ length: 31 }, (_, i) => i));
  });
});
