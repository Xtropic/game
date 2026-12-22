import { describe, it, expect } from "vitest";
import { DerbyRace, DerbyScene, TRACK, LANES } from "../../src/ui/derbyScene";

const rngOf = (seed: number) => () => { seed = (seed * 1664525 + 1013904223) % 4294967296; return seed / 4294967296; };

/** A player who looks a little way ahead and steers toward lamps, away from moss and ants. */
function smart(r: DerbyRace): void {
  const b = r.runners[0], score = (lane: number) => { let s = 0; for (let x = b.x + 1; x < b.x + 7; x += 0.5) { const p = r.patchAt(lane, x); if (p) s += p.kind === "lamp" ? 1 : p.kind === "moss" ? -1 : -3; } return s - Math.abs(lane - b.lane) * 0.2; };
  let best = b.lane; for (let l = 0; l < LANES; l++) if (score(l) > score(best)) best = l;
  if (best !== b.lane) r.steer(Math.sign(best - b.lane));
}
function play(seed: number, steer: boolean): { place: number; rank: number } {
  const r = new DerbyRace(rngOf(seed));
  for (let i = 0; i < 4000 && !r.done(); i++) { if (steer && i % 6 === 0) smart(r); r.step(1 / 60); }
  return { place: r.place(), rank: r.rank() };
}

describe("Isopod Derby", () => {
  it("finishes and ranks", () => { const p = play(1, false); expect(p.place).toBeGreaterThanOrEqual(1); expect(p.rank).toBeGreaterThanOrEqual(1); expect(TRACK).toBe(100); });
  it("rewards steering: a careful player usually wins, a player who never steers usually doesn't", () => {
    const N = 60; let smartWins = 0, idleWins = 0;
    for (let s = 1; s <= N; s++) { if (play(s, true).place === 1) smartWins++; if (play(s, false).place === 1) idleWins++; }
    console.log({ smartWins, idleWins, N });
    expect(smartWins / N).toBeGreaterThan(0.6);
    expect(idleWins / N).toBeLessThan(0.3);
  });
});

describe("leaving the Derby", () => {
  it("Esc (B) leaves it before the race, during the countdown and while running", async () => {
    for (const wait of [0, 1, 200]) { // updates after Enter: still on the title, in "3, 2, 1", and running
      let pressed = "", popped = 0, rank = -1;
      const scene = new DerbyScene(rngOf(3), 0, (r) => { rank = r; });
      (scene as unknown as { draw: () => void }).draw = () => undefined; // no canvas here
      const scenes = { top: scene as unknown, pop: () => { popped++; scenes.top = undefined; } };
      scene.enter({ input: { wasPressed: (a: string) => a === pressed }, scenes } as never);
      if (wait) { pressed = "confirm"; scene.update(1 / 60); pressed = ""; for (let i = 0; i < wait; i++) scene.update(1 / 60); }
      pressed = "cancel"; scene.update(1 / 60);
      await new Promise((r) => setTimeout(r, 1));
      expect([popped, rank], `after ${wait} updates`).toEqual([1, 0]);
    }
  });
});
