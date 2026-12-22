// God Lee's cities and towns (tools/godlee/cities.py), checked on what the game really loads: every tile, door, person,
// find and quest step can be reached with real tile collision and everybody standing in their place; every door leads
// somewhere and back; every quest can be played to its end from talking alone.
import { describe, expect, it } from "vitest";
import { StoryRunner, holds, type Actor, type Flags, type Step, type StoryHost } from "../../src/story/story";
import { MAPS } from "../../src/world/content";
import { TILE_DEFS, WorldMap } from "../../src/world/map";
import { CITIES } from "../../src/edition/cities";
import { HATS } from "../../src/edition/hats";
import { TRACKS, placeTheme } from "../../src/audio/music";
import godlee from "../../data/godlee/story.json";
import painted from "../../public-godlee/painted/index.json";
import type { Story } from "../../src/story/story";

const story = godlee as unknown as Story;
type At = [number, number];
const key = (x: number, y: number): string => `${x},${y}`;
const gotoOf = (steps: Step[]): { map: string; x: number; y: number } | undefined => { const g = steps.find((s) => "goto" in s); return g && "goto" in g ? g.goto : undefined; };
const onMap = (m: string): Actor[] => story.actors.filter((a) => a.map === m);

/** Everywhere Lee can walk on a map from a tile, with every actor in the way at once. */
function walk(m: string, from: At): Set<string> {
  const map = new WorldMap(MAPS[m]), full = new Set(onMap(m).map((a) => key(a.x, a.y))), seen = new Set<string>(), todo: At[] = [from];
  while (todo.length) {
    const [x, y] = todo.pop()!;
    if (seen.has(key(x, y)) || full.has(key(x, y)) || map.solidAt(x, y)) continue;
    seen.add(key(x, y)); todo.push([x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]);
  }
  return seen;
}
const beside = (s: Set<string>, x: number, y: number): boolean => s.has(key(x, y + 1)) || s.has(key(x, y - 1)) || s.has(key(x + 1, y)) || s.has(key(x - 1, y));

/** Talks to someone as the game would, always choosing the option `pick` likes best. Returns what was said. */
function talk(a: Actor, flags: Flags, pick: (label: string, i: number) => number = (_l, i) => -i): string[] {
  const said: string[] = [];
  const host: StoryHost = {
    where: () => ({ flags, map: a.map }), line: (_w, _n, t, done) => { said.push(t); done(); },
    choose: (_p, options, done) => { let best = 0; options.forEach((o, i) => { if (pick(o.label, i) > pick(options[best].label, best)) best = i; }); done(best); },
    fade: (_c, done) => done(), goto: (_m, _x, _y, _f, done) => done(), battle: (_id, done) => done(), follow: () => {}, toast: () => {}, changed: () => {}, end: () => {}, pay: () => true, openPage: () => {}, minigame: (id, done) => { flags[`won.${id}`] = true; done(); },
  };
  new StoryRunner(story, host).run(a.talk!); return said;
}

