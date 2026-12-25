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

/** How long before the Xbox card shows if no button gets through, in ms. After New Game the page has just loaded itself afresh
 *  on a press of A, so the pad was with the game a moment ago: the card waits, instead of covering the story's first lines. */
export const cardWait = (fresh: boolean): number => (fresh ? 25000 : 1500);

export function setupTv(game: Game, scene: BackHost, fresh = false): void {
  if (typeof window === "undefined") return;
  // Back -> B, while a controller is about or on a TV. Chromium skips history entries made without a real press, and after
  // each Back it won't count new ones until the next press, so a stack of them is made on each press, ready for several Backs.
  let trapped = false, depth = 0;
  const fill = () => { try { while (depth < 8) history.pushState({ lull: ++depth }, ""); } catch { /* fine */ } };
  const trap = () => {
    if (trapped) return; trapped = true;
    depth = (history.state as { lull?: number } | null)?.lull ?? 0; fill();
    game.pads.onPress.push(fill); for (const ev of ["pointerup", "keydown"]) window.addEventListener(ev, fill, true);
    window.addEventListener("popstate", (e) => {
      depth = (e.state as { lull?: number } | null)?.lull ?? 0; if (depth < 2) fill();
      if (performance.now() - game.pads.backAt < 700) return; // the game has already had this press as B
      const a = game.scenes.top === (scene as unknown) && scene.backOpensMenu() ? "menu" : "cancel";
      game.input.press(a); setTimeout(() => game.input.release(a), 90);
    });
  };
  if (device.tv) trap();
  window.addEventListener("gamepadconnected", trap);
  padState.listeners.push(trap);

  if (!device.tv) return;
  // full screen on the first press that's allowed it, and again if B took it away (up to a few times, then it's left alone)
  let tries = 6, full = false;
  const goFull = () => { if (!full && tries > 0 && !document.fullscreenElement) { tries--; toggleFullscreen(); } };
  document.addEventListener("fullscreenchange", () => { full = !!document.fullscreenElement || performance.now() - game.pads.backAt > 700; });
  // keep the screen from dimming through a long talk or a cutscene, where the browser can
  let awake: { released: boolean } | null = null;
  const stayAwake = () => { if (awake && !awake.released) return; void navigator.wakeLock?.request("screen").then((l) => { awake = l; }).catch(() => undefined); };
  const press = () => { goFull(); stayAwake(); };
  game.pads.onPress.push(press); for (const ev of ["pointerup", "keyup"]) window.addEventListener(ev, press, true);

  // Xbox: how to hand the controller to the game. It shows until a real button press gets through, and again if the
  // controller is ever handed back to Edge (its cursor clicks, and no buttons arrive).
  if (device.xbox) {
    try { (navigator as unknown as { gamepadInputEmulation?: string }).gamepadInputEmulation = "gamepad"; } catch { /* older Edges handed the controller over for this; where it does nothing, the card below says how */ }
    const d = document.createElement("div");
    // a browser fills the screen only for a real click, and a pad press isn't one: so Edge's own cursor has to press A once first
    const words = () => { d.innerHTML = `<b>Using an Xbox controller?</b><br>${document.fullscreenEnabled && !document.fullscreenElement ? "Press <b>A</b> once to fill the screen. Then hold" : "Hold"} the <b>&#8801; Menu</b> button for a moment, then choose <b>Use game controls</b>.<br><span style='opacity:.75;font-size:85%'>To get back to Edge later, hold &#8801; Menu again.</span>`; };
    words(); document.addEventListener("fullscreenchange", words);
    Object.assign(d.style, { position: "fixed", left: "50%", bottom: "7%", transform: "translateX(-50%)", width: "max-content", maxWidth: "80vw", padding: "16px 24px", borderRadius: "14px", background: "rgba(20,16,12,0.95)", border: "3px solid #e0c070", color: "#fff4dc", font: `${Math.round(innerHeight / 40)}px Georgia, serif`, lineHeight: "1.4", textAlign: "center", zIndex: "70", pointerEvents: "none", transition: "opacity .5s" });
    let t = 0;
    const show = (ms: number) => { clearTimeout(t); t = window.setTimeout(() => { d.style.opacity = "1"; document.body.appendChild(d); }, ms); };
    show(cardWait(fresh));
    game.pads.onPress.push(() => { clearTimeout(t); d.remove(); });
    window.addEventListener("pointerdown", (e) => { if (e.isTrusted) show(1500); }, true);
  }
}
