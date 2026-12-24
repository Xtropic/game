import { describe, expect, it, vi } from "vitest";
import { ARMY_BATTLES, withoutAbsent } from "../../src/army/army";
import { canRaise } from "../../src/base/base";
import { HATS, lastHat } from "../../src/edition/hats";
import { StoryRunner, type Flags, type Story, type StoryHost } from "../../src/story/story";
import godlee from "../../data/godlee/story.json";

vi.mock("../../src/edition/edition", async (load) => ({ ...(await load<object>()), EDITION: "godlee", GODLEE: true })); // the unit tests run in The Lull's build

// The story thread (docs/story-thread.md): one game, not a pile of places. A place that nothing in the main story remembers
// fails here, and so does a goal whose reason was never said on the way to it.
const STORY = godlee as unknown as Story;
type Step = Record<string, any>;
const S = STORY.scripts as unknown as Record<string, Step[]>;
const read = (x: unknown): string => JSON.stringify(x);

/** Places in this build: every tools/godlee/adv_<id>.py and city_<id>.py. */
const PLACES = Object.keys(import.meta.glob("../../tools/godlee/{adv,city}_*.py", { query: "?raw" })).map((f) => f.replace(/^.*\/(?:adv|city)_|\.py$/g, ""));

/** Plays scripts with nobody at the keys: every fight is won, and every choice is the first one. */
function play(flags: Flags, ...ids: string[]): string[] {
  const log: string[] = [];
  let map = "gl-shed";
  const ok = (done: (won: boolean) => void) => done(true);
  const h: StoryHost = {
    where: () => ({ flags, map }), line: (_w, _n, text, done) => { log.push(text); done(); }, choose: (_p, _o, done) => done(0),
    fade: (_c, done) => done(), goto: (m, _x, _y, _f, done) => { map = m; done(); }, battle: (_id, done) => done(),
    duel: (_id: string, done: (won: boolean) => void) => ok(done), army: (_id: string, done: (won: boolean) => void) => ok(done),
    follow: () => {}, toast: () => {}, changed: () => {}, end: () => {},
  };
  const r = new StoryRunner(STORY, h);
  for (const id of ids) r.run([{ run: id }]);
  return log;
}

// ---------------- the reasons ----------------
// Every line said on every way through the script that sets a stage. One set per group of stages reached together.
type Paths = Map<string, Set<string>>;
const both = (a: Set<string>, b: Set<string>) => new Set([...a].filter((x) => b.has(x)));
const join = (...all: Paths[]): Paths => { const out: Paths = new Map(); for (const p of all) for (const [k, v] of p) out.set(k, out.has(k) ? both(out.get(k)!, v) : v); return out; };
function walk(steps: Step[], start: Paths, depth = 0): Paths {
  let at = start;
  for (const s of steps) {
    if (typeof s.text === "string") at = new Map([...at].map(([k, v]) => [k, new Set(v).add(s.text)]));
    if ("if" in s) at = join(walk(s.then, at, depth), walk(s.else ?? [], at, depth));
    else if ("choose" in s) at = join(...s.options.map((o: Step) => walk(o.do, at, depth)));
    else if ("run" in s && depth < 8) at = walk(S[s.run], at, depth + 1);
    else if ("win" in s) at = walk(s.win, at, depth);
    else if (typeof s.stage === "string") at = join(...[...at].map(([k, v]) => new Map([[`${k}${s.stage}|`, v]]) as Paths));
  }
  return at;
}
function setters(): Map<string, Set<string>> {
  const said = new Map<string, Set<string>>();
  // dayCheck is run at the end of Mrs Crumb's job and Mo's: both are read through their own scripts, so skip it alone
  for (const [id, steps] of Object.entries(S)) {
    if (!read(steps).includes('{"stage":"g') || id === "dayCheck" || id === "moJob") continue;
    for (const [stages, lines] of walk(steps, new Map([["", new Set<string>()]]))) for (const g of stages.split("|").filter(Boolean)) said.set(g, said.has(g) ? both(said.get(g)!, lines) : lines);
  }
  const crumb = [...walk(S.crumbJob, new Map([["", new Set<string>()]]))].find(([k]) => k.includes("g9|"));
  if (crumb) said.set("g9", crumb[1]);
  return said;
}

