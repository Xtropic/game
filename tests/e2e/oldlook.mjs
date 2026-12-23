// Photographs the older places in the moments that change how they look (test-results/oldlook), and fails on any page error.
const all = ["workshop", "tower", "kennel", "garden", "hall", "dock"].map((b) => [`hq.${b}1`, true]).concat(["root", "mayor", "nan", "panic", "clatter", "brakk", "snooze"].map((c) => [`chair.${c}`, true]));
const built = { stage: "g40", light: "day", ...Object.fromEntries(all) }, ln2 = { stage: "g108", light: "night", glWellBroken: false }, ash = { stage: "g31", light: "ash" };
process.env.SHOTS = JSON.stringify([
  ["home-middle", "gl-lighthouse", 14, 10, built], ["home-kennel", "gl-lighthouse", 6, 13, {}], ["home-hall", "gl-lighthouse", 14, 14, {}], ["home-workshop", "gl-lighthouse", 25, 9, {}], ["home-garden", "gl-lighthouse", 22, 4, {}], ["home-jetty", "gl-lighthouse", 16, 16, {}],
  ["brook-grans", "gl-brookside", 8, 7, {}], ["brook-mill", "gl-brookside", 20, 6, {}], ["brook-allotment", "gl-brookside", 7, 13, {}], ["brook-log", "gl-brookside", 25, 8, {}], ["brook-clearing", "gl-brookside", 26, 14, {}],
  ["harbour-market", "gl-harbour", 25, 5, {}], ["harbour-east", "gl-harbour", 30, 7, {}], ["reef-hut", "gl-skyreef", 15, 7, {}], ["lamproom", "gl-lamproom", 9, 4, {}], ["springcave", "gl-springcave", 7, 7, {}],
  ["grey-room1", "gl-in-grey1", 4, 3, ash], ["grey-room4", "gl-in-grey4", 4, 3, {}], ["grey-room1-after", "gl-in-grey1", 4, 3, { stage: "g34", light: "day" }],
  ["road-mound", "gl-eastroad", 30, 6, { stage: "g82", light: "day" }], ["gloam-hall", "gl-gloam", 12, 9, { stage: "g95", light: "day" }], ["gloam-keep", "gl-gloam", 28, 12, {}], ["doors-cages", "gl-doors", 17, 4, {}],
  ["night1", "gl-puddlebrook", 16, 13, { stage: "g3", light: "night" }], ["night2-before", "gl-puddlebrook", 16, 13, ln2], ["night2-lit", "gl-puddlebrook", 16, 13, { glBertramLit: true }], ["night2-orla", "gl-puddlebrook", 14, 16, {}],
  ["greyford-needle", "gl-greyvillage", 12, 9, { stage: "g32", light: "ash", glNeedle: false }], ["greyford-swing", "gl-greyvillage", 14, 14, {}], ["greyford-broken", "gl-greyvillage", 12, 9, { stage: "g33", light: "day", glNeedle: true }],
  ["mill-room", "gl-in-mill", 3, 5, {}], ["home-visit", "gl-lighthouse", 18, 13, { stage: "g70" }], ["after-bertram", "gl-puddlebrook", 17, 14, { stage: "g110" }], ["gloam-girl", "gl-gloam", 13, 13, { stage: "g95" }], ["camp-fire", "gl-spirecamp", 12, 7, { stage: "g100", light: "night" }],
  ["tea-shop", "gl-teashop", 5, 5, { stage: "g22", light: "day" }], ["clash-way-in", "gl-arena", 10, 14, { stage: "g27", glFamilyCome: true, glClashDone: true }], ["clash-sand", "gl-arena", 10, 7, {}], ["clash-side", "gl-arena", 6, 9, {}], ["clash-raid", "gl-arena", 10, 11, { light: "ash", glJudeSafe: true }], ["clash-pip-gone", "gl-arena", 10, 11, { light: "dusk", glPipGone: true }], ["clash-after", "gl-arena", 10, 12, { stage: "g29", light: "day" }],
  ["gloam-north", "gl-gloam", 16, 2, { stage: "g95", light: "day" }], ["gloam-south", "gl-gloam", 18, 15, {}], ["gloam-gorge", "gl-gloam", 20, 15, {}], ["camp-edge", "gl-spirecamp", 23, 7, { stage: "g100", light: "night" }],
  ["clash-night", "gl-arena", 10, 11, { stage: "g27", light: "night", glPipGone: true, glNanDome: true, glKadeAlone: true, glClashNight: true }], ["shell-square", "gl-tidewhistle", 17, 12, { stage: "g41", light: "day" }], ["shell-ship", "gl-tidewhistle", 30, 12, {}], ["shell-after", "gl-tidewhistle", 27, 14, { stage: "g49", glSavedCrew: true }],
  ["spiretop", "gl-spiretop", 7, 7, { stage: "g103", light: "night" }],
  ["fight-troopers", "gl-arena", 10, 8, { stage: "g27", light: "ash", glClashDone: true }, "gl-armada"], ["fight-skarra", "gl-arena", 10, 8, { opened: true, stage: "g27", light: "ash", glClashDone: true }, "gl-skarra-chase"],
  ["fight-grisle", "gl-bellhall", 6, 8, { opened: true, stage: "g42", light: "day" }, "gl-bell"], ["fight-kade", "gl-doors", 8, 7, { opened: true, stage: "g95", light: "day" }, "gl-cages-k"],
]);
process.env.OUT = "test-results/oldlook"; await import("./shots.mjs");
