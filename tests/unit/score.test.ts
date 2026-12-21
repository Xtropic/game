import { describe, expect, it, vi } from "vitest";
import { TRACKS, TRACK_NAMES, audio, foeTheme, placeTheme, resolveTrack, trackFor } from "../../src/audio/music";
import godlee from "../../data/godlee/story.json";

describe("God Lee's score", () => {
  it("every track plays a minute of notes that are all real numbers", () => {
    const bad: string[] = [];
    const spy = vi.spyOn(audio, "voice").mockImplementation((kind, m, t, dur, vel) => {
      if (![m, t, dur, vel].every(Number.isFinite) || dur <= 0 || vel < 0 || vel > 1) bad.push(`${kind} ${m} ${t} ${dur} ${vel}`);
    });
    for (const [name, tr] of Object.entries(TRACKS)) {
      const e = 60 / tr.bpm / 2, steps = Math.ceil(60 / e);
      let count = 0;
      spy.mockClear();
      for (let n = 0; n < steps; n++) try { tr.play(n, n * e, null as unknown as AudioNode, e); } catch (err) { bad.push(`${name} step ${n}: ${err}`); }
      count = spy.mock.calls.length;
      expect(count / steps, `${name} plays about as many notes as the other tracks`).toBeLessThan(6);
    }
    spy.mockRestore();
    expect(bad).toEqual([]);
  }, 30000);
  it("God Lee plays its own score for the Lull's moods and fights; the Lull keeps its own", () => {
    expect(resolveTrack("tender", true)).toBe("gl-tender");
    expect(resolveTrack("dread", true)).toBe("gl-menace");
    expect(resolveTrack("boss", true)).toBe("gl-boss");
    expect(resolveTrack("tender", false)).toBe("tender");
    expect(resolveTrack("wonder", false)).toBe("gl-wonder");
    for (const m of ["wonder", "funny", "heroic", "triumph", "sad", "menace", "mystery"]) expect(TRACKS[resolveTrack(m)], m).toBeTruthy();
    expect(trackFor("gl-shed", "home", "funny")).toBe("funny");
    // place and enemy themes are real tracks
    for (const m of ["gl-puddlebrook-soft", "gl-greyford-grey", "gl-boss", "gl-skarra", "gl-armada", "gl-warden", "gl-scouts", "gl-bandits"]) expect(TRACKS[m], m).toBeTruthy();
    expect(placeTheme("gl-greyvillage", {})).toBe("gl-greyford-grey");
    expect(placeTheme("gl-greyvillage", { glNeedle: true })).toBe("gl-greyford");
    expect(placeTheme("gl-in-bakery")).toBe("gl-puddlebrook-soft");
    expect(foeTheme("gl-skarra9")).toBe("gl-skarra");
    expect(foeTheme("gl-spire")).toBe("gl-warden");
    expect(foeTheme("gl-wild-cloud")).toBe("gl-bandits");
    for (const id of Object.values({ a: placeTheme("gl-puddlebrook"), b: foeTheme("gl-umbrax") })) expect(TRACKS[id!], id).toBeTruthy();
  });
  it("every God Lee cue is a real track, and most scenes with a few lines have one", () => {
    const names = new Set(TRACK_NAMES());
    const s = godlee as unknown as { scripts: Record<string, unknown[]>; moods: { scenes: Record<string, string>; stages: Record<string, string> } };
    const inline: string[] = [];
    const walk = (x: unknown): void => { if (Array.isArray(x)) x.forEach(walk); else if (x && typeof x === "object") { const o = x as Record<string, unknown>; if (typeof o.mood === "string") inline.push(o.mood); Object.values(o).forEach(walk); } };
    walk(s.scripts);
    for (const m of [...inline.filter(Boolean), ...Object.values(s.moods.scenes), ...Object.values(s.moods.stages)]) expect(names.has(m), m).toBe(true);
    const long = Object.entries(s.scripts).filter(([, st]) => JSON.stringify(st).split('"say"').length - 1 >= 5);
    const cued = long.filter(([id, st]) => s.moods.scenes[id] || JSON.stringify(st).includes('"mood"'));
    expect(cued.length / long.length).toBeGreaterThan(0.9);
  });
});
