// God Lee's cities and towns: what each one is made of (data/godlee/cities/<id>.json, written by tools/godlee/cities.py).
export interface City {
  id: string; name: string; /** Whose music it plays (a land in ui/mapFog.ts). */ land: string;
  /** The maps you walk in from, its own district maps, and its rooms. */
  from: string[]; maps: string[]; rooms: string[];
  hats: { id: string; name: string; from: string }[];
  quests: { id: string; name: string; giver: string; steps: string[]; /** A story flag the giver waits for. */ needs?: string }[];
  finds: string[]; people: string[]; faraway?: string[];
}
const files = import.meta.glob<City>("../../data/godlee/cities/*.json", { eager: true, import: "default" });
export const CITIES: City[] = Object.values(files);
/** Adventure places (data/godlee/adventures/<id>.json, written by tools/godlee/adventures.py): caves, wrecks, mines. goal: the flag set once it's finished; level: the flag its water (or lava, or sand) level is kept in. */
export interface Adventure extends City { music: string; /** maps with a tune of their own */ tunes?: Record<string, string>; goal: string; level: string; quiet: string[]; /** People and things seen but never reached (behind bars). */ apart?: string[]; /** The stage of the story it opens at, if not from the start: the test checks it is shut until then. */ opens?: string; /** The flags on the first day Lee can get in (for the unit test). */ first: Record<string, string | boolean | number> }
const places = import.meta.glob<Adventure>("../../data/godlee/adventures/*.json", { eager: true, import: "default" });
export const ADVENTURES: Adventure[] = Object.values(places);
