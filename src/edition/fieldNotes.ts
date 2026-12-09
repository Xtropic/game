// God Lee: Lee's field notes. Real geography and science, each page unlocked the first time it comes up in the
// story (the same mechanism as The Lull's notes, src/story/terms.ts). Read them with J. Facts must be true.
import type { Term } from "../story/terms";

export const FIELD_NOTES: Term[] = [
  { id: "meteorite", name: "Meteorites", match: /\bmeteorites?\b/i, note: "A meteorite is a piece of rock or metal from space that survives the fall to the ground. Coming down through the air at tens of kilometres a second, its outside melts into a thin black skin called a fusion crust." },
  { id: "shootingstar", name: "Shooting stars", match: /\b(shooting|falling) stars?\b/i, note: "A shooting star isn't a star at all. It's a speck of space dust or rock burning up as it hits the air, high above the ground. Most are smaller than a grain of sand." },
  { id: "lever", name: "Levers", match: /\blevers?\b/i, note: "A lever is a bar that turns on a point called the fulcrum. Push on the long end and the short end moves with much more force. Seesaws, crowbars and scissors are all levers." },
  { id: "popbang", name: "Baking soda and vinegar", match: /\bbaking soda\b/i, note: "Baking soda (a base) and vinegar (an acid) react and make carbon dioxide gas. Shut the gas in a bottle and the pressure builds until the cork pops." },
  { id: "compass", name: "Finding east", match: /\bsets in the west\b|\brises in the east\b/i, note: "The Sun rises in the east and sets in the west, because the Earth spins toward the east. At sunset, east is behind you." },
  { id: "tides", name: "Tides", match: /\btides?\b/i, note: "The Moon's gravity pulls the oceans into a bulge, and the Earth turns under it. Most coasts get two high tides and two low tides every day, a little later each day." },
  { id: "cliff", name: "Sea cliffs", match: /\bsea cliffs?\b|\bthe cliffs? (are|is) (always )?falling\b/i, note: "Waves throw sand and stones at the bottom of a cliff and wear it away. Bit by bit the rock above falls in, so sea cliffs creep backwards over the years." },
  // Big ideas: the great thinkers, in plain words
  { id: "laozi", name: "Big idea: Laozi on water", match: /\bLaozi\b/, note: "Laozi was a thinker in ancient China, about 2,500 years ago. He wrote that nothing is softer than water, yet nothing is better at wearing away hard things. Gentle and patient can beat hard and strong." },
];
