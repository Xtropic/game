import { describe, it, expect } from "vitest";
import { PottleGame, WhyGame, CHAINS, LEVELS, LightPuzzle, parOf, lightRank, ShadowGame, SHAPES } from "../../src/edition/minis";
import { FIELD_NOTES } from "../../src/edition/fieldNotes";

const seeded = (s: number) => () => { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; };

describe("Mr Pottle Says", () => {
  it("starts at 3, grows by one, ends on a slip", () => {
    const g = new PottleGame(seeded(1));
    expect(g.seq.length).toBe(3);
    for (let r = 0; r < 12; r++) {
      expect(g.shown.filter((s) => s.hmm).map((s) => s.move)).toEqual(g.seq);
      for (let i = 0; i < g.seq.length - 1; i++) expect(g.press(g.seq[i])).toBe("ok");
      expect(g.press(g.seq[g.seq.length - 1])).toBe("round");
      g.next();
    }
    expect(g.best).toBe(14); expect(g.rank()).toBe(5);
    const wrong = (["tip", "hop", "spin", "bow"] as const).find((m) => m !== g.seq[0])!;
    expect(g.press(wrong)).toBe("wrong"); expect(g.over).toBe(true);
  });
  it("shows decoys from round 3", () => {
    let any = false;
    for (let s = 1; s < 30; s++) { const g = new PottleGame(seeded(s)); g.next(); g.next(); for (let i = 0; i < 4; i++) g.next(); if (g.shown.some((x) => !x.hmm)) any = true; }
    expect(any).toBe(true);
  });
});

describe("Jude's Why Chain", () => {
  it("every chain has 5 steps with three different answers and a real note", () => {
    const ids = new Set(FIELD_NOTES.map((n) => n.id));
    for (const c of CHAINS) {
      expect(c.steps.length).toBe(5);
      expect(ids.has(c.note)).toBe(true);
      for (const s of c.steps) expect(new Set([s.right, ...s.wrong]).size).toBe(3);
    }
  });
  it("the true answer isn't simply the longest one", () => {
    const steps = CHAINS.flatMap((c) => c.steps);
    const longest = steps.filter((s) => s.right.length > Math.max(...s.wrong.map((w) => w.length))).length;
    expect(longest / steps.length).toBeLessThan(0.7);
  });
  it("all right quickly is Legend, slow is Master, 3 of 5 is Pro", () => {
    const g = new WhyGame(seeded(3));
    while (!g.done) g.pick(g.answer, 4);
    expect(g.total).toBe(5); expect(g.rank()).toBe(5); expect(g.perfect.length).toBe(1);
    const h = new WhyGame(seeded(4)); while (!h.done) h.pick(h.answer, 12); expect(h.rank()).toBe(4);
    const k = new WhyGame(seeded(5)); let n = 0; while (!k.done) k.pick(n++ < 2 ? (k.answer + 1) % 3 : k.answer, 2); expect(k.rank()).toBe(2);
  });
});

describe("Light Bender", () => {
  it("8 levels, each starts unsolved and can be solved", () => {
    expect(LEVELS.length).toBe(8);
    for (const lv of LEVELS) {
      expect(new LightPuzzle(lv).solved()).toBe(false);
      const p = parOf(lv); expect(Number.isFinite(p)).toBe(true); expect(p).toBeGreaterThan(0);
    }
  });
  it("ranks", () => {
    expect(lightRank(8, 8)).toBe(5); expect(lightRank(8, 2)).toBe(4); expect(lightRank(5, 0)).toBe(3); expect(lightRank(3, 0)).toBe(2); expect(lightRank(1, 0)).toBe(1);
  });
});

describe("Shadow Cave", () => {
  it("each round has 3 different options including the answer; hard rounds share a front shadow", () => {
    for (let s = 1; s < 40; s++) {
      const g = new ShadowGame(seeded(s));
      g.rounds.forEach((r, i) => {
        expect(new Set(r.options).size).toBe(3);
        expect(r.options).toContain(r.answer);
        const same = r.options.filter((o) => o.front === r.answer.front).length;
        expect(same).toBe(r.needsTop ? 2 : 1);
        if (r.needsTop) { expect(i % 2).toBe(1); expect(new Set(r.options.filter((o) => o.front === r.answer.front).map((o) => o.top)).size).toBe(2); }
      });
    }
  });
  it("perfect play is Legend; a wasted lamp drops to Master", () => {
    const g = new ShadowGame(seeded(7));
    while (!g.done) { if (g.round.needsTop) g.lightTop(); g.pick(g.round.options.indexOf(g.round.answer)); }
    expect(g.rank()).toBe(5);
    const h = new ShadowGame(seeded(7));
    while (!h.done) { h.lightTop(); h.pick(h.round.options.indexOf(h.round.answer)); }
    expect(h.rank()).toBe(h.rounds.every((r) => r.needsTop) ? 5 : 4);
  });
  it("shapes are distinct by front+top", () => {
    expect(new Set(SHAPES.map((s) => s.front + s.top)).size).toBe(SHAPES.length);
  });
});
