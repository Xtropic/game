// Painted versions of the cut scenes: the same beats as scenes.ts, on hand-painted plates (plates.ts) with the
// painted cast standing in them. A painted scene plays when all its plates have loaded; otherwise the drawn
// version in scenes.ts plays, so a missing file never leaves a hole in the story.
import type { CutDef, Layer } from "./cutsceneScene";
import { sfx } from "../audio/music";
import { figure, fire, flakes, glow, smoke, smooth as sm } from "./kit";
import { blaze, plateImg, sparks, birds, chimney, dawnGrade, dew, hasPlates, mist, motes, onPlate, plate, px, py, ripples, steam, sun, PS } from "./plates";
import { CUTSCENES } from "./scenes";

const L = (pf: number, draw: Layer["draw"]): Layer => ({ pf, draw });
const C = (x: number, y: number, z = 1, r = 0) => ({ x, y, z, r });
/** A painted figure `hpx` plate pixels tall standing with its feet at plate point (x, y). */
const stand = (g: CanvasRenderingContext2D, look: string, x: number, y: number, hpx: number, h: number, pose: Parameters<typeof figure>[5]) =>
  figure(g, look, px(x), py(y), (hpx * PS) / h, pose);

// ------------------------------------------------------------------ the prologue: Larkfold at dawn
const larkfoldDawn: CutDef & { plates: string[] } = {
  id: "larkfold-dawn", music: "larkfold",
  plates: ["lark-wide-bg", "lark-wide-fg", "lark-terrace-bg", "lark-terrace-fg", "lark-spring-bg", "lark-spring-fg"],
  shots: [
    // wide: the village on its terraces above the cloud sea, the sun just up behind the far ridges
    { dur: 5.2, from: C(155, 88, 1.06), to: C(167, 91, 1.15), bloom: 0.3, vignette: 0.5, over: (g) => dawnGrade(g), layers: [
      L(0.55, (g, f) => { plate(g, "lark-wide-bg"); onPlate(g, () => { sun(g, 323, 343, f.T, 300); mist(g, f.T, 520, 1000, -100, 1000, 0.12); birds(g, f.T, 460, 300, 4, 0.9, 34); }); }),
      L(1, (g, f) => {
        plate(g, "lark-wide-fg");
        onPlate(g, () => {
          for (const [x, y] of [[1141, 550], [1815, 603], [1800, 369], [1323, 375]]) chimney(g, x, y, f.T, 0.32, 0.55, 1.2);
          motes(g, f.T, 30, 0.6, [0, 120, 1400, 700]);
        });
      }),
    ] },
    // the upper terraces: moss trays wet with dew, loftbucks grazing
    { dur: 5, from: C(155, 90, 1.08), to: C(165, 92, 1.17), into: "dissolve", bloom: 0.3, vignette: 0.5, over: (g) => dawnGrade(g), layers: [
      L(0.5, (g, f) => { plate(g, "lark-terrace-bg"); onPlate(g, () => { sun(g, 96, 235, f.T, 280); mist(g, f.T, 300, 720, -100, 700, 0.1); birds(g, f.t, 300, 150, 3, 0.7, 40); }); }),
      L(1, (g, f) => {
        plate(g, "lark-terrace-fg");
        onPlate(g, () => { chimney(g, 931, 245, f.T, 0.34, 0.8); chimney(g, 1165, 112, f.T, 0.3, 0.6); dew(g, f.T, 8, [1060, 480, 800, 130]); });
        stand(g, "drove-loftbuck-dawn", 1262, 434, 82, 33, { t: f.T + 1 });
        stand(g, "loftbuck-dawn", 600, 868, 236, 33, { t: f.T });
        onPlate(g, () => motes(g, f.T, 40, 0.7, [0, 100, 1920, 800]));
      }),
    ] },
    // Rhea at the warm spring on the terrace edge, looking out over the cloud
    { dur: 4.4, from: C(163, 88, 1.07), to: C(170, 93, 1.16), into: "dissolve", bloom: 0.3, vignette: 0.5, over: (g) => dawnGrade(g), layers: [
      L(0.45, (g, f) => { plate(g, "lark-spring-bg"); onPlate(g, () => { sun(g, 1693, 226, f.T, 300); mist(g, f.T, 300, 620, -200, 2100, 0.14); }); }),
      L(1, (g, f) => {
        plate(g, "lark-spring-fg");
        onPlate(g, () => { ripples(g, f.T, [220, 610, 520, 70]); steam(g, f.T, 160, 820, 690); });
        stand(g, "rhea-calm-dawn", 1000, 880, 520, 52, { t: f.T });
        onPlate(g, () => motes(g, f.T, 46, 0.8, [200, 80, 1700, 820]));
      }),
    ] },
  ],
};

