// The faults the second story audit found (docs/audits/story-round-02.md) that code can check.
import { describe, expect, it } from "vitest";
import { canAttack, kingdomDay, marchOf, owner } from "../../src/edition/kingdom";
import { autoJoins, recruitAttrs } from "../../src/edition/company";
import { holds } from "../../src/story/story";
import { ARMY_BATTLES, createArmy, give, live, matchUp, playTrick, tick, withoutAbsent, type Company } from "../../src/army/army";
import { seeded } from "../../src/battle/rules";

type F = Record<string, string | number | boolean>;

describe("after the Spire falls", () => {
  it("a march already on the road is called off, no new one starts, and a lost city can still be won back", () => {
    const f: F = { stage: "g108", "chair.nan": true, "kd.march": "grey-watch>cloudspire:1", "kd.own.clanghammer": "grey" };
    expect(marchOf(f)).toBeUndefined();
    for (let d = 0; d < 40; d++) { if (d === 5) f.stage = "g110"; expect(kingdomDay(f, 0, () => undefined, 0, () => 0).lines.join(" ")).not.toMatch(/Armada/); }
    expect(f["kd.march"]).toBe(""); expect(owner(f, "cloudspire")).toBe("lee");
    expect(owner(f, "clanghammer")).toBe("grey"); expect(canAttack(f, "clanghammer")).toBe(true);
  });
});

describe("Hetty", () => {
  const joins = (f: F) => autoJoins(f, (w) => holds(w as never, { flags: f, quests: {} } as never));
  it("joins only once she has her colour back", () => {
    expect(joins({ stage: "g33", glNeedle: true, glHettyDone: true, glKeptLight: true })).not.toContain("hetty");
    expect(joins({ stage: "g33", glNeedle: true, glHettyDone: true, glGaveHetty: true })).toContain("hetty");
  });
  // Before the green arrows, a company of boiler stokers stood in for hers. Under the army branch's rules each extra friend brings an extra
  // foe, and who fights whom decides it: the pass is won without her, and the stokers let every wrong choice win as well, so they went.
  it("the Clanghammer pass can be won without her, or anybody else: following the green arrows is enough", () => {
    const def = withoutAbsent(ARMY_BATTLES["gl-pass"], {}), ids = (f: F) => withoutAbsent(ARMY_BATTLES["gl-pass"], f).ours.map((c) => c.id);
    expect(ids({ "recruited.hetty": true })).toContain("tinkers"); expect(ids({})).not.toContain("tinkers");
    for (const lv of [5, 8]) for (let sd = 1; sd <= 3; sd++) {
      const s = createArmy(def, { hq: { attrs: recruitAttrs("snooze", lv) }, riveters: { attrs: recruitAttrs("snooze", lv) } }, def.stratagems[0].id, 10), r = seeded(sd);
      for (let i = 0; i < 4000 && !s.over; i++) {
        if (i % 20 === 0) { // one order at a time, every two seconds
          const foes = live(s, "theirs"), worth = (c: Company, t: Company): number => Math.hypot(t.x - c.x, t.y - c.y) * 0.5 - 7 * matchUp(c.kind, t.kind) + 2 * live(s, "ours").filter((o) => o !== c && o.order.target === t.id).length;
          if (s.ready <= 0 && foes.some((t) => t.engaged > 0)) playTrick(s);
          for (const c of live(s, "ours")) { if (c.pending) continue; const now = foes.find((t) => t.id === c.order.target), t = [...foes].sort((a, b) => worth(c, a) - worth(c, b))[0]; if (t && (!now || worth(c, t) < worth(c, now) - 4)) { give(s, c.id, { kind: "attack", target: t.id }); break; } }
        }
        tick(s, 0.1, r);
      }
      expect(s.over, `level ${lv}, seed ${sd}`).toBe("won");
    }
  });
});
