// God Lee's lighthouse works (tools/godlee/hq.py builds the ledger): what each built level does in play.
// Flags hq.<id>1..3 are set when Lee builds a level at Nan's ledger.
import type { Flags } from "../story/story";

/** The level a building has reached (0 = not built). */
export const hqLevel = (f: Flags, id: string): number => (f[`hq.${id}3`] ? 3 : f[`hq.${id}2`] ? 2 : f[`hq.${id}1`] ? 1 : 0);

/** What the works add to a fight. */
export function hqBattle(f: Flags): { hqGadget: number; hqSight: boolean; hqCalls: number } {
  return { hqGadget: 1 + 0.15 * hqLevel(f, "workshop"), hqSight: hqLevel(f, "tower") >= 1, hqCalls: 1 + hqLevel(f, "hall") };
}
/** Levels the training yard adds to travelling friends, and the kennel to a travelling critter. */
export const yardBonus = (f: Flags): number => 2 * hqLevel(f, "yard");
export const kennelBonus = (f: Flags): number => 4 * hqLevel(f, "kennel");
/** Levels taken off enemy army officers by the watchtower's scouting (levels 2 and 3). */
export const towerScouting = (f: Flags): number => Math.max(0, hqLevel(f, "tower") - 1) * 2;