// ------------------------------------------------------------------ the cloud path at night: Corran leads the Wardens
/** A night grade: cold blue over the top, deep shadow at the foot of the frame. */
function nightGrade(g: CanvasRenderingContext2D): void {
  g.save(); g.globalCompositeOperation = "soft-light";
  const gr = g.createLinearGradient(0, 0, 0, 180); gr.addColorStop(0, "rgba(70,100,170,.35)"); gr.addColorStop(0.6, "rgba(30,40,80,.2)"); gr.addColorStop(1, "rgba(5,6,16,.45)");
  g.fillStyle = gr; g.fillRect(-40, -40, 400, 260); g.restore();
}
/** A lamp flame's glow in plate pixels: a hot core and a wide warm spill that breathes with the flame. */
function lamp(g: CanvasRenderingContext2D, x: number, y: number, t: number, size: number): void {
  const k = 1 + Math.sin(t * 11) * 0.05 + Math.sin(t * 17.3) * 0.04;
  g.save(); g.globalCompositeOperation = "screen";
  for (const [r, a, c] of [[size * 3.2 * k, 0.28, "255,150,60"], [size * 1.2 * k, 0.5, "255,190,110"], [size * 0.32 * k, 0.95, "255,240,200"]] as const) {
    const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(${c},${a})`); gr.addColorStop(1, `rgba(${c},0)`);
    g.fillStyle = gr; g.fillRect(x - r, y - r, r * 2, r * 2);
  }
  g.restore();
}
// The path as painted (plate pixels, near to far) and how tall a man stands at each depth.
const CC_PATH: [number, number][] = [[412, 1037], [600, 900], [750, 800], [950, 681], [1125, 600], [1250, 556], [1375, 481], [1500, 412], [1550, 381]];
const manH = (y: number): number => Math.max(60, 95 + (y - 440) * 0.92);
/** The path measured in "man heights", so a steady walk looks steady at any distance: [u, x, y] every few pixels. */
const CC_U: [number, number, number][] = (() => {
  const out: [number, number, number][] = [[0, ...CC_PATH[0]]]; let u = 0;
  for (let i = 1; i < CC_PATH.length; i++) {
    const [x0, y0] = CC_PATH[i - 1], [x1, y1] = CC_PATH[i], n = 20;
    for (let k = 1; k <= n; k++) {
      const x = x0 + ((x1 - x0) * k) / n, y = y0 + ((y1 - y0) * k) / n, [, px0, py0] = out[out.length - 1];
      u += Math.hypot(x - px0, y - py0) / manH((y + py0) / 2); out.push([u, x, y]);
    }
  }
  return out;
})();
const onPath = (u: number): [number, number] => {
  const i = Math.max(1, CC_U.findIndex((p) => p[0] >= u)); const a = CC_U[i - 1], b = CC_U[i] ?? a;
  const k = b[0] > a[0] ? (u - a[0]) / (b[0] - a[0]) : 0; return [a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];
};
const cloudColumn: CutDef & { plates: string[] } = {
  id: "cloud-column",
  plates: ["cc-path", "cc-face"],
  shots: [
    // the cairn path over the cloud at night: Corran first, with the lamp, four Wardens behind him
    { dur: 5.6, from: C(160, 108, 1.3), to: C(182, 96, 1.38), ease: "linear", vignette: 0.7, over: nightGrade, layers: [
      L(1, (g, f) => {
        plate(g, "cc-path");
        onPlate(g, () => mist(g, f.T, 330, 640, -100, 1500, 0.1, "150,170,215"));
        const lead = 2.3 + f.t * 0.42;
        for (let i = 0; i <= 4; i++) {
          const [x, y] = onPath(lead - i * 0.55), h = manH(y), ph = f.T * 5.2 - i * 1.7;
          if (i === 0) {
            figure(g, "corran-walk", px(x), py(y), (h * PS) / 52, { t: f.T, run: ph, stride: 0.3 }, { tint: "#1a2440", tintAmt: 0.25 });
            onPlate(g, () => lamp(g, x + h * 0.095, y - h * 0.62, f.T, h * 0.08));
          } else {
            figure(g, "warden-walk", px(x), py(y), (h * 1.02 * PS) / 52, { t: f.T + i, run: ph, stride: 0.3 }, { tint: "#0a0e1a", tintAmt: 0.6 });
          }
        }
      }),
      L(1.35, (g, f) => onPlate(g, () => mist(g, f.T * 1.6, 820, 1100, -200, 2100, 0.16, "120,140,190"))),
    ] },
    // close on Corran's face in the lamp light, the Wardens dark behind him
    { dur: 4.2, from: C(164, 92, 1.02), to: C(170, 91, 1.08), into: "dissolve", vignette: 0.85, over: nightGrade, layers: [
      L(1, (g, f) => { plate(g, "cc-face"); onPlate(g, () => { lamp(g, 1815, 800, f.T, 120); mist(g, f.T, 80, 500, -100, 1500, 0.08, "120,140,190"); }); }),
      L(1.3, (g, f) => onPlate(g, () => mist(g, f.T * 1.4, 760, 1080, -200, 2100, 0.12, "90,110,160"))),
    ] },
  ],
};


// ------------------------------------------------------------------ batch 1: the lamp, the ash, the flag, the torches
/** Plate point to world point. */
const W = (x: number, y: number): [number, number] => [px(x), py(y)];
/** Smoke rising from plate points (heights in plate pixels). */
const smokeP = (g: CanvasRenderingContext2D, at: [number, number][], t: number, col: [number, number, number], a: number, hpx: number) => smoke(g, at.map(([x, y]) => W(x, y)), t, col, a, hpx * PS);
/** Flames along plate x0..x1 at plate ground y, hpx tall. */
const fireP = (g: CanvasRenderingContext2D, x0: number, x1: number, y: number, hpx: number, t: number, heat = 1) => fire(g, px(x0), px(x1), py(y), hpx * PS, t, heat);

const lampSignal: CutDef & { plates: string[] } = {
  id: "lamp-signal",
  plates: ["ls-ridge", "ls-crag"],
  shots: [
    // Rhea and Tamsin, black against the cloud, watching the dark crag
    { dur: 3.6, from: C(150, 96, 1.03), to: C(176, 86, 1.14), vignette: 0.6, over: nightGrade, layers: [
      L(1, (g, f) => { plate(g, "ls-ridge"); onPlate(g, () => mist(g, f.T, 480, 760, -100, 2100, 0.1, "140,160,210")); }),
      L(1.3, (g, f) => onPlate(g, () => mist(g, f.T * 1.4, 880, 1100, -200, 2100, 0.1, "60,70,110"))),
    ] },
    // the crag: once, twice, three times; then it goes out
    { dur: 4.4, from: C(160, 70, 1.25), to: C(160, 68, 1.4), into: "cut", vignette: 0.8, over: nightGrade, layers: [
      L(1, (g, f) => {
        plate(g, "ls-crag");
        const t = f.t, on = [0.6, 1.4, 2.2].some((a) => t > a && t < a + 0.45);
        onPlate(g, () => { if (on) lamp(g, 962, 372, f.T, 26); mist(g, f.T, 420, 900, -100, 2100, 0.12, "140,160,210"); });
      }),
    ] },
  ],
};

const larkfoldAsh: CutDef & { plates: string[] } = {
  id: "larkfold-ash", music: "ash",
  plates: ["ash-wide", "ash-lane"],
  shots: [
    // Larkfold from across the valley, burnt out, still smoking
    { dur: 5.4, from: C(170, 92, 1.2), to: C(162, 90, 1.03), ease: "out", vignette: 0.5, layers: [
      L(1, (g, f) => {
        plate(g, "ash-wide");
        onPlate(g, () => { sun(g, 225, 350, f.T, 220); mist(g, f.T, 520, 900, -100, 2100, 0.1, "200,170,160"); });
        smokeP(g, [[1010, 520], [1290, 360], [1560, 470], [1750, 380]], f.T, [70, 64, 64], 0.4, 600);
      }),
      L(1.25, (g, f) => flakes(g, 90, f.T, "#c8c0b8", 7, 0.4, 3)),
    ] },
    // Rhea alone in the lane between the burnt houses
    { dur: 4.2, from: C(160, 104, 1.3), to: C(160, 102, 1.42), into: "fade", vignette: 0.6, layers: [
      L(1, (g, f) => {
        plate(g, "ash-lane");
        smokeP(g, [[630, 320], [1035, 440], [1500, 270], [1660, 250]], f.T, [60, 56, 56], 0.35, 500);
        figure(g, "rhea-calm", px(960), py(860), (330 * PS) / 52, { t: f.T }, { tint: "#4a3a36", tintAmt: 0.42 });
      }),
      L(1.4, (g, f) => flakes(g, 70, f.T, "#d8d0c8", 6, 0.45, 2)),
    ] },
  ],
};

let flagCv: HTMLCanvasElement | null = null;
const rookGone: CutDef & { plates: string[] } = {
  id: "rook-gone", music: "grief",
  plates: ["rook-pole", "rook-flag"],
  shots: [
    { dur: 6.5, from: C(160, 128, 1.3), to: C(160, 60, 1.12), layers: [
      L(1, (g, f) => {
        plate(g, "rook-pole");
        smokeP(g, [[300, 900], [1650, 900]], f.T, [80, 74, 74], 0.3, 900);
        // the torn flag at the top of the pole: the painted cloth drawn in thin upright strips, each lifted by
        // a wave that grows toward the fly end and shaded by which way its fold faces
        const img = plateImg("rook-flag");
        if (img) {
          const [x0, y0] = W(960, 92), fw = 34, k = fw / img.width, pad = 40;
          if (!flagCv) { flagCv = document.createElement("canvas"); flagCv.width = img.width; flagCv.height = img.height + pad * 2; }
          const fg = flagCv.getContext("2d")!, n = 60, sw = img.width / n;
          fg.clearRect(0, 0, flagCv.width, flagCv.height);
          for (let i = 0; i < n; i++) {
            const u = i / n, ph = f.T * 2.2 - u * 5, amp = u * pad * 0.8, dy = Math.sin(ph) * amp, slope = Math.cos(ph) * Math.min(1, u * 4);
            const sx = i * sw * (1 - 0.03 * (1 + Math.sin(f.T * 1.3)) * u);
            fg.globalCompositeOperation = "source-over"; fg.drawImage(img, i * sw, 0, sw, img.height, sx, pad + dy, sw + 1, img.height * (1 - u * 0.05));
            fg.globalCompositeOperation = "source-atop";
            fg.fillStyle = slope > 0 ? `rgba(255,215,180,${0.16 * slope})` : `rgba(18,6,6,${-0.42 * slope})`; fg.fillRect(sx, 0, sw + 1, flagCv.height);
          }
          fg.globalCompositeOperation = "source-over";
          g.drawImage(flagCv, x0, y0 - pad * k, flagCv.width * k, flagCv.height * k);
        }
        // one bird, going
        const bx = 120 + f.T * 14, by = 40 - f.T * 2; g.strokeStyle = "rgba(30,26,28,.8)"; g.lineWidth = 0.6; g.beginPath(); g.moveTo(bx - 3, by - 1 + Math.sin(f.T * 9)); g.lineTo(bx, by); g.lineTo(bx + 3, by - 1 + Math.sin(f.T * 9)); g.stroke();
      }),
      L(1.3, (g, f) => flakes(g, 60, f.T, "#cfc8c0", 4, 0.4, 1)),
    ] },
  ],
};

// torch posts along the lane, far to near: plate point at the post top and flame height
const TORCHES: [number, number, number][] = [[1080, 760, 26], [1035, 748, 28], [1358, 718, 40], [878, 688, 46], [776, 672, 58], [1403, 708, 60], [1538, 706, 72], [548, 670, 84], [1823, 766, 100]];
const torches: CutDef & { plates: string[] } = {
  id: "torches", music: "fire",
  plates: ["tor-lane", "tor-house"],
  shots: [
    { dur: 3.4, from: C(160, 96, 1.06), to: C(160, 94, 1.16), vignette: 0.6, cues: [[0.4, () => sfx.door()], [1.1, () => sfx.door()], [1.8, () => sfx.door()]], over: nightGrade, layers: [
      L(1, (g, f) => {
        plate(g, "tor-lane");
        // torches catching, one after another, up the lane toward us
        TORCHES.forEach(([x, y, h], i) => {
          const at = 0.3 + i * 0.28; if (f.t < at) return;
          const k = sm(0, 1, (f.t - at) / 0.3);
          g.save(); g.globalCompositeOperation = "lighter"; const [wx, wy] = W(x, y); glow(g, wx, wy - h * PS * 0.4, h * PS * 4 * k, `rgba(255,130,50,${0.22 * k})`); g.restore();
          fireP(g, x - h * 0.22, x + h * 0.22, y, h * k, f.T + i, 1);
        });
      }),
    ] },
    { dur: 5, from: C(160, 96, 1.05), to: C(160, 92, 1.25), into: "cut", shake: (p) => p * 1.2, cues: [[0.2, () => sfx.door()], [1.4, () => sfx.hit()]], vignette: 0.6, layers: [
      L(1, (g, f) => {
        plate(g, "tor-house");
        smokeP(g, [[300, 560], [700, 500], [1100, 420]], f.T, [30, 16, 14], 0.6, 700);
        const reach = 200 + 1450 * sm(0, 0.85, f.p);
        onPlate(g, () => {
          blaze(g, 170, reach, 560, 260 + f.p * 260, f.T, 1);
          blaze(g, 180, Math.min(1640, reach), 745, 140, f.T + 3, 0.85, 0.7);
          sparks(g, f.T, 70, 170, reach, 520, 520);
        });
      }),
    ] },
  ],
};

const PAINTED: (CutDef & { plates: string[] })[] = [larkfoldDawn, lampSignal, larkfoldAsh, rookGone, cloudColumn, torches];
const byId: Record<string, CutDef & { plates: string[] }> = Object.fromEntries(PAINTED.map((d) => [d.id, d]));

/** The scene to play for `id`: its painted version when that is ready, else the drawn one. */
export function cutsceneFor(id: string): CutDef | undefined {
  const p = byId[id];
  return p && hasPlates(p.plates) ? p : CUTSCENES[id];
}
export const PAINTED_IDS = PAINTED.map((d) => d.id);
export const paintedDef = (id: string): (CutDef & { plates: string[] }) | undefined => byId[id];
