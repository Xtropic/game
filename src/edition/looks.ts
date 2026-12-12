// God Lee build: the hero slot ("rhea") and the bonded partner ("ash") wear Lee's and Charlee's looks, on the map
// and in battle. Paintings, when there are any, come from public-godlee/ instead. Does nothing in The Lull.
import { GODLEE } from "./edition";
import { BEAST, LOOKS } from "../art/people";
import { CAST, LOOK_TOP } from "../battle/art";
import { BODIES } from "../art/bodies";

/** Lee (from Mathew's photos, stylised): 13, ordinary height, spiky dirty-blond hair, blue-grey eyes, brown tweed flat cap,
 *  charcoal hoodie with a gold trim, dark trousers. */
export const LEE = { hair: "#b89660", hairLight: "#dcc08a", skin: "#f4d2b8", skinShade: "#d0a88e", coat: "#34343c", coatShade: "#24242a", accent: "#f2a630", legs: "#2c2e38", boots: "#1e1e24", cap: "#6a4a2c" };

/** Puddlebrook's people: bright, sunny colours (placeholders until the photos and portraits come). */
const TOWN: Record<string, Partial<typeof LEE> & { style?: "short" | "braid" | "bun" | "bald" | "cap"; beardStyle?: "full" | "moustache"; beard?: string; cap?: string }> = {
  jude: { hair: "#d8601e", hairLight: "#f0843a", coat: "#d02a2a", coatShade: "#a01e1e", accent: "#f0e060", legs: "#2a2e4a" },
  loughlan: { hair: "#c8a070", hairLight: "#e0c090", coat: "#f4f4f0", coatShade: "#d4d4cc", accent: "#8ac4e8", legs: "#f4f4f0", style: "cap", cap: "#8ac4e8" },
  // Orla and Daddy, from Mathew's photos (stylised): Orla long wavy blonde, Daddy short ginger, clean-shaven, bottle-green jacket
  mum: { hair: "#e8cf8e", hairLight: "#f6e6b8", coat: "#8ab0c8", coatShade: "#6a90a8", accent: "#ffffff", legs: "#3a4a5a", style: "braid" },
  dad: { hair: "#c8642a", hairLight: "#e08a48", coat: "#1e4a34", coatShade: "#143626", accent: "#f2f2ec", legs: "#22242a" },
  mayor: { hair: "#d8d8d0", hairLight: "#f0f0ea", coat: "#a02a40", coatShade: "#7a1e30", accent: "#f2c640", legs: "#2a2a34", beardStyle: "moustache", beard: "#e0e0d8", style: "bald" },
  baker: { hair: "#c8a070", hairLight: "#e0bc90", coat: "#f0e8d8", coatShade: "#c8beac", accent: "#e88a8a", legs: "#6a5a4a", style: "bun" },
  fisher: { hair: "#e8e8e4", hairLight: "#ffffff", coat: "#e0a030", coatShade: "#b07c20", accent: "#2a4a6a", legs: "#3a4a5a", beardStyle: "full", beard: "#f0f0ec", style: "cap", cap: "#2a4a6a" },
  mo: { hair: "#1a1412", hairLight: "#3a2e28", coat: "#f0a020", coatShade: "#c07c14", accent: "#6a2ac8", legs: "#3a3a5a", style: "braid" },
  pottle: { hair: "#2a2420", hairLight: "#4a3e36", coat: "#e8c428", coatShade: "#b8981c", accent: "#2a8a4a", legs: "#2a5a3a", style: "cap", cap: "#2a8a4a" },
  bertram: { hair: "#8a3a1a", hairLight: "#b05a2a", coat: "#2a8a8a", coatShade: "#1e6a6a", accent: "#f2d040", legs: "#3a2e28", beardStyle: "full", beard: "#8a3a1a", style: "bald" },
  // Part 2, Cloudspire
  nan: { hair: "#f2f2f0", hairLight: "#ffffff", coat: "#6a3a7a", coatShade: "#4e2a5a", accent: "#f2c640", legs: "#3a2a4a", style: "bun" },
  kade: { hair: "#2a1a12", hairLight: "#5a3a2a", coat: "#2a6ab0", coatShade: "#1e4e86", accent: "#f08a2a", legs: "#3a3a44", style: "short" },
  pip: { hair: "#2a1a12", hairLight: "#5a3a2a", coat: "#f2d040", coatShade: "#c8a828", accent: "#e84a6a", legs: "#3a5aa0", style: "braid" },
  brakk: { hair: "#d0a050", hairLight: "#f0c878", coat: "#b03a2a", coatShade: "#8a2a1e", accent: "#f2f2ec", legs: "#3a3028", style: "braid" },
  wren: { hair: "#7a4a2a", hairLight: "#a0683e", coat: "#4a7a3a", coatShade: "#3a5e2c", accent: "#d8c070", legs: "#4a3a2a", style: "braid" },
  fen: { hair: "#1a3a2a", hairLight: "#2e5a42", coat: "#8a8a2a", coatShade: "#6a6a1e", accent: "#2a2a2a", legs: "#3a3a2a", style: "short" },
  // Grandad and Granny (stylised from Mathew's photos): silver-white hair under the brown tweed flat cap Lee's is passed down from; wavy strawberry-blonde, pink top
  grandad: { hair: "#e4e4e0", hairLight: "#ffffff", coat: "#1e1e22", coatShade: "#141418", accent: "#8a8a90", legs: "#4a4a50", style: "cap", cap: "#6a4a2c" },
  granny: { hair: "#e0a070", hairLight: "#f2c49a", coat: "#e888a8", coatShade: "#c06888", accent: "#ffffff", legs: "#4a4a5a", style: "bun" },
  // Part 3: the lighthouse, Greyford, Clanghammer
  snooze: { hair: "#3a2a22", hairLight: "#5a4436", coat: "#c86a1e", coatShade: "#9a5014", accent: "#3a3a3a", legs: "#3a3430", style: "bun" },
  marisol: { hair: "#1a1a2a", hairLight: "#3a3a52", coat: "#1e3a6a", coatShade: "#142a4e", accent: "#f2d040", legs: "#2a2a34", style: "braid" },
  hetty: { hair: "#8a8a8a", hairLight: "#a8a8a8", coat: "#9a9a9a", coatShade: "#7a7a7a", accent: "#b0b0b0", legs: "#6a6a6a", style: "braid" },
  hettymum: { hair: "#b07a3a", hairLight: "#d09a5a", coat: "#5a8a6a", coatShade: "#3e6a4e", accent: "#f0e0a0", legs: "#3a3a3a", style: "bun" },
  // Part 4, Tidewhistle
  doldrum: { hair: "#3a2418", hairLight: "#5a3a26", coat: "#e88a6a", coatShade: "#c06a4e", accent: "#3ab0b0", legs: "#2a4a5a", style: "bun" },
  tidewhistler1: { hair: "#1e1410", hairLight: "#3a2a20", coat: "#e8a090", coatShade: "#c07a6a", accent: "#d8b878", legs: "#8ac0a0", style: "cap" },
  tidewhistler2: { hair: "#d8d8d8", hairLight: "#f0f0f0", coat: "#8ab89a", coatShade: "#6a987a", accent: "#c8a060", legs: "#8ab89a", style: "bun" },
  grisle: { hair: "#2a2420", hairLight: "#4a3e36", coat: "#7a7e86", coatShade: "#5a5e66", accent: "#3a3a40", legs: "#4a4e56", style: "cap" },
  greysailor: { hair: "#1e2028", hairLight: "#3a3c46", coat: "#c8c8cc", coatShade: "#a0a0a6", accent: "#6a5a8a", legs: "#b8b8bc", style: "cap" },
  clatter: { hair: "#e8e0d0", hairLight: "#ffffff", coat: "#3ab0b0", coatShade: "#2a8a8a", accent: "#e0e0e8", legs: "#e88a9a", style: "braid" },
  // Part 5, Emberglen: Dr Tansy Panic (calm healer), the two clan chiefs (patterned wool jumpers), an Armada sergeant
  tansy: { hair: "#c8c8d0", hairLight: "#e8e8f0", coat: "#f2f2ea", coatShade: "#c8c8bc", accent: "#3a8a6a", legs: "#3a4a5a", style: "bun" },
  grimma: { hair: "#1e1a1a", hairLight: "#3a3232", coat: "#3a2a2a", coatShade: "#241a1a", accent: "#e86a2a", legs: "#2a2a2a", style: "braid" },
  bolli: { hair: "#d8b070", hairLight: "#f0d090", coat: "#e8e0d0", coatShade: "#bcb2a0", accent: "#3a6a9a", legs: "#3a3a40", style: "short" },
  slag: { hair: "#3a3a3a", hairLight: "#5a5a5a", coat: "#5a5e66", coatShade: "#3e4248", accent: "#e86a2a", legs: "#2a2c30", style: "cap", cap: "#3a3c42" },
  // Part 6: Sunmarch (indigo scarves) and Frostmoor (felt and fur)
  azar: { hair: "#1a1a22", hairLight: "#3a3a48", coat: "#2a3a8a", coatShade: "#1a2a6a", accent: "#e0b040", legs: "#c8a070", style: "bun" },
  grit: { hair: "#3a3a3a", hairLight: "#5a5a5a", coat: "#5a5e66", coatShade: "#3e4248", accent: "#c8a070", legs: "#2a2c30", style: "cap", cap: "#3a3c42" },
  oyun: { hair: "#d8d8d8", hairLight: "#f0f0f0", coat: "#b8282a", coatShade: "#8a1a1c", accent: "#2a4a8a", legs: "#3a2a22", style: "braid" },
  aslak: { hair: "#2a1a12", hairLight: "#4a3222", coat: "#1e3a8a", coatShade: "#142a6a", accent: "#d8322a", legs: "#3a3a3a", style: "cap", cap: "#d8322a" },
  sunny: { hair: "#3a3a3a", hairLight: "#5a5a5a", coat: "#5a5e66", coatShade: "#3e4248", accent: "#a0c0d8", legs: "#2a2c30", style: "cap", cap: "#3a3c42" },
  // Part 8: Underroot
  umbrax: { hair: "#c8c8cc", hairLight: "#e8e8ec", coat: "#8a8a90", coatShade: "#6a6a70", accent: "#3a3a40", legs: "#5a5a60", style: "bald" },
  skye: { hair: "#c8582a", hairLight: "#e8784a", coat: "#b07a3a", coatShade: "#8a5a2a", accent: "#c8402a", legs: "#5a5a60", style: "cap", cap: "#b8402a" },
  gloamguard: { hair: "#2a2a2a", hairLight: "#4a4a4a", coat: "#a8acb4", coatShade: "#8a8e96", accent: "#7a4a9a", legs: "#6a6e76", style: "cap", cap: "#a8acb4" },
  slabguardian: { hair: "#8a8890", hairLight: "#a8a6ae", coat: "#8a8890", coatShade: "#6a6870", accent: "#c070e0", legs: "#6a6870", style: "bald" },
  rootwarden: { hair: "#5a7a3a", hairLight: "#7a9a5a", coat: "#6a4a2a", coatShade: "#4a321c", accent: "#5ad8c8", legs: "#3a2a1a", style: "bun" },
  riveter: { hair: "#2a2420", hairLight: "#4a3e36", coat: "#6a5a4a", coatShade: "#4a3e32", accent: "#c86a1e", legs: "#2a2a2a", style: "cap", cap: "#3a3a3a" },
  kid: { hair: "#e8c060", hairLight: "#f8dc90", coat: "#e86aa0", coatShade: "#c04a80", accent: "#ffffff", legs: "#5a6aa0", style: "braid" },
};
const SKIN = { skin: "#f0caa8", skinShade: "#cc9e80", boots: "#2a2a30" };

