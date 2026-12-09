import { defineConfig } from "vite";

// `vite build` makes The Lull; `vite build --mode godlee` makes God Lee from the same engine, with its own
// public folder (portraits, battle paintings, voices) and its own output folder.
export default defineConfig(({ mode }) => {
  const godlee = mode === "godlee";
  return {
    base: "./",
    define: { "import.meta.env.VITE_EDITION": JSON.stringify(godlee ? "godlee" : "lull") },
    publicDir: godlee ? "public-godlee" : "public",
    build: { target: "es2022", outDir: godlee ? "dist-godlee" : "dist", sourcemap: true,
      rollupOptions: { input: godlee ? { index: "index.html" } : { index: "index.html", test3d: "test3d.html" } } },
    test: { environment: "node", include: ["tests/unit/**/*.test.ts"] },
  } as never;
});
