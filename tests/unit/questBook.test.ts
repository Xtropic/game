import { describe, expect, it } from "vitest";
import FAVOURS from "../../data/godlee/favours.json";
import { MAPS } from "../../src/world/content";
import { landOf, questBook } from "../../src/ui/quests";

const F = {
  peg: { name: "Peg", where: "Puddlebrook", steps: ["Find her hammer.", "Take it back."] },
  zed: { name: "Zed", where: "Cloudspire", steps: ["Fly his kite."] },
  ann: { name: "Ann", where: "Cloudspire", steps: ["Post her letter."], city: true },
  sam: { name: "Sam", where: "Clanghammer", flag: "metSam", stages: ["g40"], story: true },
};
describe("the Quests page", () => {
  it("lists only what somebody has asked for, the land Lee is in first", () => {
    const b = questBook({ "quest.peg.1": true, "quest.zed.1": true, "quest.ann.1": true }, "gl-puddlebrook", F);
    expect(b.lands.map((l) => l.land)).toEqual(["Puddlebrook", "Cloudspire"]);
    expect(b.lands[1].quests.map((q) => q.name)).toEqual(["Zed", "Ann"]);
    expect(questBook({}, "gl-puddlebrook", F)).toEqual({ lands: [], done: [] });
  });
  it("shows the step Lee is on, then where to go back to", () => {
    const text = (f: Record<string, unknown>) => questBook(f, "gl-puddlebrook", F).lands[0].quests[0].text;
    expect(text({ "quest.peg.1": true })).toBe("Find her hammer.");
    expect(text({ "quest.peg.1": true, "quest.peg.2": true })).toBe("Take it back.");
    expect(text({ "quest.peg.1": true, "quest.peg.2": true, "quest.peg.3": true })).toBe("Done! Go back to Peg.");
  });
  it("moves finished quests out of the way: a recruit who joined, a city quest that ended", () => {
    const b = questBook({ "quest.peg.1": true, "recruited.peg": true, "quest.ann.1": true, "quest.ann.end": true }, "gl-shed", F);
    expect(b.lands).toEqual([]); expect(b.done.map((q) => q.name)).toEqual(["Peg", "Ann"]);
  });
  it("shows someone with something to say only while they are there to say it", () => {
    expect(questBook({ "chair.nan": true, metSam: true, stage: "g40" }, "gl-shed", F).lands[0]?.land).toBe("Clanghammer");
    expect(questBook({ "chair.nan": true, metSam: true, stage: "g41" }, "gl-shed", F).lands).toEqual([]);
  });
  it("stays in order with 80 quests in ten lands: one row a land, every quest once, finished ones apart", () => {
    const places = ["Puddlebrook", "Cloudspire", "Clanghammer", "Sunmarch", "Tidewhistle", "Emberglen", "Frostmoor", "Greyford", "The lighthouse", "Skyreef"];
    const many: Record<string, { name: string; where: string; steps: string[]; city: boolean }> = {}, f: Record<string, unknown> = {};
    for (let i = 0; i < 80; i++) { many[`q${i}`] = { name: `Friend ${i}`, where: places[i % 10], steps: ["Find it.", "Take it back."], city: true }; f[`quest.q${i}.1`] = true; if (i >= 60) f[`quest.q${i}.end`] = true; }
    const b = questBook(f, "gl-clanghammer", many);
    expect(b.lands.length).toBe(10); expect(b.lands[0].land).toBe("Clanghammer");
    expect(b.lands.every((l) => l.quests.length === 6)).toBe(true); expect(b.done.length).toBe(20);
    expect(new Set([...b.lands.flatMap((l) => l.quests), ...b.done].map((q) => q.name)).size).toBe(80);
  });
  it("puts places in their land, and city and adventure places (by their prefix) too", () => {
    expect(landOf("gl-shed")).toBe("Puddlebrook"); expect(landOf("gl-gg-anything")).toBe("Puddlebrook"); expect(landOf("gl-in-ch-shop")).toBe("Clanghammer");
    // everyone who asks for something is somewhere the page can put in a land (else it shows under the place's own name)
    const known = new Set(["Cloudspire", "Clanghammer", "Sunmarch", "Tidewhistle", "Emberglen", "Frostmoor", "Greyford", "The lighthouse", "Puddlebrook", "Skyreef"]); // Skyreef is a land of its own
    const lost = Object.values(FAVOURS as Record<string, { where: string }>).filter((v) => !known.has(landOf(Object.values(MAPS).find((m) => m.id.startsWith("gl-") && m.name === v.where)?.id ?? ""))).map((v) => v.where);
    expect([...new Set(lost)]).toEqual([]);
  });
});
