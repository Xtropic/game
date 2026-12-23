// Army battles: companies on a field, real time with pause. Pure rules; the scene (armyScene.ts) draws and takes orders.
//
//   Companies   each is led by an officer whose attributes (cast/attributes `command`) set its size, morale,
//               attack, tactics, volleys and endurance; its kind (foot, pikes, bows, riders) sets speed and reach
//   Orders      move, attack, hold. They take time to arrive: further from your own company and a slower-witted
//               officer means a longer delay (command delay)
//   Fighting    companies in contact fight; a blow to the flank or rear counts double, and breaks nerve faster;
//               woods and walls shelter, high ground helps; pikes stop riders, riders smash anyone caught in the open;
//               bows loose at anyone in range
//   Morale      losses, flanking and friends running drain it; at nothing a company breaks and runs. Battles are
//               won by breaking the other side, not by killing it
//   The enemy   has a plan: phases of orders for its companies, set going by time or by what you do. Your sharpest
//               officer's wits against its commander's decide how much of the plan you can see (intelligence)
//   The council before the battle picks one stratagem, which changes the ground, the plan, or where you start
//
// God Lee's battles (def.simple) use the same field with rules a nine-year-old can hold in his head:
//   Match-ups   foot beat pikes, pikes beat riders, riders beat bows, bows beat foot (BEATS), and it matters a lot
//   A trick     the stratagem picked in council is a button in the battle (effect.power): press it at the right moment,
//               and again once it is ready
//   Reserves    only def.most companies fight at once; the rest wait, and march on when one of their side runs
//   Good sense  a company with nothing to do takes on whoever comes close, unless it was told to hold (it digs in)
//   Fair fights both sides are weighed up, and the foe's numbers are moved most of the way towards an even fight
import data from "../../data/army/battles.json";
import { attrsAt, command, type Attrs } from "../cast/attributes";

export type Kind = "foot" | "pike" | "bow" | "horse";
export type Terrain = "open" | "woods" | "hill" | "water" | "ford" | "road" | "wall" | "gate" | "yard";
export const KINDS: Record<Kind, { name: string; speed: number; melee: number; defence: number; range: number; men: number }> = {
  foot: { name: "Foot", speed: 1.0, melee: 1.0, defence: 1.0, range: 0, men: 1 },
  pike: { name: "Pikes", speed: 0.8, melee: 0.8, defence: 1.3, range: 0, men: 1 },
  bow: { name: "Bows", speed: 1.0, melee: 0.5, defence: 0.7, range: 7, men: 0.8 },
  horse: { name: "Riders", speed: 2.0, melee: 1.3, defence: 0.9, range: 0, men: 0.5 },
};
const TER: Record<Terrain, { move: number; shelter: number; pass: boolean }> = {
  open: { move: 1, shelter: 1, pass: true }, road: { move: 1.2, shelter: 1, pass: true }, woods: { move: 0.55, shelter: 0.7, pass: true },
  hill: { move: 0.75, shelter: 0.85, pass: true }, water: { move: 0, shelter: 1, pass: false }, ford: { move: 0.45, shelter: 1.25, pass: true },
  wall: { move: 0, shelter: 1, pass: false }, gate: { move: 0.6, shelter: 0.5, pass: true }, yard: { move: 1, shelter: 0.6, pass: true },
};

