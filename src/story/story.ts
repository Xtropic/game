// Story scripts: what happens when the player talks to someone, steps somewhere, sings or looks at something.
// Written as data (data/story/*.json) so the writing stays readable and every spoken line can be found and
// recorded. A script is a list of steps; the runner plays them in order, pausing on lines, choices, fades,
// map changes and battles until the scene says they're done.

export type Value = boolean | number | string;
export type Flags = Record<string, Value>;

/** All conditions given must hold. */
export interface Cond {
  stage?: string | string[];
  stagePrefix?: string;
  flag?: string | string[];
  not?: string | string[];
  eq?: Record<string, Value>;
  /** Numbers that must be at least this much (an unset number counts as 0). */
  atLeast?: Record<string, number>;
  /** Numbers that must be less than this (an unset number counts as 0): the tide is below... */
  below?: Record<string, number>;
  /** God Lee: this flag holds the current stage (something already done this chapter; see the mark step). */
  sameStage?: string;
  hero?: string;
  map?: string | string[];
}

export interface Option { label: string; hint?: string; by?: string; when?: Cond; do: Step[]; }

export type Step =
  | { say: string; text: string }
  | { choose: string; options: Option[] }
  | { if: Cond; then: Step[]; else?: Step[] }
  | { set?: Flags; add?: Record<string, number> }
  | { stage: string }
  | { follow: string[] }
  /** The party travelling with the hero: join and leave change it; alone sends them off for a while; regroup brings them back. */
  | { join: string } | { leave: string } | { alone: true } | { regroup: true }
  /** Changes the music's mood partway through a scene ("" goes back to the stage's mood). */
  | { mood: string }
  | { toast: string }
  /** Plays a one-off comedy sound effect (squeal, burp, trump). */
  | { sfx: string }
  /** Weeks of road and drilling: everyone in the company (people and kith) below this level is brought up to it. */
  | { drill: number }
  | { fade: string }
  | { goto: { map: string; x: number; y: number; facing?: "up" | "down" | "left" | "right" } }
  | { battle: string; win?: Step[] }
  | { run: string }
  | { hero: string }
  | { chapter: string }
  | { end: string }
  /** A kith joins: a wild one won over (by the song and food, or bait). The game makes it from its kind and level. */
  | { kith: KithGift }
  /** A kith is gone for good (taken, run off, dead): out of the company, the pens and the party. */
  | { loseKith: string }
  /** Opens the party picker (the roll-keeper at camp and at Thornwick), at a page (tab) if given. With wait, the
   *  script waits until it is closed: God Lee's hands-on tutorials check what the player did there. */
  | { menu: "party" | "base"; tab?: string; wait?: boolean }
  /** Opens a town stall (data/towns/shops.json); with wait, the script goes on when it is closed. */
  | { shop: string; wait?: boolean }
  /** Shows these Guide topics as "How it works" cards now, even if met before (the end of a hands-on tutorial); the script waits for them. */
  | { card: string[] }
  /** God Lee: everyone back to full health (the lighthouse sick bay). */
  | { heal: true }
  /** Sets a flag to the current stage (once-a-chapter things; test it with the sameStage condition). */
  | { mark: string }
  /** Opens the entry table of a kith tournament (data/kith/tournaments.json). */
  | { tourney: string }
  /** A one-on-one duel (data/battle/duels.json); win runs on a win or a yield, lose on a loss the story allows. */
  | { duel: string; win?: Step[]; lose?: Step[] }
  /** An army battle (data/army/battles.json): the war council, then the field. */
  | { army: string; win?: Step[]; lose?: Step[] }
  /** Spends coin from the purse: then runs if there was enough (and it's spent), else runs if there wasn't. A negative amount is coin paid to the company. */
  | { pay: number; then: Step[]; else?: Step[] }
  /** A short cinematic scene (src/cutscene/scenes.ts). Usually woven in at load from src/cutscene/hooks.ts. */
  | { cut: string }
  /** God Lee: play a minigame (src/edition/minigames.ts); the script waits until it's over. */
  | { minigame: string }
  /** Lee hops to a tile on this map (off a ledge, onto a stone); `with` an actor's id, he rides across on it (a boat), and it stays where it lands. */
  | { hop: { x: number; y: number; with?: string; /** Carried over on the wind, hanging from a blanket. */ fly?: boolean; /** bounce: high, off something springy; slide: flat along the ground, faster and faster. */ how?: "bounce" | "slide" } }
  /** The camera slides over to a tile for a moment, so Lee sees what he has just done, and comes back. */
  | { look: { x: number; y: number; secs?: number; /** stays there while the talking goes on, until the next look or the end of the scene */ stay?: boolean } }
  /** An actor (a mine cart) runs along a list of tiles, with Lee aboard, or by itself (solo). It doesn't stay there: set the flag that says where it is now straight after. */
  | { ride: { who: string; path: [number, number][]; solo?: boolean; /** drifting or swimming, not on wheels: slow and quiet */ float?: boolean; /** somebody walking: slower still, and no sound */ soft?: boolean; /** where the track has a gap: the cart flies from one tile of the path to another (their places in the list) */ jump?: [number, number]; /** a ball: it turns over and over as it goes */ turn?: boolean } };

