// God Lee's wild critters (data/godlee/critters.json, written by tools/godlee/critters.py): each kind's plain name,
// its family, and the figure it is drawn with. Used for join cards, the ledger and battle figures.
import data from "../../data/godlee/critters.json";

export interface CritterKind { name: string; look: string; family: string; }
export const CRITTERS = data as Record<string, CritterKind>;
/** What Lee calls a kind of critter ("Coal beetle"), if it is one of Haloria's. */
export const critterName = (species: string): string | undefined => CRITTERS[species]?.name;