/** Why Lee is doing it, in the words he hears before (or as) the goal appears. */
const REASONS: Record<string, RegExp> = {
  g2: /take it to the Mayor/, g3: /Sundown, Lee/, g4: /It went east/, g5: /points his nose east/, g6: /He's looking up/, g7: /all the way home/, g8: /Mrs Crumb needs a hand/,
  g9: /by the old well/, g12: /We're going to Cloudspire/, g13: /We're going to Cloudspire/, g20: /takes you on the sky-ferry/, g21: /Ask for the tea/, g22: /The broom's in the corner/,
  g23: /Go and see Wren/, g24: /a boy at the docks/, g25: /Nan Tilly wants you/, g26: /Tea, then bed/, g27: /the Grand Clash/, g29: /The Stoics had a saying/, g30: /the lamp's at the top of the tower/,
  g31: /Want me to fly you home/, g32: /It wasn't grey last week/, g33: /a whole room full of maps/, g34: /Clanghammer's next/, g35: /We need a strategist|needs a quartermaster/, g36: /Council's gathering/,
  g40: /that's where we're going too/, g41: /We're sinking/, g43: /Then it's the bell/, g50: /On the bit that got torn off/, g51: /We need proof, not shouting/, g52: /We need proof, not shouting/,
  g53: /a debate\. Tonight/, g54: /Something's draining it/, g60: /That's the bottom of the page/, g61: /The well's dry/, g62: /The well fills/, g64: /That's the bottom of the page/, g65: /that blizzard drove your hounds/,
  g67: /The bridge drops/, g70: /while it's quiet/, g72: /the pram, with Lochlann in it/, g80: /ends right in the middle of the Gloam/, g81: /ends right in the middle of the Gloam/, g82: /ends right in the middle of the Gloam/,
  g83: /The grey wall is a day east/, g85: /The snow stops at a wall/, g90: /There is no colour in the Gloam/, g91: /There is no colour in the Gloam/, g93: /The guards scatter/, g95: /He's in there/, g100: /That's where he'll make his last stand/,
  g103: /The gate of the Grey Spire swings open/, g108: /holds a second Lantern Night/, g109: /like a great big crack/,
};
/** Goals that answer something in plain sight, and so need nobody to say why. */
const IN_SIGHT = ["g1", "g10", "g55", "g110"];

