// God Lee breeding (Mathew 21 Dec): well-trained parents give stronger babies, story friends' babies are stronger
// with a rare gift, and secret critters come only from breeding, only in the right circumstances, and rarely.
// Runs with God Lee's rules: npx vitest run --mode godlee tests/unit/critterBreeding.test.ts
import { describe, expect, it } from "vitest";
import { GODLEE } from "../../src/edition/edition";
import { EXPEDITIONS, expeditionDay, send, type Expedition } from "../../src/kith/expedition";
import { SECRETS, breed, secretsFor, trainCap, wildKith, type Kith } from "../../src/kith/kith";

let seed = 11; const rng = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
const pair = (a: string, b: string, f: (k: Kith) => void = () => {}): [Kith, Kith] => { const x = { ...wildKith(a, 20, rng), id: "a", potential: [3, 3, 3, 3, 3, 3, 3] }, y = { ...wildKith(b, 20, rng), id: "b", potential: [3, 3, 3, 3, 3, 3, 3] }; f(x); f(y); return [x, y]; };
const stars = (a: Kith, b: Kith, n = 300) => { let t = 0; for (let i = 0; i < n; i++) t += breed(a, b, { rng })!.potential.reduce((p, q) => p + q, 0); return t / n; };

describe.skipIf(!GODLEE)("God Lee breeding", { timeout: 60000 }, () => {
  it("parents trained as far as they can go have babies with more stars", () => {
    const [a, b] = pair("reedcat", "fen-wadeskin"), [c, d] = pair("reedcat", "fen-wadeskin", (k) => { k.trained = k.potential.map((p) => trainCap(p)); });
    expect(stars(c, d)).toBeGreaterThan(stars(a, b) + 1.5); // gentler since critter audit 08: a line used to hit 35 stars in two generations, now growth takes several
  });
  it("a story friend's baby is stronger and always has a rare gift", () => {
    const [a, b] = pair("mistwing", "reedcat"), puff = { ...a, id: "gl-puffwing" };
    expect(stars(puff, b)).toBeGreaterThan(stars(a, b) + 3);
    expect(breed(puff, b, { rng })!.traits.length).toBeGreaterThan(0);
  });
  it("well-trained lines grow over several generations, not two", () => {
    let [a, b] = pair("reedcat", "reedcat", (k) => { k.trained = k.potential.map((p) => trainCap(p)); });
    for (let g = 0; g < 2; g++) { const x = breed(a, b, { rng })!, y = breed(a, b, { rng })!; a = { ...a, id: "a", potential: x.potential, trained: x.potential.map((p) => trainCap(p)) }; b = { ...b, id: "b", potential: y.potential, trained: y.potential.map((p) => trainCap(p)) }; }
    expect(a.potential.reduce((p, q) => p + q, 0)).toBeLessThan(35);
  });
  it("a secret critter needs its circumstances, and even then is rare", () => {
    const glim = SECRETS.find((x) => x.id === "sx-glimmerpaw")!;
    const [a, b] = pair("reedcat", "reedcat"), [c, d] = pair("reedcat", "reedcat", (k) => { k.bond = 100; });
    expect(secretsFor(a, b, { rng }).map((x) => x.id)).not.toContain(glim.id);
    expect(secretsFor(c, d, { rng }).map((x) => x.id)).toContain(glim.id);
    let got = 0; for (let i = 0; i < 2000; i++) if (breed(c, d, { rng })!.species === glim.id) got++;
    expect(got / 2000).toBeGreaterThan(0.05); expect(got / 2000).toBeLessThan(0.2);
    let none = 0; for (let i = 0; i < 500; i++) if (breed(a, b, { rng })!.species === glim.id) none++;
    expect(none).toBe(0);
  });
});

// Release audit, 23 December: the second friend of a kind was written over the first
it.runIf(GODLEE)("two trips can each bring home a friend of the same kind, and both stay", () => {
  const e = EXPEDITIONS.find((x) => x.finds?.length); expect(e).toBeDefined();
  const one: Expedition = { ...e!, days: 1, finds: [e!.finds![0]] }; EXPEDITIONS[EXPEDITIONS.indexOf(e!)] = one;
  const kith: Record<string, Kith> = { a: wildKith("reedcat", 25, () => 0.5, "a") }, f: Record<string, string | number | boolean> = {};
  for (let i = 0; i < 3; i++) { send(f, kith.a, one); expeditionDay(f, kith, () => 0); }
  expect(Object.keys(kith).filter((x) => x.startsWith("trip-")).length).toBe(3);
});
