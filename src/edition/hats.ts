// God Lee: Lochlann's hat collection. He hates a cold head, so he "borrows" other people's woolly hats.
// Pure comedy (Mathew 2026-12-10): no story role. Each hat is a find or a story moment; the Notebook's Hats tab lists them.

import { ADVENTURES, CITIES } from "./cities";

export interface Hat { id: string; name: string; from: string; got: (f: Record<string, unknown>) => boolean; }

const has = (k: string) => (f: Record<string, unknown>) => !!f[k];

export const HATS: Hat[] = [
  { id: "mayor", name: "The Mayor's ceremonial bobble hat", from: "Puddlebrook, Lantern Night: in the pram", got: has("glHatsKept") },
  { id: "crumb", name: "Mrs Crumb's flour-dusted beret", from: "Puddlebrook, Lantern Night: in the pram", got: has("glHatsKept") },
  { id: "salt", name: "Old Salt's fishing beanie (smells of fish)", from: "Puddlebrook harbour", got: has("hat.salt") },
  { id: "lifeboat", name: "A lifeboat crew's yellow hat", from: "Puddlebrook Harbour, the net loft", got: has("hat.lifeboat") },
  { id: "golf", name: "Grandad's golf hat (stolen by a squirrel)", from: "Brookside, up a tree", got: has("hat.golf") },
  { id: "yak", name: "A yak-wool hat with ear flaps", from: "Cloudspire, the yak pasture on the Terraces", got: has("hat.yak") },
  { id: "orchard", name: "Farmer Pike's red bobble hat", from: "Greyford Orchards, the cider barn", got: has("hat.orchard") },
  { id: "foundry", name: "A singed foundry cap", from: "Clanghammer, the Lower Works", got: has("hat.foundry") },
  { id: "tidewhistle", name: "A fog cap with tiny bells", from: "Tidewhistle, the Mangrove Walk", got: has("hat.tidewhistle") },
  { id: "emberglen", name: "A patterned mountain hat", from: "Emberglen, the Black Sand Beach", got: has("hat.emberglen") },
  { id: "garden", name: "The night watchman's star cap", from: "Sunmarch, the Garden of Four Streams", got: has("hat.garden") },
  { id: "lake", name: "An ice-fishing hat with ear flaps", from: "Frostmoor, the Frozen Lake", got: has("hat.lake") },
  { id: "skyreef", name: "A puffin hat from the birds' scarecrow", from: "Skyreef, by the bird stack", got: has("hat.skyreef") },
  { id: "sunken", name: "The librarian's grey bobble hat (bone dry)", from: "The Sunken Library, a jar on the bottom shelf", got: has("hat.sunken") },
  { id: "pottle", name: "Mr Pottle's knitted tea cosy (close enough)", from: "Behind Mr Pottle's ladder", got: has("hat.pottle") },
  { id: "scarecrow", name: "A scarecrow's knitted hat", from: "The cliff path", got: has("hat.scarecrow") },
  { id: "sunmarch", name: "A camel driver's wool cap", from: "Sunmarch, among the caravanserai bales", got: has("hat.sunmarch") },
  { id: "frostmoor", name: "A herder's fur-lined hat", from: "Frostmoor, by a storehouse on legs", got: has("hat.frostmoor") },
  { id: "quarry", name: "A quarryman's lost balaclava", from: "The old quarry", got: has("hat.quarry") },
  ...[...CITIES, ...ADVENTURES].flatMap((c) => c.hats.map((h) => ({ ...h, got: has(`hat.${h.id}`) }))), // hats lost in the cities and towns
];

/** The hat Lee found last (flags keep the order they were set in), for the second Lantern Night's "{hat}". */
export function lastHat(f: Record<string, unknown>): string {
  const id = Object.keys(f).filter((k) => k.startsWith("hat.") && f[k]).pop()?.slice(4);
  return (HATS.find((h) => h.id === id) ?? HATS[0]).name.replace(/^(An?|The) /, (w) => w.toLowerCase());
}

export const hatsOwned = (f: Record<string, unknown>): Hat[] => HATS.filter((h) => h.got(f));

/** Big Bertram's bobble hat, on his painting when it is drawn 90 tall with his feet at (134, 156). His painting has none. */
export function bertramsHat(g: CanvasRenderingContext2D): void {
  g.strokeStyle = "#2a1210"; g.lineWidth = 0.5; g.fillStyle = "#3a5a9a"; g.beginPath(); g.ellipse(136, 70.4, 5, 7, 0, Math.PI, 0); g.closePath(); g.fill(); g.stroke(); g.strokeStyle = "rgba(16,26,60,0.6)"; g.lineWidth = 0.4; for (const d of [-2.6, 0, 2.6]) { g.beginPath(); g.moveTo(136 + d, 70); g.lineTo(136 + d * 0.5, 64); g.stroke(); }
  g.fillStyle = "#d8a23a"; g.strokeStyle = "#1a1420"; g.beginPath(); g.roundRect(130.4, 68.8, 11.2, 2.6, 1.2); g.fill(); g.stroke(); g.beginPath(); g.arc(136, 62.4, 1.9, 0, 7); g.fill(); g.stroke();
}
