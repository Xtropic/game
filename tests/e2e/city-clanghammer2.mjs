// Clanghammer's other three quests, once Lee has a place of his own (CITY=clanghammer WALK=clanghammer2 node tests/e2e/city.mjs):
// the hot pies, Big Marigold the crane (Hob joins) and the knocking in the pipes (Wick joins), done all mixed up together.
export default async function ({ page, flags, shot, read, pick, painted, walk, through, talk, house, ok, fail }) {
  const CH = "gl-clanghammer", LW = "gl-lowerworks", YD = "gl-ch-yards", MK = "gl-ch-market", TR = "gl-ch-terraces", OD = "gl-ch-old";
  const need = async (flag, good) => { if ((await flags())[flag]) ok(good); else fail(`not yet: ${good} (${flag})`); };
  /** Drives Big Marigold as a player would: watches the needle and slides the weight, and sends the wheel out while she's level. */
  const drive = async () => {
    await page.waitForFunction(() => window.__lull.game.scenes.top.id === "mini-crane"); await page.waitForTimeout(300); await page.screenshot({ path: "test-results/crane-0.png" }); await page.keyboard.press("Enter"); const held = new Set(); let seen = -1;
    const hold = async (k, on) => { if (on === held.has(k)) return; if (on) { held.add(k); await page.keyboard.down(k); } else { held.delete(k); await page.keyboard.up(k); } };
    for (let i = 0; i < 4000; i++) {
      const s = await page.evaluate(() => { const t = window.__lull.game.scenes.top; return t.id === "mini-crane" ? { phase: t.phase, n: t.n, tilt: t.tilt, high: t.high } : null; }); if (!s) break;
      if (s.n !== seen && s.high > 0.4) { seen = s.n; await page.screenshot({ path: `test-results/crane-${s.n + 1}.png` }); }
      await hold("ArrowLeft", s.phase === "play" && s.tilt > 0.08); await hold("ArrowRight", s.phase === "play" && s.tilt < -0.08); await hold("ArrowUp", s.phase === "play" && s.n === 2 && s.high >= 1 && s.tilt < 0.12);
      if (s.phase === "won") { await page.waitForTimeout(700); await page.keyboard.press("Enter"); } await page.waitForTimeout(30);
    }
    for (const k of [...held]) await page.keyboard.up(k); await page.waitForTimeout(400); return read();
  };
  await page.evaluate((MK) => { const l = window.__lull, g = l.game; Object.assign(g.flags, { opened: true, stage: "g36", glEngine: true, glKind: true, "chair.nan": true, "tut.party": true, "guide.basics": 1, "guide.items": 1, "guide.wounds": 1, "guide.levels": 1 }); l.goto(MK, 24, 4); g.scenes.top.changed(); }, MK);
  await page.waitForTimeout(800); await read(); await painted();
  // the steam organ: listen, then play each tune back
  await talk("clanghammer-organist"); await pick("Play the steam organ"); await page.waitForFunction(() => window.__lull.game.scenes.top.id === "mini-organ"); await page.waitForTimeout(300); await page.keyboard.press("Enter");
  for (let i = 0; i < 900; i++) {
    const s = await page.evaluate(() => { const t = window.__lull.game.scenes.top; return { phase: t.phase, n: t.n, at: t.at }; }); if (s.phase === "free") break;
    if (s.phase === "copy") { if (s.at === 1) await page.screenshot({ path: `test-results/organ-${s.n + 1}.png` }); await page.keyboard.press(["ArrowLeft", "ArrowDown", "ArrowUp", "ArrowRight"][[[0, 2, 1], [0, 1, 2, 3], [3, 2, 0, 1, 3]][s.n][s.at]]); } await page.waitForTimeout(90);
  }
  await page.keyboard.press("Escape"); await page.waitForTimeout(500); await read(); await need("paid.organ", "played the steam organ, and the market paid him");
  await house("pies", async () => { await talk("clanghammer-piemaker"); await pick("I'll take them"); }); await need("quest.chpies.1", "three pies to carry");
  await through(5, 0, TR, "up to the Terraces"); await talk("clanghammer-washer"); await pick("The thick woolly blanket"); await need("quest.chpies.2", "a blanket for the pies");
  await house("school", async () => { await talk("clanghammer-teacher"); }); await through(47, 12, CH, "to the top town"); await through(31, 14, YD, "to the Yards");
  await talk("clanghammer-rigger"); await talk("clanghammer-hob"); await pick("I'll find them"); await need("quest.chcrane.1", "bits to find for Big Marigold"); await shot("30-crane");
  await through(23, 33, OD, "down to the Old Workings"); await talk("clanghammer-wheeler"); await need("quest.chpies.3", "three hot pies delivered"); await talk("q-chcrane-1a-find");
  await talk("clanghammer-miner"); await talk("clanghammer-valve"); await need("ch.warm", "the heat gets down to the Old Workings"); await shot("33-warm");
  await house("lamproom", async () => { await talk("clanghammer-wick"); await pick("I'll go and look"); }); await need("quest.chknock.1", "off to look for Old Tapper");
  await through(0, 25, LW, "along the river"); await talk("clanghammer-bargee"); await walk(12, 13); await through(0, 9, MK, "to the market"); await talk("clanghammer-nuts");
  await house("pies", async () => { await talk("clanghammer-piemaker"); }); await need("quest.chpies.end", "QUEST DONE: hot pies, cold tunnels");
  await through(5, 0, TR, "up to the Terraces again"); await talk("clanghammer-washer"); await need("quest.chcrane.2", "all three bits for the crane");
  await house("nine", async () => { await talk("clanghammer-ninegran"); }); await house("laundry", async () => { await talk("clanghammer-laundress"); }); await need("quest.chknock.2", "two people have told Lee about the pipe");
  await talk("q-chknock-2-find"); await shot("31-pipe"); await pick("A very big mouse"); await talk("q-chknock-2-find"); await pick("The pipe itself, growing as it gets hot"); await need("quest.chknock.3", "it was the pipe all along");
  await through(47, 12, CH, "to the top town"); await through(31, 14, YD, "to the Yards"); await talk("clanghammer-hob"); await drive(); await need("quest.chcrane.end", "QUEST DONE: Big Marigold lifts"); await need("clanghammer.done", "Hob has promised to come if the lamp is lit"); await need("met.hob", "RECRUIT: Hob joins");
  await through(23, 33, OD, "down to the Old Workings"); await house("lamproom", async () => { await talk("clanghammer-wick"); }); await need("quest.chknock.end", "QUEST DONE: something is knocking"); await need("met.wick", "RECRUIT: Wick joins"); await shot("32-lanterns");
}
