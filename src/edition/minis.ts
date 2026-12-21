// God Lee: the rules of four minigames, with no drawing (so they can be tested). Scenes are in src/ui/miniScenes.ts.
//   Mr Pottle Says   copy a growing string of moves; skip the ones he does without his "Hmm." (working memory)
//   Jude's Why Chain answer "why?" five times running with the true answer, never a made-up one
//   Light Bender     turn mirrors and beam splitters until the lamp's beam lights every target (law of reflection)
//   Shadow Cave      name the object from its shadows: one lamp in front, one overhead (projections, Plato's cave)
// Every game ends with a rank 1..5 (Rookie .. Legend), as in minigames.ts.
type Rng = () => number;

// ---------------------------------------------------------------- Mr Pottle Says
export type Move = "tip" | "hop" | "spin" | "bow";
export const MOVES: Move[] = ["tip", "hop", "spin", "bow"];
/** The button for each move: up tips the cap, left hops, right spins, down bows. */
export const MOVE_KEY: Record<Move, "up" | "left" | "right" | "down"> = { tip: "up", hop: "left", spin: "right", bow: "down" };
export interface Shown { move: Move; hmm: boolean; }

export class PottleGame {
  /** The moves to copy, in order (it grows by one each round, like the gate routine he does every morning). */
  seq: Move[] = [];
  /** What he does this round: the moves with "Hmm.", plus (from round 3) a few without it, which must NOT be copied. */
  shown: Shown[] = [];
  round = 0;
  /** How far into this round's copy the player is. */
  at = 0;
  over = false;
  /** Longest string copied without a slip. */
  best = 0;
  constructor(private rng: Rng) { for (let i = 0; i < 2; i++) this.seq.push(this.pick()); this.next(); }
  private pick(): Move { return MOVES[Math.floor(this.rng() * 4)]; }
  /** Starts the next round: one more move, then shows the lot (with decoys mixed in). */
  next(): void {
    this.round++; this.seq.push(this.pick()); this.at = 0;
    this.shown = [];
    for (const m of this.seq) {
      if (this.round >= 3 && this.rng() < 0.2) this.shown.push({ move: this.pick(), hmm: false });
      this.shown.push({ move: m, hmm: true });
    }
  }
  /** The player does a move. Returns "ok", "round" (the whole string copied) or "wrong". */
  press(m: Move): "ok" | "round" | "wrong" {
    if (this.over) return "wrong";
    if (m !== this.seq[this.at]) { this.over = true; return "wrong"; }
    this.at++;
    if (this.at < this.seq.length) return "ok";
    this.best = this.seq.length;
    return "round";
  }
  /** Rank from the longest string copied: under 5 Rookie, 5 Pro, 7 Expert, 9 Master, 12 Legend. */
  rank(): number { const b = this.best; return b >= 12 ? 5 : b >= 9 ? 4 : b >= 7 ? 3 : b >= 5 ? 2 : 1; }
}

// ---------------------------------------------------------------- Jude's Why Chain
export interface WhyStep { q: string; right: string; wrong: [string, string]; }
export interface Chain { id: string; note: string; steps: WhyStep[]; }

