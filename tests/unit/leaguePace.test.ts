// The last League ring, the Frostmoor Crown, can be won before the last battle by a child who only plays the story and the
// League: critters take the experience of the story fights they are equipped in and of the rings themselves, nothing else.
// Wren's critters come to the last battle on won.tourney.frost-crown, so it must be in reach (story thread, 22 December).
// npx vitest run --mode godlee tests/unit/leaguePace.test.ts (LEAGUE=1 prints the table).
import { describe, expect, it } from "vitest";
import skills from "../../data/battle/skills.json";
import b0 from "../../data/battle/gl-armada.json";
import b1 from "../../data/battle/gl-skarra-chase.json";
import b2 from "../../data/battle/gl-greyford.json";
import b3 from "../../data/battle/gl-bell.json";
import b4 from "../../data/battle/gl-flood.json";
import b5 from "../../data/battle/gl-brakk2.json";
import b6 from "../../data/battle/gl-vent.json";
import b7 from "../../data/battle/gl-qanat.json";
import b8 from "../../data/battle/gl-raiders.json";
import b9 from "../../data/battle/gl-gorge.json";
import b10 from "../../data/battle/gl-lhraid.json";
import b11 from "../../data/battle/gl-road8.json";
import b12 from "../../data/battle/gl-wall.json";
import b13 from "../../data/battle/gl-cages.json";
import b14 from "../../data/battle/gl-skarra9.json";
import { GODLEE } from "../../src/edition/edition";
import { xpForFoe } from "../../src/cast/attributes";
import { TOURNEYS, ringsClosing, rivalNews, roundBattle } from "../../src/kith/tourney";
import { addKithXp, trainCap, wildKith, type Kith } from "../../src/kith/kith";
import { act, acting, afterBattle, autoChoice, createBattle, endRound, foeAct, foeQueue, seeded, type BattleDef, type BattleState, type SkillBook } from "../../src/battle/rules";

const book = skills as unknown as SkillBook, KINDS = ["reedcat", "coal-delver", "fen-wadeskin"];
const DEFS = Object.fromEntries([b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14].map((d) => [d.id, d as unknown as BattleDef])) as Record<string, BattleDef>;
const foesXp = (us: { side: string; level?: number }[]): number => us.filter((u) => u.side === "foe").reduce((n, u) => n + xpForFoe(u.level), 0);
/** Story fights in order, with the League's rings where their land opens. */
const ROAD = ["gl-armada", "gl-skarra-chase", "gl-greyford", "ring:puddle-show", "ring:kite-fair", "ring:hammer-bout", "gl-bell", "gl-flood", "gl-brakk2", "ring:ember-cup", "gl-vent", "gl-qanat", "gl-raiders", "gl-gorge", "TRY", "gl-lhraid", "gl-road8", "gl-wall", "gl-cages", "gl-skarra9", "TRY"];
function ring(id: string, team: Kith[], good: number, rng: () => number): boolean {
  const t = TOURNEYS.find((x) => x.id === id)!; let health: Record<string, number> = {}; const mine = team.slice(0, t.size);
  for (let r = 0; r < t.rounds.length; r++) {
    const s: BattleState = createBattle(roundBattle(t, r, mine, rng), book, rng, {}, {}, Object.fromEntries(mine.map((k) => [k.id, k])), health);
    for (let i = 0; i < 600 && s.phase !== "won" && s.phase !== "lost"; i++) {
      const g = (): "good" | "none" => (rng() < good ? "good" : "none");
      if (s.phase === "ally") { const u = acting(s), c = u && autoChoice(s, book, u); if (!u || !c) break; const q = g(); act(s, book, u.id, c.skill, c.target, [q, q, q], rng); }
      else { for (const f of foeQueue(s)) { if (s.phase !== "foe") break; foeAct(s, book, f.id, g(), rng); } endRound(s, book, rng); }
    }
    if (s.phase !== "won") return false;
    health = afterBattle(s); for (const k of mine) addKithXp(k, foesXp(s.units));
  }
  return true;
}
/** Plays the road once: how many tries each ring took (up to 6), the levels at each try at the Crown, and its odds there. */
function road(size: number, trained: number, good: number, seed: number) {
  const rng = seeded(seed), team: Kith[] = Array.from({ length: size }, (_, i) => { const k = { ...wildKith(KINDS[i], 5, rng), id: `k${i}`, name: `K${i}`, lull: false }; k.potential = k.potential.map(() => 3); return k; });
  const tries: number[] = [], crown: { level: number; won: boolean }[] = [];
  for (const step of ROAD) {
    for (const k of team) k.trained = k.potential.map((p) => Math.round(trainCap(p) * trained));
    if (step === "TRY") { const copy = structuredClone(team); crown.push({ level: Math.min(...team.map((k) => k.level)), won: ring("frost-crown", copy, good, rng) }); }
    else if (step.startsWith("ring:")) { let n = 1; while (n < 6 && !ring(step.slice(5), team, good, rng)) n++; tries.push(n); }
    else { const def = DEFS[step]; for (const k of team) addKithXp(k, foesXp(def.units)); }
  }
  return { tries, crown };
}

describe.skipIf(!GODLEE)("the League at a story player's pace", { timeout: 240000 }, () => {
  it("two or three critters, lightly trained and fairly well timed, can win the Crown before the road to the Spire", () => {
    for (const size of [2, 3]) for (const [tr, good] of [[0, 0.6], [0.5, 0.6], [0.5, 0.3]]) {
      const rs = Array.from({ length: 24 }, (_, i) => road(size, tr, good, i + 1)), avg = (f: (r: (typeof rs)[0]) => number) => rs.reduce((n, r) => n + f(r), 0) / rs.length;
      if (tr && good > 0.5) expect(avg((r) => +r.crown[0].won), `${size} critters at the Crown`).toBeGreaterThan(0.8);
      if ((globalThis as { process?: { env: Record<string, string | undefined> } }).process?.env.LEAGUE) console.log(`# critters ${size} trained ${tr} timing ${good}: tries ${[0, 1, 2, 3].map((i) => avg((r) => r.tries[i]).toFixed(1)).join(" ")} | after Frostmoor lv ${avg((r) => r.crown[0].level).toFixed(1)} win ${(avg((r) => +r.crown[0].won) * 100).toFixed(0)}% | night before the battle lv ${avg((r) => r.crown[1].level).toFixed(1)} win ${(avg((r) => +r.crown[1].won) * 100).toFixed(0)}%`);
    }
  });
});

describe.skipIf(!GODLEE)("the rings say when they are about to close", () => {
  it("only from Frostmoor until Lee leaves it, and not once the Crown is won", () => {
    for (const stage of ["g31", "g62", "g69", "g70", "g100", "g110"]) expect(ringsClosing({ stage }), stage).toBe("");
    for (const stage of ["g64", "g65", "g67"]) expect(ringsClosing({ stage }), stage).toMatch(/Every ring is open now/);
    expect(ringsClosing({ stage: "g67", "won.tourney.frost-crown": true })).toBe("");
  });
});
describe.skipIf(!GODLEE)("Posy's news follows the story", () => {
  it("gives the latest line the story has reached, and none too early", () => {
    expect(rivalNews("g23")).toBe(""); expect(rivalNews("")).toBe("");
    expect(rivalNews("g33")).toMatch(/growled at nothing/); expect(rivalNews("g34")).toMatch(/colours back/);
    expect(rivalNews("g69")).toBe(rivalNews("g64")); expect(rivalNews("g110")).toMatch(/really over/);
  });
});
