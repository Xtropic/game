// Playing from the sofa (a pad in hand, or a TV): panels keep clear of the outer 5% of the screen, which some TVs cut
// off, and use bigger letters. The TV screen size setting already draws everything about 1.5 times bigger at 1080p, so
// SOFA_TEXT (16) comes out at 24 px there: the smallest that reads from three metres.
import { device } from "../core/device";
import { padState } from "../core/input";

export const SOFA_TEXT = 16;
export const sofa = (): boolean => device.tv || padState.used;
/** How far in from each edge a panel must stay. */
export const safe = (w: number, h: number): { x: number; y: number } => (sofa() ? { x: Math.round(w * 0.05), y: Math.round(h * 0.05) } : { x: 8, y: 8 });
/** A letter size: never below SOFA_TEXT on the sofa. */
export const readable = (size: number): number => (sofa() ? Math.max(SOFA_TEXT, size) : size);

/** How long each has shown so far: only that it's done is saved, as every saved number makes the phone code bigger. */
const shown = new Map<string, number>();
/** Whether a label naming a button still shows. With a controller each one shows for its first `secs` seconds in a game and never
 *  again (Mathew, 24 December: buttons on the screen look amateur, and Lee will remember them). Keys and touch keep theirs. */
export const stillNew = (flags: Record<string, boolean | number | string>, id: string, showing: boolean, dt: number, secs = 45): boolean => {
  if (!showing || !sofa()) return showing;
  const k = `seen.${id}`, t = (shown.get(id) ?? 0) + dt; if (flags[k]) return false;
  shown.set(id, t); if (t >= secs) flags[k] = true; return true;
};