/** Every right answer is true; every wrong one is made up (some are common mistakes people really believe). */
export const CHAINS: Chain[] = [
  { id: "sky", note: "skyblue", steps: [
    { q: "I say, Lee! Why is the sky blue?", right: "Air scatters sunlight about, and it scatters blue light much more than red.", wrong: ["Sunlight is mostly blue, and the red and yellow parts get used up warming the ground.", "Air is a blue gas, like ink."] },
    { q: "Why does blue get scattered more?", right: "Blue light has shorter waves, and short waves bounce off tiny air molecules far more.", wrong: ["Blue light is heavier than red, so it drops out of the sunshine and spreads across the sky.", "Red light is too hot to bounce."] },
    { q: "Then why are sunsets red?", right: "At sunset the light comes through much more air, so most of the blue is scattered away before it gets to us.", wrong: ["In the evening the sun cools down, and cooler things always glow red instead of yellow.", "The sun gets rusty by the end of the day."] },
    { q: "Why isn't the sky purple? Purple waves are even shorter.", right: "Sunlight has less violet in it, some is soaked up high in the air, and our eyes don't see violet as well.", wrong: ["Purple waves are so short that they slip straight through the air without ever touching it.", "Purple is too dark to show up in the day."] },
    { q: "Why is space black?", right: "Space has almost no air, so there's nothing to scatter the light towards your eyes.", wrong: ["Space is full of black dust that soaks up all the light before it can reach anything.", "The sun switches off once you're in space."] },
  ] },
  { id: "seasons", note: "seasons", steps: [
    { q: "Brrr! Good heavens! Why is it cold in winter?", right: "Our half of the world is tilted away from the sun, so sunlight comes in low and the days are short.", wrong: ["The Earth swings much further away from the sun in winter, so far less of the sun's heat can reach us here.", "The sun shrinks a bit every winter."] },
    { q: "Why does low sunshine make it colder?", right: "The same sunbeam gets spread over more ground, so each bit of ground gets less warmth.", wrong: ["Low sunshine is a colder colour of light, more orange than white, and orange carries less heat.", "It all gets used up by the trees first."] },
    { q: "Why is the Earth tilted?", right: "Most scientists think giant crashes, while the planets were still forming, knocked it over.", wrong: ["The North Pole is heavier because of all the thick ice piled up on it, so that end slowly leans over.", "The Moon pulls it over every winter."] },
    { q: "Why does it stay tilted the same way?", right: "A spinning thing keeps pointing the same way, like a spinning top, and the Moon helps keep it steady.", wrong: ["The stars all around pull on it equally from every side, so it can't move.", "The Earth stops spinning in winter to rest."] },
    { q: "Why is it summer in Australia when it's winter here?", right: "Australia is in the southern half, which tilts towards the sun when our half tilts away.", wrong: ["Australia is much closer to the sun than we are, because it's at the bottom of the world.", "Their year runs backwards, so winter comes in the middle of it."] },
  ] },
  { id: "volcano", note: "magma", steps: [
    { q: "Great smoking crumpets! Why do volcanoes erupt?", right: "Melted rock, called magma, is lighter than the solid rock around it, so it rises, and the gas in it pushes it out.", wrong: ["The middle of the Earth is a giant fire, and the smoke has to escape through the weakest mountains.", "Lightning strikes the mountain and melts it."] },
    { q: "Why is the rock melted?", right: "It's very hot deep down, and where the squeeze on the rock drops, or water gets in, it can melt.", wrong: ["Sunshine soaks down through the ground over thousands and thousands of years, and slowly melts the rock.", "Hot springs pour down and melt it."] },
    { q: "Why is it hot deep down?", right: "Heat left over from when the Earth was made, plus heat from radioactive rocks slowly breaking down.", wrong: ["All the volcanoes keep pumping their heat back down into the ground, so the deep rock never gets to cool off.", "All the volcanoes keep it warm."] },
    { q: "Why hasn't the heat all leaked out by now?", right: "Rock is very bad at letting heat through, so it leaks out incredibly slowly.", wrong: ["The oceans sit on top of the rock like a big lid and stop any of the heat from getting out at all.", "The ice at the poles keeps it in."] },
    { q: "Why is there gas in magma?", right: "Water and carbon dioxide are squashed into it under pressure, like the fizz in a sealed bottle. Open it up and it bubbles out.", wrong: ["It's smoke from all the trees and plants that fell into the ground and burned up long ago.", "Volcanoes breathe in air through the top."] },
  ] },
  { id: "panting", note: "panting", steps: [
    { q: "Why does Charlee pant, old chap?", right: "Dogs hardly sweat, so they pant: water dries off their tongue and mouth and takes heat with it.", wrong: ["Dogs breathe out lots of extra damp air to stop their tongues from drying out and cracking on hot days.", "He's laughing at a joke the cat told earlier."] },
    { q: "Why does drying water cool you down?", right: "Water needs heat to turn into vapour, and it takes that heat from you.", wrong: ["Water is always colder than skin, so it chills you until it has all dried off.", "The steam blows on you like a fan."] },
    { q: "Why don't dogs sweat all over like us?", right: "Dogs only have cooling sweat glands on their paw pads. Sweat under thick fur wouldn't dry well anyway.", wrong: ["Their fur soaks up every drop of sweat and stores it for later, like a sponge.", "Dogs sweat through their ears instead."] },
    { q: "Why has Charlee got fur, then?", right: "Fur traps a layer of still air, which keeps him warm in winter and shades his skin from the sun.", wrong: ["Fur is there to make him look bigger to other animals, and that's all it does.", "So he can dust the floor."] },
    { q: "Why does he shed so much in spring?", right: "The longer days tell his body to drop his thick winter undercoat.", wrong: ["Spring pollen makes his skin itchy, so the itching shakes his loose fur out.", "He's making a nest for Loughlan."] },
  ] },
  { id: "rainbow", note: "rainbow", steps: [
    { q: "Gracious! Why are there rainbows, old bean?", right: "Raindrops bend sunlight, and each colour bends a slightly different amount, so white light splits into colours.", wrong: ["Clouds are coloured on the inside, and rain washes the colours down where we can see them.", "A painter in the sky is testing her colours."] },
    { q: "Why does the sun have to be behind you?", right: "The light goes into each drop, bounces off the back, and comes out again back towards the sun's side.", wrong: ["Sunlight shining straight into your eyes is too bright, so it hides the rainbow from you.", "The sun would melt the rainbow."] },
    { q: "Why is a rainbow curved?", right: "Every drop sends its colours out at the same angle, about 42 degrees, so the drops that shine at you make a circle round the spot opposite the sun.", wrong: ["The Earth is round, and the rainbow bends to follow its curve over the horizon.", "The wind bends it."] },
    { q: "Why can't you get to the end of one?", right: "It isn't in one place. It depends on where your eyes are, so when you move, it moves too.", wrong: ["It's always much, much further away than it looks, usually somewhere just over the next big hill.", "It floats away when people come close."] },
    { q: "Why is red on the outside?", right: "Red leaves each drop at a slightly bigger angle than blue, so its circle is bigger.", wrong: ["Red is the hottest colour, and hot things rise, so it floats to the top of the arc.", "Red always pushes to the front of the queue."] },
  ] },
  { id: "tides", note: "springtide", steps: [
    { q: "Jumping jellyfish! Why does the sea go in and out?", right: "The Moon's gravity pulls the oceans into a bulge, and the Earth turns through it.", wrong: ["The wind blows the water towards the land each morning and pulls it back at night.", "The sea is breathing in and out, very slowly."] },
    { q: "Why are there two high tides a day, not one?", right: "There's a bulge on the side facing the Moon and another on the far side, and we pass through both each day.", wrong: ["The Moon goes all the way round the Earth twice every day, once by day and once by night.", "The sea gets tired and has a rest halfway."] },
    { q: "Why is there a bulge on the far side?", right: "The Moon pulls the near side hardest, the middle less, and the far side least, so the Earth gets stretched a little both ways.", wrong: ["The sea on the far side is trying to get away from the Moon, so it piles up there.", "The far side is heavier."] },
    { q: "Why are some tides much bigger?", right: "At full moon and new moon the Sun and Moon line up, and their pulls add together. Those are spring tides.", wrong: ["Spring tides only happen in spring, when melting snow from the mountains fills up the sea.", "Big fish swim in and push the water up."] },
    { q: "Why don't lakes have tides?", right: "They do, a tiny bit, but a lake is so small that it's only a few centimetres at most.", wrong: ["Only salty water has tides, because the Moon pulls on the salt in the sea and not on the water itself.", "The Moon can't see lakes."] },
  ] },
];

