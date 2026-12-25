// After a build: packs dist/vo/<hash>.mp3 into a few large files, so the published page stays well under the
// artifact's file-count limit. dist/vo/packs.json maps each line's hash to [pack, byte offset, byte length];
// src/audio/voice.ts slices the line back out of its pack. Dev builds (no packs.json) still load one file per line.
import { copyFileSync, readdirSync, readFileSync, writeFileSync, unlinkSync } from "node:fs";
import { join } from "node:path";
import { createHash } from "node:crypto";

const dir = process.env.VO_DIR ? new URL("../../" + process.env.VO_DIR.replace(/\/?$/, "/"), import.meta.url).pathname : new URL("../../dist/vo/", import.meta.url).pathname;
const PACK = 4 * 1024 * 1024;
// in the order the story says them (the narrator's name is ""), so a scene's lines share a pack and the game need only keep a pack or two in memory
const root = new URL("../../data/", import.meta.url), said = new Map();
const hash = (t) => { let h = 0x811c9dc5; for (let i = 0; i < t.length; i++) h = Math.imul(h ^ t.charCodeAt(i), 0x01000193) >>> 0; return h.toString(16).padStart(8, "0"); }; // the same as lineHash in src/audio/voice.ts
const walk = (x) => { if (!x || typeof x !== "object") return; if (typeof x.say === "string" && x.text) { const h = hash(`${x.say}|${x.text.replace(/[“”"]/g, "").replace(/\s+/g, " ").trim()}`); if (!said.has(h)) said.set(h, said.size); } Object.values(x).forEach(walk); };
for (const f of ["godlee/story.json", ...readdirSync(new URL("story/", root)).filter((f) => f.endsWith(".json")).map((f) => "story/" + f)]) walk(JSON.parse(readFileSync(new URL(f, root), "utf8")));
const at = (f) => said.get(f.slice(0, 8)) ?? Infinity;
const files = readdirSync(dir).filter((f) => /^[0-9a-f]{8}\.mp3$/.test(f)).sort((a, b) => (at(a) === at(b) ? (a < b ? -1 : 1) : at(a) - at(b)));
const map = {}; let pack = 0, parts = [], size = 0;
// VO_KEEP=<folder>: the packs already on the live page (and their packs.json) are used again as they are, so an update needn't send the voices; only new lines are packed
const keep = process.env.VO_KEEP;
if (keep) {
  const had = JSON.parse(readFileSync(join(keep, "packs.json"), "utf8")), old = readdirSync(keep).filter((f) => /^pack-.*\.mp3$/.test(f));
  Object.assign(map, had); pack = old.length; for (const f of old) copyFileSync(join(keep, f), join(dir, f));
  for (const f of files.splice(0)) {
    const e = had[f.slice(0, 8)], b = readFileSync(join(dir, f));
    if (e && readFileSync(join(keep, `pack-${e[0]}.mp3`)).subarray(e[1], e[1] + e[2]).equals(b)) unlinkSync(join(dir, f)); else files.push(f), delete map[f.slice(0, 8)];
  }
}
// the name carries a hash of the contents: a browser that kept an older version's pack must not play it against this list
const flush = () => { if (!parts.length) return; const b = Buffer.concat(parts), name = `${pack}-${createHash("sha256").update(b).digest("hex").slice(0, 8)}`; writeFileSync(join(dir, `pack-${name}.mp3`), b); for (const m of Object.values(map)) if (m[0] === pack) m[0] = name; pack++; parts = []; size = 0; };
for (const f of files) {
  const b = readFileSync(join(dir, f));
  if (size + b.length > PACK) flush();
  map[f.slice(0, 8)] = [pack, size, b.length]; parts.push(b); size += b.length;
  unlinkSync(join(dir, f));
}
flush();
writeFileSync(join(dir, "packs.json"), JSON.stringify(map));
console.log(`packed ${files.length} voice lines into ${pack} files, ${files.filter((f) => said.has(f.slice(0, 8))).length} of them in story order`);
