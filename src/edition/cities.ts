// God Lee's cities and towns: what each one is made of (data/godlee/cities/<id>.json, written by tools/godlee/cities.py).
export interface City {
  id: string; name: string; /** Whose music it plays (a land in ui/mapFog.ts). */ land: string;
  /** The maps you walk in from, its own district maps, and its rooms. */
  from: string[]; maps: string[]; rooms: string[];
  hats: { id: string; name: string; from: string }[];
  quests: { id: string; name: string; giver: string; steps: string[] }[];
  finds: string[]; people: string[]; faraway?: string[];
}
const files = import.meta.glob<City>("../../data/godlee/cities/*.json", { eager: true, import: "default" });
export const CITIES: City[] = Object.values(files);
