// The faults the second story audit found (docs/audits/story-round-02.md) that code can check.
import { describe, expect, it } from "vitest";
import { canAttack, kingdomDay, marchOf, owner } from "../../src/edition/kingdom";
import { autoJoins, recruitAttrs } from "../../src/edition/company";
import { holds } from "../../src/story/story";
import { ARMY_BATTLES, createArmy, give, live, tick, withoutAbsent } from "../../src/army/army";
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
  it("the Clanghammer pass can be won without her: somebody else takes her place, and simple orders are enough", () => {
    const def = withoutAbsent(ARMY_BATTLES["gl-pass"], {}), ids = (f: F) => withoutAbsent(ARMY_BATTLES["gl-pass"], f).ours.map((c) => c.id);
    expect(ids({ "recruited.hetty": true })).toContain("tinkers"); expect(ids({ "recruited.hetty": true })).not.toContain("stokers");
    expect(ids({})).not.toContain("tinkers");
    for (let sd = 1; sd <= 3; sd++) {
      const s = createArmy(def, { hq: { attrs: recruitAttrs("snooze", 5) }, riveters: { attrs: recruitAttrs("snooze", 5) } }), r = seeded(sd);
      for (let i = 0; i < 3000 && !s.over; i++) {
        if (i % 40 === 0) for (const c of live(s, "ours")) { // now and then, everybody goes for the weakest near them
          const foe = live(s, "theirs").filter((e) => Math.hypot(e.x - c.x, e.y - c.y) < 9).sort((a, b) => a.men - b.men)[0]; if (foe) give(s, c.id, { kind: "attack", target: foe.id });
        }
        tick(s, 0.1, r);
      }
      expect(s.over, `seed ${sd}`).toBe("won");
    }
  });
});