export interface CompanyDef { id: string; name: string; kind: Kind; at: [number, number]; facing?: number; officer?: string; level?: number; /** Left out of the field when this story flag is set. */ unless?: string; /** Only on the field when this story flag (or every one of these) is set (God Lee: a recruit's own company). */ if?: string | string[]; }
export interface PlanStep { at?: number; when?: "contact" | "half"; orders: { company: string; to: [number, number]; via?: [number, number] }[]; note: string; }
export interface Stratagem { id: string; name: string; text: string; /** Who says what about it in council: archetype -> line. */ opinions?: Record<string, string>; effect: { /** God Lee: a button to press during the battle. */ power?: Power; hide?: string[]; move?: Record<string, [number, number]>; stakes?: [number, number, number, number]; skipPlan?: number; enemyMorale?: number; /** Cells whose ground changes (a bridge raised): [x, y, legend char]. */ terrain?: [number, number, string][]; }; }
export type PowerKind = "scare" | "slow" | "blind" | "charge" | "cheer";
export interface Power { kind: PowerKind; /** How long it lasts, in seconds. */ secs: number; /** What it does, in a few words. */ does: string; }
/** What each kind beats, in God Lee's battles. */
export const BEATS: Record<Kind, Kind> = { foot: "pike", pike: "horse", horse: "bow", bow: "foot" };
/** How `a` does against `b`: 1 well, -1 badly, 0 evenly. */
export const matchUp = (a: Kind, b: Kind): -1 | 0 | 1 => (BEATS[a] === b ? 1 : BEATS[b] === a ? -1 : 0);
/** Seconds before a trick can be played again. */
export const TRICK_WAIT = 40;
export interface ArmyDef {
  id: string; name: string; intro: string[]; terrain: string[]; legend: Record<string, Terrain>;
  /** Seconds the player must hold, if holding wins; otherwise break them. */ hold?: number;
  /** We are the ones attacking: they hold their ground, and if they aren't broken by the limit (seconds), the day is lost. */
  attack?: boolean; limit?: number;
  ours: CompanyDef[]; theirs: CompanyDef[]; commander: { name: string; cast: string; level: number };
  plan: PlanStep[]; stratagems: Stratagem[]; won: string; lost: string; /** The line under the result, when the default (a Warden road fight) doesn't fit. */ wonNote?: string; lostNote?: string;
  /** How the ground looks (src/army/looks.ts); plain green fields if left out. */ look?: string;
  /** God Lee's rules (see the top of the file). */ simple?: boolean;
  /** simple: how many companies a side has on the field at once (the rest wait their turn). */ most?: number;
  /** simple: how much harder (above 1) or easier than usual the foe is. */ hard?: number; /** simple: seconds before the enemy sets off, when Lee defends and nobody comes near them (6, whatever he does). */ grace?: number;
  /** simple: how many of their companies the story has already sent home (nobody takes their place). */ fewer?: number;
  /** simple: who won't come: the land being fought is their home. */ away?: string[];
  /** simple: leaves the war council without a fight. */ back?: () => void;
  /** simple: what is lost by giving up after a defeat. */ stake?: string;
  /** simple: harder by this much for each friend's company waiting at camp (a bigger choice of who to send is worth a lot). */ grow?: number;
  /** simple: one line on what this ground does. */ tip?: string;
  /** simple: who they are, for how they dress and what they're called on the bar. */ foe?: "armada" | "gloam" | "bandits" | "land"; foeName?: string;
  /** simple: the button for giving up after a loss, where "Go home" doesn't fit. */ quit?: string;
  /** simple: a hands-on drill: a friend's prompt for each step, and what finishes it ("pike>horse": that kind sent at
   *  that kind; "trick"; "pause"; "go"). {pick}, {next}, {trick} and {pause} become the button for the device. */
  coach?: { by: string; council: string; steps: { say: string; until: string }[] };
}
export const ARMY_BATTLES = data.battles as unknown as Record<string, ArmyDef>;

export interface Order { kind: "move" | "attack" | "hold"; /** simple: told to stay put (digs in, and won't wander off after anyone). */ dig?: boolean; to?: [number, number]; via?: [number, number]; target?: string; /** simple: Lee gave it himself (a company finds fights of its own otherwise). */ lee?: boolean; }
export interface Company {
  id: string; name: string; side: "ours" | "theirs"; kind: Kind; officer?: string; attrs: Attrs;
  x: number; y: number; facing: number; men: number; max: number; morale: number; maxMorale: number; fatigue: number;
  order: Order; pending: { order: Order; in: number } | null; state: "ok" | "routing" | "gone"; hidden: boolean; engaged: number; firstBlow: boolean; flanked: number; kills: number;
  /** simple: seconds left of a fright (it runs back and can't fight), and how much hurt it took from a kind that beats it. */ shaken: number; badHurt: number; hitAt: number; broke: number; /** simple: when it was last given an order. */ told: number;
}
export interface ArmyState { def: ArmyDef; t: number; cos: Company[]; planDone: number[]; stakes?: [number, number, number, number]; log: string[]; over: null | "won" | "lost"; intel: 0 | 1 | 2;
  /** simple: companies waiting their turn, and when the next may march on. */ waiting: Company[]; nextIn: { ours: number; theirs: number };
  /** simple: Lee's company has had its one rest at camp. */ rested: boolean; /** simple: when he next needs telling to attack; done once he has given an order. */ nudge: number; /** simple: the trick picked in council; seconds till it is ready, and seconds left of it working. */ trick?: Stratagem; ready: number; power: number;
}

const clamp = (x: number, lo: number, hi: number): number => Math.max(lo, Math.min(hi, x));
export const terrainAt = (s: ArmyState, x: number, y: number): Terrain => { const k = s.def.terrain[Math.floor(y)]?.[Math.floor(x)]; return k == null ? "water" : s.def.legend[k] ?? "open"; };

/** simple: how many companies a side can bring in all (the ones past def.most wait their turn). */
export const brings = (def: ArmyDef): number => (def.most ?? 5) + 3;
/** simple: as many of theirs as of ours, so a big company of friends makes a bigger battle, not a walkover. */
function matchNumbers(def: ArmyDef): ArmyDef {
  const ours = def.ours.slice(0, brings(def)), n = def.theirs.length;
  const theirs = [...def.theirs]; for (let i = 0; !def.coach && theirs.length < ours.length - (def.fewer ?? 0); i++) { const c = def.theirs[i % n]; theirs.push({ ...c, id: `${c.id}-more${Math.floor(i / n) || ""}`, name: /^(more|the other) /i.test(c.name) ? c.name : /^The /.test(c.name) ? c.name.replace(/^The /, "The rest of the ") : `More ${c.name.replace(/^The /, "").replace(/^[A-Z](?=[a-z])(?!rmada|loam|loudspire|langhammer|mberglen|unmarch|uddlebrook|idewhistle|rostmoor|ramble)/, (x) => x.toLowerCase())}` }); }
  return { ...def, ours, theirs };
}

