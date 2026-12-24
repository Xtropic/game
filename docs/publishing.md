# Publishing God Lee: packed files

`npm run build:godlee` ends by packing the pictures and JSON into `dist-godlee/packs/` (`tools/pack.mjs`), so the page stays far
under the artifact's file limit. The build fails if it has more than 400 files, or if any picture isn't in a pack.
`node tools/pack.mjs --check` checks a build again.

- **Adding pictures or JSON:** nothing changes. Put them in `public-godlee` as before.
- **Code that loads something:** PixiJS's `Assets.load` works as it is. For `fetch` and `new Image`, import `fetch` and `Image`
  from `src/core/files.ts`; a unit test says so if you forget.

## Each publish
1. Send every file in `dist-godlee` except `*.map`. (`sfx/nothing-left.mp3` goes too, since 24 December 2026, but never into git.)
2. In the same call, remove every file the artifact has that the build doesn't. The first packed publish removes all the loose
   files in `painted/`, `battle/`, `portraits/`, `map/` and `critters/`; later ones remove the old `packs/*` and `assets/*.js`,
   whose names change with their contents. `handover/artdiff.py` lists only old `assets/*.js`, so it isn't enough by itself.
3. Two limits are on record: 512 files (the handover notes) and 256 files and 64 MiB in one call (the publishing tool this
   account has). A packed build fits both by count. If it is over 64 MiB, send the voices in a call of their own first.

## If the publisher won't take `.bin` files
Nobody has published one yet. Build with `PACK_TEXT=1 npm run build:godlee`: the packs are then `.json` (a third bigger), a type
the live page already uses, and the game reads both. After publishing, open the link signed out: a file the host can't review
stops people outside the organisation opening the page at all, and gives no error when publishing.

## Carrying a game to a phone
On an Xbox, Menu > Save > "Continue on a phone" shows the save as one or more square codes. On a phone, "Bring my Xbox game" (title
screen, or Menu > Save) photographs them and starts that game. It goes one way only, and needs nothing from the host: no page
permission, no storage outside the browser. The code is in `src/core/handover.ts` and `src/ui/handoverScene.ts`;
`tests/e2e/handover.mjs` plays it with imitation photos. It adds two libraries to the page, `jsqr` and `qrcode-generator`.

`npm install` removes Playwright, which isn't in `package.json`. Put it back with `npm install --no-save playwright@1.66.1`.
