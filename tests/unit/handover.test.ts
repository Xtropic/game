import { describe, expect, it } from "vitest";
import { Gather, readSquares, squares, toParts } from "../../src/core/handover";

/** Draws a code as a picture and reads it back, as the phone does. */
const seen = (part: Uint8Array): Uint8Array | null => {
  const s = squares(part), px = 4, n = (s.length + 8) * px, data = new Uint8ClampedArray(n * n * 4).fill(255);
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (s[Math.floor(y / px) - 4]?.[Math.floor(x / px) - 4]) data.fill(0, (y * n + x) * 4, (y * n + x) * 4 + 3);
  return readSquares({ data, width: n, height: n });
};
const save = (flags: number) => JSON.stringify({ version: 4, place: { map: "gl-puddlebrook", x: 1, y: 2 }, name: "Zoë ✨", flags: Object.fromEntries(Array.from({ length: flags }, (_, i) => [`k${(i * 7919) % 99991}.${i}`, i % 3 ? true : i * 31])) });

describe("carrying a game to a phone", () => {
  it("a small save is one code, and comes back exactly", async () => {
    const parts = await toParts(save(10)), g = new Gather(); expect(parts.length).toBe(1);
    expect(g.add(seen(parts[0])!)).toBe("new"); expect(await g.text()).toBe(save(10));
  });
  it("a big save comes back from several codes, photographed in any order and more than once", async () => {
    const parts = await toParts(save(700)), g = new Gather(); expect(parts.length).toBeGreaterThan(3);
    for (const p of [...parts].reverse()) { expect(g.add(seen(p)!)).toBe("new"); expect(g.add(p)).toBe("again"); }
    expect(g.done).toBe(true); expect(await g.text()).toBe(save(700));
  });
  it("never mixes two saves, and refuses other codes and damaged data", async () => {
    const a = await toParts(save(700)), b = await toParts(save(701)), g = new Gather();
    g.add(a[0]); g.add(b[1]); expect(g.have).toBe(1); expect(g.next).toBe(1);
    expect(g.add(new TextEncoder().encode("https://example.com"))).toBe("no");
    const one = (await toParts(save(5)))[0], h = new Gather(); one[20] ^= 1; h.add(one); expect(await h.text()).toBe(null);
  });
});
