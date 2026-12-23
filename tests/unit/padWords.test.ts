import { describe, expect, it } from "vitest";
import { padWords } from "../../src/core/input";
describe("words for a pad", () => {
  it("leaves ordinary English alone", () => {
    for (const t of ["Welcome, click beetle!", "The blue pane clicks into place.", "Look for the green arrows!", "Click! The lid pops open.", "The crab clicks its claws.", "The faint red arrows are what you know.", "left stick click run on/off"]) expect(padWords(t)).toBe(t);
  });
  it("still swaps the keys", () => {
    expect(padWords("Click a company of yours")).toBe("point with the right stick and press A on a company of yours");
    expect(padWords("Stick or arrows: walk")).toBe("Stick or D-pad: walk");
    expect(padWords("Arrows move · Enter picks · Esc back")).toBe("D-pad move · A picks · B back");
    expect(padWords("Walk with the arrow keys or WASD, Shift to run")).toBe("Walk with the left stick or D-pad, RT to run");
  });
});
