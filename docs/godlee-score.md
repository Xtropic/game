# God Lee's score

Every track is synthesised live in `src/audio/music.ts` (Web Audio, no files). God Lee's own cues are the tracks whose
names start `gl-`. They all grow out of two motifs, so the score sounds like one piece.

## The two motifs

- **Lee's theme** (G major, four bars). Up a bright triad (G–B–D), a skip back down, then a cheeky "Bap ba-NAP!" ending:
  a leap up to the top G, a breath, and the G again. The second two bars answer the first and walk home to G.
- **The Grey** (the Grey Armada, Umbrax and the Gloam). Lee's rising triad turned upside down into a falling minor one
  (D–B♭–G), then a semitone sag (A♭–G) that wobbles and sinks, like colour draining out of the world.

## The cues

| Mood a script asks for | Track | What it is |
|---|---|---|
| `home` | gl-home | Puddlebrook and the lighthouse. Lee's theme slow and small on bells over warm G chords, then a rocking pluck. |
| `lull` | gl-lullaby | Night and rest. The theme very slow and a little unsteady, like someone humming it half asleep. |
| `wonder` | gl-wonder | Discovery. Sparkling arpeggios over G and A, and the theme on flute with its C sharpened (lydian), full of awe. |
| `funny` | gl-funny | Silly moments. Oom-pah bounce, the theme hopped out staccato, with a wonky flat note on its "NAP!". |
| `heroic` (and `hope`) | gl-heroic | Lee steps up. The theme bold on flute, doubled by bells the second time, over driving plucks and drums. |
| `triumph` | gl-triumph | Victory. The theme lifted into D major as a fanfare, bells on top, drums on every beat. |
| `tender` | gl-tender | Warm family and friend moments. The theme slow and soft on bells over G, E minor, C and G. |
| `sad` (and `grief`) | gl-sad | Sorry, loss, a broken friendship. The theme in G minor, low and slow, with gaps; no drums or clashes, and each round ends on a warm major chord so it never frightens. |
| `tension` | gl-tension | Danger near. A ticking pulse; the Grey motif creeps in high while the head of Lee's theme can't finish. |
| `menace` (and `dread`) | gl-menace | The Grey arrives. Drones a semitone apart, a slow heartbeat, the Grey motif sinking low. |
| `mystery` | gl-mystery | Puzzles and secrets. Plinks round E minor and C augmented; the theme's first bar ends a semitone too high, like a question. |
| fights (`battle`, `skirmish`) | gl-battle | The Grey motif as a driving bass riff in D; Lee's theme answers on flute in D dorian. |
| the open road (`road`) | gl-road | Walking somewhere new. Two steady feet in the bass, a strummed offbeat, the theme whistled high. |
| games, races, fairs (`town`) | gl-fair | A barrel organ: oom-pah-pah, and the theme spinning round as a quick waltz. |
| practice (`drill`) | gl-drill | Pillow fights, sparring, the scarecrow drill. A small eager march that keeps having another go at the theme. |
| duels (`duel`) | gl-duel | Two people circling: the Grey has two bars, Lee answers with two of his own. |
| the camp (`camp`) | gl-camp | The night before the Spire: a fire, a low guitar picking out the theme, a held breath. |
| boss fights (`boss`) | gl-boss | The Grey motif huge and low, a clashing pad, metal on the off-beat, and Lee's theme in minor fighting through on top. |


## Places

In the God Lee build each land's maps play its own theme (`placeTheme` in music.ts). Indoors, a land's houses play the
same theme softly (the `-soft` version, at about half the volume). A scene's mood, or a stage's feeling, still wins;
a stage's everyday place music (`town`, `road`...) gives way to the land's theme.