/** Officers in council: the companies of our side, each with whoever leads it. Unled companies have a sergeant (level 6 warden). */
export function createArmy(def: ArmyDef, officers: Record<string, { attrs: Attrs } | undefined>, stratagem?: string | string[], heroWits = 10): ArmyState {
  if (def.simple) def = matchNumbers(def);
  const picked = (Array.isArray(stratagem) ? stratagem : stratagem ? [stratagem] : []).map((id) => def.stratagems.find((x) => x.id === id)).filter((x): x is Stratagem => !!x);
  for (const chosen of picked) if (chosen.effect.terrain) { const rows = def.terrain.map((r) => [...r]); for (const [x, y, ch] of chosen.effect.terrain) rows[y][x] = ch; def = { ...def, terrain: rows.map((r) => r.join("")) }; }
  const make = (c: CompanyDef, side: "ours" | "theirs"): Company => {
    const a = officers[c.id]?.attrs ?? attrsAt(c.officer ?? "warden", c.level ?? 6), k = KINDS[c.kind];
    const men = Math.round(command.unitSize(a) * k.men), mor = command.morale(a);
    return { id: c.id, name: c.name, side, kind: c.kind, officer: c.officer, attrs: a, x: c.at[0], y: c.at[1], facing: c.facing ?? (side === "ours" ? Math.PI / 2 : -Math.PI / 2), men, max: men, morale: mor, maxMorale: mor, fatigue: 0, order: { kind: "hold" }, pending: null, told: -Infinity, state: "ok", hidden: false, engaged: 0, firstBlow: false, flanked: 0, kills: 0, shaken: 0, badHurt: 0, hitAt: -9, broke: 0 };
  };
  const s: ArmyState = { def, t: 0, cos: [...def.ours.map((c) => make(c, "ours")), ...def.theirs.map((c) => make(c, "theirs"))], planDone: [], log: [], over: null, intel: 0, waiting: [], nextIn: { ours: 0, theirs: 0 }, rested: false, nudge: 12, ready: 0, power: 0 };
  const cmd = attrsAt(def.commander.cast, def.commander.level);
  const wits = Math.max(heroWits, ...s.cos.filter((c) => c.side === "ours").map((c) => c.attrs.wits));
  s.intel = wits >= cmd.wits + 2 ? 2 : wits >= cmd.wits - 3 ? 1 : 0;
  if (def.simple) { evenUp(s); s.trick = picked.find((st) => st.effect.power); }
  for (const st of picked) {
    if (def.simple) break; // a trick is played during the battle
    for (const id of st.effect.hide ?? []) { const c = s.cos.find((q) => q.id === id); if (c) { c.hidden = true; c.firstBlow = true; } }
    for (const [id, at] of Object.entries(st.effect.move ?? {})) { const c = s.cos.find((q) => q.id === id); if (c) { c.x = at[0]; c.y = at[1]; } }
    if (st.effect.stakes) s.stakes = st.effect.stakes;
    if (st.effect.skipPlan != null) s.planDone.push(st.effect.skipPlan);
    if (st.effect.enemyMorale) for (const c of s.cos) if (c.side === "theirs") { c.morale = Math.max(10, c.morale - st.effect.enemyMorale); }
  }
  return s;
}

/** simple: roughly what a company is worth in a fight. */
export const worth = (c: Company): number => c.max * c.maxMorale * clamp(command.endurance(c.attrs), 0.7, 1.5) * (c.kind === "bow" ? command.volley(c.attrs) : command.attack(c.attrs));
/** simple: moves the foe's numbers most of the way towards an even fight, so a kingdom that has grown strong wins more
 *  easily but never without trying; then sends the companies past def.most to wait their turn. */
function evenUp(s: ArmyState): void {
  const sum = (side: string) => s.cos.filter((c) => c.side === side).reduce((n, c) => n + worth(c), 0), raw = sum("theirs") / sum("ours");
  // more soldiers both hit harder and last longer, so numbers count twice over: hence the square root
  const most = s.def.most ?? 5, extra = Math.max(0, s.cos.filter((c) => c.side === "ours").length - most);
  const f = Math.sqrt((clamp(Math.pow(raw, 0.3), 0.95, 1.2) * (s.def.hard ?? 1) * (1 + (s.def.grow ?? 0) * extra)) / raw);
  for (const c of s.cos) if (c.side === "theirs") c.men = c.max = Math.max(8, Math.round(c.max * f));
  for (const side of ["ours", "theirs"] as const) for (const c of s.cos.filter((q) => q.side === side).slice(most)) { s.waiting.push(c); s.cos.splice(s.cos.indexOf(c), 1); }
}
/** simple: plays the trick, if it is ready. */
export function playTrick(s: ArmyState): boolean {
  const p = s.trick?.effect.power; if (!p || s.ready > 0 || s.over) return false;
  s.power = p.secs; s.ready = TRICK_WAIT + p.secs; s.log.push(`${s.trick!.name}!`);
  if (p.kind === "scare") for (const c of live(s, "theirs")) { c.shaken = p.secs; c.morale = Math.max(5, c.morale - c.maxMorale * 0.12); }
  if (p.kind === "cheer") for (const c of live(s, "ours")) { c.morale = Math.min(c.maxMorale, c.morale + c.maxMorale * 0.4); c.men = Math.min(c.max, c.men + c.max * 0.1); c.fatigue = 0; }
  return true;
}
const working = (s: ArmyState, k: PowerKind): boolean => s.power > 0 && s.trick?.effect.power?.kind === k;
/** simple: whether a company is following an order of Lee's. It is until that order is done, and for 45 seconds after. One left to itself fights half-heartedly, so a battle can't be won by watching. */
export const led = (s: ArmyState, c: Company): boolean => !!s.def.coach || !!c.pending || !!c.order.lee || s.t - c.told < 45;
/** simple: how a company is bearing up, 1 fresh to 0 about to run (it runs when its nerve goes or too few are left). */
export const heart = (c: Company): number => clamp(Math.min(c.morale / c.maxMorale, (c.men / c.max - 0.12) / 0.88), 0, 1);
/** simple: how each side is doing, 0 to 1 (1: everybody fresh, the ones waiting too). */
export function standing(s: ArmyState, side: "ours" | "theirs"): number {
  const all = s.cos.filter((c) => c.side === side), rest = s.waiting.filter((c) => c.side === side);
  return (all.reduce((n, c) => n + (c.state === "ok" ? heart(c) : 0), 0) + rest.length) / Math.max(1, all.length + rest.length);
}

