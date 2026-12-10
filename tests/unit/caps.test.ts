import { describe, expect, it } from "vitest";
import { CAPS, capWorn, capsOwned, newCaps } from "../../src/edition/caps";
import story from "../../data/godlee/story.json";

describe("Lee's caps (God Lee halo)", () => {
  it("starts with only the tweed cap, worn", () => {
    expect(capsOwned({}).map((c) => c.id)).toEqual(["tweed"]);
    expect(capWorn({}).id).toBe("tweed");
  });
  it("a cap he hasn't earned can't be worn", () => {
    expect(capWorn({ glCap: "meteor" }).id).toBe("tweed");
    expect(capWorn({ glCap: "meteor", glStar: true }).id).toBe("meteor");
  });
  it("tells the player about each new cap once", () => {
    const f: Record<string, unknown> = { glBap: true };
    expect(newCaps(f).map((c) => c.id)).toEqual(["bap"]);
    expect(newCaps(f)).toEqual([]);
  });
  it("every Part 1 cap can be earned in Part 1's story", () => {
    const text = JSON.stringify(story);
    for (const k of ["glBap", "glMango", "glPottleHelp", "glStar", "glAngry", "glCalm"]) expect(text, k).toContain(`"${k}"`);
  });
  it("ids are unique", () => { expect(new Set(CAPS.map((c) => c.id)).size).toBe(CAPS.length); });
});
