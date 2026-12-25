// After a build (vite, then tools/voice/pack.mjs): packs the build's pictures and JSON into a few files, because a
// published page may only hold so many. The game reads them back through src/core/files.ts, which finds the index
// through <meta name="packs"> in index.html. Source files in public-godlee are never touched.
//   node tools/pack.mjs             packs dist-godlee, then checks it
//   node tools/pack.mjs --check     only checks: every source file is in the build or its pack, byte for byte, and the
//                                   build has at most MAX_FILES files
//   DIST=<folder> SRC=<folder>      another build, or another public folder
//   PACK_TEXT=1                     packs as base64 in .json, in case the publisher won't take .bin files (a third bigger)
// Packs are grouped by when they are needed: each land's places and rooms together (lands are worked out from the
// story's open doors, as tests/unit/travel.test.ts does), and people, battle figures and portraits by themselves.
import { createHash } from "node:crypto";
import { mkdirSync, readFileSync, readdirSync, rmSync, rmdirSync, statSync, writeFileSync, existsSync } from "node:fs";
import { dirname, join, relative, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = fileURLToPath(new URL("..", import.meta.url));
export const TARGET = 4 * 1024 * 1024, MAX_PACK = 8 * 1024 * 1024, MAX_FILES = 400, SMALL = 1024 * 1024;
const walk = (dir) => readdirSync(dir, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(join(dir, e.name)) : [join(dir, e.name)]));
const list = (dir) => walk(dir).map((f) => relative(dir, f).split(sep).join("/")).sort();
/** Voices have packs of their own, sound effects may not be published, and code stays as Vite wrote it. */
const packable = (f) => /\.(webp|jpg|png|json)$/.test(f) && !/^(vo|sfx|assets|packs)\//.test(f) && f.includes("/");

/** A file as it goes into a pack: the big list of painted places loses the spaces that make it readable (the page may hold only 256 MiB). */
const packed = (f) => (f.endsWith("painted/index.json") ? Buffer.from(JSON.stringify(JSON.parse(readFileSync(f, "utf8")))) : readFileSync(f));

/** map -> a name for its land: every map joined to it by a door or edge that isn't shut by the story's stage. */
export function lands(story, maps) {
  const up = new Map(); const top = (m) => { while (up.has(m) && up.get(m) !== m) m = up.get(m); return m; };
  const ways = (steps) => (Array.isArray(steps) ? steps : []).flatMap((s) => (s.goto?.map ? [s.goto.map] : []));
  for (const w of [...(story.steps ?? []), ...(story.zones ?? [])]) {
    if (w.when?.stage || w.when?.stagePrefix) continue;
    for (const to of ways(w.do)) { const a = top(w.map), b = top(to); if (a !== b) up.set(a, b); }
  }
  return Object.fromEntries(maps.map((m) => [m, top(m).replace(/^gl-/, "")]));
}

/** file -> group */
function grouper(dist) {
  const read = (f, or) => (existsSync(f) ? JSON.parse(readFileSync(f, "utf8")) : or);
  const places = read(join(dist, "painted/index.json"), {}), story = read(join(ROOT, "data/godlee/story.json"), {});
  const land = lands(story, Object.keys(places).filter((m) => m !== "_people")), dirs = {};
  for (const [m, d] of Object.entries(places)) if (m !== "_people") dirs[d.dir.replace(/\/$/, "")] ??= land[m];
  return (f) => {
    const [a, b, c] = f.split("/");
    if (b === "index.json" || b === "title.webp") return "start";
    if (a !== "painted") return a;
    if (b === "people") return "people";
    return c && dirs[b] ? `land-${dirs[b]}` : "places";
  };
}