export interface KithGift { species: string; level: number; id: string; name?: string; temperament?: string; }

export interface Actor { /** something he stands on top of while it carries him (an ice floe): how many pixels above its foot */ deck?: number; id: string; map: string; x: number; y: number; look: string; name?: string; when?: Cond; talk?: Step[]; touch?: Step[]; pickup?: boolean; /** God Lee: a recruit who is here only while they stay at the lighthouse (not travelling, not guarding a realm). */ home?: string; /** Lee can shove it along by walking into it; these steps run after each shove. */ push?: Step[]; /** God Lee: where they come hopping from when they turn up (a chase). */ from?: [number, number];
  /** Runs away from the hero inside this box (x0, y0, x1, y1), and stops for breath now and then. Caught by touching it: then it talks. */
  flee?: [number, number, number, number]; }
export interface StepTrigger { map: string; at: [number, number]; when?: Cond; do: Step[]; }
export interface Zone { map: string; area: [number, number, number, number]; when?: Cond; do: Step[]; }
export interface Look { map?: string; tile: string; when?: Cond; do: Step[]; }
export interface Song { when?: Cond; near?: string; range?: number; do: Step[]; }
export interface Hazard { map: string; when?: Cond; kind: "steam" | "fire" | "flood"; sources: [number, number][]; spreadEvery: number; spreadBy: number; max: number; on: string; burn: number; fail: Step[]; /** flood: water that comes down the passages from its sources, one more tile every spreadEvery seconds, after a head start of `wait` seconds. */ wait?: number; /** flood: once it is coming it keeps within this many tiles of Lee, so it is always on the screen behind him. */ heel?: number; }

export interface Story {
  id: string;
  title: string;
  /** Where a new game begins. Only the first story file's counts; later acts begin from a script. */
  start: { map: string; x: number; y: number; facing: "up" | "down" | "left" | "right"; stage: string; hero: string; set?: Flags };
  cast: Record<string, string>;
  objectives: Record<string, string>;
  /** Where the goal needle points: stage -> map id -> tile. "map?flag" wins while the flag is set, "map?!flag" while it
   *  isn't (first match first), so a stage with several jobs points at the next one still to do. See goalFor. */
  goals?: Record<string, Record<string, [number, number]>>;
  actors: Actor[];
  steps: StepTrigger[];
  zones: Zone[];
  looks: Look[];
  songs: Song[];
  hazards: Hazard[];
  scripts: Record<string, Step[]>;
  /** The plot-point scripts whose spoken lines are voiced. Everything else is read, not heard. */
  voiced?: string[];
  /** What each scene, and each stage of the story, should make the player feel: a music track name.
   *  A scene's mood plays while it runs; between scenes the stage's mood plays, else the place's own music. */
  moods?: { scenes: Record<string, string>; stages: Record<string, string> };
}

/** Numbers named here are kept within 0..100 when added to. */
export const BOUNDED = new Set(["hold", "finchTrust"]);

const list = (v: string | string[] | undefined): string[] => (v === undefined ? [] : Array.isArray(v) ? v : [v]);

export interface Where { flags: Flags; map: string; }

export function holds(c: Cond | undefined, w: Where): boolean {
  if (!c) return true;
  const stage = String(w.flags.stage ?? "");
  if (c.stage !== undefined && !list(c.stage).includes(stage)) return false;
  if (c.stagePrefix !== undefined && !stage.startsWith(c.stagePrefix)) return false;
  if (list(c.flag).some((f) => !w.flags[f])) return false;
  if (list(c.not).some((f) => !!w.flags[f])) return false;
  if (c.eq && Object.entries(c.eq).some(([k, v]) => w.flags[k] !== v)) return false;
  if (c.atLeast && Object.entries(c.atLeast).some(([k, v]) => Number(w.flags[k] ?? 0) < v)) return false;
  if (c.below && Object.entries(c.below).some(([k, v]) => Number(w.flags[k] ?? 0) >= v)) return false;
  if (c.sameStage !== undefined && w.flags[c.sameStage] !== stage) return false;
  if (c.hero !== undefined && (w.flags.hero ?? "rhea") !== c.hero) return false;
  if (c.map !== undefined && !list(c.map).includes(w.map)) return false;
  return true;
}

