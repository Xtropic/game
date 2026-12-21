// Lee's fights as the story writes them, with nobody else along (critter audit 11: the harder-fights boost had only been
// tuned with two friends, and Lee alone lost the game's second fight). Runs with God Lee's rules:
// npx vitest run --mode godlee tests/unit/soloBalance.test.ts   (SOLO=1 prints the table)
import { describe, expect, it } from "vitest";
import skills from "../../data/battle/skills.json";
import { GODLEE } from "../../src/edition/edition";
import { companyUnits } from "../../src/edition/company";
import { wildKith } from "../../src/kith/kith";
import { act, acting, autoChoice, createBattle, endRound, foeAct, foeQueue, seeded, setDifficulty, type BattleDef, type Difficulty, type SkillBook } from "../../src/battle/rules";

const book = skills as unknown as SkillBook;
const DEFS = import.meta.glob<BattleDef>("../../data/battle/gl-*.json", { eager: true, import: "default" });
/** Each fight, Lee's level there, and his Light. */
const AT: [string, number, number][] = [["gl-thornpups", 2, 0], ["gl-scouts", 3, 0], ["gl-clash1", 3, 2], ["gl-brakk", 4, 2], ["gl-armada", 4, 2], ["gl-greyford", 5, 2], ["gl-bell", 6, 2], ["gl-flood", 6, 2], ["gl-crabs", 6, 2], ["gl-steamwings", 7, 2], ["gl-qanat", 8, 2], ["gl-raiders", 9, 2], ["gl-gorge", 9, 2],
  ["gl-lhraid", 11, 3], ["gl-road8", 12, 3], ["gl-wallc", 13, 3], ["gl-cages", 14, 3], ["gl-skarra9", 15, 3], ["gl-umbrax", 17, 4]];
/** The fights after Wren gives Lee his first critter (it is equipped to him straight away). */
const FROM_WREN = new Set(AT.map((a) => a[0]).filter((id) => !["gl-thornpups", "gl-scouts"].includes(id)));
function won(id: string, lv: number, light: number, good: number, seed: number, diff: Difficulty = 1): boolean {
  const base = DEFS[`../../data/battle/${id}.json`], rng = seeded(seed), pet = FROM_WREN.has(id) ? { ...wildKith("reedcat", Math.max(2, lv - 2), rng), id: "gl-starter", name: "Bramble", temperament: "curious" as const, lull: false } : undefined;
  const def = pet ? { ...base, units: [...base.units, ...companyUnits(base, [], [{ owner: "rhea", id: pet.id, name: pet.name, look: "gl-thornpup", level: pet.level, species: pet.species, compat: 85 }], lv)] } : base;
  const s = createBattle(def, book, rng, { rhea: lv }, {}, pet ? { [pet.id]: pet } : {});
  s.spark = { stage: light, meter: 0, burst: 0, dizzy: false, hero: "rhea" }; setDifficulty(s, diff);
  const g = (): "good" | "none" => (rng() < good ? "good" : "none");
  for (let i = 0; i < 600 && s.phase !== "won" && s.phase !== "lost"; i++) {
    if (s.phase === "ally") { const u = acting(s)!, c = autoChoice(s, book, u); if (!c) break; const q = g(); act(s, book, u.id, c.skill, c.target, [q, q, q], rng); }
    else { for (const f of foeQueue(s)) { if (s.phase !== "foe") break; foeAct(s, book, f.id, g(), rng); } endRound(s, book, rng); }
  }
  return s.phase === "won";
}
const rate = (a: [string, number, number], good: number, diff: Difficulty = 1, n = 20): number => Array.from({ length: n }, (_, i) => won(...a, good, i + 1, diff)).filter(Boolean).length / n;

describe.skipIf(!GODLEE)("Lee's story fights with nobody else along", { timeout: 600000 }, () => {
  it("sensible play wins most, careless play can lose, and Story difficulty is kind to a child who never times a press", () => {
    const rows = AT.map((a) => ({ id: a[0], perfect: rate(a, 1), sensible: rate(a, 0.6), careless: rate(a, 0), story: rate(a, 0, 0) }));
    if ((globalThis as { process?: { env: Record<string, string | undefined> } }).process?.env.SOLO) { console.log("fight           perfect sensible careless | Story careless"); for (const r of rows) console.log(`${r.id.padEnd(15)} ${[r.perfect, r.sensible, r.careless, r.story].map((x) => `${(x * 100).toFixed(0)}%`.padStart(7)).join(" ")}`); }
    for (const r of rows) { expect.soft(r.perfect, `${r.id} perfect`).toBeGreaterThan(0.85); expect.soft(r.sensible, `${r.id} sensible`).toBeGreaterThan(0.6); expect.soft(r.story, `${r.id} Story, no timing`).toBeGreaterThan(0.75); }
    expect(rows.filter((r) => r.careless < 1).length).toBeGreaterThan(3);
  });
});