export function pack(dist, text = !!process.env.PACK_TEXT) {
  const html = join(dist, "index.html"), page = readFileSync(html, "utf8");
  if (page.includes('name="packs"')) throw new Error(`${dist} is already packed: build it again first`);
  const group = grouper(dist), groups = {}, size = (f) => statSync(join(dist, f)).size;
  for (const f of list(dist).filter(packable)) (groups[group(f)] ??= []).push(f);
  const total = (fs) => fs.reduce((n, f) => n + size(f), 0);
  for (const g of Object.keys(groups)) if (g.startsWith("land-") && total(groups[g]) < SMALL) { (groups.places ??= []).push(...groups[g]); delete groups[g]; } // no pack for one little place
  const index = { packs: [], files: {} };
  mkdirSync(join(dist, "packs"));
  const name = (stem, ext, data) => `packs/${stem}-${createHash("sha256").update(data).digest("hex").slice(0, 8)}.${ext}`; // a new name for new bytes, so an old index never meets a new pack
  for (const [g, fs] of Object.entries(groups).sort()) {
    let parts = [], at = 0, n = 0;
    const flush = () => {
      if (!parts.length) return;
      const all = Buffer.concat(parts), data = text ? Buffer.from(JSON.stringify(all.toString("base64"))) : all, file = name(`${g}-${n++}`, text ? "json" : "bin", data);
      writeFileSync(join(dist, file), data); index.packs.push(file); parts = []; at = 0;
    };
    // one place's files stay together: a pack ends between folders, unless one folder is bigger than a whole pack
    const byDir = {}; for (const f of fs.sort()) (byDir[dirname(f)] ??= []).push(f);
    for (const d of Object.values(byDir)) {
      if (at + total(d) > TARGET) flush();
      for (const f of d) {
        const b = packed(join(dist, f)); if (at && at + b.length > TARGET) flush();
        index.files[f] = [index.packs.length, at, b.length]; parts.push(b); at += b.length;
      }
    }
    flush();
  }
  const data = JSON.stringify(index), file = name("index", "json", data);
  writeFileSync(join(dist, file), data);
  writeFileSync(html, page.replace("</head>", `  <meta name="packs" content="${file}">\n</head>`));
  if (!readFileSync(html, "utf8").includes(file)) throw new Error("index.html has no </head> to name the pack index in");
  for (const f of Object.keys(index.files)) { rmSync(join(dist, f)); for (let d = dirname(f); d !== "."; d = dirname(d)) if (readdirSync(join(dist, d)).length) break; else rmdirSync(join(dist, d)); }
  return index;
}

/** What is wrong with a packed build (nothing, if it is right). `src` is the public folder it was built from. */
export function check(dist, src) {
  const bad = [], built = list(dist), at = readFileSync(join(dist, "index.html"), "utf8").match(/name="packs" content="([^"]+)"/)?.[1];
  if (built.length > MAX_FILES) bad.push(`the build has ${built.length} files (at most ${MAX_FILES})`);
  // The host won't let anybody open the page without signing in while one file holds media it can't review (vite.config.ts).
  for (const f of built.filter((f) => /\.(js|css|html)$/.test(f))) for (const m of readFileSync(join(dist, f), "utf8").matchAll(/data:(image|video|audio|font|application)\/[\w.+-]+/g))
    if (!/^data:image\/(png|jpeg|gif|webp)$/.test(m[0])) bad.push(`${f} holds ${m[0]}, which the host can't review for public sharing`);
  if (!at) return [...bad, "the build isn't packed"];
  const index = JSON.parse(readFileSync(join(dist, at), "utf8"));
  const packs = index.packs.map((p) => { const b = readFileSync(join(dist, p)); if (b.length > MAX_PACK) bad.push(`${p} is ${(b.length / 1e6).toFixed(1)} MB`); return p.endsWith(".json") ? Buffer.from(JSON.parse(b), "base64") : b; });
  for (const f of list(src).filter(packable)) {
    const e = index.files[f]; if (!e) { bad.push(`${f} is in no pack`); continue; }
    if (!packs[e[0]]?.subarray(e[1], e[1] + e[2]).equals(packed(join(src, f)))) bad.push(`${f} is not the same in its pack`);
  }
  for (const f of built.filter(packable)) bad.push(`${f} was left loose`);
  return bad;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const dist = resolve(process.env.DIST ?? join(ROOT, "dist-godlee")), src = resolve(process.env.SRC ?? join(ROOT, "public-godlee"));
  const before = list(dist).length;
  if (!process.argv.includes("--check")) {
    const index = pack(dist);
    for (const [i, p] of index.packs.entries()) console.log(`${(statSync(join(dist, p)).size / 1e6).toFixed(2).padStart(6)} MB ${String(Object.values(index.files).filter((f) => f[0] === i).length).padStart(4)} files  ${p}`);
  }
  const bad = check(dist, src), files = list(dist);
  console.log(`${before} files before, ${files.length} now, ${(files.reduce((n, f) => n + statSync(join(dist, f)).size, 0) / 1e6).toFixed(1)} MB (${files.filter((f) => f.endsWith(".map")).length} are source maps, not published)`);
  if (bad.length) { console.error(`FAIL: ${bad.length} faults\n` + bad.slice(0, 20).join("\n")); process.exitCode = 1; }
}