/** What the runner asks the scene to do. Each blocking call gets `done` to resume the script. */
export interface StoryHost {
  where(): Where;
  line(who: string, name: string, text: string, done: () => void): void;
  choose(prompt: string, options: { label: string; hint?: string }[], done: (i: number) => void): void;
  fade(caption: string, done: () => void): void;
  goto(map: string, x: number, y: number, facing: "up" | "down" | "left" | "right" | undefined, done: () => void): void;
  battle(id: string, done: () => void): void;
  follow(ids: string[]): void;
  toast(text: string): void;
  /** Plays a named comedy sound effect, if the host has one. */
  sound?(name: string): void;
  changed(): void;
  end(id: string): void;
  /** Adds a kith to the company. */
  addKith?(k: KithGift): void;
  loseKith?(id: string): void;
  healAll?(): void;
  /** Brings everyone in the company up to at least this level. */
  drill?(level: number): void;
  /** Opens the in-game menu on its party page. */
  openPage?(page: "party" | "base" | `shop:${string}` | `tourney:${string}`, tab?: string, done?: () => void): void;
  /** Shows Guide cards (the card step); done once they're closed. */
  cards?(ids: string[], done: () => void): void;
  duel?(id: string, done: (won: boolean) => void): void;
  army?(id: string, done: (won: boolean) => void): void;
  /** Takes coin from the purse if there's enough; true if it was paid. */
  pay?(coin: number): boolean;
  /** Plays a cut scene over the world; done when it ends or is skipped. */
  cutscene?(id: string, done: () => void): void;
  /** Plays a minigame; done when it ends. */
  minigame?(id: string, done: () => void): void;
  /** Moves the hero to a tile on this map in one hop, or riding on an actor. */
  hop?(x: number, y: number, ride: string | undefined, done: () => void, fly?: boolean, how?: "bounce" | "slide"): void;
  /** Shows a tile on this map for a moment. */
  lookAt?(x: number, y: number, secs: number, done: () => void, stay?: boolean): void;
  /** Runs an actor along a path of tiles, with the hero aboard unless solo. */
  roll?(who: string, path: [number, number][], solo: boolean, done: () => void, float?: boolean, jump?: [number, number], soft?: boolean, turn?: boolean): void;
}

export class StoryRunner {
  private queue: Step[] = [];
  private waiting = false;
  constructor(readonly story: Story, private host: StoryHost) {}

  get busy(): boolean { return this.waiting || this.queue.length > 0; }

  /** Starts a script; if one is already running, its steps run after the current ones. */
  run(steps: Step[]): void { this.queue.push(...steps); this.pump(); }

  private flags(): Flags { return this.host.where().flags; }

  private pump(): void {
    while (!this.waiting && this.queue.length) {
      const st = this.queue.shift()!;
      this.exec(st);
    }
    // a scene's mood lasts as long as the scene; when the story goes quiet the stage's mood takes over again
    if (!this.waiting && !this.queue.length && this.flags().scene) this.flags().scene = "";
  }

  private resume = (): void => { this.waiting = false; this.pump(); };
  private block(): void { this.waiting = true; }
  private front(steps: Step[]): void { this.queue.unshift(...steps); }