describe.each(CITIES.map((c) => [c.name, c] as const))("%s", (_name, c) => {
  const maps = [...c.maps, ...c.rooms];
  it("is painted, plays its land's music, and its rooms the soft version", () => {
    for (const m of maps) { expect((painted as Record<string, unknown>)[m], m).toBeTruthy(); expect(TRACKS[placeTheme(m)!], m).toBeTruthy(); }
    expect(placeTheme(c.maps[0])).toBe(`gl-${c.land}`); if (c.rooms.length) expect(placeTheme(c.rooms[0])).toBe(`gl-${c.land}-soft`);
  });
  it("every tile, person and thing can be walked to from every way in", () => {
    const ins = story.steps.flatMap((s) => { const g = gotoOf(s.do); return g && maps.includes(g.map) && s.map !== g.map ? [g] : []; });
    for (const m of maps) expect(ins.some((g) => g.map === m), `no way into ${m}`).toBe(true);
    for (const g of ins) {
      const seen = walk(g.map, [g.x, g.y]), map = new WorldMap(MAPS[g.map]), full = new Set(onMap(g.map).map((a) => key(a.x, a.y)));
      expect(seen.size, `${g.map} ${g.x},${g.y} is blocked`).toBeGreaterThan(5);
      const cut: string[] = [];
      for (let y = 0; y < map.height; y++) for (let x = 0; x < map.width; x++) if (!map.solidAt(x, y) && !seen.has(key(x, y)) && !full.has(key(x, y))) cut.push(key(x, y));
      expect(cut.length, `${g.map}: can't walk to ${cut.slice(0, 8)}`).toBeLessThan(c.rooms.includes(g.map) ? 3 : 1);
      for (const a of onMap(g.map)) if (!c.faraway?.includes(a.id)) expect(beside(seen, a.x, a.y), `${g.map}: can't get to ${a.id}`).toBe(true);
    }
  });
  it("every door and way out does something, and every way in has a way back", () => {
    for (const m of [...c.maps, ...c.rooms]) MAPS[m].rows.forEach((r, y) => [...r].forEach((ch, x) => {
      const k = MAPS[m].legend[ch]; if (k !== "door" && k !== "exit") return;
      const s = story.steps.find((s) => s.map === m && s.at[0] === x && s.at[1] === y); expect(s, `${k} at ${m} ${x},${y} does nothing`).toBeTruthy();
      const g = gotoOf(s!.do); if (!g) { expect(k, `${m} ${x},${y}`).toBe("door"); return; }
      expect(new WorldMap(MAPS[g.map]).solidAt(g.x, g.y), `${m} ${x},${y} leads into something solid`).toBe(false);
      const back = story.steps.filter((t) => t.map === g.map && gotoOf(t.do)?.map === m && Math.abs(t.at[0] - g.x) + Math.abs(t.at[1] - g.y) <= 3);
      expect(back.length, `no way back from ${g.map} to ${m}`).toBeGreaterThan(0);
    }));
  });
  it("joins the old town both ways", () => {
    for (const f of c.from) {
      expect(story.steps.some((s) => s.map === f && c.maps.includes(gotoOf(s.do)?.map ?? "")), `${f} has no way in`).toBe(true);
      const inn = story.steps.filter((s) => c.maps.includes(s.map) && gotoOf(s.do)?.map === f); expect(inn.length, f).toBeGreaterThan(0);
      for (const s of inn) { const g = gotoOf(s.do)!; const seen = walk(f, [g.x, g.y]); expect(seen.size, `${f} ${g.x},${g.y} is cut off`).toBeGreaterThan(60); }
    }
  });
  it("every find can be found once, and pays", () => {
    for (const f of c.finds.filter((f) => !f.endsWith(".done"))) {
      const a = story.actors.find((a) => maps.includes(a.map) && a.when && [a.when.not ?? []].flat().includes(f)); expect(a, f).toBeTruthy();
      const flags: Flags = { stage: "g21" }; expect(holds(a!.when, { flags, map: a!.map }), f).toBe(true); talk(a!, flags); expect(flags[f], f).toBe(true); expect(holds(a!.when, { flags, map: a!.map })).toBe(false);
    }
    for (const h of c.hats) { expect(HATS.some((x) => x.id === h.id)).toBe(true); expect(c.finds.includes(`hat.${h.id}`) || JSON.stringify(story.actors).includes(`"hat.${h.id}":true`), h.id).toBe(true); }
  });
  it("nobody speaks in asterisks", () => { const bad = JSON.stringify(story.actors.filter((a) => maps.includes(a.map))).match(/"text":"[^"]*\*[^"]*/g); expect(bad).toBeNull(); });
  it.each(c.quests.map((q) => [q.name, q] as const))("whoever gave \"%s\" reminds Lee of the step he is on", (_n, q) => {
    const giver = story.actors.find((a) => a.id === q.giver)!, talkText = (v: unknown, f: Flags): string => JSON.stringify(v, (_k, x) => (x && typeof x === "object" && "if" in x ? (holds(x.if, { flags: f, map: giver.map }) ? x.then : x.else ?? []) : x));
    for (let k = 1; k <= q.steps.length; k++) {
      const f: Flags = { stage: "g36" }; for (let i = 1; i <= k; i++) f[`quest.${q.id}.${i}`] = true;
      const seen = talkText(giver.talk, f); if (k > 1) expect(seen, `step ${k}`).not.toContain(JSON.stringify(q.steps[0]).slice(1, -1));
      if (seen.includes("I'm on it")) expect(seen, `step ${k}`).toContain(JSON.stringify(q.steps[k - 1]).slice(1, -1));
    }
  });
  it.each(c.quests.map((q) => [q.name, q] as const))("the quest \"%s\" can be played to its end, before the council and after it", (_n, q) => {
    for (const council of [false, true]) {
      const flags: Flags = { stage: council ? "g36" : "g21"/* Sunmarch shares its water once it has some */, glQanat: true, ...(q.needs ? { [q.needs]: true } : {}), ...(council ? { "chair.nan": true } : {}) };
      const shown = (): Actor[] => story.actors.filter((a) => a.talk && maps.includes(a.map) && holds(a.when, { flags, map: a.map }));
      const giver = story.actors.find((a) => a.id === q.giver)!;
      const yes = (l: string, i: number): number => (l === "Just chat" ? 50 : l === "Not now" || l === "I'm on it" ? -99 : -i); // take the job; "just chat" gets past a reminder
      talk(giver, flags, yes); expect(flags[`quest.${q.id}.1`], "the giver asks").toBe(true);
      const wants = (a: Actor): boolean => JSON.stringify(a.talk).includes(`quest.${q.id}.`);
      for (let k = 1; k <= q.steps.length; k++) {
        for (let hop = 0; hop < 20; hop++) { const runner = shown().find((a) => /run\d+-find$/.test(a.id) && a.id.startsWith(`q-${q.id}-`)); if (!runner) break; talk(runner, flags); } // a chase: from spot to spot
        for (const a of shown().filter((a) => wants(a) && (a.id !== giver.id || JSON.stringify(a.talk).includes(`"quest.${q.id}.${k + 1}":true`)))) {
          if (flags[`quest.${q.id}.${k + 1}`]) break;
          for (let t = 0; t < 4 && !flags[`quest.${q.id}.${k + 1}`]; t++) talk(a, flags, (l, i) => (l === "Just chat" ? (a.id === giver.id ? -99 : 50) : ((i + 3 - t) % 3))); // try each answer in turn; a step with the giver must never hide behind "just chat"
        }
        expect(flags[`quest.${q.id}.${k + 1}`], `step ${k}: ${q.steps[k - 1]}`).toBe(true);
      }
      const end = talk(giver, flags); expect(flags[`quest.${q.id}.end`]).toBe(true); expect(end.length).toBeGreaterThan(0);
      expect(talk(giver, flags).length, "and they still have something to say").toBeGreaterThan(0);
    }
  });
});

describe.each(["cloudspire", "sunmarch"])("%s is a city", (id) => {
  it("is as big and as full as Mathew asked", () => {
    const c = CITIES.find((c) => c.id === id)!;
    expect(c.maps.length).toBe(4); for (const m of c.maps) expect(MAPS[m].rows.length * MAPS[m].rows[0].length).toBeGreaterThanOrEqual(48 * 34);
    expect(c.rooms.length).toBeGreaterThanOrEqual(12); expect(c.people.length).toBeGreaterThanOrEqual(35); expect(c.finds.length).toBeGreaterThanOrEqual(25); expect(c.quests.length).toBeGreaterThanOrEqual(4);
  });
});

describe("Clanghammer is a city", () => {
  const c = CITIES.find((c) => c.id === "clanghammer")!;
  it("is as big and as full as Mathew asked", () => {
    expect(c.maps.length).toBe(4); for (const m of c.maps) expect(MAPS[m].rows.length * MAPS[m].rows[0].length).toBeGreaterThanOrEqual(48 * 34);
    expect(c.rooms.length).toBeGreaterThanOrEqual(12); expect(c.people.length).toBeGreaterThanOrEqual(35); expect(c.finds.length).toBeGreaterThanOrEqual(25); expect(c.quests.length).toBeGreaterThanOrEqual(4);
  });
  it("stands on rock over a gorge, never on clouds, and says nothing of what is to come", () => {
    for (const m of [...c.maps, ...c.from]) expect(Object.values(MAPS[m].legend), m).not.toContain("cloud");
    const said = JSON.stringify(story.actors.filter((a) => c.maps.includes(a.map) || c.rooms.includes(a.map))); expect(said).not.toMatch(/Kade|Skye|Umbrax|betray|Christmas/i);
  });
  it("everybody who minds goes cold once Lee has marched on it, shops and quest-givers too", () => {
    for (const id of ["canteen", "hob", "wick", "nuts", "washer", "foreman", "clocker"]) { const said = talk(story.actors.find((a) => a.id === `clanghammer-${id}`)!, { stage: "g110", "chair.nan": true, "kd.broken.clanghammer": true }); expect(said.length, id).toBe(1); }
  });
  it("Snooze's errand makes sense in either order", () => {
    const s = story.actors.find((a) => a.id === "snooze-lh")!, f: Flags = { stage: "g35", glEngine: true, "chair.snooze": true };
const no = (l: string, i: number): number => (l === "Not just now" ? 9 : -i);
    expect(talk(s, f, no).join()).toMatch(/STILL cold/); expect(f["ch.settled"]).toBe(true); expect(f["quest.chcold.1"]).toBeFalsy(); // turned down: she may talk of other things
    expect(talk(s, f).join()).toMatch(/Hurtlestone/); expect(talk(s, f).join()).toMatch(/time for them now/); expect(f["quest.chcold.1"]).toBe(true); expect(talk(s, f).join()).toMatch(/still cold, Lee/); f["ch.warm"] = true; expect(talk(s, f).join()).toMatch(/WARM/); expect(talk(s, f).join()).toMatch(/kettle/);
    const g: Flags = { stage: "g35", glEngine: true, "chair.snooze": true, "ch.warm": true }; expect(talk(s, g).join()).not.toMatch(/STILL|Hurtlestone/); expect(talk(s, g).join()).toMatch(/Hurtlestone/); expect(talk(s, g).join()).toMatch(/kettle/); // the mine only once the Old Workings are settled
  });
  it("follows the grey ships as the story goes on, and gives nothing away", () => {
    for (const id of ["clanghammer-gate", "clanghammer-telescope", "clanghammer-digger"]) {
      const a = story.actors.find((a) => a.id === id)!, first = ["g34", "g36", "g72", "g90", "g110"].map((stage) => talk(a, { stage, glEngine: stage !== "g34" })[0]);
      expect(new Set(first).size, id).toBe(5); expect(talk(a, { stage: "g70", glEngine: true })[0], `${id}: before the raid`).toBe(first[1]);
    }
    expect(JSON.stringify(story)).toContain('"clanghammer.done":true');
  });
  it("both banks of the canal can be walked, over the lock gate", () => { const seen = walk("gl-lowerworks", [15, 2]); expect(seen.has("28,16")).toBe(true); expect(seen.has("30,17")).toBe(true); });
});

describe("the city kit's maps", () => {
  it("use only tiles the game has, and nobody walks through a pine", () => {
    for (const c of CITIES) for (const m of c.maps) for (const k of Object.values(MAPS[m].legend)) { expect(TILE_DEFS[k as keyof typeof TILE_DEFS], `${m}: ${k}`).toBeTruthy(); expect(k, m).not.toBe("pines"); }
  });
});

describe("everybody in the story", () => {
  it("has an id of their own", () => {
    const ids = (godlee as unknown as Story).actors.map((a) => a.id), twice = ids.filter((id, i) => ids.indexOf(id) !== i);
    expect(twice).toEqual([]);
  });
});