export class WhyGame {
  chains: Chain[];
  ci = 0; si = 0;
  /** The three answers on screen, shuffled; which one is right. */
  options: string[] = []; answer = 0;
  right = 0; total = 0;
  /** Every answer came within this many seconds (for Legend). */
  slowest = 0;
  /** Chains answered all five right. */
  perfect: Chain[] = [];
  private chainOk = true;
  constructor(private rng: Rng, count = 2) {
    const pool = [...CHAINS]; this.chains = [];
    while (this.chains.length < count && pool.length) this.chains.push(pool.splice(Math.floor(rng() * pool.length), 1)[0]);
    this.deal();
  }
  get step(): WhyStep { return this.chains[this.ci].steps[this.si]; }
  get done(): boolean { return this.ci >= this.chains.length; }
  private deal(): void {
    if (this.done) return;
    const s = this.step, opts = [s.right, ...s.wrong];
    for (let i = opts.length - 1; i > 0; i--) { const j = Math.floor(this.rng() * (i + 1)); [opts[i], opts[j]] = [opts[j], opts[i]]; }
    this.options = opts; this.answer = opts.indexOf(s.right);
  }
  /** Picks an answer after `secs` seconds; true if it was the true one. Moves on either way. */
  pick(i: number, secs: number): boolean {
    const ok = i === this.answer; this.total++; if (ok) this.right++; else this.chainOk = false;
    this.slowest = Math.max(this.slowest, secs);
    this.si++;
    if (this.si >= this.chains[this.ci].steps.length) { if (this.chainOk) this.perfect.push(this.chains[this.ci]); this.chainOk = true; this.ci++; this.si = 0; }
    this.deal();
    return ok;
  }
  /** Out of ten: under 6 Rookie, 6 Pro, 8 Expert, all 10 Master; all 10 with every answer inside 10 seconds Legend. */
  rank(): number { const r = this.right, all = this.total; if (r === all && all >= 10) return this.slowest <= 10 ? 5 : 4; return r >= 8 ? 3 : r >= 6 ? 2 : 1; }
}