  private exec(st: Step): void {
    const f = this.flags();
    if ("say" in st) { this.block(); this.host.line(st.say || "narrator", st.say ? (this.story.cast[st.say] ?? st.say) : "", st.text, this.resume); return; }
    if ("choose" in st) {
      const shown = st.options.filter((o) => holds(o.when, this.host.where()));
      this.block();
      this.host.choose(st.choose, shown.map((o) => ({ label: o.label, hint: o.hint })), (i) => {
        const o = shown[i];
        const then = [...o.do];
        if (o.by) then.unshift({ say: o.by, text: o.label });
        this.front(then); this.resume();
      });
      return;
    }
    if ("if" in st) { this.front(holds(st.if, this.host.where()) ? st.then : st.else ?? []); return; }
    if ("pay" in st) { this.front((this.host.pay ? this.host.pay(st.pay) : true) ? st.then : st.else ?? []); return; }
    if ("stage" in st) { f.stage = st.stage; this.host.changed(); return; }
    if ("follow" in st) { this.host.follow(st.follow); return; }
    if ("join" in st || "leave" in st) {
      const id = "join" in st ? st.join : st.leave, list = partyOf(f).filter((x) => x !== id);
      if ("join" in st) list.push(id);
      f.party = list.join(","); f[`party.${id}`] = "join" in st; this.host.follow(list); this.host.changed(); return;
    }
    if ("alone" in st) { this.host.follow([]); return; }
    if ("regroup" in st) { this.host.follow(partyOf(f)); return; }
    if ("toast" in st) { this.host.toast(st.toast); return; }
    if ("sfx" in st) { this.host.sound?.(st.sfx); return; }
    if ("drill" in st) { this.host.drill?.(st.drill); return; }
    if ("fade" in st) { this.block(); this.host.fade(st.fade, this.resume); return; }
    if ("goto" in st) { this.block(); const g = st.goto; this.host.goto(g.map, g.x, g.y, g.facing, this.resume); return; }
    if ("battle" in st) { const win = st.win ?? []; this.block(); this.host.battle(st.battle, () => { this.front(win); this.resume(); }); return; }
    if ("army" in st) { this.block(); this.host.army?.(st.army, (won) => { this.front((won ? st.win : st.lose) ?? []); this.resume(); }); return; }
    if ("duel" in st) { this.block(); this.host.duel?.(st.duel, (won) => { this.front((won ? st.win : st.lose) ?? []); this.resume(); }); return; }
    if ("run" in st) { const s = this.story.scripts[st.run]; if (!s) throw new Error(`no script ${st.run}`); const m = this.story.moods?.scenes[st.run]; if (m) f.scene = m; this.front(s); return; }
    if ("mood" in st) { f.scene = st.mood; return; }
    if ("hero" in st) { f.hero = st.hero; this.host.changed(); return; }
    if ("chapter" in st) { f.chapter = st.chapter; this.host.changed(); return; }
    if ("end" in st) { this.queue = []; this.host.end(st.end); return; }
    if ("menu" in st) { if (st.wait && this.host.openPage) { this.block(); this.host.openPage(st.menu, st.tab, this.resume); } else this.host.openPage?.(st.menu, st.tab); return; }
    if ("shop" in st) { if (st.wait && this.host.openPage) { this.block(); this.host.openPage(`shop:${st.shop}`, undefined, this.resume); } else this.host.openPage?.(`shop:${st.shop}`); return; }
    if ("card" in st) { if (this.host.cards) { this.block(); this.host.cards(st.card, this.resume); } return; }
    if ("heal" in st) { this.host.healAll?.(); return; }
    if ("mark" in st) { f[st.mark] = f.stage; this.host.changed(); return; }
    if ("tourney" in st) { this.host.openPage?.(`tourney:${st.tourney}`); return; }
    if ("loseKith" in st) { this.host.loseKith?.(st.loseKith); f[`lost.${st.loseKith}`] = true; this.host.changed(); return; }
    if ("kith" in st) { this.host.addKith?.(st.kith); f[`kith.${st.kith.id}`] = true; this.host.changed(); return; }
    if ("minigame" in st) { if (!this.host.minigame) return; this.block(); this.host.minigame(st.minigame, this.resume); return; }
    if ("look" in st) { if (!this.host.lookAt) return; this.block(); this.host.lookAt(st.look.x, st.look.y, st.look.secs ?? (st.look.stay ? 0.8 : 1.6), this.resume, st.look.stay); return; }
    if ("ride" in st) {
      const { who, path, solo } = st.ride, end = path[path.length - 1];
      if (this.host.roll) { this.block(); this.host.roll(who, path, !!solo, this.resume, st.ride.float, st.ride.jump, st.ride.soft, st.ride.turn); } else if (!solo && this.host.hop) { this.block(); this.host.hop(end[0], end[1], undefined, this.resume); }
      return;
    }
    if ("hop" in st) { if (st.hop.with) f[`at.${st.hop.with}`] = `${st.hop.x},${st.hop.y}`; if (!this.host.hop) return; this.block(); this.host.hop(st.hop.x, st.hop.y, st.hop.with, this.resume, st.hop.fly, st.hop.how); return; }
    if ("cut" in st) { if (!this.host.cutscene) return; this.block(); this.host.cutscene(st.cut, this.resume); return; }
    if ("set" in st || "add" in st) {
      for (const [k, v] of Object.entries(st.set ?? {})) f[k] = v;
      for (const [k, v] of Object.entries(st.add ?? {})) { const n = (typeof f[k] === "number" ? (f[k] as number) : 0) + v; f[k] = BOUNDED.has(k) ? Math.max(0, Math.min(100, n)) : n; }
      this.host.changed(); return;
    }
    throw new Error(`unknown story step ${JSON.stringify(st)}`);
  }
}

