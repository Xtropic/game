// Higglebridge's own jokes: haggling backwards with Ma Crust pays out one pie, once; the town notices when its clock is mended.
import hgArt from "../../tools/godlee/city_art/higglebridge.json";
import twArt from "../../tools/godlee/city_art/tidewhistle.json";
import { MAPS } from "../../src/world/content";
import { expect, it } from "vitest";
import { StoryRunner, type Actor, type Flags, type StoryHost, type Story } from "../../src/story/story";
import godlee from "../../data/godlee/story.json";

const story = godlee as unknown as Story, who = (id: string): Actor => story.actors.find((a) => a.id === `higglebridge-${id}`)!;
function talk(a: Actor, flags: Flags, wants: string[] = []): string {
  const said: string[] = [], left = [...wants];
  const host: StoryHost = {
    where: () => ({ flags, map: a.map }), line: (_w, _n, t, done) => { said.push(t); done(); },
    choose: (_p, o, done) => { const w = left.shift(), i = o.findIndex((q) => q.label === w); if (i < 0) throw new Error(`no "${w}" in ${o.map((q) => q.label)}`); done(i); },
    fade: (_c, done) => done(), goto: (_m, _x, _y, _f, done) => done(), battle: (_id, done) => done(), follow: () => {}, toast: () => {}, changed: () => {}, end: () => {}, pay: () => true, openPage: () => {},
  };
  new StoryRunner(story, host).run(a.talk!); return said.join("\n");
}

it("haggling backwards: going up wins one pie, being sensible doesn't, and it only works once", () => {
  const flags: Flags = {}, H = "Haggle backwards!", up = "Never! I'll give you TWENTY!", up2 = "THIRTY! And that's my LAST offer!", up3 = "FORTY! And you can keep the change!";
  expect(talk(who("pies"), flags, [H, "Too much! I'll give you ten."])).toContain("Other way round"); expect(flags["have.pumpkinpie"]).toBeUndefined();
  talk(who("pies"), flags, [H, up, "Ten? That's a fair price."]); expect(flags["have.pumpkinpie"]).toBeUndefined();
  expect(talk(who("pies"), flags, [H, up, up2, up3])).toContain("just TAKE it"); expect(flags["have.pumpkinpie"]).toBe(1);
  expect(talk(who("pies"), flags, [H])).toContain("Not again"); expect(flags["have.pumpkinpie"]).toBe(1);
});
it("people notice when the clock is mended", () => {
  for (const id of ["gent", "gran", "board", "clockwork"]) expect(talk(who(id), {}), id).not.toBe(talk(who(id), { "quest.hgswap.end": true }));
});

it.each([["higglebridge", ["mayor", "bargee", "bridge", "miller"], "hgswap"], ["tidewhistle", ["oldgran", "captain", "eel"], "twbells"]] as const)("%s keeps up with the story, and helping it sets one done flag", (town, people, quest) => {
  for (const id of people) {
    const a = story.actors.find((q) => q.id === `${town}-${id}`)!, said = ["g50", "g100", "g110"].map((stage) => talk(a, { stage }, ["Just chat", "Just chat"]));
    expect(new Set(said).size, id).toBe(3);
  }
  expect(JSON.stringify(story).split(`"${town}.done":true`).length, "set in one place").toBe(2);
  const giver = story.actors.find((a) => JSON.stringify(a.talk ?? "").includes(`"${town}.done":true`))!; expect(JSON.stringify(giver.talk)).toContain(`quest.${quest}.end`);
});
it("the flour story holds together whenever Lee does it", () => {
  const done = { "higglebridge.done": true, "quest.hgswap.end": true };
  expect(talk(who("miller"), { stage: "g31" })).toContain("piling up"); expect(talk(who("miller"), { stage: "g31", ...done })).not.toContain("piling up");
  expect(talk(who("bargee"), { stage: "g50", ...done })).toContain("If that lamp's ever lit"); expect(talk(who("bargee"), { stage: "g110", ...done })).not.toContain("lamp");
});
it("no planter, lantern or crate stands on a doorstep in the medium towns", () => {
  for (const town of [hgArt, twArt]) for (const [id, art] of Object.entries(town as unknown as Record<string, { items: { pic: string; x: number; y: number; w: number }[] }>)) {
    const map = MAPS[id] as unknown as { legend: Record<string, string>; rows: string[] };
    map.rows.forEach((row, y) => [...row].forEach((c, x) => { if (map.legend[c] !== "door") return;
      const blocks = art.items.filter((i) => /^made\/(planter|lantern|crates|barrels|flowerbed)/.test(i.pic) && i.x < x + 0.9 && i.x + i.w > x + 0.1 && i.y > y - 1 && i.y < y + 2);
      expect(blocks, `${id} door ${x},${y}`).toEqual([]); }));
  }
});