| Place | Track | What it is |
|---|---|---|
| Puddlebrook (square, harbour, Brookside) | gl-puddlebrook | Cosy seaside village. A lilting squeezebox pluck, Lee's theme on flute, gulls and sea wind. |
| Cloudspire (town, terraces, kite meadow, arena; Nan's tea shop softly) | gl-cloudspire | Tea terraces above the clouds. An open-fifth drone, the theme in a five-note scale, slow plucked strings, high chimes. |
| The lighthouse (lamp room softly) | gl-lighthouse | Home base, steady and warm. A slow pulse like the turning beam, the theme on bells, a low toll. |
| Greyford (village, orchards) | gl-greyford-grey, then gl-greyford | Drained: hollow fifths, the theme in minor with notes missing, the Grey underneath. Once the needle is broken (`glNeedle`): rising plucks and the theme blooming on flute. |
| Clanghammer (town, Lower Works) | gl-clanghammer | Cliff mill town. Clank, clank, clank-clank on metal, a pumping bass, steam, the theme hammered out low in minor. |
| Tidewhistle (village, mangroves; bell tower softly) | gl-tidewhistle | Stilt village. Rocking wave bass, the great tide bell every two bars, the theme on flute. |
| Emberglen (valley, black sand) | gl-emberglen | Hot springs and two clans. One clan calls a bar of the theme low on flute, the other answers high; crackling ground. |
| Sunmarch (town, garden) | gl-sunmarch | Desert caravan. A camel-gait drum, a drone, quick hammered-string repeats, the theme in Hijaz with a little turn. |
| The Rainbow Kettle (five sunny maps) | gl-kettle | A burbling walk up the mountain: skipping bass, bubbles popping up a chord, the theme on bells, then flute, and a kettle's whistle. |
| The Kettle's Heart (inside the mountain) | gl-kettle-heart | The same, slow and glowing, over a deep warm hum. |
| The House of a Thousand Mornings | gl-mornings | Light from mirror to mirror: hammered strings chasing up a scale, small bells, and the theme coming in like the sun. |
| Frostmoor (camp, ice gorge; frozen lake softly) | gl-frostmoor | The steppe. A throat-singing drone with overtones whistling above it, a galloping drum, an eagle's cry. |
| The Glitterway (all six maps) | gl-glitterway | A skating waltz in sunshine: swinging bass, sleigh ticks, glassy bells sliding up and down, Lee's theme gliding over the top. |
| The Gloam (plain, keep, grey wall, Spire top; Hall of Doors softly) | gl-gloam | The Grey motif at its strongest, in octaves over semitone drones; once in a long while one far bell plays the head of Lee's theme. |
| Captain Ami's ship | gl-ami | Her shanty (below). |
| Grandad and Granny's cottage | gl-grans | Their theme (below). |
| Lee's house | gl-family | The family theme (below). |
| The cliff path, the ferry, the sky trail, the eastern road | gl-road | Above. |
| Hidden realms (Skyreef, the Sunken Library, Underroot) | gl-hidden | A slow music box: the theme as a waltz on far bells. All three share it, so finding one feels like finding the others. |
| The quarry | gl-mystery | Above. |
| The camp under the Spire | gl-camp | Above. |
| The shed | gl-home | Above. |
| The spring cave, the qanat | their land's theme, softly | Emberglen and Sunmarch, underground. |

A land's cities and towns (data/godlee/cities) play that land's theme in their districts and the soft version in their
rooms, so Clanghammer city sounds like Clanghammer. Higglebridge is in Puddlebrook's land.

The adventure places (data/godlee/adventures; each file can name its own tune and one for any map, see `cityTheme`):

| Place | Track | What it is |
|---|---|---|
| The Gurgles (sea caves; the shore keeps Puddlebrook's) | gl-gurgle | Glug, glug: a bass that swallows, bubbles rising in pairs, the theme plonked out low. |
| The Humdrums (hollow mountain) | gl-humdrum | It hums: one long breathing low note, the theme hummed, and its echo coming back. |
| The Muddlewood (whispering forest) | gl-muddle | The wood moves the paths about, and the bars of the theme with them. |
| The Rainbow Kettle, the Glitterway, the House of a Thousand Mornings | their own | In the table above. |
| The Hurtlestone Mine | gl-hurtle | Clickety-clack over a gap in the rails: skipping bass and offbeat plucks, the theme in a minor key on flute. |
| The Groaning Countess (tilting wreck) | gl-countess | A sea waltz leaning one way and then the other, with a knock, knock... knock at the end of each verse. |

Every God Lee map now has a theme from this score; tests/unit/score.test.ts fails if a new one doesn't.

## People

Scene moods named after a person play their theme at that person's big moments.

| Mood | Track | What it is | Cued at |
|---|---|---|---|
| `lee` (and `heroic`, `hope`) | gl-heroic | Lee's own theme, bold. | brave choices, the Clash, the council |
| `charlee` | gl-charlee | Bouncy and waggy: a bouncing bass, a two-note tail-wag, the theme's head hopping on bells. | `toLonely` (Charlee sets off to find Lee), `roadStart` (on Lee's scent) |
| `jude` | gl-jude | A posh little lord's pompous mini-march: snare ticks, a stately bass, the theme in C major, short and grand, with a fussy trill. | `jude`, `judeCam`, `judeWhy`, `bsJude` |
| `nan` | gl-nan | Warm and wise: the theme low and unhurried on flute, a kettle's soft bell. | `nanMeet`, `council10`, Nan's Stoic words in `spark` |
| `ami` | gl-ami | Captain Ami's jaunty sea shanty: squeezebox chords, heave-ho bass, the theme in G dorian. | `fog` (her first arrival), `toTidewhistle`, `voyage`; her ship's map |
| `kade` | gl-kade | Lee's new friend: a friendly, easy-going tune on bells. Nothing in it may hint at what comes later. | `kade` |
| `kadesad` | gl-kade-low | Kade alone: his bells slow and low, only the falling half of the tune. Only for after the player knows. | `kadeEyes` |
| `family` | gl-family | Daddy and Orla: the theme sung in two parts a third apart over a rocking accompaniment. | `mum`, `ferryDad`, `homeVisit`, `homeLeave`, `orlaVisit`, `orlaWall`; Lee's house |
| `grans` | gl-grans | Grandad and Granny: an old-time stride, the theme on a slightly out-of-tune bell. | `bsGrandad`, `bsGranny`; their cottage |

## Enemies

Ominous but never frightening (no sudden loud hits, nothing shrieking). Each is used when the enemy appears in a scene
and as the music of the fights they lead (`foeTheme` in music.ts; battle ids from data/battle/gl-*.json and the army
battles in tools/godlee/armies.py).

| Mood | Track | What it is | Fights |
|---|---|---|---|
| `umbrax` | gl-umbrax | The great Grey, deepest and coldest: the Grey motif slow and very low, a hollow tritone pad, a cold high bell, and far off the head of Lee's theme in minor (he loved his mum once). Scenes: `umbrax`, `umbraxLast`. | gl-umbrax, gl-umbrax-k play **gl-boss**: the Grey motif huge and low, Lee's theme in minor fighting through. |
| `skarra` | gl-skarra | Commander Skarra, a marching menace: snare on every step, a heavy left-right bass, the Grey motif clipped short like a barked order. Scenes: `skarra`, `stair`, `bridge9`. | gl-skarra, gl-skarra-chase, gl-skarra9 |
| `armada` | gl-armada | The Grey Armada: war drums under the Grey motif on low brass-like pads. Scenes: `greyShip`, `raid`, `passPrep`, `lhRaid`, `bell`, `vent`, `qanat`, `gorge`. | gl-armada, gl-lhraid, gl-flood, the needle and sergeant fights (gl-greyford, gl-bell, gl-vent, gl-qanat, gl-gorge), the slab guardian (gl-wall, gl-wallc), and the army battles gl-headland, gl-pass, gl-defend, gl-assault |
| `warden` | gl-warden | The Spire's warden, the last battle: the Grey motif in octaves with metal, and Lee's theme in major breaking through as every land fights together. | the army battle gl-spire |
| `scouts` | gl-scouts | Grey scouts and Gloam guards, small and skulking: tiptoe plucks on the Grey motif, quiet ticks. Scenes: `patrol`, the alarm in `cages`. | gl-scouts, gl-road8, gl-road8c, gl-cages, gl-cages-k |
| `bandits` | gl-bandits | Bandits and wild critters: a cheeky scrap, not scary, the Grey motif's shape in a bright bouncing minor. | gl-gulls, gl-crabs, gl-thornpups, gl-steamwings, gl-dunebeetles, gl-raiders, every gl-wild-* and gl-quest-* fight and adventure critters |
| (fights only) | gl-guardian | An adventure's guardian: enormous, grumpy, not wicked. The theme stomped out in minor by something with very big feet. | the big creature at the end of each adventure place |

Practice fights (sparring, the pillow fight, Pinchy the crab, the scarecrow drill) play gl-drill. Other God Lee fights (the
Grand Clash, Brakk) play gl-battle; duels play gl-duel.

In the God Lee build every one of the Lull's mood, place and fight names (`tender`, `town`, `road`, `caves`, `duel`...)
plays a God Lee track instead (`resolveTrack` in music.ts). The Lull keeps its own music.

## How it changes from moment to moment

- **Map, talk, fight and back.** Tracks fade into each other over about two seconds. A place's theme remembers where it
  had got to and carries on from the start of that phrase; moods and fights always begin at their beginning.
- **Through a door.** Indoors is the same tune, quieter; it doesn't stop or start again.
- **The end of a fight.** Winning is Lee's "Bap ba-NAP!" in under two seconds; losing is three notes sinking home, gently.
  The place's own theme comes back while the result is on the screen.
- **Voices.** The music drops about 8 decibels (dB) under a recorded voice and comes back a second or so after it stops,
  so it doesn't pump between one line and the next.
- **The recruit fanfare** (`sfx.join`, about six seconds, the theme's opening in D) is only for someone joining, a pact
  sealed and the very best training results. Everything smaller has a smaller sound.

## Loudness

Measured with `node tests/e2e/sound.mjs`, which renders every track and effect in a real browser and fails if one is out of
line. LUFS is the broadcast measure of loudness; nearer 0 is louder. Recorded voices sit at about -18.

| What | Loudness |
|---|---|
| Places, people and moods | -28.5 to -23.5, most near -26 |
| Fights, and the bold moods (heroic, triumph) | -26 to -20.5 |
| Indoors (`-soft`) | -34 to -28 |
| Effects heard all the time (feet, menus, next line, doors) | well under the music |
| Rewards and endings | about as loud as a fight, never louder than the voices |

## Small sounds

`step` (feet, by what's underfoot), `bump` (moving in a menu or a choice, or can't), `choose`, `next`, `door`, `pickup` (something found
or paid), `quest` (a goal done, a new idea), `level`, `hit`, `swing`, `miss`, `good`, `heal`, `win`, `lose`, `join`. A line of
news on the screen picks its own through `newsSound` in music.ts.

Every menu answers a press: `menuSound` in music.ts makes a small tok for moving or going back and a bell for choosing,
unless the menu made a sound of its own, so a new menu only has to be named in `panelUp` (exploreScene.ts) or `menuUp` (main.ts).

Big moments have one of their own, asked for by name with `sfx("...")` in a script: `star` (the falling star lands), `whoosh`
(the Launcher, a geyser), `crack` (a grey needle breaks), `bong` (the great bell), `gong` (Daddy's slap), `kettle` (Nan's), `clear`
(the Starwing's note). Long comic clips fade when someone speaks or the scene's music changes.

## How cues work

A script's `mood("x")` step (tools/godlee/part1.py) changes the music until the scene ends; a later `mood()` in the same
scene changes it again when the feeling changes, and `mood("")` hands back to the stage's music. `moods.scenes` in
part1.py's story dict gives a whole scene a mood when it is run. Serious scenes (the rifts, amends, broken alliances,
the ending lines for lands Lee lost) only use `tension`, `sad` and `tender`, never `funny`.

Scenes left on the place's music on purpose: the notice board (`hqNews`), the spymaster's board (`hqSpy`), the ledger
help (`hqWorks`), short four-line room chats, and recruits' join lines (the join fanfare plays there).

## Cue sheet (script → moods in order)

Branches are flattened: where a choice or a condition picks one of two paths, both paths' moods are listed in order
(for example a rift is `tension`, then `tender` if Lee makes peace or `sad` if he doesn't).

The cities, towns and adventure places set their moods in their own content files (tools/godlee/city_*.py and adv_*.py);
they are not listed here.

### part1.py

- `opening`: tender
- `tanks`: funny
- `mum`: family
- `dad`: funny
- `jude`: jude
- `mayor`: funny
- `fisher`: mystery
- `pottle`: funny
- `contest`: hope → jude → sad (if Lee shouts) → heroic
- `pathFight`: skirmish
- `quarryEnter`: mystery
- `star`: wonder → tender
- `bed`: home
- `morning`: home
- `crumbJob`: funny
- `flourCart`: funny → mystery
- `moJob`: funny
- `greyShip`: armada
- `skarra`: skarra
- `afterBurst`: dread
- `wakeAfter`: tender
- `findPottle`: funny
- `findScarecrow`: funny
- `findFossil`: wonder

### part2.py

- `toFerry`: road → tender
- `ferryDad`: family
- `lift`: tension → tender
- `nanMeet`: nan
- `nan`: home
- `choreSweep`: funny
- `chorePour`: mystery
- `choreLeaves`: mystery
- `choreRealise`: wonder
- `wren`: wonder
- `kade`: kade
- `race`: heroic → triumph
- `glide`: wonder
- `night2`: tender
- `judeCam`: jude
- `clash`: hope
- `backstage`: tender
- `raid`: armada
- `nanShield`: tension
- `spark`: sad → nan → wonder
- `part2End`: tender
- `wildTrail`: funny

### part3.py

- `toLighthouse`: wonder

### tutorials.py

- `lamp`: wonder → triumph

### part3.py

- `islandMaker`: mystery → wonder
- `mapRoom`: mystery
- `nanLH`: home
- `homeVisit`: family
- `homeLeave`: family
- `mayorHerald`: funny
- `greyArrive`: tension → dread
- `greyNeedle`: menace → wonder → tension
- `hettyMum`: sad
- `hetty`: tender → wonder
- `toClang`: tension
- `engine`: mystery
- `fetchWater`: heroic
- `engineGo`: mystery → triumph → menace

### tutorials.py

- `passPrep`: armada

### part3.py

- `passWon`: triumph
- `fog`: ami → mystery
- `brakkLH`: hope
- `council`: hope

### part4.py

- `toTidewhistle`: ami
- `voyage`: ami → mystery
- `arriveTW`: tension
- `floatHouse`: mystery → triumph
- `tideClock`: mystery
- `clatterHunt`: mystery → funny → mystery → funny
- `bell`: armada
- `bellFreed`: triumph
- `springTide`: tension → heroic
- `crewSaved`: tender → sad
- `tideAfter`: tender

### part5.py

- `toEmberglen`: home → wonder
- `reservoir`: mystery → wonder
- `tansy`: funny → mystery
- `callDebate`: funny
- `brakkRival`: tension
- `brakkFriend`: tender
- `socratic`: hope
- `vent`: armada → heroic
- `ventWon`: triumph
- `feast`: tender → funny → tender
- `page`: mystery → sad
- `homeAgain`: sad

### part6.py

- `toSunmarch`: home → mystery
- `still`: mystery → funny
- `caravan`: tension
- `qanat`: armada
- `qanatWon`: triumph
- `azarGo`: wonder
- `crossing`: wonder
- `passFoot`: triumph
- `toFrostmoor`: mystery
- `oyun`: tender
- `gerDoors`: mystery
- `gorge`: armada
- `bridge`: tension → dread → tender
- `kadeHurt`: sad
- `frostEnd`: triumph → sad → tender
- `wildDunes`: funny → wonder

### part7.py

- `toVisit`: funny
- `judeWhy`: jude
- `dadVisit`: funny
- `orlaVisit`: family
- `lhRaid`: home → armada
- `pram`: tension → heroic
- `afterRaid`: tender
- `stair`: skarra
- `greyLighthouse`: menace → tender

### part8.py

- `toLonely`: charlee → tender
- `roadStart`: charlee
- `patrol`: scouts
- `kadeEyes`: kadesad
- `mound`: mystery
- `underroot`: wonder
- `toWall`: dread
- `guardian`: tension
- `crack`: triumph

### part9.py

- `toGloam`: dread
- `lastDoor`: mystery
- `cages`: tender → scouts
- `bridge9`: skarra → tender
- `toKeep`: tension → heroic
- `umbrax`: umbrax → tender → triumph → tender → heroic

### part10.py

- `toSpire`: hope → sad (for each land that stayed away) → hope
- `omelette`: funny
- `council10`: nan
- `armyWon`: triumph
- `umbraxLast`: umbrax
- `umbraxEnd`: tender
- `lanternNight2`: triumph
- `bertram2`: tender
- `orlaWall`: family
- `hatch`: wonder → funny → wonder → funny

### districts.py

- `hbSalt`: wonder
- `hbPools`: wonder
- `hbArch`: wonder
- `hbMo`: funny
- `hbPottle`: funny
- `bsJude`: jude
- `bsGrandad`: grans
- `bsGranny`: grans
- `bsMill`: wonder
- `bsHeron`: funny
- `bsLog`: wonder
- `findGolf`: funny
- `teMonk`: wonder
- `tePicker`: wonder
- `teYak`: funny
- `teWindow`: wonder
- `kmArcher`: heroic
- `kmKite`: funny
- `orBees`: wonder
- `orFarmer`: wonder
- `lwLock`: wonder
- `lwScrew`: wonder
- `lwFoundry`: wonder
- `mgKai`: wonder
- `mgMud`: funny
- `bbSand`: wonder
- `bbPuffins`: funny
- `gdGardener`: wonder
- `gdIce`: wonder
- `flFish`: wonder
- `flEagle`: funny

### hidden.py

- `cliffEdge`: wonder
- `kiteBuild`: heroic → wonder
- `skyLanding`: wonder
- `haldis`: mystery
- `skyBowline`: heroic
- `moss`: wonder
- `fulmar`: funny
- `clearIce`: mystery
- `sunkBell`: wonder
- `atlas`: mystery

### interiors.py

- `inBakery`: funny
- `inMonkHouse`: funny
- `inGrey3`: tender

### rifts.py

- `riftClang`: tension → tender (peace) or sad (rift)
- `riftEmber`: tension → tender (peace) or sad (rift)
- `riftSun`: tension → tender (peace) or sad (rift)
- `riftCloud`: tension → tender (peace) or sad (rift)
- `amends.clanghammer.1`: sad → tender
- `amends.clanghammer.2`: sad → tender
- `amends.clanghammer.3`: sad → tender
- `amends.emberglen.1`: sad → tender
- `amends.emberglen.2`: sad → tender
- `amends.emberglen.3`: sad → tender
- `amends.sunmarch.1`: sad → tender
- `amends.sunmarch.2`: sad → tender
- `amends.sunmarch.3`: sad → tender
- `amends.cloudspire.1`: sad → tender
- `amends.cloudspire.2`: sad → tender
- `amends.cloudspire.3`: sad → tender
- `riftEnding`: sad for each land still broken, tender for each land mended