/** Who is travelling with the hero, from the save. */
export const partyOf = (f: Flags): string[] => String(f.party ?? "").split(",").filter(Boolean);

/** Joins story files (prologue, act I, ...) into one story. Triggers from later acts are checked first, so an
 *  act can give an old door something new to do without the earlier act's catch-all getting there first. */
export function mergeStories(parts: Story[]): Story {
  const [first] = parts, later = [...parts].reverse();
  const out: Story = { ...first, cast: {}, objectives: {}, scripts: {}, actors: [], steps: [], zones: [], looks: [], songs: [], hazards: [], voiced: [], moods: { scenes: {}, stages: {} } };
  for (const p of parts) {
    for (const k of Object.keys(p.scripts)) if (k in out.scripts) throw new Error(`script ${k} is in two story files`);
    Object.assign(out.cast, p.cast); Object.assign(out.objectives, p.objectives); if (p.goals) Object.assign(out.goals ??= {}, p.goals); Object.assign(out.scripts, p.scripts);
    out.actors.push(...p.actors); out.hazards.push(...p.hazards); out.voiced!.push(...(p.voiced ?? [])); Object.assign(out.moods!.scenes, p.moods?.scenes); Object.assign(out.moods!.stages, p.moods?.stages);
  }
  for (const p of later) { out.steps.push(...p.steps); out.zones.push(...p.zones); out.looks.push(...p.looks); out.songs.push(...p.songs); }
  return out;
}

/** Every spoken line in a story, with who says it: lines, and choices a character says aloud. For voice recording. */
export function storyLines(s: Story): { who: string; text: string }[] {
  const out: { who: string; text: string }[] = [];
  const walk = (steps: Step[] | undefined): void => {
    for (const st of steps ?? []) {
      if ("say" in st) out.push({ who: st.say || "narrator", text: st.text });
      if ("choose" in st) { out.push({ who: "narrator", text: st.choose }); for (const o of st.options) { if (o.by) out.push({ who: o.by, text: o.label }); walk(o.do); } }
      if ("if" in st || "pay" in st) { walk(st.then); walk(st.else); }
      if ("battle" in st) walk(st.win);
      if ("duel" in st || "army" in st) { walk(st.win); walk(st.lose); }
    }
  };
  for (const a of s.actors) { walk(a.talk); walk(a.touch); walk(a.push); }
  for (const g of [...s.steps, ...s.zones, ...s.looks, ...s.songs]) walk(g.do);
  for (const h of s.hazards) walk(h.fail);
  for (const sc of Object.values(s.scripts)) walk(sc);
  const seen = new Set<string>();
  return out.filter((l) => { const k = `${l.who}|${l.text}`; if (seen.has(k)) return false; seen.add(k); return true; });
}

/** The lines that are spoken aloud: what characters (not the narrator) say in the plot-point scripts listed in
 *  story.voiced. Speech is kept for the moments that matter; everyday talk is read. tools/voice records these. */
export function voicedLines(s: Story): { who: string; text: string }[] {
  const out: { who: string; text: string }[] = [];
  const walk = (steps: Step[] | undefined): void => {
    for (const st of steps ?? []) {
      if ("say" in st && st.say && st.say !== "narrator") out.push({ who: st.say, text: st.text });
      if ("choose" in st) for (const o of st.options) walk(o.do);
      if ("if" in st || "pay" in st) { walk(st.then); walk(st.else); }
      if ("battle" in st) walk(st.win);
      if ("duel" in st || "army" in st) { walk(st.win); walk(st.lose); }
    }
  };
  for (const id of s.voiced ?? []) walk(s.scripts[id]);
  const seen = new Set<string>();
  return out.filter((l) => { const k = `${l.who}|${l.text}`; if (seen.has(k)) return false; seen.add(k); return true; });
}

