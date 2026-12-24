# Update the God Lee page

This branch holds only the files that changed. Do exactly these steps and nothing else. Do not build, edit or commit anything.

1. Artifact: https://claude.ai/artifact/QcX6HY7tui1Bbn6RWqjLCi (title "God Lee", public, owned by this account). Call `get_artifact` and note its live version and its `read` value, then call `list_files`. It should hold 79 or 80 files, `sfx/nothing-left.mp3` and the `vo/` files among them. If the title or owner is different, stop and say so.
2. Make ONE `publish_files` call, in patch mode, with `base_version` = that live version, `shared_live` = the `read` value, `artifact_title` = "God Lee", and no `title`. For each file below, `as` is the path shown and `path` is the absolute path of `game/` in this checkout plus that path. `remove` is the list further down. Never pass `mode: "replace"`: the voices and one sound are only on the page, not here.
3. Call `list_files` again. Every file under "Send" must be there, none under "Remove", and `sfx/nothing-left.mp3`, `vo/index.json`, `vo/packs.json` and 21 `vo/pack-*.mp3` must still be there.
4. Say whether it worked, with the new version. If a call is refused, stop and show the exact message.

## Send
- index.html
- assets/BitmapFont-CkxSvOL1.js
- assets/CanvasRenderer-C7t3j8-G.js
- assets/RenderTargetSystem-C_GzWk9n.js
- assets/WebGLRenderer-aRDDq39o.js
- assets/WebGPURenderer-Dyw3d1tR.js
- assets/browserAll-BhHXmyBd.js
- assets/getTexelRangeRects-C_QZZQfy.js
- assets/index-DBhVl5JX.js
- assets/webworkerAll-CKOiuQaf.js
- packs/index-02d42704.json
- packs/land-gw-old-0-8bc8ebfd.json
- packs/land-gw-old-1-3540a9b6.json
- packs/land-gw-old-2-cd69b139.json
- packs/start-0-860dbd1f.json

## Remove
- assets/BitmapFont-DD77O51o.js
- assets/CanvasRenderer-J5OMaaAr.js
- assets/RenderTargetSystem-BGYWqEkJ.js
- assets/WebGLRenderer-DOg96Fdw.js
- assets/WebGPURenderer-BMojdeao.js
- assets/browserAll-xddvD3P-.js
- assets/getTexelRangeRects-B9UGhiFb.js
- assets/index-Cr7ouApI.js
- assets/webworkerAll-L10Eny2E.js
- packs/index-acce9916.json
- packs/land-gw-old-0-c8116da3.json
- packs/land-gw-old-1-42220e1e.json
- packs/land-gw-old-2-b13c43db.json
- packs/land-gw-old-3-69e2899f.json
- packs/start-0-8bc1c12d.json
