import { defineConfig } from "vite";

// `vite build` makes The Lull; `vite build --mode godlee` makes God Lee from the same engine, with its own
// public folder (portraits, battle paintings, voices) and its own output folder.
export default defineConfig(({ mode }) => {
  const godlee = mode === "godlee";
  return {
    base: "./",
    define: { "import.meta.env.VITE_EDITION": JSON.stringify(godlee ? "godlee" : "lull") },
    publicDir: godlee ? "public-godlee" : "public",
    plugins: godlee ? [{ name: "godlee-title", transformIndexHtml: (html: string) => html.replace("<title>The Lull</title>",
      '<title>God Lee</title>\n  <meta name="claude:search" content="God Lee is a bright top-down role-playing game. A young inventor and his floppy-eared dog explore a cliff town, fight critters and grey-armoured invaders in timed turn-based battles, and discover a golden power. Playable with keyboard, touch or a game controller.">') }] : [],
    build: { target: "es2022", outDir: godlee ? "dist-godlee" : "dist", sourcemap: true,
      rollupOptions: { input: godlee ? { index: "index.html" } : { index: "index.html", test3d: "test3d.html" } } },
    test: { environment: "node", testTimeout: 60000 /* the joined-up game has many maps to check */, include: ["tests/unit/**/*.test.ts"] },
  } as never;
});