describe("the story thread", () => {
  it("every place in the build is remembered by the main story", () => {
    const main = [...walkAll("toSpire", "council10", "armyWon", "umbraxEnd", "omelette", "lanternNight2"), read(STORY.actors.find((a: { id: string }) => a.id === "faces-ln2"))].join("");
    for (const p of PLACES) expect(main.includes(`"${p}.done"`), `${p}.done is set by the place, and nobody at the Spire or on Lantern Night reads it (tools/godlee/gathering.py, PLACES)`).toBe(true);
  });

  it("every place in the build sets the flag the main story reads", () => {
    for (const p of PLACES) expect(read(STORY).includes(`"${p}.done":true`), `nothing sets ${p}.done`).toBe(true);
  });

  it("every goal in the main story has had its reason said, on every way to it", () => {
    const said = setters(), goals = [...new Set(Object.entries(STORY.objectives).filter(([, v]) => v).map(([k]) => k.split(/[?@]/)[0]))].sort((a, b) => +a.slice(1) - +b.slice(1));
    const heard = new Set<string>(), all = [...said.keys()].sort((a, b) => +a.slice(1) - +b.slice(1));
    for (const g of all) {
      for (const t of said.get(g)!) heard.add(t);
      if (!goals.includes(g) || IN_SIGHT.includes(g)) continue;
      expect(REASONS[g], `${g} has a goal ("${STORY.objectives[g]}") and no reason: add the line that gives it, then add it here`).toBeTruthy();
      expect([...heard].some((t) => REASONS[g].test(t)), `${g}: "${STORY.objectives[g]}" can be reached without hearing ${REASONS[g]}`).toBe(true);
    }
    for (const g of goals) expect(said.has(g) || IN_SIGHT.includes(g), `nothing sets ${g}`).toBe(true);
  });

  it("nothing about a place shows until it's done, and never more than four of them at once", () => {
    const bare = play({ stage: "g99" }, "toSpire", "lanternNight2").join("\n");
    for (const name of ["Clonk", "Grumble", "boot crabs", "Weighmaster", "Dema", "Hob", "Behrooz", "Batu", "League", "They came anyway"]) expect(bare).not.toContain(name);
    const flags: Flags = { stage: "g99" };
    for (const m of read([S.toSpire, S.lanternNight2]).matchAll(/"([\w]+\.(?:done|warm))"/g)) flags[m[1]] = true;
    const camp = play(flags, "toSpire"), night = play(flags, "lanternNight2");
    expect(Object.keys(flags).filter((k) => k.startsWith("camp.")).length).toBe(4);
    expect(Object.keys(flags).filter((k) => k.startsWith("night.")).length).toBe(4);
    expect(camp.join("\n")).toContain("They came anyway."); expect(night.length).toBeLessThan(bare.length);
  });

  it("nobody comes from a land Lee broke with and never mended", () => {
    const camp = play({ stage: "g99", "cloudspire.done": true, "clanghammer.done": true, "kd.broken.cloudspire": true, "kd.broken.clanghammer": true, glSaveCrowd: true }, "toSpire").join("\n");
    for (const name of ["Dema", "Hob", "Grand Clash"]) expect(camp).not.toContain(name);
  });

  it("the Critter League brings its critters to the last battle, and Pema's flyers aren't Skye's until Skye is home", () => {
    const at = (f: Record<string, unknown>) => withoutAbsent(ARMY_BATTLES["gl-spire"], f).ours.map((c) => c.id);
    expect(at({})).not.toContain("r-critters");
    expect(at({ "won.tourney.hammer-bout": true })).toContain("r-critters"); expect(at({ "won.tourney.hammer-bout": true })).not.toContain("r-crown");
    expect(at({ "won.tourney.frost-crown": true })).toContain("r-crown");
    expect(at({ "recruited.kiteboy": true })).toEqual(expect.arrayContaining(["r-kite"])); expect(at({ "recruited.kiteboy": true })).not.toContain("r-kites");
    const home = at({ "recruited.kiteboy": true, glSkyeHome: true }); expect(home).toContain("r-kites"); expect(home).not.toContain("r-kite");
  });

  it("Ami's dock waits for Ami, and her letter from Wren points to it", () => {
    const f: Flags = { ...STORY.start.set, stage: "g35", glKind: "bugs" };
    expect(canRaise(f, 999, "dock").why).toMatch(/boat/);
    f["chair.marisol"] = true; expect(canRaise(f, 999, "dock").why ?? "").not.toMatch(/boat to tie/);
    expect(play({ stage: "g36" }, "wrenLetter").join("\n")).toMatch(/Build me a dock/);
    expect(play({ stage: "g36", "hq.dock1": true }, "wrenLetter").join("\n")).not.toMatch(/Build me a dock/);
  });

  it("being kind to Brakk doesn't cost his trials, and only the bucket is the bucket", () => {
    const f: Flags = { stage: "g35", glBrakkSoft: true };
    play(f, "brakkLH"); expect(read(S.brakkLH)).toContain('"run":"brakkTrials"');
    const sets = Object.entries(S).filter(([, v]) => read(v).includes('"glWater":true')).map(([k]) => k);
    expect(sets.length).toBeLessThanOrEqual(1);
  });

  it("Lochlann wears the hat Lee found last", () => {
    expect(lastHat({ "hat.salt": true, "hat.golf": true })).toBe(HATS.find((h) => h.id === "golf")!.name);
    expect(lastHat({ "hat.golf": true, "hat.yak": true })).toBe("a yak-wool hat with ear flaps");
    expect(lastHat({})).toMatch(/^the Mayor/);
  });
});

/** Scripts as text, with the scripts they run. */
function walkAll(...ids: string[]): string[] {
  const seen = new Set<string>(), go = (id: string) => { if (seen.has(id) || !S[id]) return; seen.add(id); for (const m of read(S[id]).matchAll(/"run":"([\w.]+)"/g)) go(m[1]); };
  ids.forEach(go); return [...seen].map((id) => read(S[id]));
}
