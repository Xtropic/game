import { describe, expect, it } from "vitest";
import { ARMY_BATTLES, createArmy, give, live, terrainAt, tick } from "../../src/army/army";
import { FIELDS, regionBattle, type Holder } from "../../src/army/fields";
import { seeded } from "../../src/battle/rules";
import { LOOKS } from "../../src/army/looks";
import { LANDS, REALMS } from "../../src/edition/kingdom";

// Mathew 2026-12-21: "each regions battlefield should look different or at least come from a selection of different battle field types"
const make = (id: string, attack: boolean, holder: Holder, level = 8) => { const r = REALMS.find((q) => q.id === id)!; return regionBattle(r, attack, holder, level, ARMY_BATTLES[attack ? "gl-assault" : "gl-defend"], LANDS[r.land] ?? r.name); };
const holders = (id: string): Holder[] => { const r = REALMS.find((q) => q.id === id)!; return r.wild ? ["bandits", "armada"] : r.fort ? ["armada"] : ["armada", "land"]; };

describe("kingdom battlefields", () => {
  it("every region has its own field: no two look the same, from at least ten kinds of ground", () => {
    expect(Object.keys(FIELDS).sort()).toEqual(REALMS.map((r) => r.id).sort());
    expect(new Set(Object.values(FIELDS).map((f) => f.type)).size).toBeGreaterThanOrEqual(10);
    for (const f of Object.values(FIELDS)) expect(LOOKS[f.look], f.look).toBeTruthy();
    expect(new Set(Object.values(FIELDS).map((f) => f.attack.terrain.join("\n"))).size).toBe(REALMS.length);
  });
  it("the ground is the land's own: sand in the desert, snow and ice in the north, lava by the volcano, and never plain grass there", () => {
    const want: Record<string, string[]> = { sunmarch: ["dunes", "gardens"], frostmoor: ["steppe", "icefield"], emberglen: ["lava", "terraces"], tidewhistle: ["tidal"], cloudspire: ["terraces"], clanghammer: ["works"], puddlebrook: ["downs"] };
    for (const r of REALMS) { if (want[r.land]) expect(want[r.land], r.id).toContain(FIELDS[r.id].type); }
    for (const [id, types] of Object.entries({ "red-dunes": ["dunes"], "dune-fort": ["dunes"], "wolf-steppe": ["steppe"], "ice-fort": ["icefield"], "ash-fields": ["lava"], "cinder-fort": ["lava"], "yak-pass": ["snowpass"], "wreck-reef": ["reef"] })) expect(types, id).toContain(FIELDS[id].type);
    for (const id of ["gl-headland", "gl-pass", "gl-spire", "gl-drill"]) expect(LOOKS[ARMY_BATTLES[id].look ?? ""], id).toBeTruthy();
  });
  it("bandits fight as themselves, and a land Lee breaks with fields its own people", () => {
    expect(make("wreck-reef", true, "bandits").theirs[0].name).toBe("Pirates");
    expect(make("cloudspire", true, "land").theirs.every((c) => c.name.startsWith("Cloudspire"))).toBe(true);
    expect(make("dune-fort", true, "armada").theirs.some((c) => c.name === "Fort troopers")).toBe(true);
    for (const r of REALMS) if (r.wild) expect(FIELDS[r.id].bandits.length, r.id).toBe(4);
  });
  it("on every field both sides can start, reach each other and finish the fight", () => {
    for (const r of REALMS) for (const attack of [true, false]) for (const h of attack ? holders(r.id) : ["armada" as Holder]) {
      const def = make(r.id, attack, h, 6), s = createArmy({ ...def, ours: def.ours.filter((c) => !c.if).concat([2, 3].map((n) => ({ ...def.ours[1], id: `extra${n}`, at: [9 + n * 3, 4.8] as [number, number] }))) }, {}), rng = seeded(4), at = `${r.id} ${attack ? "attack" : "defend"} ${h}`;
      for (const c of s.cos) expect(["wall", "water"], `${at}: ${c.name} starts in it`).not.toContain(terrainAt(s, c.x, c.y));
      for (const p of def.plan) for (const o of p.orders) { expect(def.theirs.some((c) => c.id === o.company), `${at}: ${o.company}`).toBe(true); for (const q of [o.to, ...(o.via ? [o.via] : [])]) expect(["wall", "water"], `${at}: sent into it`).not.toContain(terrainAt(s, q[0], q[1])); }
      for (let i = 0; i < 4200 && !s.over; i++) {
        if (i % 40 === 0) for (const c of live(s, "ours")) { const t = live(s, "theirs").sort((x, y) => Math.hypot(x.x - c.x, x.y - c.y) - Math.hypot(y.x - c.x, y.y - c.y))[0]; if (t) give(s, c.id, { kind: "attack", target: t.id }); }
        tick(s, 0.1, rng);
      }
      expect(s.over, `${at}: never finished`).toBeTruthy(); expect(s.cos.some((c) => c.kills > 0), `${at}: nobody met`).toBe(true);
    }
  }, 120000);
});
