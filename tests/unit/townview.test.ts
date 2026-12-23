import { describe, expect, it } from "vitest";
import { TOWN, isTown } from "../../src/world/town";

describe("towns and cities feel big (Mathew 2026-12-22)", () => {
  it("counts towns and city districts as towns, and rooms, roads and adventures as not", () => {
    for (const id of ["gl-puddlebrook", "gl-cloudspire", "gl-cs-market", "gl-sm-bazaar", "gl-fm-ring", "gl-lighthouse"]) expect(isTown(id), id).toBe(true);
    // the lighthouse joined them on 22 December: its new buildings stood no taller than Lee (look of the older places, audit round 1)
    for (const id of ["gl-in-home", "gl-in-cloudspire-inn", "gl-eastroad", "gl-gg-shore"]) expect(isTown(id), id).toBe(false);
  });
  it("keeps Lee as big on the screen as he is elsewhere", () => expect(TOWN.people / TOWN.tilesHigh).toBeCloseTo(1 / 9, 2));
});
