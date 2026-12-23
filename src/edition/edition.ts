// Which game this build is. The same engine plays two stories:
//   "lull"   The Lull (default build: npm run build)
//   "godlee" God Lee, a brighter story for Lee (npm run build:godlee; own public folder public-godlee/)
// Inside the engine the hero keeps the id "rhea" and the bonded partner the id "ash", so every system written for
// The Lull works unchanged; this file gives them their God Lee names and looks, and swaps Lull words in the UI.
export type Edition = "lull" | "godlee";
export const EDITION: Edition = (import.meta.env?.VITE_EDITION === "godlee" ? "godlee" : "lull");
export const GODLEE = EDITION === "godlee";

/** The hero's and the bonded partner's names as the player sees them. */
export const HERO = GODLEE ? "Lee" : "Rhea";
export const PARTNER = GODLEE ? "Charlee" : "Ash";
export const TITLE = GODLEE ? "God Lee" : "The Lull";

/** Lull words still written into the engine's UI, and what God Lee calls them. Whole words, longest first. */
const SWAPS: [RegExp, string][] = GODLEE ? [
  [/\bRhea sings the foal song\b/g, "Lee whistles for Charlee"], [/\bRhea hums a phrase of the foal song\b/g, "Lee whistles a little tune"], [/\bhum them back\b/g, "whistle them back"],
  [/\bthe drover's pace\b/g, "a steady pace"], [/\bthe drover's band\b/g, "the steady band"], [/\bbefore the whole post\b/g, "in front of everyone"], [/\bbelow the bathhouse\b/g, "below the lighthouse"],
  [/\bfor hard bones and long marches\b/g, "for strong bones and long walks"], [/\bwhat an army can spare; wiry and wary\b/g, "small meals; light and careful"], [/\branging ahead of the column\b/g, "exploring ahead of everyone"], [/\blying beside the hurt in the infirmary\b/g, "keeping poorly friends company"], // the pens' hints
  [/\bkind of kith\b/g, "kind of critter"], [/\bthe kith are\b/g, "the critters are"], [/\bThe kith are\b/g, "The critters are"], [/\bwhich kith\b/g, "which critter"], [/\byearlings\b/g, "youngsters"], [/\byearling\b/g, "youngster"], [/\bYearling\b/g, "Youngster"],
  [/\bthe foal song\b/g, "Lee's whistle"], [/\bfoal song\b/g, "whistle"], [/\bFoal song\b/g, "Whistle"],
  [/\bRhea's\b/g, "Lee's"], [/\bRhea\b/g, "Lee"],
  [/\bAsh's\b/g, "Charlee's"], [/\bAsh\b(?! Fields)/g, "Charlee"],
  [/\bthe Thornwick\b/g, "the lighthouse"], [/\bThornwick's\b/g, "the Lighthouse's"], [/\bThornwick\b/g, "the Lighthouse"],
  [/\bBrannoc's\b/g, "Brakk's"], [/\bBrannoc\b/g, "Brakk"], [/\bthe kith\b/g, "the critter"], [/\bThe kith\b/g, "The critter"],
  [/\bOstrel\b/g, "Haloria"],
  [/\bfoals\b/g, "babies"], [/\bA foal\b/g, "A baby"], [/\bfoal\b/g, "baby"],
  [/\ba kith\b/g, "a critter"], [/\bA kith\b/g, "A critter"], [/\bkith's\b/g, "critter's"],
  [/\bkith\b/g, "critters"], [/\bKith\b/g, "Critters"],
  [/\bShe always goes\b/g, "He always goes"], [/\bwith her\b/g, "with him"], [/\bat her side\b/g, "at his side"],
  [/\bwhile she's\b/g, "while he's"], [/\bshe first\b/g, "he first"],
  [/^Notes$/, "Lee's field notes"],
  [/\bSing\b/g, "Whistle"], [/\bsing\b/g, "whistle"],
] : [];

/** God Lee's words for a piece of engine UI text (unchanged in The Lull). */
export function skin(s: string): string {
  if (!SWAPS.length || !s) return s;
  for (const [re, to] of SWAPS) s = s.replace(re, to);
  return s;
}
