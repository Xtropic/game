// Pictures drawn once and shown for a long time. On Lee's Xbox the battlefield came out empty (24 December), so nothing covered the
// last frame and every fighter left a trail. These are kept in ordinary memory, not on the graphics chip, and looked at once drawn.

/** Whether anything at all has been drawn on it. */
export const drawnOn = (g: CanvasRenderingContext2D, w: number, h: number): boolean =>
  [[0.5, 0.5], [0.2, 0.3], [0.8, 0.7]].some(([x, y]) => g.getImageData(Math.floor(w * x), Math.floor(h * y), 1, 1).data[3] > 250);

/** Makes `cv` this size and draws on it, trying each way in turn until one shows. */
export function steady(cv: HTMLCanvasElement, w: number, h: number, ...ways: ((g: CanvasRenderingContext2D) => void)[]): HTMLCanvasElement {
  const g = cv.getContext("2d", { willReadFrequently: true })!;
  for (const way of ways) {
    cv.width = w; cv.height = h; // also wipes it
    try { way(g); if (drawnOn(g, w, h)) break; } catch { /* the next way */ }
  }
  return cv;
}