// ---------------------------------------------------------------- Light Bender
// A grid. L = the lamp (its beam leaves in `dir`), T = a target, # = wall, . = floor.
// / and \ = mirrors the player can turn; A and B = fixed / and \ mirrors.
// s and z = beam splitters (half-silvered glass, like / and \): half the light goes straight on, half reflects.
export type Dir = 0 | 1 | 2 | 3; // right, down, left, up
export const DX = [1, 0, -1, 0], DY = [0, 1, 0, -1];
export interface Level { rows: string[]; dir: Dir; }

/** Hand-made levels, easy to hard. Each starts unsolved and has a solution (tests/unit/minis.test.ts checks both). */
export const LEVELS: Level[] = [
  { dir: 0, rows: [
    "#########",
    "#L...../#",
    "#.......#",
    "#.......#",
    "#......T#",
    "#########"] },
  { dir: 0, rows: [
    "#########",
    "#L....\\.#",
    "#.......#",
    "#.......#",
    "#..#../T#",
    "#########"] },
  { dir: 0, rows: [
    "#########",
    "#L./....#",
    "#T....#.#",
    "#.#.....#",
    "#\\./....#",
    "#########"] },
  { dir: 1, rows: [
    "##########",
    "#L\\.....T#",
    "#........#",
    "#........#",
    "#s\\....#.#",
    "#T.......#",
    "##########"] },
  { dir: 1, rows: [
    "##########",
    "#L....A//#",
    "#/...../.#",
    "#........#",
    "#....#.#.#",
    "#.#.....T#",
    "##########"] },
  { dir: 0, rows: [
    "##########",
    "#L/..T.T.#",
    "#...#....#",
    "#........#",
    "#./..z./.#",
    "#...#...A#",
    "##########"] },
  { dir: 1, rows: [
    "###########",
    "#LB#......#",
    "#.......\\T#",
    "#s....\\...#",
    "#.....\\.\\.#",
    "#T..##....#",
    "###########"] },
  { dir: 1, rows: [
    "###########",
    "#L..T.....#",
    "#/.\\....#.#",
    "#.......T.#",
    "##........#",
    "#..\\z...\\.#",
    "###########"] },
];

const TURN: Record<string, string> = { "/": "\\", "\\": "/", s: "z", z: "s" };
/** Where a beam heading `d` goes after a mirror shaped / or \. */
const bounce = (d: Dir, slash: boolean): Dir => (slash ? [3, 2, 1, 0] : [1, 0, 3, 2])[d] as Dir;

export class LightPuzzle {
  grid: string[][];
  lamp = { x: 0, y: 0 };
  turns = 0;
  constructor(public level: Level) {
    this.grid = level.rows.map((r) => [...r]);
    this.grid.forEach((row, y) => row.forEach((c, x) => { if (c === "L") this.lamp = { x, y }; }));
  }
  /** Cells the player can turn, in reading order. */
  pieces(): { x: number; y: number }[] { const out: { x: number; y: number }[] = []; this.grid.forEach((row, y) => row.forEach((c, x) => { if (TURN[c]) out.push({ x, y }); })); return out; }
  turn(x: number, y: number): boolean { const c = this.grid[y][x]; if (!TURN[c]) return false; this.grid[y][x] = TURN[c]; this.turns++; return true; }
  /** Every lit segment (cell to cell) and the targets the light reaches. */
  trace(): { segs: [number, number, number, number][]; lit: Set<string> } {
    const segs: [number, number, number, number][] = [], lit = new Set<string>(), seen = new Set<string>();
    const beams: { x: number; y: number; d: Dir }[] = [{ ...this.lamp, d: this.level.dir }];
    while (beams.length) {
      const b = beams.pop()!;
      for (let guard = 0; guard < 400; guard++) {
        const nx = b.x + DX[b.d], ny = b.y + DY[b.d], c = this.grid[ny]?.[nx];
        if (c === undefined || c === "#" || c === "L") break;
        const key = `${nx},${ny},${b.d}`; if (seen.has(key)) break; seen.add(key);
        segs.push([b.x, b.y, nx, ny]); b.x = nx; b.y = ny;
        if (c === "T") { lit.add(`${nx},${ny}`); break; }
        if (c === "/" || c === "A") b.d = bounce(b.d, true);
        else if (c === "\\" || c === "B") b.d = bounce(b.d, false);
        else if (c === "s" || c === "z") beams.push({ x: nx, y: ny, d: bounce(b.d, c === "s") }); // half reflects; half goes on
      }
    }
    return { segs, lit };
  }
  targets(): string[] { const out: string[] = []; this.grid.forEach((row, y) => row.forEach((c, x) => { if (c === "T") out.push(`${x},${y}`); })); return out; }
  solved(): boolean { const { lit } = this.trace(); return this.targets().every((t) => lit.has(t)); }
}