export const live = (s: ArmyState, side?: "ours" | "theirs"): Company[] => s.cos.filter((c) => c.state === "ok" && (!side || c.side === side));
/** Seconds before an order reaches a company: distance from your own company, and the officer's wits. */
export function orderDelay(s: ArmyState, c: Company): number {
  const hq = s.cos.find((q) => q.id === s.def.ours[0].id);
  const d = hq && hq !== c && hq.state === "ok" ? Math.hypot(hq.x - c.x, hq.y - c.y) : 0;
  return s.def.simple ? 0.4 : clamp(0.3 + d * 0.12 / command.tactics(c.attrs), 0.3, 6);
}
export function give(s: ArmyState, id: string, order: Order): number {
  const c = s.cos.find((q) => q.id === id); if (!c || c.state !== "ok") return 0;
  const d = orderDelay(s, c); c.told = s.t; c.pending = { order: { ...order, lee: true }, in: d }; if (c.side === "ours") s.nudge = Infinity; return d;
}

/** The plan steps not yet set going, in order. */
export const planAhead = (s: ArmyState): PlanStep[] => s.def.plan.filter((_, i) => !s.planDone.includes(i));

/** True if nothing impassable lies on the straight way between two points. */
function clear(s: ArmyState, x0: number, y0: number, x1: number, y1: number): boolean {
  const n = Math.ceil(Math.hypot(x1 - x0, y1 - y0) * 3);
  for (let i = 1; i <= n; i++) { const t = i / n; if (!TER[terrainAt(s, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t)].pass) return false; }
  return true;
}
const fields = new WeakMap<ArmyState, Map<string, Int16Array>>();
/** Steps from every cell to the target cell over ground that can be crossed (a flow field, cached per target). */
function flow(s: ArmyState, tx: number, ty: number): Int16Array {
  const W = s.def.terrain[0].length, H = s.def.terrain.length, gx = Math.floor(tx), gy = Math.floor(ty), key = `${gx},${gy}`;
  let m = fields.get(s); if (!m) { m = new Map(); fields.set(s, m); }
  const hit = m.get(key); if (hit) return hit;
  const d = new Int16Array(W * H).fill(-1), q: number[] = [];
  if (gx >= 0 && gy >= 0 && gx < W && gy < H) { d[gy * W + gx] = 0; q.push(gy * W + gx); }
  for (let i = 0; i < q.length; i++) {
    const x = q[i] % W, y = Math.floor(q[i] / W);
    for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const nx = x + dx, ny = y + dy; if (nx < 0 || ny < 0 || nx >= W || ny >= H || d[ny * W + nx] >= 0) continue;
      if (!TER[terrainAt(s, nx + 0.5, ny + 0.5)].pass) continue;
      d[ny * W + nx] = d[q[i]] + 1; q.push(ny * W + nx);
    }
  }
  m.set(key, d); return d;
}
/** The centre of the next cell on the shortest way round whatever blocks the straight line. */
function nextCell(s: ArmyState, x: number, y: number, tx: number, ty: number): [number, number] | undefined {
  const W = s.def.terrain[0].length, H = s.def.terrain.length, d = flow(s, tx, ty), cx = Math.floor(x), cy = Math.floor(y);
  let best: [number, number] | undefined, bd = cx >= 0 && cy >= 0 && cx < W && cy < H && d[cy * W + cx] >= 0 ? d[cy * W + cx] : 1e9;
  for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
    const nx = cx + dx, ny = cy + dy; if (nx < 0 || ny < 0 || nx >= W || ny >= H) continue;
    const v = d[ny * W + nx]; if (v >= 0 && v < bd) { bd = v; best = [nx + 0.5, ny + 0.5]; }
  }
  return best;
}

const dist = (a: Company, b: Company): number => Math.hypot(a.x - b.x, a.y - b.y);
const angDiff = (a: number, b: number): number => { let d = Math.abs(a - b) % (Math.PI * 2); return d > Math.PI ? Math.PI * 2 - d : d; };

