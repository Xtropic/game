// Draws the title (Mathew's pick, 23 December 2026): storybook gold letters, the O a sun for Lee's Light.
// Needs a Mac, for the Luminari font. Usage: node tools/godlee/title.mjs <out.png> [width]; the game's copy is public-godlee/painted/title.webp.
import { chromium } from "playwright";
const out = process.argv[2], W = Number(process.argv[3] ?? 1370), VB = [-10, -75, 1370, 530], H = Math.round((W * VB[3]) / VB[2]);
const stops = (l) => l.map(([o, c, a = 1]) => `<stop offset="${o}" stop-color="${c}" stop-opacity="${a}"/>`).join("");
const defs = `<defs><linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">${stops([[0, "#fffef0"], [0.2, "#ffec94"], [0.47, "#ffb91f"], [0.53, "#d96a00"], [0.62, "#ff9d12"], [0.85, "#ffe06a"], [1, "#fff6c4"]])}</linearGradient>
<radialGradient id="sun">${stops([[0, "#ffffff"], [0.45, "#fff3a8"], [1, "#ffb21a"]])}</radialGradient><radialGradient id="halo">${stops([[0, "#ffe88a", 0.85], [0.55, "#ffb830", 0.28], [1, "#ffb830", 0]])}</radialGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="10" stdDeviation="9" flood-color="#000" flood-opacity=".75"/></filter></defs>`;
const star = (x, y, r, c = "#fffbe0") => `<path d="M${x} ${y - r}Q${x + r * 0.1} ${y - r * 0.1} ${x + r} ${y}Q${x + r * 0.1} ${y + r * 0.1} ${x} ${y + r}Q${x - r * 0.1} ${y + r * 0.1} ${x - r} ${y}Q${x - r * 0.1} ${y - r * 0.1} ${x} ${y - r}Z" fill="${c}"/>`;
const rays = (x, y, a, b, n, fill, w) => Array.from({ length: n }, (_, i) => { const t = (i / n) * Math.PI * 2, L = i % 2 ? b * 0.8 : b, d = (Math.PI / n) * w, p = (r, u) => `${(x + Math.sin(u) * r).toFixed(1)} ${(y - Math.cos(u) * r).toFixed(1)}`; return `<path d="M${p(a, t - d)}L${p(L, t)}L${p(a, t + d)}Z" fill="${fill}"/>`; }).join("");
/** One shape in layers: dark outline and depth, amber rim, gold face. */
const layers = (draw) => { const line = (c, w) => `fill="${c}" stroke="${c}" stroke-width="${w}" stroke-linejoin="round"`; const down = (n, c, w) => Array.from({ length: n }, (_, i) => draw(line(c, w), n - i)).join(""); return `<g filter="url(#sh)">${down(14, "#3b1000", 26)}${down(10, "#8a3200", 9)}${draw(line("#ffd76a", 9), 0)}${draw('fill="url(#gold)" stroke="#a34700" stroke-width="2"', 0)}</g>`; };
const letters = (a, dy) => [["G", 30], ["D", 452], ["L", 742, 1.1], ["E", 892], ["E", 1092]].map(([t, x, k = 1]) => `<text x="${x}" y="${290 + dy}" font-family="Luminari" font-size="${290 * k}" ${a}>${t}</text>`).join("");
const circle = (x, y, r) => `M${x - r} ${y}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0Z`;
const ring = (a, dy) => `<path fill-rule="evenodd" ${a} d="${circle(352, 196 + dy, 96)}${circle(352, 196 + dy, 52)}"/>`;
const flourish = (x, y, w) => `<g stroke="#ffd76a" fill="none" stroke-width="5" stroke-linecap="round" filter="url(#sh)">${[1, -1].map((s) => `<path d="M${x + s * 24} ${y}H${x + s * w * 0.36}C${x + s * w * 0.46} ${y} ${x + s * w * 0.5} ${y - 34} ${x + s * w * 0.44} ${y - 34}c${-s * 18} 0 ${-s * 18} 24 ${-s * 2} 22"/>`).join("")}</g>${star(x, y, 20, "#ffe99a")}`;
const svg = `<svg width="${W}" height="${H}" viewBox="${VB.join(" ")}" xmlns="http://www.w3.org/2000/svg">${defs}<circle cx="352" cy="190" r="260" fill="url(#halo)"/>${rays(352, 196, 92, 190, 24, "#ffd451", 0.62)}${rays(352, 196, 92, 150, 24, "#fff6c4", 0.3)}${layers(letters)}${layers(ring)}<circle cx="352" cy="196" r="48" fill="url(#sun)"/>${star(352, 196, 58)}${star(118, 92, 26)}${star(1282, 96, 40)}${star(800, 84, 20)}${flourish(665, 400, 1120)}</svg>`;
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: W, height: H } });
await p.setContent(`<body style="margin:0">${svg}`); await p.waitForTimeout(300); await p.screenshot({ path: out, omitBackground: true }); await b.close();
