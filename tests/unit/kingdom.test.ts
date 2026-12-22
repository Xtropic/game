import { describe, expect, it } from "vitest";
import { REALMS, REALM, MAP_AT, attackResult, canAttack, canBetray, defence, spireArmy, kingdomDay, kingdomOpen, marchOf, need, odds, owner, siegeResult } from "../../src/edition/kingdom";
import story from "../../data/godlee/story.json";
import type { Story } from "../../src/story/story";
import { mapSeen } from "../../src/ui/mapFog";
import { seeded } from "../../src/battle/rules";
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
  it("bandit country can be claimed, and must be held or it rises up", () => {
    const f: Record<string, string | number | boolean> = { stage: "g35", "chair.nan": true };
    expect(owner(f, "bramble-downs")).toBe("wild"); expect(canAttack(f, "bramble-downs")).toBe(true);
    expect(owner(f, "wreck-reef")).toBe("far");
    attackResult(f, "bramble-downs", true); expect(owner(f, "bramble-downs")).toBe("lee"); expect(need(f, "bramble-downs")).toBe(3);
    for (let d = 0; d < 3; d++) kingdomDay(f, 0, () => undefined, 0, () => 0.9);
    expect(owner(f, "bramble-downs")).toBe("wild");
    attackResult(f, "bramble-downs", true); f["kd.wall.bramble-downs"] = 1;
    for (let d = 0; d < 3; d++) kingdomDay(f, 0, () => undefined, 0, () => 0.9);
    expect(owner(f, "bramble-downs")).toBe("lee");
  });
  it("a friend's town won back from the Armada is glad to be free, and never throws Lee out", () => {
    const f: Record<string, string | number | boolean> = { stage: "g40", "chair.nan": true, "kd.own.clanghammer": "grey" };
    const a = attackResult(f, "clanghammer", true); expect(a.line).toMatch(/free/); expect(a.line).not.toMatch(/rise up/);
    for (let d = 0; d < 10; d++) kingdomDay(f, 0, () => undefined, 0, () => 0.9);
    expect(owner(f, "clanghammer")).toBe("lee");
  });
  it("a land Lee has made amends with stays his friend", () => {
    const S = (story as unknown as Story).scripts, sets = (steps: unknown): Record<string, unknown>[] => Array.isArray(steps) ? steps.flatMap(sets) : steps && typeof steps === "object" ? ["set" in steps ? (steps as { set: Record<string, unknown> }).set : {}, ...Object.values(steps).flatMap(sets)] : [];
    for (const land of ["clanghammer", "emberglen", "sunmarch", "cloudspire"]) {
      const mended = sets(S[`amends.${land}.1`]).find((x) => x[`kd.mended.${land}`]); expect(mended, land).toBeTruthy();
      const f = { stage: "g69", "chair.nan": true, [`kd.broken.${land}`]: true, [`kd.own.${land}`]: "lee", [`kd.was.${land}`]: "rival", "kd.lastNews": "They won't stand with Lee now.", ...mended } as Record<string, string | number | boolean>;
      for (let d = 0; d < 10; d++) { kingdomDay(f, 0, () => undefined, 0, () => 0.9); expect(owner(f, land), `${land} after ${d + 1} days`).toBe("lee"); expect(need(f, land)).toBe(0); }
    }
  });
  it("a rift's land is in the ledger the day the rift opens", () => {
    for (const [land, st] of [["clanghammer", 35], ["emberglen", 60], ["sunmarch", 70], ["cloudspire", 35]] as const) { const f = { stage: `g${st}`, "chair.nan": true, [`kd.rift.${land}`]: true }; expect(kingdomOpen(f), land).toBe(true); expect(canBetray(f, land), land).toBe(true); expect(mapSeen(f, ...MAP_AT[land]), land).toBe(true); }
  });
  it("a player who leaves the ledger alone never loses Puddlebrook, nor more than two of his friends' regions", () => {
    for (let seed = 1; seed <= 40; seed++) {
      const f: Record<string, string | number | boolean> = { stage: "g30", "chair.nan": true }, rng = seeded(seed);
      for (let st = 30; st <= 70; st++) { f.stage = `g${st}`; kingdomDay(f, 0, () => undefined, 0, rng); }
      const lost = REALMS.filter((r) => !r.fort && !r.wild && owner(f, r.id) === "grey").map((r) => r.id); expect(lost.length).toBeLessThanOrEqual(2); expect(lost).not.toContain("puddlebrook");
    }
  });
  it("an ally can be marched on only in a story rift, and it breaks the alliance", () => {
    const f: Record<string, string | number | boolean> = { stage: "g40", "chair.nan": true };
    expect(canBetray(f, "clanghammer")).toBe(false);
    f["kd.rift.clanghammer"] = true; expect(canBetray(f, "clanghammer")).toBe(true);
    attackResult(f, "clanghammer", true);
    expect(f["kd.broken.clanghammer"]).toBe(true); expect(owner(f, "clanghammer")).toBe("lee"); expect(owner(f, "lower-works")).toBe("rival");
    expect(need(f, "clanghammer")).toBeGreaterThan(need({ ...f, "kd.was.clanghammer": "wild" }, "clanghammer"));
    expect(canAttack(f, "lower-works")).toBe(false); // a broken land can be invaded only after the main game (Mathew 2026-12-21)
    expect(canAttack({ ...f, stage: "g110" }, "lower-works")).toBe(true);
  });
  it("every region on Lee's banner is in a land the map shows", () => {
    for (const r of REALMS) if (r.from && !r.wild) expect(mapSeen({ stage: `g${r.from}` }, ...MAP_AT[r.id]), r.id).toBe(true);
    for (const r of REALMS) expect(MAP_AT[r.id], r.id).toBeTruthy();
  });
  it("the last battle is harder for each broken alliance", () => {
    const def = { ours: [{ id: "hq" }, { id: "clang" }, { id: "sun" }], theirs: [{ level: 13 }] };
    expect(spireArmy(def, {})).toBe(def);
    const two = spireArmy(def, { "kd.broken.clanghammer": true, "kd.broken.sunmarch": true });
    expect(two.ours.map((c) => c.id)).toEqual(["hq"]); expect(two.theirs[0].level).toBe(15);
  });
});
