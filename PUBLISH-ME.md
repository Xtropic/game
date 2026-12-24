# Update the God Lee page

This branch holds only the files that changed. Do exactly these steps and nothing else. Do not build, edit or commit anything.

1. Artifact: https://claude.ai/artifact/QcX6HY7tui1Bbn6RWqjLCi (title "God Lee", public, owned by this account). Call `get_artifact` and note its live version and its `read` value, then call `list_files`. It should hold 79 or 80 files, `sfx/nothing-left.mp3` and the `vo/` files among them. If the title or owner is different, stop and say so.
2. Make ONE `publish_files` call, in patch mode, with `base_version` = that live version, `shared_live` = the `read` value, `artifact_title` = "God Lee", and no `title`. For each file below, `as` is the path shown and `path` is the absolute path of `game/` in this checkout plus that path. `remove` is the list further down. Never pass `mode: "replace"`: the voices and one sound are only on the page, not here.
3. Call `list_files` again. Every file under "Send" must be there, none under "Remove", and `sfx/nothing-left.mp3`, `vo/index.json`, `vo/packs.json` and 21 `vo/pack-*.mp3` must still be there.
4. Say whether it worked, with the new version. If a call is refused, stop and show the exact message.

## Send
- index.html
- assets/BitmapFont-DOQL1S-I.js
- assets/CanvasRenderer-DInGsYXp.js
- assets/RenderTargetSystem-DCO8jCvV.js
- assets/WebGLRenderer-D6PuoVIc.js
- assets/WebGPURenderer-Djv3rHC3.js
- assets/browserAll-B1g-g0sI.js
- assets/getTexelRangeRects-DzrtcF6-.js
- assets/index-Db2CA6ON.js
- assets/webworkerAll-DvfAC_N8.js
- packs/battle-0-b72a80a3.json
- packs/index-b5747e99.json
- packs/people-0-40eb9a32.json
- packs/people-1-6d00284c.json
- packs/people-2-301e23cf.json
- packs/start-0-906e64d5.json

## Remove
- assets/BitmapFont-CkxSvOL1.js
- assets/CanvasRenderer-C7t3j8-G.js
- assets/RenderTargetSystem-C_GzWk9n.js
- assets/WebGLRenderer-aRDDq39o.js
- assets/WebGPURenderer-Dyw3d1tR.js
- assets/browserAll-BhHXmyBd.js
- assets/getTexelRangeRects-C_QZZQfy.js
- assets/index-DBhVl5JX.js
- assets/webworkerAll-CKOiuQaf.js
- packs/battle-0-204b1fd8.json
- packs/index-02d42704.json
- packs/people-0-212c3fa1.json
- packs/people-1-a3d4ca7b.json
- packs/people-2-be61866c.json
- packs/start-0-860dbd1f.json
