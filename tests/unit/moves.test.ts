import { describe, expect, it } from "vitest";
import { LEE_MOVES, MOVES_MOST, knownMoves, movesFor, pickMove, takenMoves } from "../../src/edition/moves";
import { SKILLS } from "../../src/battle/data";

const name = (m: string) => m;
describe("the four moves Lee takes into a fight", () => {
  it("only names moves that exist", () => { for (const m of LEE_MOVES) expect(SKILLS[m], m).toBeTruthy(); });
  it("never gives him more than four, however many a fight offers, and always leaves the whistle", () => {
    const f: Record<string, unknown> = {}, got = movesFor(f, [...LEE_MOVES, "gl.whistle"]);
    expect(got).toEqual([...LEE_MOVES.slice(0, MOVES_MOST), "gl.whistle"]);
    expect(knownMoves(f)).toEqual(LEE_MOVES);
  });
  it("keeps what he has learnt when a later fight offers fewer", () => {
    const f: Record<string, unknown> = {}; movesFor(f, LEE_MOVES); movesFor(f, ["gl.combo"]);
    expect(knownMoves(f)).toEqual(LEE_MOVES);
  });
  it("takes his own picks, never a fifth, and never none", () => {
    const f: Record<string, unknown> = {}; movesFor(f, LEE_MOVES);
    expect(pickMove(f, "gl.frost", name).ok).toBe(false);
    expect(pickMove(f, "gl.zap", name).ok).toBe(true); expect(pickMove(f, "gl.frost", name).ok).toBe(true);
    expect(takenMoves(f)).toEqual(["gl.combo", "gl.launch", "gl.squirt", "gl.frost"]);
    for (const m of ["gl.combo", "gl.launch", "gl.squirt"]) pickMove(f, m, name);
    expect(pickMove(f, "gl.frost", name).ok).toBe(false);
    expect(movesFor(f, LEE_MOVES)).toEqual(["gl.frost"]);
  });
  it("has the move a fight is teaching him, whatever he picked", () => {
    const f: Record<string, unknown> = {}; movesFor(f, LEE_MOVES.slice(0, 4));
    const got = movesFor(f, [...LEE_MOVES.slice(0, 4), "gl.popbang"]);
    expect(got).toContain("gl.popbang"); expect(got).toHaveLength(MOVES_MOST);
  });
});
