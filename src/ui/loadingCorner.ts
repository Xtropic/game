// God Lee's loading screen (src/ui/loading/loading.html): built into the page itself, so it needs nothing from the internet. The page
// opens with it; the game puts it away, and shows it again over a dark screen while a place's pictures are on their way.
const box = (): HTMLElement | null => (typeof document === "undefined" ? null : document.getElementById("loading"));
let shows = 0, timer = 0;

export const loadingCorner = {
  /** Shows it for as long as this is called every frame. False when the page hasn't got one (The Lull). */
  show(gone: boolean, long: boolean): boolean {
    const b = box(); if (!b || !b.querySelector(".scene")) return false;
    shows++; b.hidden = false; b.classList.remove("open"); b.classList.toggle("gone", gone);
    const say = long ? "Still loading. Is the internet on?" : gone ? "Finding Charlee..." : "Loading...", t = b.querySelector(".say")!; if (t.textContent !== say) t.textContent = say;
    // something else may take the screen (a fight, the menu) before the place is ready, and then nobody calls hide()
    if (!timer) { const watch = (n: number): void => { timer = window.setTimeout(() => requestAnimationFrame(() => requestAnimationFrame(() => { if (b.hidden) timer = 0; else if (shows === n) { timer = 0; b.hidden = true; } else watch(shows); })), 300); }; watch(shows); }
    return true;
  },
  hide(): void { const b = box(); if (b && !b.hidden) b.hidden = true; },
  /** Whether Charlee has been taken, for the next time the game is opened: the page asks before any save can be read. */
  remember(gone: boolean): void { try { if (gone) localStorage.setItem("godlee.gone", "1"); else localStorage.removeItem("godlee.gone"); } catch { /* fine */ } },
};
