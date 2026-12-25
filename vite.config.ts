import { readFileSync } from "node:fs";
import { defineConfig } from "vite";

// `vite build` makes The Lull; `vite build --mode godlee` makes God Lee from the same engine, with its own
// public folder (portraits, battle paintings, voices) and its own output folder.

// The host reviews every file before a page can be opened without signing in, and refuses one that holds media it can't check.
// PixiJS carries a tiny AVIF picture and a tiny video, only to ask the browser whether it can show them, and an SVG loader. God Lee
// uses none of the three (its pictures are WebP, PNG and JPEG), so the build leaves them out. tools/pack.mjs checks that they're gone.
const UNUSED: Record<string, string> = {
  "detectAvif.mjs": 'import { ExtensionType } from "../../../extensions/Extensions.mjs"; export const detectAvif = { extension: { type: ExtensionType.DetectionParser, priority: 1 }, test: async () => false, add: async (f) => f, remove: async (f) => f.filter((x) => x !== "avif") };',
  "detectVideoAlphaMode.mjs": 'export const detectVideoAlphaMode = async () => "premultiply-alpha-on-upload";',
};
const reviewable = { name: "godlee-reviewable", enforce: "pre", transform(code: string, id: string) {
  const file = id.split("?")[0].split("/").pop()!; if (!id.includes("/pixi.js/")) return null;
  if (UNUSED[file]) return { code: UNUSED[file], map: null };
  if (file !== "loadSVG.mjs") return null;
  const out = code.replace(/image\.src = `data:image\/svg\+xml[^`]*`;/, 'throw new Error("God Lee has no SVG pictures");');
  if (out === code) throw new Error("PixiJS has changed: look at loadSVG.mjs again"); return { code: out, map: null };
} };
// God Lee's loading screen goes into the page whole, pictures and all: it has to show before anything else has arrived.
const loading = (): string => readFileSync("src/ui/loading/loading.html", "utf8").replace(/\{\{(\w+)\}\}/g, (_, f: string) => `data:image/webp;base64,${readFileSync(`src/ui/loading/${f}.webp`).toString("base64")}`);
export default defineConfig(({ mode }) => {
  const godlee = mode === "godlee";
  return {
    base: "./",
    define: { "import.meta.env.VITE_EDITION": JSON.stringify(godlee ? "godlee" : "lull") },
    publicDir: godlee ? "public-godlee" : "public",
    plugins: godlee ? [reviewable, { name: "godlee-title", transformIndexHtml: (html: string) => html.replace("<title>The Lull</title>",
      '<title>God Lee</title>\n  <meta name="claude:search" content="God Lee is a bright top-down role-playing game. A young inventor and his floppy-eared dog explore a cliff town, fight critters and grey-armoured invaders in timed turn-based battles, and discover a golden power. Playable with keyboard, touch or a game controller.">').replace(/<p id="loading">.*?<\/p>/, loading) }] : [],
    build: { target: "es2022", outDir: godlee ? "dist-godlee" : "dist", sourcemap: true,
      rollupOptions: { input: godlee ? { index: "index.html" } : { index: "index.html", test3d: "test3d.html" } } },
    test: { environment: "node", testTimeout: 60000 /* the joined-up game has many maps to check */, include: ["tests/unit/**/*.test.ts"] },
  } as never;
});
