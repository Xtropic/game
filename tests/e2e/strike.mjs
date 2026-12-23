// Draws the painted fighters mid-strike, large, with the game's own code (test-results/strike), and times it against
// simply moving the same number of pictures, and against a grid four times finer. Fails if a strike costs too much.
import { build } from "esbuild"; import { createRequire } from "node:module"; const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile } from "node:fs/promises"; import { mkdirSync } from "node:fs"; import { join } from "node:path"; import { fileURLToPath } from "node:url";
const at = (p) => fileURLToPath(new URL("../../" + p, import.meta.url)), out = "test-results/strike"; mkdirSync(out, { recursive: true });
const js = (await build({ entryPoints: [at("src/battle/painted.ts")], bundle: true, write: false, format: "iife", globalName: "P", define: { "import.meta.env": '{"MODE":"godlee"}' } })).outputFiles[0].text;
const server = createServer(async (q, r) => { const p = new URL(q.url, "http://x").pathname; if (p === "/") { r.setHeader("content-type", "text/html"); return r.end("<body style='margin:0;background:#9a9a9a'>"); } try { r.end(await readFile(join(at("public-godlee"), p))); } catch { r.writeHead(404); r.end(); } }).listen(0);
const b = await chromium.launch();
try {
  const page = await b.newPage({ viewport: { width: 1920, height: 1080 } }); page.on("pageerror", (e) => { console.error("FAIL:", e.message); process.exitCode = 1; });
  await page.goto(`http://127.0.0.1:${server.address().port}/`); await page.addScriptTag({ content: js }); await page.evaluate(() => P.loadBattleArt("battle/"));
  const looks = ["rhea", "skarra", "grisle", "brakk", "kade", "scout"], poses = { strike: { t: 1, lunge: true }, stand: { t: 1 }, hit: { t: 1, flash: 0.8 }, brace: { t: 1, brace: true }, run: { t: 1, run: 1.2 }, runback: { t: 1, run: 4.4 }, "strike-left": { t: 2, lunge: true, flip: true }, "fall": { t: 1, fall: 0.6 }, beasts: { t: 1, lunge: true } };
  for (const [name, o] of Object.entries(poses)) {
    await page.evaluate(([looks, o]) => { document.body.innerHTML = "<canvas width=1920 height=1080></canvas>"; const g = document.querySelector("canvas").getContext("2d"); looks.forEach((l, i) => P.drawPainted(g, l, 20 + i * 38, 115, o, 8)); }, [name === "beasts" ? ["ash", "glcrab", "mistwing", "glass-delver"] : looks, o]);
    await page.screenshot({ path: join(out, name + ".png") }); console.log(name);
  }
  const ms = await page.evaluate(() => {
    const c = document.createElement("canvas"); c.width = 1920; c.height = 1080; const g = c.getContext("2d"), img = P.paintedImage("skarra"), N = 60, out = {};
    const time = (name, f) => { for (let i = 0; i < 5; i++) f(); g.getImageData(0, 0, 1, 1); const t = performance.now(); for (let i = 0; i < N; i++) f(); g.getImageData(0, 0, 1, 1); out[name] = +((performance.now() - t) / N).toFixed(2); };
    const moved = (cols, rows) => () => { const H = 480, W = H * img.width / img.height, sw = img.width / cols, sh = img.height / rows; for (let r = 0; r < rows; r++) for (let q = 0; q < cols; q++) g.drawImage(img, q * sw, r * sh, sw, sh, 300 + q * W / cols + r, 200 + r * H / rows, W / cols + 2, H / rows + 2); };
    time("moved 12x18 (before, without its sums)", moved(12, 18)); time("moved 24x48 (the finer grid, without its sums)", moved(24, 48)); time("the game now", () => P.drawPainted(g, "skarra", 60, 100, { t: 1, lunge: true }, 8));
    const s = performance.now(), stub = new Proxy({}, { get: (_, k) => k === "getTransform" ? () => ({ a: 1, b: 0, c: 0, d: 1, e: 0, f: 0 }) : k === "globalAlpha" ? 1 : () => {}, set: () => true }); for (let i = 0; i < 400; i++) P.drawPainted(stub, "skarra", 60, 100, { t: 1, lunge: true }, 8); out["its sums alone"] = +((performance.now() - s) / 400).toFixed(3); return out;
  });
  console.log("milliseconds a figure (no graphics card here):", JSON.stringify(ms)); if (ms["its sums alone"] > 1.5) { console.error("FAIL: the sums for one figure take too long"); process.exitCode = 1; }
} finally { await b.close(); server.close(); }