/** simple: a good match-up, a bad one, what a company does to those it's touching but not fighting, the room friends and foes keep, how near counts as touching, and how hard one hits that was left to itself, or dug in (it is safer, but it stays put; high ground helps). */
const T = { up: 2.3, down: 0.25, spill: 0.3, room: 2, foe: 1.4, touch: 1.6, alone: 0.78, dug: 0.55, hill: 0.2 };
/** Advances the battle by dt seconds. */
export function tick(s: ArmyState, dt: number, rng: () => number): void {
  if (s.over) return;
  s.t += dt;
  // the enemy plan
  s.def.plan.forEach((p, i) => {
    if (s.planDone.includes(i)) return;
    const go = p.at != null ? s.t >= p.at : p.when === "contact" ? live(s, "theirs").some((c) => c.engaged > 0) : p.when === "half" ? live(s, "theirs").length <= s.def.theirs.length / 2 : false;
    if (!go) return;
    s.planDone.push(i);
    for (const o of p.orders) { const c = s.cos.find((q) => q.id === o.company); if (c && c.state === "ok") c.order = { kind: "move", to: o.to, via: o.via }; }
  });
  for (const c of s.cos) {
    if (c.state === "gone") continue;
    if (c.pending) { c.pending.in -= dt; if (c.pending.in <= 0) { c.order = c.pending.order; c.pending = null; } }
    c.engaged = Math.max(0, c.engaged - dt); c.flanked = Math.max(0, c.flanked - dt);
  }
  if (s.def.simple) sensible(s, dt);
  // the enemy: anyone of theirs not on a march takes on the nearest of ours in reach
  else for (const c of live(s, "theirs")) {
    if (c.order.kind === "move") continue;
    const near = live(s, "ours").filter((o) => !o.hidden).sort((a, b) => dist(a, c) - dist(b, c))[0];
    if (near && dist(near, c) < (c.kind === "bow" ? 9 : 6) * (s.def.attack ? 0.6 : 1)) c.order = { kind: "attack", target: near.id };
  }
  // the hidden show themselves when they attack, or when the enemy blunders into them
  for (const c of live(s, "ours")) if (c.hidden && (c.order.kind === "attack" || live(s, "theirs").some((o) => dist(o, c) < 2.5))) c.hidden = false;
  // movement
  const K = s.def.simple ? 0.5 : 1; // God Lee's fights take their time, so there is time to think
  for (const c of live(s)) {
    if (c.shaken > 0) { // frightened: runs back a little way
      const y = c.y + (c.side === "ours" ? -1 : 1) * dt * 0.8; if (y > 0.5 && y < s.def.terrain.length - 0.5 && TER[terrainAt(s, c.x, y)].pass) c.y = y;
      c.facing = c.side === "ours" ? Math.PI / 2 : -Math.PI / 2; continue;
    }
    if (s.def.simple && !s.def.attack && c.side === "theirs" && s.t < (s.def.grace ?? 6) && !(s.def.grace && s.cos.some((o) => o.side === "ours" && dist(o, c) < 10))) continue; // a moment to look round and give the first orders (they won't stand there while somebody runs at them)
    let tx: number | undefined, ty: number | undefined;
    const tgt = c.order.target ? s.cos.find((q) => q.id === c.order.target && q.state === "ok") : undefined;
    if (c.order.kind === "attack" && !tgt) { if (c.order.lee) c.told = s.t; c.order = { kind: "hold" }; }
    if (tgt) { const reach = c.kind === "bow" ? KINDS.bow.range - 1 : s.def.simple ? T.foe + 0.05 : 1.1; if (dist(c, tgt) > reach) { tx = tgt.x; ty = tgt.y; } else c.facing = Math.atan2(tgt.y - c.y, tgt.x - c.x); }
    else if (c.order.kind === "move" && c.order.to) {
      const via = c.order.via; if (via && Math.hypot(via[0] - c.x, via[1] - c.y) < 0.6) c.order.via = undefined;
      [tx, ty] = c.order.via ?? c.order.to;
      if (!c.order.via && Math.hypot(tx - c.x, ty - c.y) < 0.3) { if (c.order.lee) c.told = s.t; c.order = { kind: "hold" }; tx = undefined; }
    }
    if (tx == null || ty == null) { c.fatigue = Math.max(0, c.fatigue - dt * 0.02); continue; }
    // stop to fight anyone of theirs in contact (melee companies)
    // (God Lee: ours do as they're told, so a company can be pulled out of a bad fight)
    if (c.kind !== "bow" && !(s.def.simple && c.side === "ours") && live(s).some((o) => o.side !== c.side && !o.hidden && dist(o, c) < (s.def.simple ? T.foe + 0.1 : 1.15))) continue;
    // a wall or a stream in the way: make for the gate or ford that gives the shortest way round
    if (!clear(s, c.x, c.y, tx, ty)) { const w = nextCell(s, c.x, c.y, tx, ty); if (w) [tx, ty] = w; }
    const ang = Math.atan2(ty - c.y, tx - c.x), here = TER[terrainAt(s, c.x, c.y)];
    const sp = KINDS[c.kind].speed * here.move * (1 - c.fatigue * 0.4) * clamp(command.endurance(c.attrs), 0.7, 1.4) * 0.9 * (c.side === "theirs" && working(s, "slow") ? 0.35 : c.side === "ours" && working(s, "charge") ? 1.6 : 1);
    const step = Math.min(Math.hypot(tx - c.x, ty - c.y), sp * dt);
    const nx = c.x + Math.cos(ang) * step, ny = c.y + Math.sin(ang) * step;
    if (TER[terrainAt(s, nx, ny)].pass) { c.x = nx; c.y = ny; }
    else { // slide along whatever blocks the way
      if (TER[terrainAt(s, nx, c.y)].pass) c.x = nx; else if (TER[terrainAt(s, c.x, ny)].pass) c.y = ny;
    }
    c.facing = ang; c.fatigue = Math.min(1, c.fatigue + dt * (c.kind === "horse" ? 0.012 : 0.008));
  }
  if (s.def.simple) elbowRoom(s, dt);
  // fighting
  const loss = new Map<Company, number>();
  const hurt = (who: Company, n: number, by: Company) => { loss.set(who, (loss.get(who) ?? 0) + n); by.kills += n; };
  for (const a of live(s)) {
    if (a.hidden || a.shaken > 0) continue;
    const pow = (a.side === "theirs" ? (working(s, "slow") ? 0.5 : working(s, "blind") ? 0.4 : 1) : working(s, "charge") ? 1.7 : 1) * K;
    for (const b of live(s)) {
      if (b.side === a.side || b.hidden) continue;
      const d = dist(a, b);
      const melee = d < (s.def.simple ? T.touch : 1.2), shoot = a.kind === "bow" && !melee && d <= KINDS.bow.range && (!a.order.target || a.order.target === b.id) && (a.engaged <= 0 || a.order.target === b.id);
      if (!melee && !shoot) continue;
      if (s.def.simple) { // the match-up counts most, then the ground, then the side it comes from
        if (shoot && a.side === "theirs" && working(s, "blind")) continue;
        const m = matchUp(a.kind, b.kind), ter = terrainAt(s, b.x, b.y), side = angDiff(Math.atan2(a.y - b.y, a.x - b.x), b.facing);
        const back = melee && side > 1.9 ? 1.35 : 1; if (back > 1) b.flanked = Math.max(b.flanked, 0.3);
        const ground = ter === "ford" ? 1.7 : ter === "hill" ? 0.62 : ter === "woods" ? (shoot ? 0.45 : 0.8) : ter === "gate" || ter === "yard" ? 0.85 : 1;
        const k = pow * (m > 0 ? T.up : m < 0 ? T.down : 1) * (melee && a.order.target && a.order.target !== b.id ? T.spill : 1) * ground * back * (b.order.dig && b.order.kind === "hold" ? 0.8 : 1) * (b.shaken > 0 ? 1.4 : 1) * (a.side === "ours" && !led(s, a) ? T.alone : 1) * (a.order.dig && s.def.simple ? T.dug + (terrainAt(s, a.x, a.y) === "hill" ? T.hill : 0) : 1) * (a.kind === "bow" ? command.volley(a.attrs) * (melee ? 0.6 : 0.95) : command.attack(a.attrs));
        const n = a.men * 0.0115 * k * dt * (0.8 + rng() * 0.4);
        hurt(b, n, a); b.hitAt = s.t; if (m > 0) b.badHurt += n;
        if (melee) { a.engaged = b.engaged = 1; } else { a.facing = Math.atan2(b.y - a.y, b.x - a.x); a.engaged = Math.max(a.engaged, 0.1); }
        if (melee) a.facing = Math.atan2(b.y - a.y, b.x - a.x);
        continue;
      }
      const ka = KINDS[a.kind], kb = KINDS[b.kind], terB = TER[terrainAt(s, b.x, b.y)];
      const hill = terrainAt(s, b.x, b.y) === "hill" && terrainAt(s, a.x, a.y) !== "hill" ? 0.8 : 1;
      if (melee) {
        // which side of b is a coming from? front 1, flank 1.5, rear 2
        const side = angDiff(Math.atan2(a.y - b.y, a.x - b.x), b.facing), mult = side > 2.2 ? 2 : side > 1.1 ? 1.5 : 1;
        if (mult > 1) b.flanked = 1.5;
        let k = ka.melee * command.attack(a.attrs) * mult * terB.shelter * hill / kb.defence;
        if (a.kind === "horse" && b.kind === "pike" && mult === 1) k *= 0.35;
        if (b.kind === "horse" && a.kind === "pike") k *= 1.8;
        if (a.kind === "horse" && a.engaged <= 0) k *= 2.2; // the charge
        if (a.firstBlow) { k *= 1.8; a.firstBlow = false; s.log.push(`${a.name} come out of hiding into ${b.name}'s flank.`); b.flanked = 3; }
        if (s.stakes && b.side === "ours" && a.side === "theirs") { const [x0, y0, x1, y1] = s.stakes; if (a.x >= x0 && a.x <= x1 && a.y >= y0 && a.y <= y1) { k *= 0.6; hurt(a, a.men * 0.02 * dt * 10 * (a.kind === "horse" ? 2 : 1), b); } }
        hurt(b, a.men * 0.012 * k * dt * (0.85 + rng() * 0.3), a);
        a.engaged = 1; b.engaged = 1;
      } else {
        const k = command.volley(a.attrs) * terB.shelter * (terrainAt(s, b.x, b.y) === "woods" ? 0.6 : 1) * (1 - a.fatigue * 0.3);
        hurt(b, a.men * 0.006 * k * dt * (0.85 + rng() * 0.3), a);
        a.facing = Math.atan2(b.y - a.y, b.x - a.x);
      }
    }
  }
  for (const [c, n] of loss) {
    const before = c.men; c.men = Math.max(0, c.men - n);
    const end = clamp(command.endurance(c.attrs), 0.7, 1.5);
    c.morale -= ((before - c.men) / c.max) * 140 / end;
  }
  for (const c of live(s)) {
    if (c.flanked > 0 && !s.def.simple) c.morale -= dt * 2.5;
    else if (c.engaged <= 0) c.morale = Math.min(c.maxMorale, c.morale + dt * 1.2);
    // your own company steadies those near it
    const hq = s.cos.find((q) => q.id === s.def.ours[0].id);
    if (c.side === "ours" && hq && hq !== c && hq.state === "ok" && dist(hq, c) < 5) c.morale = Math.min(c.maxMorale, c.morale + dt * 0.6);
    if (c.men < c.max * 0.12 || c.morale <= 0) {
      c.state = "routing";
      s.log.push(s.def.simple ? s.def.foe === "land" ? `${c.name} fall back.` : `${c.name} run for it!` : `${c.name} break and run.`);
      for (const o of live(s, c.side)) if (dist(o, c) < 6) o.morale -= s.def.simple ? 5 : 12;
      if (s.def.simple) for (const o of live(s, c.side === "ours" ? "theirs" : "ours")) if (dist(o, c) < 2.5) { o.broke++; o.morale = Math.min(o.maxMorale, o.morale + 12); }
    }
  }
  // the routed run for their own edge and leave the field
  for (const c of s.cos.filter((q) => q.state === "routing")) {
    // our side holds the top of the field, theirs comes from the bottom
    const ty = c.side === "ours" ? -3 : s.def.terrain.length + 2, dir = Math.sign(ty - c.y);
    c.y += dir * KINDS[c.kind].speed * 1.3 * dt; c.facing = dir > 0 ? Math.PI / 2 : -Math.PI / 2;
    if (c.y < -1 || c.y > s.def.terrain.length + 1) {
      c.state = "gone";
      if (s.def.simple && !s.rested && c.id === s.def.ours[0].id) { // Lee gets his breath back at camp, once
        s.rested = true; s.waiting.push({ ...c, state: "ok", men: c.max * 0.7, morale: c.maxMorale * 0.8, fatigue: 0, order: { kind: "hold" }, pending: null }); s.cos.splice(s.cos.indexOf(c), 1);
      }
    }
  }
  const more = (side: string) => s.waiting.some((c) => c.side === side);
  if (!live(s, "theirs").length && !more("theirs")) s.over = "won";
  else if (s.def.simple ? !live(s, "ours").length && !more("ours") : !live(s, "ours").length || s.cos.find((q) => q.id === s.def.ours[0].id)?.state !== "ok") s.over = "lost"; // God Lee: only when everybody has run
  else if (s.def.simple) { if (timeLeft(s) <= 0) s.over = standing(s, "ours") > standing(s, "theirs") && !(s.nudge < Infinity && !s.def.coach) ? "won" : "lost"; } // out of time: the longer half of the bar wins (but nobody wins by sitting and watching)
  else if (s.def.hold && s.t >= s.def.hold) s.over = "won";
  else if (s.def.attack && s.t >= attackLimit(s.def)) s.over = "lost";
}
/** simple: companies shuffle apart, so none stand on top of each other and you can see who is fighting whom. */
function elbowRoom(s: ArmyState, dt: number): void {
  const cos = live(s);
  cos.forEach((a, i) => { for (const b of cos.slice(i + 1)) {
    const want = a.side === b.side ? T.room : T.foe, d = dist(a, b); if (d >= want) continue;
    const ang = d > 0.05 ? Math.atan2(b.y - a.y, b.x - a.x) : i, by = Math.min((want - d) / 2, dt * 0.8);
    for (const [c, k] of [[a, -1], [b, 1]] as const) { const x = c.x + Math.cos(ang) * by * k, y = c.y + Math.sin(ang) * by * k; if (TER[terrainAt(s, x, c.y)].pass) c.x = x; if (TER[terrainAt(s, c.x, y)].pass) c.y = y; }
  } });
}
/** simple: who does what without being told, and who marches on next. */
function sensible(s: ArmyState, dt: number): void {
  s.ready = Math.max(0, s.ready - dt); s.power = Math.max(0, s.power - dt);
  const H = s.def.terrain.length, most = s.def.most ?? 5;
  for (const c of live(s)) {
    c.shaken = Math.max(0, c.shaken - dt); if (c.shaken > 0) continue;
    if (c.order.kind !== "hold" || c.pending || (s.def.coach && c.side === "theirs")) continue; // scarecrows don't go anywhere
    const foes = live(s, c.side === "ours" ? "theirs" : "ours"), bow = c.kind === "bow";
    // ours look after themselves close by; theirs come looking, and more of them as the day goes on
    const reach = c.order.dig ? (bow ? KINDS.bow.range : T.touch) : c.side === "ours" ? (bow ? KINDS.bow.range : 3.5) : s.def.attack && (s.t < 25 || s.nudge < Infinity) ? 5.5 : 99;
    const best = foes.map((o) => ({ o, d: dist(o, c) })).filter((q) => q.d < reach).sort((a, b) => a.d - 3 * matchUp(c.kind, a.o.kind) * (c.side === "theirs" ? 1 : 0) - (b.d - 3 * matchUp(c.kind, b.o.kind) * (c.side === "theirs" ? 1 : 0)))[0];
    if (best && !c.order.dig) c.order = { kind: "attack", target: best.o.id };
  }
  if (!s.def.coach && s.t > s.nudge) { s.nudge = s.t + 15; s.log.push(s.def.attack ? "They won't come to you. Send someone at them!" : "Your friends fight harder when Lee tells them who to fight!"); }
  for (const side of ["ours", "theirs"] as const) {
    const next = s.waiting.find((c) => c.side === side); s.nextIn[side] = Math.max(0, s.nextIn[side] - dt);
    if (!next || live(s, side).length >= most) { s.nextIn[side] = 4; continue; }
    if (s.nextIn[side] > 0) continue;
    s.waiting.splice(s.waiting.indexOf(next), 1); s.cos.push(next); s.nextIn[side] = 4;
    let x = side === "ours" ? s.def.ours[0].at[0] : s.def.terrain[0].length / 2;
    let y = side === "ours" ? 0.8 : H - 0.8; for (let up = 0; up < H / 2 && !s.def.terrain[0].split("").some((_, i) => TER[terrainAt(s, i + 0.5, y)].pass); up++) y += side === "ours" ? 1 : -1; // the first row from their edge that isn't all sea or wall
    for (let k = 0; k < 40; k++) { const q = x + (k % 2 ? 1 : -1) * Math.ceil(k / 2); if (TER[terrainAt(s, q, y)].pass && !live(s).some((o) => Math.hypot(o.x - q, o.y - y) < 1.6)) { x = q; break; } }
    next.x = x; next.y = y; s.log.push(side === "ours" ? `${next.name} march on to help!` : /^The /.test(next.name) ? `Here come ${next.name.replace(/^The /, "the ")}!` : `Here come more: ${next.name.replace(/^More /, "")}!`);
  }
}
/** simple: seconds till the day is over, when whoever is doing better wins. */
export const timeLeft = (s: ArmyState): number => Math.max(0, (s.def.hold ?? attackLimit(s.def)) - s.t);
export const attackLimit = (d: ArmyDef): number => d.limit ?? 420;

