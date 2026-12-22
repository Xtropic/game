// The Critter League can be won by a sensibly raised team and lost by a weak one (critters fight without Lee there).
// Runs with God Lee's rules: npx vitest run --mode godlee tests/unit/league.test.ts (LEAGUE=1 prints the table).
import { describe, expect, it } from "vitest";
import skills from "../../data/battle/skills.json";
import { GODLEE } from "../../src/edition/edition";
import { TOURNEYS, roundBattle } from "../../src/kith/tourney";
import { trainCap, wildKith, type Kith } from "../../src/kith/kith";
import { act, acting, afterBattle, autoChoice, createBattle, endRound, foeAct, foeQueue, seeded, type SkillBook } from "../../src/battle/rules";

const book = skills as unknown as SkillBook, KINDS = ["reedcat", "coal-delver", "fen-wadeskin"];
/** Plays every round of a ring; how much training (0..1 of the cap) and how well timed the presses are. */
function run(id: string, level: number, trained: number, good: number, seed: number): boolean {
  const t = TOURNEYS.find((x) => x.id === id)!, rng = seeded(seed);
  const team: Kith[] = Array.from({ length: t.size }, (_, i) => { const k = { ...wildKith(KINDS[i], level, rng), id: `k${i}`, name: `K${i}`, lull: false }; k.potential = k.potential.map(() => 3); k.trained = k.potential.map((p) => Math.round(trainCap(p) * trained)); return k; });
  let health: Record<string, number> = {};
  for (let r = 0; r < t.rounds.length; r++) {
    const s = createBattle(roundBattle(t, r, team, rng), book, rng, {}, {}, Object.fromEntries(team.map((k) => [k.id, k])), health);
    for (let i = 0; i < 600 && s.phase !== "won" && s.phase !== "lost"; i++) {
      const g = (): "good" | "none" => (rng() < good ? "good" : "none");
      if (s.phase === "ally") { const u = acting(s), c = u && autoChoice(s, book, u); if (!u || !c) break; const q = g(); act(s, book, u.id, c.skill, c.target, [q, q, q], rng); }
      else { for (const f of foeQueue(s)) { if (s.phase !== "foe") break; foeAct(s, book, f.id, g(), rng); } endRound(s, book, rng); }
    }
    if (s.phase !== "won") return false;
    expect(s.routed, "a League round is won by beating the critters, never by them running away").toBe(false);
    health = afterBattle(s);
  }
  return true;
}
const rate = (id: string, lv: number, tr: number, good: number, n = 24): number => Array.from({ length: n }, (_, i) => run(id, lv, tr, good, i + 1)).filter(Boolean).length / n;

describe.skipIf(!GODLEE)("the Critter League", { timeout: 120000 }, () => {
  it("each ring is won by a raised team at the final's level, and is no gift to a raw one", () => {
    for (const t of TOURNEYS) {
      const top = Math.max(...t.rounds.flatMap((r) => r.foes.map((f) => f.level)));
      const raised = rate(t.id, top, 0.5, 0.6), raw = rate(t.id, Math.max(1, top - 5), 0, 0), careless = rate(t.id, top - 1, 0.5, 0); // careless: a trained team, but no press ever timed
      if ((globalThis as { process?: { env: Record<string, string | undefined> } }).process?.env.LEAGUE) console.log(`${t.id.padEnd(14)} top ${top}  raised ${(raised * 100).toFixed(0)}%  raw ${(raw * 100).toFixed(0)}%  careless ${(careless * 100).toFixed(0)}%`);
      expect.soft(raised, `${t.id} raised`).toBeGreaterThan(0.85);
      expect.soft(raw, `${t.id} raw`).toBeLessThan(0.3);
      if (t.id !== "puddle-show") expect.soft(careless, `${t.id} careless`).toBeLessThan(0.85); // the first ring is meant to be won by any team that has trained
    }
  });
});
