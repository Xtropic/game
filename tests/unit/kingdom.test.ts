import { describe, expect, it } from "vitest";
import { REALMS, REALM, attackResult, canAttack, defence, kingdomDay, marchOf, odds, owner, siegeResult } from "../../src/edition/kingdom";
import { NEUTRAL } from "../../src/cast/attributes";

describe("God Lee kingdom", () => {
  it("every realm's neighbours exist and are neighbours back", () => {
    for (const r of REALMS) for (const n of r.next) { expect(REALM[n], `${r.id} -> ${n}`).toBeTruthy(); expect(REALM[n].next, `${n} back to ${r.id}`).toContain(r.id); }
  });
  it("realms join as the story reaches them; forts start the Armada's", () => {
    const f = { stage: "g40", "chair.nan": true };
    expect(owner(f, "cloudspire")).toBe("lee"); expect(owner(f, "emberglen")).toBe("far"); expect(owner(f, "grey-watch")).toBe("grey");
    expect(canAttack(f, "grey-watch")).toBe(true); expect(canAttack(f, "cinder-fort")).toBe(false);
  });
  it("a march is announced, comes nearer, and lands", () => {
    const f: Record<string, string | number | boolean> = { stage: "g40", "chair.nan": true };
    let rolls = 0; const rng = () => (rolls++ === 0 ? 0.1 : 0.5);
    let out = kingdomDay(f, 0, () => undefined, 0, rng);
    expect(out.coin).toBeGreaterThan(0);
    const m = marchOf(f); expect(m?.left).toBe(2); expect(out.lines.join(" ")).toMatch(/marching/);
    out = kingdomDay(f, 0, () => undefined, 0, () => 0.5); expect(marchOf(f)?.left).toBe(1);
    out = kingdomDay(f, 0, () => undefined, 0, () => 0.5); expect(marchOf(f)).toBeUndefined();
    expect(out.lines.join(" ")).toMatch(/held|fallen|broke through/);
  });
  it("walls and a garrison make a realm far safer", () => {
    const f = { stage: "g40", "kd.wall.cloudspire": 2 };
    expect(defence(f, "cloudspire", NEUTRAL)).toBeGreaterThan(defence({ stage: "g40" }, "cloudspire") + 8);
    expect(odds(14, 7)).toBe(1); expect(odds(4, 9)).toBeLessThan(0.2);
  });
  it("a lost realm can be won back, and a won fort pays once", () => {
    const f: Record<string, string | number | boolean> = { stage: "g40" };
    siegeResult(f, { from: "grey-watch", to: "cloudspire", left: 0 }, () => undefined, () => 0);
    expect(owner(f, "cloudspire")).toBe("grey"); expect(canAttack(f, "cloudspire")).toBe(true);
    const a = attackResult(f, "grey-watch", true); expect(owner(f, "grey-watch")).toBe("lee"); expect(a.coin).toBeGreaterThan(40);
    expect(attackResult(f, "grey-watch", true).coin).toBe(20);
  });
});