/** Problems with a story's data: unknown scripts, maps, battles or speakers. */
export function checkStory(s: Story, maps: Set<string>, battles: Set<string>): string[] {
  const errs: string[] = [];
  const walk = (steps: Step[] | undefined, where: string): void => {
    for (const st of steps ?? []) {
      if ("run" in st && !s.scripts[st.run]) errs.push(`${where}: no script ${st.run}`);
      if ("goto" in st && !maps.has(st.goto.map)) errs.push(`${where}: no map ${st.goto.map}`);
      if ("battle" in st && !battles.has(st.battle)) errs.push(`${where}: no battle ${st.battle}`);
      if ("say" in st && st.say && !s.cast[st.say]) errs.push(`${where}: ${st.say} is not in the cast`);
      if ("stage" in st && !s.objectives[st.stage]) errs.push(`${where}: stage ${st.stage} has no objective`);
      if ("choose" in st) for (const o of st.options) walk(o.do, where);
      if ("if" in st || "pay" in st) { walk(st.then, where); walk(st.else, where); }
      if ("battle" in st) walk(st.win, where);
      if ("duel" in st || "army" in st) { walk(st.win, where); walk(st.lose, where); }
    }
  };
  for (const a of s.actors) { if (!maps.has(a.map)) errs.push(`actor ${a.id}: no map ${a.map}`); walk(a.talk, `actor ${a.id}`); walk(a.touch, `actor ${a.id}`); walk(a.push, `actor ${a.id}`); }
  s.steps.forEach((g, i) => { if (!maps.has(g.map)) errs.push(`step ${i}: no map ${g.map}`); walk(g.do, `step ${i} on ${g.map}`); });
  s.zones.forEach((g, i) => walk(g.do, `zone ${i}`));
  s.looks.forEach((g, i) => walk(g.do, `look ${i}`));
  s.songs.forEach((g, i) => walk(g.do, `song ${i}`));
  s.hazards.forEach((h, i) => walk(h.fail, `hazard ${i}`));
  for (const [k, sc] of Object.entries(s.scripts)) walk(sc, `script ${k}`);
  if (s.start && !maps.has(s.start.map)) errs.push(`start: no map ${s.start.map}`);
  return errs;
}

/** The goal tile a stage names on one map, if any. */
function goalOn(s: Story, flags: Flags, map: string): [number, number] | null {
  const g = s.goals?.[String(flags.stage ?? "")]; if (!g) return null;
  for (const [k, v] of Object.entries(g)) {
    const [m, f] = k.split("?"); if (m !== map || !f) continue;
    if (f[0] === "!" ? !flags[f.slice(1)] : flags[f]) return v;
  }
  return g[map] ?? null;
}

/** Every map a script could take the player to right now, looking into every answer they could give (but not past a fight). */
function leadsTo(s: Story, steps: Step[], w: Where, seen = new Set<string>()): string[] {
  const out: string[] = [];
  for (const st of steps) {
    if ("goto" in st) out.push(st.goto.map);
    else if ("if" in st) out.push(...leadsTo(s, holds(st.if, w) ? st.then : st.else ?? [], w, seen));
    else if ("choose" in st) for (const o of st.options) { if (holds(o.when, w)) out.push(...leadsTo(s, o.do, w, seen)); }
    else if ("run" in st) { if (!seen.has(st.run)) { seen.add(st.run); out.push(...leadsTo(s, s.scripts[st.run] ?? [], w, seen)); } }
  }
  return out;
}

/** Where the goal needle points on the map Lee is on: the stage's goal here or, if he has wandered off to a place the
 *  stage says nothing about, the door or boat that starts the shortest way back to one. */
export function goalFor(s: Story, w: Where): [number, number] | null {
  if (!s.goals?.[String(w.flags.stage ?? "")]) return null;
  const here = goalOn(s, w.flags, w.map); if (here) return here;
  const seen = new Set([w.map]);
  let edge: { map: string; first: [number, number] | null }[] = [{ map: w.map, first: null }];
  while (edge.length) {
    const next: typeof edge = [];
    for (const e of edge) {
      const at: Where = { flags: w.flags, map: e.map };
      const ways = [...s.steps.filter((x) => x.map === e.map && holds(x.when, at)).map((x) => ({ to: x.at, do: x.do })),
        ...s.actors.filter((a) => a.map === e.map && a.talk && holds(a.when, at)).map((a) => ({ to: [a.x, a.y] as [number, number], do: a.talk! }))];
      for (const way of ways) for (const map of leadsTo(s, way.do, at)) {
        if (seen.has(map)) continue; seen.add(map);
        const first = e.first ?? way.to;
        if (goalOn(s, w.flags, map)) return first;
        next.push({ map, first });
      }
    }
    edge = next;
  }
  return null;
}
