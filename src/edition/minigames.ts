// God Lee: the minigames and their ranks (outline "Minigame ranks, skills and items"). Ranks are kept in flags
// rank.<id> (1..5); found.<id> is set when Lee first finds the game. The Notebook's Ranks tab lists them.

export const RANK_NAMES = ["Rookie", "Pro", "Expert", "Master", "Legend"];

export interface Minigame { id: string; name: string; note: string; }

export const MINIGAMES: Minigame[] = [
  { id: "derby", name: "Isopod Derby", note: "Race Bap, Lee's rubber ducky isopod, down a plank track. Woodlice hurry over dry, bright ground and dawdle on damp moss." },
  { id: "pottle", name: "Mr Pottle Says", note: "Copy Mr Pottle's moves exactly. He will not smile." },
  { id: "light", name: "Light Bender", note: "Bounce a beam with mirrors and bend it with lenses to hit the target." },
  { id: "cave", name: "Shadow Cave", note: "Work out what is really making the shadows on the wall." },
  { id: "why", name: "Jude's Why Chain", note: "Answer Jude's \"why?\" again, and again, and again, without making anything up." },
];
