import { describe, expect, it } from "vitest";
import { mapSeen, sectionAt } from "../../src/ui/mapFog";
import { MAP_AT } from "../../src/edition/kingdom";

describe("Lee's map in sections", () => {
  it("puts each town in its own land", () => {
    for (const id of ["puddlebrook", "cloudspire", "lighthouse", "clanghammer", "tidewhistle", "emberglen", "sunmarch", "frostmoor"]) expect(sectionAt(...MAP_AT[id]), id).toBe(id);
    expect(sectionAt(...MAP_AT.greyford)).toBe("puddlebrook");
  });
  it("shows a land only once the story reaches it", () => {
    expect(mapSeen({ stage: "g5" }, ...MAP_AT.puddlebrook)).toBe(true);
    expect(mapSeen({ stage: "g5" }, ...MAP_AT.cloudspire)).toBe(false);
    expect(mapSeen({ stage: "g35" }, ...MAP_AT.clanghammer)).toBe(true);
    expect(mapSeen({ stage: "g35" }, ...MAP_AT.tidewhistle)).toBe(false);
    expect(mapSeen({ stage: "g95" }, 0.86, 0.3)).toBe(true);
  });
});