export function applyEditionLooks(): void {
  if (!GODLEE) return;
  for (const [id, l] of Object.entries(TOWN)) LOOKS[id] = { ...LEE, ...SKIN, style: "short", ...l } as (typeof LOOKS)[string];
  Object.assign(BODIES, { jude: "small", loughlan: "small", mum: "slim", dad: "broad", mayor: "heavy", baker: "short", fisher: "average", mo: "small", kid: "small", pottle: "tall", bertram: "huge",
    nan: "short", kade: "average", pip: "small", brakk: "huge", wren: "tall", fen: "slim",
    grandad: "average", granny: "short", snooze: "broad", marisol: "tall", hetty: "small", hettymum: "slim", riveter: "broad", doldrum: "slim", clatter: "small",
    tansy: "slim", grimma: "broad", bolli: "heavy", slag: "broad",
    azar: "short", grit: "broad", oyun: "short", aslak: "tall", sunny: "broad", rootwarden: "short" });
  Object.assign(LOOKS.rhea, LEE, { style: "cap" });
  Object.assign(CAST.rhea, { skin: LEE.skin, skinS: LEE.skinShade, hair: LEE.hair, hairL: LEE.hairLight, coat: LEE.coat, coatS: LEE.coatShade,
    pants: LEE.legs, boot: LEE.boots, eye: "#5a86b0", style: "cap", cap: LEE.cap, scarf: LEE.accent, weapon: "none", lash: false });
  BODIES.rhea = "average";
  // God Lee: the same boy, cap blown off, hair gone gold and spiky, eyes lit (battle look "godlee", used while transformed)
  CAST.godlee = { ...CAST.rhea, style: "short", hair: "#ffd23a", hairL: "#fff4a8", eye: "#ffe680", scarf: "#fff4a8" };
  BODIES.godlee = "average";
  // Blaze and God Lee wear their own outfits (Draw Things paintings glspark/glblaze/glgod): gold-plated hoodie, ember coat and goggles, white-and-gold robe
  CAST.glspark = { ...CAST.godlee };
  CAST.glblaze = { ...CAST.godlee, coat: "#a8321a", coatS: "#7a2010", pants: "#8a2a14" };
  CAST.glgod = { ...CAST.godlee, hair: "#fff4c8", coat: "#f4ecd8", coatS: "#d8ccb0", pants: "#efe6d0", boot: "#e8dcc0" };
  BODIES.glspark = BODIES.glblaze = BODIES.glgod = "average";
  // the Gloom Armada: grey armour that drinks colour, a purple sash
  CAST.scout = { skin: "#e6c8b0", skinS: "#c4a48c", hair: "#2b2b30", hairL: "#4a4a52", coat: "#6a6e78", coatS: "#4e525a", pants: "#3a3c44", boot: "#1e1e24", eye: "#7a6a9a", style: "helm", scarf: "#6a3a9a", weapon: "staff", long: true };
  CAST.skarra = { skin: "#ecd2c0", skinS: "#c8ac98", hair: "#d8dce4", hairL: "#f4f6fa", coat: "#545862", coatS: "#3c4048", pants: "#2c2e36", boot: "#16161c", eye: "#8a5ac8", style: "braid", scarf: "#7a3ab0", weapon: "staff", long: true };
  BODIES.skarra = "tall";
  // Grand Clash fighters (battle figures until their paintings come)
  CAST.brakk = { skin: "#e6c0a0", skinS: "#c29878", hair: "#d0a050", hairL: "#f0c878", coat: "#b03a2a", coatS: "#8a2a1e", pants: "#3a3028", boot: "#221a14", eye: "#4a6a3a", style: "braid", weapon: "none", long: false } as (typeof CAST)[string];
  CAST.fen = { skin: "#f0d0b8", skinS: "#cca890", hair: "#1a3a2a", hairL: "#2e5a42", coat: "#8a8a2a", coatS: "#6a6a1e", pants: "#3a3a2a", boot: "#222", eye: "#3a5a3a", style: "short", weapon: "dart" } as (typeof CAST)[string];
  CAST.kade = { skin: "#e8c4a4", skinS: "#c49c7c", hair: "#2a1a12", hairL: "#5a3a2a", coat: "#2a6ab0", coatS: "#1e4e86", pants: "#3a3a44", boot: "#222", eye: "#5a4a3a", style: "short", weapon: "dart" } as (typeof CAST)[string];
  BODIES.brakk = "huge"; BODIES.fen = "slim";
  LOOK_TOP.scout = LOOK_TOP.warden; LOOK_TOP.skarra = Math.round((LOOK_TOP.warden ?? 51) * 1.08); LOOK_TOP.rhea = Math.round((LOOK_TOP.warden ?? 51) * 0.9); LOOK_TOP.godlee = LOOK_TOP.glspark = LOOK_TOP.glblaze = LOOK_TOP.glgod = LOOK_TOP.rhea;
  BEAST.ash = { body: "#e8bf6c", dark: "#c98f3e", light: "#fbf1dc", horn: "#b07a34" }; // Charlee (from his photo, golden in real life): golden coat, deeper gold floppy ears and back, white muzzle and paws
}

