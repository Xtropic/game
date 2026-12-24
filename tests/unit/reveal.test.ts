import { describe, expect, it } from "vitest";
import { CAPS, capsShown } from "../../src/edition/caps";

// Mathew, 24 December 2026: "We shouldn't be able to see things that aren't part of the story yet in the menu."
describe("the menu names nothing the story hasn't reached", () => {
  const ids = (f: Record<string, unknown>): string[] => capsShown(f).map((c) => c.id);
  it("shows only the caps Lee has or could be earning now", () => {
    expect(ids({ stage: "g2" })).toEqual(["tweed", "bap", "mango", "pottle"]);
    expect(ids({ stage: "g30" })).not.toContain("owl");
    expect(ids({ stage: "g30", "realm.sunken": true })).toContain("owl");
    expect(ids({ stage: "g2", glCapLava: true })).toContain("lava"); // one that is his is always there
  });
  it("shows every cap in the end", () => {
    const all = Object.fromEntries(CAPS.filter((c) => c.after).map((c) => [c.after!, true]));
    expect(ids({ stage: "g110", ...all })).toEqual(CAPS.map((c) => c.id));
  });
});
