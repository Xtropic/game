// Playing on a TV with a controller, above all Microsoft Edge on an Xbox:
//  - B is the browser's Back button there. The page keeps one extra history entry, so Back stays in the game and
//    acts as B (opens the menu on the open world, otherwise goes back a step) instead of leaving the page.
//  - Edge on Xbox starts in "browsing controls", where the controller drives Edge's own cursor and the game never
//    sees the buttons. Until a button gets through, a banner says how to switch to game controls.
//  - The first press asks for full screen (browsers only allow it from a press).
import type { Game } from "./game";
import { device, toggleFullscreen } from "./device";
import { padState } from "./input";

interface BackHost { backOpensMenu(): boolean; }

export function setupTv(game: Game, scene: BackHost): void {
  if (typeof window === "undefined") return;
  // Back -> B, while a controller is about or on a TV
  let trapped = false;
  const trap = () => {
    if (trapped) return; trapped = true;
    try { history.pushState({ lull: 1 }, ""); } catch { return; }
    window.addEventListener("popstate", () => {
      try { history.pushState({ lull: 1 }, ""); } catch { /* fine */ }
      const a = game.scenes.top === (scene as unknown) && scene.backOpensMenu() ? "menu" : "cancel";
      game.input.press(a); setTimeout(() => game.input.release(a), 90);
    });
  };
  if (device.tv) trap();
  window.addEventListener("gamepadconnected", trap);
  padState.listeners.push(trap);

  // full screen on the first press, on a TV
  if (device.tv) {
    const once = () => { if (!document.fullscreenElement) toggleFullscreen(); window.removeEventListener("pointerup", once, true); window.removeEventListener("keyup", once, true); };
    window.addEventListener("pointerup", once, true); window.addEventListener("keyup", once, true);
    padState.listeners.push(() => { if (!document.fullscreenElement) toggleFullscreen(); });
  }

  // Xbox: how to hand the controller to the game
  if (device.tv && /Xbox/i.test(navigator.userAgent)) {
    const d = document.createElement("div");
    d.innerHTML = "<b>Using an Xbox controller?</b><br>Hold the <b>&#8801; Menu</b> button for a moment, then choose <b>Use game controls</b>.<br><span style='opacity:.75;font-size:85%'>To get back to Edge later, hold &#8801; Menu again.</span>";
    Object.assign(d.style, { position: "fixed", left: "50%", bottom: "6%", transform: "translateX(-50%)", maxWidth: "min(90vw, 760px)", padding: "16px 24px", borderRadius: "14px", background: "rgba(20,16,12,0.95)", border: "3px solid #e0c070", color: "#fff4dc", font: "26px Georgia, serif", lineHeight: "1.4", textAlign: "center", zIndex: "70", pointerEvents: "none", transition: "opacity .5s" });
    const show = setTimeout(() => { if (!padState.used) document.body.appendChild(d); }, 1500);
    padState.listeners.push(() => { clearTimeout(show); d.style.opacity = "0"; setTimeout(() => d.remove(), 600); });
  }
}
