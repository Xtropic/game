// The whole of God Lee in one game, on the hard road (godlee-whole.mjs plays the kind one): Lee breaks with Clanghammer,
// Emberglen and Sunmarch and marches on each, never makes amends, refuses Kade, walks alone, and leaves Umbrax in the grey.
import { whole } from "./lib/godlee.mjs";

whole.hard = true;
await import("./godlee-whole.mjs");
