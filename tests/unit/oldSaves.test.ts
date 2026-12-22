import { describe, expect, it } from "vitest";
import story from "../../data/godlee/story.json";
import { MAPS } from "../../src/world/content";

// Lee will have a saved game when a newer version is published. These are the story stages and places of the version that was
// live on 21 December 2026 (59ff152): a save can hold any of them, so none may be dropped. If one must go, give it a way on
// (a step in migrate, src/core/save.ts) first. Add to these lists after each publish; never take from them.
const STAGES = "g1 g2 g3 g4 g5 g6 g7 g8 g9 g10 g12 g13 g20 g21 g22 g23 g24 g25 g26 g27 g29 g30 g31 g32 g33 g34 g35 g36 g39 g40 g41 g43 g44 g49 g50 g51 g52 g53 g54 g55 g57 g59 g60 g61 g62 g64 g65 g67 g69 g70 g72 g79 g80 g81 g82 g83 g85 g89 g90 g91 g93 g95 g99 g100 g103 g108 g109 g110".split(" ");
const PLACES = "gl-arena gl-bellhall gl-blacksand gl-brookside gl-clanghammer gl-cliffpath gl-cloudspire gl-doors gl-eastroad gl-emberglen gl-ferry gl-frostmoor gl-frozenlake gl-garden gl-gloam gl-greyvillage gl-greywall gl-harbour gl-icegorge gl-in-bakery gl-in-birdhut gl-in-bluedoor gl-in-brass gl-in-ciderbarn gl-in-fishmarket gl-in-foundry gl-in-grans gl-in-grey1 gl-in-grey2 gl-in-grey3 gl-in-grey4 gl-in-gully gl-in-herder gl-in-home gl-in-hotbread gl-in-mayor gl-in-mill gl-in-monk gl-in-netloft gl-in-netmaker gl-in-pottle gl-in-reefhut gl-in-ropehut gl-in-salt gl-in-seedhouse gl-in-stilt1 gl-in-stilt2 gl-in-teafactory gl-in-turf1 gl-in-turf2 gl-in-turf3 gl-in-weaver gl-in-windtower gl-in-workshop gl-keep gl-kitemeadow gl-lamproom gl-lighthouse gl-lowerworks gl-mangroves gl-orchard gl-puddlebrook gl-qanat gl-quarry gl-shed gl-ship gl-skyreef gl-skytrail gl-spirecamp gl-spiretop gl-springcave gl-sunken gl-sunmarch gl-teashop gl-terraces gl-tidewhistle gl-underroot".split(" ");

describe("saves from the published version", () => {
  const known = new Set<string>(); JSON.stringify(story, (k, v) => { if (k === "stage" && typeof v === "string") known.add(v); return v; });
  it("every story stage still goes somewhere", () => { expect(STAGES.filter((s) => !known.has(s))).toEqual([]); });
  it("every place is still there", () => { expect(PLACES.filter((p) => !MAPS[p])).toEqual([]); });
});
