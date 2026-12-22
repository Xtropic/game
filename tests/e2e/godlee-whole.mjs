// The whole of God Lee in one game, from the first scene to THE END, in a real browser with real keys (npm run
// build:godlee first): the ten parts (godlee.mjs to godlee10.mjs) one after another on one save, with nothing set up in
// between, so a gap between two parts can't hide. After every part Lee leaves the game and comes back.
import { play, whole } from "./lib/godlee.mjs";

whole.on = true;
for (const n of ["", 2, 3, 4, 5, 6, 7, 8, 9, 10]) await import(`./godlee${n}.mjs`);
whole.on = false;

await play("godlee-whole", async (p) => {
  for (const { name, story } of whole.parts) {
    console.log(`---- ${name} ----`);
    await story(p);
    await p.leaveAndReturn();
  }
});
