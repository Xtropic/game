import { describe, expect, it } from "vitest";
import { MAPS } from "../../src/world/content";
import godlee from "../../data/godlee/story.json";
import company from "../../data/godlee/company.json";

type Node = unknown;
const story = godlee as unknown as { actors: { id: string; map: string; talk?: Node[]; when?: Record<string, unknown> }[]; scripts: Record<string, Node[]>; steps: { do: Node[] }[]; zones: { do: Node[] }[] };
const people = company as unknown as { id: string; ask?: string; when?: { flag?: string | string[] } }[];

/** Every flag set to true anywhere in the story: scripts, actors' talk, steps and zones, down every branch. */
function flagsSet(): Set<string> {
  const out = new Set<string>();
  const walk = (x: Node): void => {
    if (Array.isArray(x)) { x.forEach(walk); return; }
    if (!x || typeof x !== "object") return;
    const o = x as Record<string, unknown>;
    if (o.set && typeof o.set === "object") for (const [k, v] of Object.entries(o.set as Record<string, unknown>)) if (v === true) out.add(k);
    Object.values(o).forEach(walk);
  };
  walk(story.scripts); walk(story.actors.map((a) => a.talk)); walk(story.steps.map((s) => s.do)); walk(story.zones.map((z) => z.do));
  return out;
}

describe("God Lee recruits and their quests", () => {
  it("has at least 55 recruits", () => {
    expect(people.length).toBeGreaterThanOrEqual(55);
    expect(new Set(people.map((p) => p.id)).size).toBe(people.length);
  });
  it("every recruit has a way to join: a chair, a story condition the story can meet, or a script that sets recruited.<id>", () => {
    const set = flagsSet();
    for (const p of people) {
      if (p.ask) { expect(set.has(`recruited.${p.id}`), `${p.id}: nothing sets recruited.${p.id}`).toBe(true); continue; }
      expect(p.when, `${p.id}: no way to join`).toBeTruthy();
      const flags = [p.when!.flag ?? []].flat();
      expect(flags.length, p.id).toBeGreaterThan(0);
      for (const f of flags) expect(set.has(f), `${p.id}: nothing sets ${f}`).toBe(true);
    }
  });
  it("every quest giver, quest glint and story recruit stands on a map that exists", () => {
    const ids = new Set(people.filter((p) => p.ask).map((p) => p.ask!));
    const quest = story.actors.filter((a) => a.id.startsWith("q-") || ids.has(a.id));
    expect(quest.length).toBeGreaterThan(40);
    for (const a of quest) expect(MAPS[a.map], `${a.id} on ${a.map}`).toBeTruthy();
    for (const id of ids) expect(story.actors.some((a) => a.id === id), `no actor ${id}`).toBe(true);
  });
  it("a quest's glints only show while that step is under way", () => {
    for (const a of story.actors.filter((a) => /^q-.*-(find|fight)$/.test(a.id))) {
      const w = a.when as { flag: string[]; not: string[] };
      const step = w.flag.find((f) => f.startsWith("quest."))!;
      const [, id, k] = step.split(".");
      expect(w.not).toContain(`quest.${id}.${Number(k) + 1}`);
      expect(w.not).toContain(`recruited.${id}`);
    }
  });
});
