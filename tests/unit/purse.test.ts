// Coins must go on mattering all the way through: the gifts in the whole story come to about one of everything in the shops (tools/godlee/purse.py).
import { describe, expect, it } from "vitest";
import story from "../../data/godlee/story.json";
import towns from "../../data/towns/shops.json";

interface Gift { coin: number; said: string }
const gifts = (o: unknown, near: unknown[] = []): Gift[] => {
  if (Array.isArray(o)) return o.flatMap((v) => gifts(v, o.slice(o.indexOf(v))));
  if (!o || typeof o !== "object") return [];
  const pay = (o as { pay?: number }).pay, own = pay && pay < 0 ? [{ coin: -pay, said: near.map((n) => (n as { toast?: string })?.toast ?? "").find((t) => /\d+ coin/.test(t)) ?? "" }] : [];
  return [...own, ...Object.values(o).flatMap((v) => gifts(v))];
};

describe("the gifts of coin", () => {
  const all = gifts([story.actors, story.scripts, story.steps]);
  it("come to about one of everything in the shops, all told", () => {
    const price = new Map<string, number>(); for (const [id, s] of Object.entries(towns.shops)) if (id.startsWith("gl-")) for (const [w, p] of s.wares as [string, number][]) price.set(w, p);
    const total = all.reduce((n, g) => n + g.coin, 0), shops = [...price.values()].reduce((a, b) => a + b, 0);
    expect(total).toBeGreaterThan(2400); expect(total).toBeLessThan(3300); expect(total / shops).toBeLessThan(1.2);
  });
  it("are what the message says they are", () => { for (const g of all) if (g.said) expect(g.said).toMatch(new RegExp(`\\b${g.coin} coin`)); });
});
