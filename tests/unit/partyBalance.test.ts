// Every size of party, with and without critters (critter audit 12): well-timed play wins, play with no timing can lose,
// equipping critters never leaves Lee worse off, and the League is won by beating critters, not by them running away.
// npx vitest run --mode godlee tests/unit/partyBalance.test.ts   (PARTY=1 prints the table)
import { describe, expect, it } from "vitest";
import skills from "../../data/battle/skills.json";
import { companyUnits, type Equipped } from "../../src/edition/company";
import { GODLEE } from "../../src/edition/edition";
import { act, acting, autoChoice, createBattle, endRound, foeAct, foeQueue, seeded, setDifficulty, type BattleDef, type SkillBook } from "../../src/battle/rules";
import { wildKith, type Kith } from "../../src/kith/kith";

const book = skills as unknown as SkillBook, DEFS = import.meta.glob<BattleDef>("../../data/battle/gl-*.json", { eager: true, import: "default" });
const AT: [string, number, number][] = [["gl-greyford", 5, 1], ["gl-bell", 6, 2], ["gl-flood", 6, 2], ["gl-crabs", 6, 2], ["gl-steamwings", 7, 2], ["gl-vent", 7, 2], ["gl-qanat", 8, 2], ["gl-dunebeetles", 8, 2], ["gl-raiders", 9, 2], ["gl-gorge", 9, 2], ["gl-lhraid", 11, 3], ["gl-cages", 14, 3], ["gl-skarra9", 15, 3], ["gl-umbrax", 17, 4]];
const FRIENDS = ["tashi", "founder", "hetty"], KINDS = ["reedcat", "coal-delver", "fen-wadeskin", "mistwing"], N = 16;
function won([id, lv, light]: [string, number, number], friends: number, pets: number, good: number, seed: number, over = -1): { won: boolean; left: number; down: number } {
  const rng = seeded(seed), base = DEFS[`../../data/battle/${id}.json`], kith: Record<string, Kith> = {};
  const eq: Equipped[] = ["rhea", ...FRIENDS.slice(0, friends)].slice(0, pets).map((owner, i) => { const k: Kith = { ...wildKith(KINDS[i], Math.max(2, lv + over), rng), id: `p${i}`, name: `P${i}`, lull: false }; kith[k.id] = k; return { owner, id: k.id, name: k.name, look: "gl-thornpup", level: k.level, species: k.species, compat: 60 }; });
  const s = createBattle({ ...base, units: [...base.units, ...companyUnits(base, FRIENDS.slice(0, friends), eq, lv)] }, book, rng, { rhea: lv }, {}, kith);
  s.spark = { stage: light, meter: 0, burst: 0, dizzy: false, hero: "rhea" }; setDifficulty(s, 1);
  const g = (): "good" | "none" => (rng() < good ? "good" : "none");
  for (let i = 0; i < 900 && s.phase !== "won" && s.phase !== "lost"; i++) {
    if (s.phase === "ally") { const u = acting(s), c = u && autoChoice(s, book, u); if (!u || !c) break; const q = g(); act(s, book, u.id, c.skill, c.target, [q, q, q], rng); }
    else { for (const f of foeQueue(s)) { if (s.phase !== "foe") break; foeAct(s, book, f.id, g(), rng); } endRound(s, book, rng); }
  }
  const foes = s.units.filter((u) => u.side === "foe"), left = foes.reduce((n, u) => n + Math.max(0, u.hp), 0) / foes.reduce((n, u) => n + u.maxHp, 0);
  return { won: s.phase === "won", left, down: foes.filter((u) => u.hp <= 0 || u.gone).length };
}
const mean = (a: number[]) => a.reduce((x, y) => x + y, 0) / a.length;
describe.skipIf(!GODLEE)("story fights at every party size", { timeout: 900000 }, () => {
  it("is fair, still a challenge, and critters are worth having", () => {
    const sizes: [number, number][] = [[0, 0], [0, 1], [1, 0], [1, 2], [2, 0], [2, 3], [3, 0], [3, 4]];
    const ends: number[] = []; let untouched = 0; // how much of the foes' health was left at each win, and wins with nobody beaten
    const t = sizes.map(([f, p]) => AT.map((a) => [0.6, 0].map((good) => { const all = Array.from({ length: N }, (_, i) => won(a, f, p, good, i + 1)).filter((x) => x.won); if (good) for (const x of all) { ends.push(x.left); if (!x.down) untouched++; } return all.length / N; })));
    const early = ends.filter((x) => x > 1 / 3).length / ends.length;
    if ((globalThis as { process?: { env: Record<string, string | undefined> } }).process?.env.PARTY) { console.log(`# wins with over a third of the foes' health left: ${(early * 100).toFixed(0)}%, with nobody beaten: ${(untouched / ends.length * 100).toFixed(1)}%`); console.log(`# ${"timed/untimed win %".padEnd(15)} ${sizes.map(([f, p]) => `${f}f ${p}c`.padStart(8)).join(" ")}`); AT.forEach(([id], i) => console.log(`# ${id.padEnd(19)} ${t.map((r) => `${Math.round(r[i][0] * 100)}/${Math.round(r[i][1] * 100)}`.padStart(8)).join(" ")}`)); }
    sizes.forEach(([f, p], j) => {
      AT.forEach(([id], i) => expect.soft(t[j][i][0], `${id}, ${f} friends, ${p} critters, timed`).toBeGreaterThanOrEqual(0.7));
      expect.soft(AT.filter((_, i) => t[j][i][1] < 0.9).length, `${f} friends, ${p} critters: fights that can be lost with no timing`).toBeGreaterThan(2);
    });
    expect.soft(early, "wins by nerve with over a third of the foes' health left").toBeLessThan(0.1); expect.soft(untouched / ends.length, "wins with nobody beaten").toBeLessThan(0.02);
    for (const j of [0, 2, 4, 6]) expect.soft(mean(t[j + 1].map((r) => r[0])), `critters never make it much worse (${sizes[j][0]} friends)`).toBeGreaterThan(mean(t[j].map((r) => r[0])) - 0.07); // a little harder is meant: Mathew, "Improve the difficulty the more critters are equipped in the party" (was 0.04)
  });
  it("critters raised far above Lee in the League still leave him a fight, and are worth having raised", () => {
    const late = AT.filter(([, lv]) => lv >= 7), rate = (f: number, p: number, good: number, over: number) => mean(late.map((a) => mean(Array.from({ length: N }, (_, i) => +won(a, f, p, good, i + 1, over).won))));
    for (const [f, p] of [[0, 1], [1, 2], [2, 3], [3, 4]]) {
      const [timed, even, careless] = [rate(f, p, 0.6, 10), rate(f, p, 0.6, -1), rate(f, p, 0, 10)];
      if ((globalThis as { process?: { env: Record<string, string | undefined> } }).process?.env.PARTY) console.log(`# ${f} friends, ${p} champions: timed ${(timed * 100).toFixed(0)}% (even-level critters ${(even * 100).toFixed(0)}%), no timing ${(careless * 100).toFixed(0)}%`);
      expect.soft(timed, `${f} friends, timed`).toBeGreaterThan(even - 0.03); expect.soft(careless, `${f} friends, no timing`).toBeLessThan(0.9);
    }
  });
  it("Story and Hard change the foes in every fight, even before Lee has any Light", () => {
    for (const id of ["gl-gulls", "gl-thornpups", "gl-road8c"]) {
      const hp = ([0, 1, 2] as const).map((d) => { const s = createBattle(DEFS[`../../data/battle/${id}.json`], book, seeded(1), { rhea: 3 }); setDifficulty(s, d); return s.units.filter((u) => u.side === "foe").reduce((a, u) => a + u.maxHp, 0); });
      expect(hp[0], id).toBeLessThan(hp[1]); expect(hp[2], id).toBeGreaterThan(hp[1]);
    }
  });
});