/** The fewest turns that solve a level from its start (each piece has two ways round, so it's 0 or 1 turn each). */
export function parOf(level: Level): number {
  const p = new LightPuzzle(level), ps = p.pieces(); let best = Infinity;
  for (let mask = 0; mask < 1 << ps.length; mask++) {
    const q = new LightPuzzle(level);
    ps.forEach((c, i) => { if (mask & (1 << i)) q.turn(c.x, c.y); });
    if (q.solved()) best = Math.min(best, q.turns);
  }
  return best;
}
/** Rank from levels cleared (of 8): 1 Rookie, 3 Pro, 5 Expert, all 8 Master; all 8 in the fewest possible turns Legend. */
export function lightRank(cleared: number, atPar: number): number { return cleared >= LEVELS.length ? (atPar >= LEVELS.length ? 5 : 4) : cleared >= 5 ? 3 : cleared >= 3 ? 2 : 1; }

// ---------------------------------------------------------------- Shadow Cave
export type Outline = "circle" | "square" | "rect" | "triangle";
export interface Shape { id: string; name: string; front: Outline; top: Outline; }
/** What each object's shadow looks like from a lamp in front (on the back wall) and from a lamp overhead (on the floor). */
export const SHAPES: Shape[] = [
  { id: "ball", name: "a ball", front: "circle", top: "circle" },
  { id: "can", name: "a tin can, standing up", front: "rect", top: "circle" },
  { id: "log", name: "a log, pointing at you", front: "circle", top: "rect" },
  { id: "cube", name: "a box", front: "square", top: "square" },
  { id: "brick", name: "a brick, lying flat", front: "rect", top: "rect" },
  { id: "cone", name: "a cone", front: "triangle", top: "circle" },
  { id: "pyramid", name: "a pyramid", front: "triangle", top: "square" },
  { id: "tent", name: "a tent", front: "triangle", top: "rect" },
];

export interface ShadowRound { answer: Shape; options: Shape[]; /** More than one option casts this front shadow, so the overhead lamp is needed. */ needsTop: boolean; }

export class ShadowGame {
  rounds: ShadowRound[] = [];
  at = 0; right = 0;
  /** Lit the overhead lamp when the front shadow already told you (wasted), or guessed when it couldn't (lucky or not). */
  wasted = 0; guesses = 0;
  topLit = false;
  constructor(private rng: Rng, n = 8) {
    for (let i = 0; i < n; i++) this.rounds.push(this.make(i % 2 === 1));
  }
  private make(hard: boolean): ShadowRound {
    const r = this.rng, answer = SHAPES[Math.floor(r() * SHAPES.length)];
    const twins = SHAPES.filter((s) => s !== answer && s.front === answer.front), others = SHAPES.filter((s) => s.front !== answer.front);
    const take = (from: Shape[]) => from.splice(Math.floor(r() * from.length), 1)[0];
    const opts = [answer];
    const needsTop = hard && twins.length > 0;
    if (needsTop) opts.push(take(twins));
    while (opts.length < 3) opts.push(take(others));
    for (let i = opts.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [opts[i], opts[j]] = [opts[j], opts[i]]; }
    return { answer, options: opts, needsTop };
  }
  get round(): ShadowRound { return this.rounds[this.at]; }
  get done(): boolean { return this.at >= this.rounds.length; }
  lightTop(): void { if (!this.topLit) { this.topLit = true; if (!this.round.needsTop) this.wasted++; } }
  pick(i: number): boolean {
    const rd = this.round, ok = rd.options[i] === rd.answer;
    if (rd.needsTop && !this.topLit) this.guesses++;
    if (ok) this.right++;
    this.at++; this.topLit = false;
    return ok;
  }
  /** Of 8: under 5 Rookie, 5 Pro, 7 Expert, all 8 Master; all 8 lighting the overhead lamp only when it was needed, and never guessing, Legend. */
  rank(): number { const r = this.right, n = this.rounds.length; if (r === n) return this.wasted === 0 && this.guesses === 0 ? 5 : 4; return r >= 7 ? 3 : r >= 5 ? 2 : 1; }
}
