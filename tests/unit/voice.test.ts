import { describe, expect, it } from "vitest";
import { Voices, lineHash } from "../../src/audio/voice";
import { mapLines } from "../../src/world/lines";
import type { MapFile } from "../../src/world/map";
import { voicedLines } from "../../src/story/story";
import { STORY } from "../../src/world/content";

import index from "../../public/vo/index.json";

const maps = import.meta.glob<MapFile>("../../data/maps/*.json", { eager: true, import: "default" });
const mp3s = new Set(Object.keys(import.meta.glob("../../public/vo/*.mp3")).map((p) => p.split("/").pop()));
const idx = index as Record<string, string>;

describe("voice lines", () => {
  it("hashes like the recording tool (FNV-1a over UTF-16, quotes and spacing ignored)", () => {
    expect(lineHash("rhea", "Hello")).toBe(lineHash("rhea", "  “Hello”  "));
    expect(lineHash("rhea", "Hello")).not.toBe(lineHash("finch", "Hello"));
    expect(lineHash("rhea", "Hello")).toMatch(/^[0-9a-f]{8}$/);
    expect(lineHash("mum", "Night, Lochlann.")).toBe(lineHash("mum", "Night, Loughlan.")); // the recordings keep the old spelling
  });

  it("only plot-point lines are voiced, and every one of them is recorded (run tools/voice if this fails)", () => {
    const lines = voicedLines(STORY);
    expect(lines.length).toBeGreaterThan(40);
    expect(lines.every((l) => l.who !== "narrator")).toBe(true);
    for (const l of lines) {
      const h = lineHash(l.who, l.text);
      expect(idx[h], `${l.who}: ${l.text}`).toMatch(/^[0-9]+$/);
      expect(mp3s.has(`${h}.mp3`), `${h}.mp3 for ${l.text}`).toBe(true);
    }
    // everyday talk stays unvoiced: no recordings beyond the plot lines
    expect(Object.keys(idx).length).toBe(lines.length);
  });

  it("everyday lines on the maps are read, not heard", () => {
    expect(Object.keys(maps).length).toBeGreaterThan(0);
    const spoken = mapLines(Object.values(maps)[0]);
    for (const l of spoken) expect(idx[lineHash(l.who, l.text)]).toBeUndefined();
  });
});

describe("a build with no recordings", () => {
  const asked = async (index: Record<string, string>): Promise<string[]> => {
    const urls: string[] = [], real = globalThis.fetch;
    globalThis.fetch = (async (u: string) => { urls.push(u); return { ok: true, json: async () => (u.endsWith("index.json") ? index : {}) }; }) as never;
    try { await new Voices().load(); } finally { globalThis.fetch = real; }
    return urls;
  };
  it("doesn't ask for the packed voices it hasn't got", async () => {
    expect(await asked({})).toEqual(["vo/index.json"]);
    expect(await asked({ "1234abcd": "0123" })).toEqual(["vo/index.json", "vo/packs.json"]);
  });
});

describe("packed voices don't pile up in memory", () => {
  it("keeps the two packs used last, and lets go of each line once it is over", async () => {
    const lines = ["a", "b", "c"].map((t) => lineHash("mum", t));
    const packs = Object.fromEntries(lines.map((h, i) => [h, [i, 0, 1]])), index = Object.fromEntries(lines.map((h) => [h, "1"]));
    const real = { fetch: globalThis.fetch, Audio: globalThis.Audio, make: URL.createObjectURL, drop: URL.revokeObjectURL };
    const live = new Set<string>(); let n = 0, fetched = 0;
    globalThis.fetch = (async (u: string) => { if (u.includes("pack-")) fetched++; return { ok: true, json: async () => (u.endsWith("index.json") ? index : packs), arrayBuffer: async () => new ArrayBuffer(4) }; }) as never;
    globalThis.Audio = class { src = ""; volume = 1; ended = false; paused = false; play() { return Promise.resolve(); } pause() { /* silent */ } } as never;
    URL.createObjectURL = () => { const u = `blob:${n++}`; live.add(u); return u; }; URL.revokeObjectURL = (u) => { live.delete(u); };
    try {
      const v = new Voices(), kept = () => (v as unknown as { packData: Map<number, unknown> }).packData.size; await v.load();
      const say = async (t: string) => { expect(v.play("mum", t)).toBe(true); await new Promise((r) => setTimeout(r)); };
      for (const t of ["a", "b", "a", "b", "c"]) { await say(t); expect(live.size).toBe(1); expect(kept()).toBeLessThanOrEqual(2); }
      expect(fetched).toBe(3);
      await say("a"); expect(fetched).toBe(4); // let go when "c" came, so fetched again (from the browser's own store)
      v.stop(); expect(live.size).toBe(0);
    } finally { globalThis.fetch = real.fetch; globalThis.Audio = real.Audio; URL.createObjectURL = real.make; URL.revokeObjectURL = real.drop; }
  });
});

describe("the narrator is heard", () => {
  it("finds a narrator line under the empty name the story and its recordings use", async () => {
    const real = { fetch: globalThis.fetch, Audio: globalThis.Audio }, index = { [lineHash("", "The lamp turns.")]: "1", [lineHash("mum", "Rest, Lee.")]: "1" };
    globalThis.fetch = (async (u: string) => ({ ok: u.endsWith("index.json"), json: async () => index })) as never;
    globalThis.Audio = class { src = ""; volume = 1; play() { return Promise.resolve(); } pause() { /* silent */ } } as never;
    try {
      const v = new Voices(); await v.load();
      expect(v.has("narrator", "The lamp turns.")).toBe(true); expect(v.play("narrator", "The lamp turns.")).toBe(true);
      expect(v.play("mum", "Rest, Lee.")).toBe(true);
      expect(v.play("narrator", "Rest, Lee.")).toBe(false); expect(v.play("wren", "The lamp turns.")).toBe(false);
      v.stop();
    } finally { globalThis.fetch = real.fetch; globalThis.Audio = real.Audio; }
  });
});
