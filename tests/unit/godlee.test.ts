import { describe, expect, it } from "vitest";
import { validateMap } from "../../src/world/map";
import { MAPS } from "../../src/world/content";
import godlee from "../../data/godlee/story.json";
import { skin } from "../../src/edition/edition";

describe("God Lee", () => {
  it("has valid maps of its own", () => {
    const ids = Object.keys(MAPS).filter((k) => k.startsWith("gl-"));
    expect(ids.length).toBeGreaterThanOrEqual(4);
    for (const id of ids) expect(validateMap(MAPS[id]), id).toEqual([]);
  });
  it("only sends the player to maps that exist and runs only scripts it has", () => {
    const text = JSON.stringify(godlee);
    for (const m of text.matchAll(/"map": ?"([^"]+)"/g)) expect(MAPS[m[1]], m[1]).toBeTruthy();
    for (const m of text.matchAll(/"run": ?"([^"]+)"/g)) expect((godlee.scripts as Record<string, unknown>)[m[1]], m[1]).toBeTruthy();
  });
  it("leaves The Lull's words alone in The Lull build", () => { expect(skin("Rhea sings to Ash at Thornwick")).toBe("Rhea sings to Ash at Thornwick"); });
});
