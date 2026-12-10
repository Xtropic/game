// Painted versions of the cut scenes: the same beats as scenes.ts, on hand-painted plates (plates.ts) with the
// painted cast standing in them. A painted scene plays when all its plates have loaded; otherwise the drawn
// version in scenes.ts plays, so a missing file never leaves a hole in the story.
import type { CutDef, Layer } from "./cutsceneScene";
import { figure } from "./kit";
import { birds, chimney, dawnGrade, dew, hasPlates, mist, motes, onPlate, plate, px, py, ripples, steam, sun, PS } from "./plates";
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

const PAINTED: (CutDef & { plates: string[] })[] = [larkfoldDawn];
const byId: Record<string, CutDef & { plates: string[] }> = Object.fromEntries(PAINTED.map((d) => [d.id, d]));

/** The scene to play for `id`: its painted version when that is ready, else the drawn one. */
export function cutsceneFor(id: string): CutDef | undefined {
  const p = byId[id];
  return p && hasPlates(p.plates) ? p : CUTSCENES[id];
}
export const PAINTED_IDS = PAINTED.map((d) => d.id);
export const paintedDef = (id: string): (CutDef & { plates: string[] }) | undefined => byId[id];