/** Fair default officers: the best fit among those offered for each company's kind. */
export function suggestOfficers(def: ArmyDef, pool: { id: string; attrs: Attrs }[], heroId: string): Record<string, string> {
  const fit = (k: Kind, a: Attrs): number => k === "horse" ? a.might + a.finesse + a.nerve : k === "bow" ? a.finesse * 2 + a.wits : k === "pike" ? a.nerve * 2 + a.grit : a.might + a.grit + a.presence;
  const out: Record<string, string> = { [def.ours[0].id]: heroId }, used = new Set([heroId]);
  // a company named for someone ("Brakk's guards") is led by that person when they are here
  for (const c of def.ours.slice(1)) if (c.officer && pool.some((p) => p.id === c.officer) && !used.has(c.officer)) { out[c.id] = c.officer; used.add(c.officer); }
  for (const c of def.ours.slice(1)) {
    if (out[c.id]) continue;
    if (c.id.startsWith("ally-")) continue; // allies come with their own captains
    const best = pool.filter((p) => !used.has(p.id)).sort((p, q) => fit(c.kind, q.attrs) - fit(c.kind, p.attrs))[0];
    if (best) { out[c.id] = best.id; used.add(best.id); }
  }
  return out;
}

/** Companies whose `unless` flag is set stay off the field, with any stratagem that moves or hides them. */
export function withoutAbsent(def: ArmyDef, flags: Record<string, unknown>): ArmyDef {
  const gone = new Set([...def.ours, ...def.theirs].filter((c) => (c.unless && flags[c.unless]) || [c.if ?? []].flat().some((k) => !flags[k])).map((c) => c.id));
  if (!gone.size) return def;
  const uses = (st: ArmyDef["stratagems"][number]) => [...(st.effect.hide ?? []), ...Object.keys(st.effect.move ?? {})].some((id) => gone.has(id));
  // an enemy company that never came takes its orders with it
  const plan = def.plan.map((p) => ({ ...p, orders: p.orders.filter((o) => !gone.has(o.company)) })).filter((p) => p.orders.length);
  return { ...def, ours: def.ours.filter((c) => !gone.has(c.id)), theirs: def.theirs.filter((c) => !gone.has(c.id)), ...(def.simple ? { fewer: def.theirs.filter((c) => gone.has(c.id)).length } : {}), plan, stratagems: def.stratagems.filter((st) => !uses(st)) };
}
