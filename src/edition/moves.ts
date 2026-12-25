// God Lee: the four moves Lee takes into a fight (Mathew, 24 December 2026: "You should have to decide which moves you want to
// equip. Instead of having 10 or 15 moves you can do. Combination moves are separate, obviously."). He picks them on Menu > Moves.
// Team, Light, council, critter and item moves aren't counted: each has its own tab in a fight, and only shows when it can be used.
type Flags = Record<string, unknown>;

export const MOVES_MOST = 4;
/** Lee's own moves, in the order empty places fill up: hits first, and a pair that makes a combo. The calming whistle is always with him. */
export const LEE_MOVES = ["gl.combo", "gl.launch", "gl.squirt", "gl.zap", "gl.sweep", "gl.shove", "gl.popbang", "gl.lantern", "gl.frost", "gl.glue", "smoke"];
const listOf = (v: unknown): string[] => String(v ?? "").split(",").filter(Boolean);

/** Every move Lee has learnt: from the fights he has been in, or given by the story (the flag knows.<move>). */
export const knownMoves = (f: Flags): string[] => { const k = listOf(f.glKnown); return LEE_MOVES.filter((m) => k.includes(m) || f[`knows.${m}`]); };
/** The ones he takes into a fight: his picks, with any empty place filled until he has chosen for himself. */
export function takenMoves(f: Flags): string[] {
  const known = knownMoves(f), mine = listOf(f.glMoves).filter((m) => known.includes(m));
  return f.glMoves !== undefined && mine.length ? mine : known.slice(0, MOVES_MOST);
}
/** Notes the moves a fight gives Lee, and returns what he fights with there: any it teaches him now (its opening words say so), then the ones he picked, and the fight's special ones. */
export function movesFor(f: Flags, given: string[]): string[] {
  const had = knownMoves(f), fresh = LEE_MOVES.filter((m) => given.includes(m) && !had.includes(m));
  const known = new Set([...listOf(f.glKnown), ...given.filter((m) => LEE_MOVES.includes(m))]); f.glKnown = LEE_MOVES.filter((m) => known.has(m)).join(",");
  const go = [...new Set([...fresh, ...takenMoves(f)])].slice(0, MOVES_MOST);
  return [...LEE_MOVES.filter((m) => go.includes(m)), ...given.filter((m) => !LEE_MOVES.includes(m))];
}
/** Takes a move along, or leaves it behind. Says why not when it can't. */
export function pickMove(f: Flags, move: string, name: (m: string) => string): { ok: boolean; text: string } {
  const now = takenMoves(f), on = now.includes(move);
  if (on && now.length === 1) return { ok: false, text: "Lee needs at least one move." };
  if (!on && now.length >= MOVES_MOST) return { ok: false, text: `Lee takes ${MOVES_MOST} moves into a fight. Leave one behind first.` };
  f.glMoves = (on ? now.filter((m) => m !== move) : LEE_MOVES.filter((m) => m === move || now.includes(m))).join(",");
  return { ok: true, text: on ? `${name(move)} stays behind.` : `${name(move)} comes along.` };
}
