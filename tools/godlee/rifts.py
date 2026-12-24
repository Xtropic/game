"""God Lee's rifts with allied lands (Mathew 21 December 2026): Lee "can only attack an allied nation at certain points in
the game when either Lee or the nation do something that is diplomatically something the other disagrees with. These
should always be story points and do not necessarily have to happen with every nation." If Lee does attack, that land's
people speak differently, and the ending changes with the alliances he has broken. Later the same day: "Lee should have
several opportunities to make amends after breaking. If they can't fix their alliance then Lee will have the
opportunity to invade after the main game has been completed. Jokes should not happen in serious scenes." Player text
says "land" (nations control lands and regions).

Four story points, each an envoy at the lighthouse in a stage window, ending in a choice:
  Clanghammer (g35-36, back from the pass): Foreman Bodge wants to sell the engine's coal to the Armada.
  Emberglen (g60, the week before the caravan): Chief Grimma wants to dam the shared spring.
  Sunmarch (g70, visiting day): Farrokh the merchant wants Lee to stop sending water to Frostmoor.
  Cloudspire (once Lee holds Yak Pass): Elder Pasang wants the yaks' summer grazing back.
Three chances to make amends once a land is broken: its leader comes to the lighthouse (any free stage up to
g70), again on visiting day (g70, if the first chance came earlier), and to the camp the night before the battle (g100).
A land broken after visiting day (only Sunmarch's rift can open that late) gets the camp chance only.
Flags (src/edition/kingdom.ts reads and writes these too):
  kd.rift.<land>      set here on the hard choice: the ledger's Kingdom page lets Lee march on that land.
  kd.broken.<land>    set by the rules when Lee attacks an ally; read here, and set false when amends are made.
  kd.mended.<land>    true once Lee has made amends (the land's regions go back: kd.own/was/taken/unrest set to "").
  kd.own.yak-pass     "lee" once Lee has claimed Yak Pass from the snow bandits.
  riftScene.<land>    "talked" or "rift": the scene has been played (the envoy goes home).
  amends.<land>.<1-3> "yes" or "no": that chance has been played.
  kd.grazing.cloudspire  Lee gave the Cloudspire yaks their summer grazing on Yak Pass.
Called from part1.py last, after every actor is in place (it wraps some of their talk). Jokes only in light moments:
an envoy's arrival, friendly lines and peace; never in the disagreement, the cold lines or the sad ending lines.
"""
from company import stages

HQ = stages(30, 69) + stages(100, 110)
LH, CH, EM, SM, CS, CAMP, PB = "gl-lighthouse", "gl-clanghammer", "gl-emberglen", "gl-sunmarch", "gl-cloudspire", "gl-spirecamp", "gl-puddlebrook"
LANDS = ["clanghammer", "emberglen", "sunmarch", "cloudspire"]
NAME = {"clanghammer": "Clanghammer", "emberglen": "Emberglen", "sunmarch": "Sunmarch", "cloudspire": "Cloudspire"}
REGIONS = {"clanghammer": ["clanghammer", "lower-works"], "emberglen": ["emberglen", "fire-terraces"],
           "sunmarch": ["sunmarch", "qanat-wells"], "cloudspire": ["cloudspire", "kite-meadow"]}
# who speaks for each land, their look, and where they stand at the lighthouse and at the camp
# Grimma and Farrokh stand apart: if Lee has broken with Emberglen she is back to make amends on visiting day (g70), when Farrokh comes. Both
# are clear of the workshop crate, and not behind the great hall's roof once it is built
LEADER = {"clanghammer": ("bodge", "bodge", "Foreman Bodge", (5, 9), (4, 6)),
          "emberglen": ("grimma", "grimma", "Chief Grimma", (11, 11), (8, 6)),
          "sunmarch": ("farrokh", "farrokh", "Farrokh the merchant", (9, 11), (22, 8)),
          "cloudspire": ("pasang", "pasang", "Elder Pasang", (18, 8), (16, 11))}
AMENDS_COST = 150
def after(a): return [s for s in HQ if int(s[1:]) >= a]


def add(G):
    say, n, sett, toast, iff, opt, choose, actor, run, mood = (G[k] for k in ("say", "n", "sett", "toast", "iff", "opt", "choose", "actor", "run", "mood"))
    S, actors, cast = G["S"], G["actors"], G["cast"]
    LEE = G["LEE"]
    cast.update({"bodge": "Foreman Bodge", "pasang": "Elder Pasang", "farrokh": "Farrokh the merchant"})  # Farrokh, not Speedy Azar: Azar may already have joined Lee by Part 6

    def stakes(land, what):
        return [
            n(f"This is a real disagreement. {land} is Lee's friend, but {what}"),
            n(f"If Lee holds firm, {land} and the lighthouse fall out. Then Nan's ledger, on its Kingdom page, would let Lee march into {land}'s land."),
            n("But friends you fight are very, very hard to win back."),
        ]

    def rifted(key, leave):
        return [mood("sad"), *leave, sett(**{f"kd.rift.{key}": True, f"riftScene.{key}": "rift"}),
                toast(f"A rift with {NAME[key]}. Nan's ledger, Kingdom page: you could march on them now. Or make peace.")]

    # ---------------- Clanghammer: coal for the grey ships ----------------
    S["riftClang"] = [
        n("A big man in a leather apron is waiting by the lighthouse door. Every bit of him is black with coal dust, except two very white eyeballs."),
        n("Charlee sniffs his boots and sneezes a little black cloud."),
        say("bodge", "Foreman Bodge, from Clanghammer. With Snooze up here at your lighthouse, the guild put me in charge of the coal."),
        mood("tension"),
        say("bodge", "The grey ships want to buy coal. A lot of it. They'll pay in gold."),
        say(LEE, "The Armada? Bodge, coal is what makes their ships go. They turned Greyford grey."),
        say("bodge", "I know what they did, lad. They did it to us and all. But the pipes still want paying for, and nobody else has offered."),
        *stakes("Clanghammer", "selling coal to the Armada would help the grey ships come back."),
        choose("What does Lee say to Bodge?",
            opt("Talk him out of it", [
                mood("tender"),
                say(LEE, "If the grey ships get your coal, they'll fly straight back to Clanghammer. Then who's going to buy your pipes?"),
                say("bodge", "...Hm. I hadn't thought of that bit."),
                say("bodge", "All right. No coal for the grey ships. Snooze would have clipped my ear anyway. She'd have been up all night doing it. She always is."),
                n("Bodge shakes Lee's hand. Hard. Lee's hand comes back black. Charlee licks it clean, and sneezes."),
                sett(**{"riftScene.clanghammer": "talked"}),
            ]),
            opt("\"Then we're not friends on this\"", rifted("clanghammer", [
                say(LEE, "If you sell coal to the Armada, Bodge, then we're not friends on this."),
                say("bodge", "Then we're not. Clanghammer sells to who it likes."),
                n("Bodge walks back down the path to the jetty. He doesn't look back."),
            ]))),
    ]

    # ---------------- Emberglen: a dam on the shared spring ----------------
    S["riftEmber"] = [
        n("Chief Grimma of Ashfell comes up the lighthouse path, red as a beetroot. She stops every ten steps to puff."),
        say("grimma", "Two hundred and... HUFF... twelve steps. Who builds a lighthouse on a mountain?"),
        say(LEE, "Lightkeepers. Three hundred years ago. Hello, Chief Grimma!"),
        mood("tension"),
        n("She gets her breath back. Then her face goes serious."),
        say("grimma", "Emberglen's chiefs take turns to decide things. It's my turn. We're putting the fence back across the great spring. And a dam on our half."),
        say(LEE, "But we proved it's one spring. One reservoir of water underground, warmed by one magma chamber. If you dam your half, Steamrift's half goes cold."),
        say("grimma", "Then Steamrift can find their own warm water."),
        *stakes("Emberglen", "Lee thinks a dam on the shared spring is unfair to Steamrift. That's taking, not sharing."),
        choose("What does Lee say to Grimma?",
            opt("Talk her round", [
                mood("tender"),
                say(LEE, "Remember how cross you were when you thought Steamrift was stealing YOUR heat? A dam would make Bolli feel exactly like that."),
                say("grimma", "...Hmph. That's a sneaky good point. I hate sneaky good points."),
                say("grimma", "No dam. But Bolli owes me a bun. A big one. With the crunchy bits."),
                n("Grimma stomps back down all two hundred and twelve steps, counting them out loud. Charlee walks her to the bottom."),
                sett(**{"riftScene.emberglen": "talked"}),
            ]),
            opt("\"Then we're not friends on this\"", rifted("emberglen", [
                say(LEE, "If you dam the spring, Chief Grimma, then we're not friends on this. Steamrift is my friend too."),
                say("grimma", "Then we're not. I'm sorry it's come to this, Lee."),
                n("She goes back down the steps without counting them."),
            ]))),
    ]

    # ---------------- Sunmarch: water for Frostmoor ----------------
    S["riftSun"] = [
        n("Farrokh the merchant ties his camel to the lighthouse fence. The camel starts eating the fence."),
        say(LEE, "Your camel's eating my fence."),
        say("farrokh", "He's called Speedy, after Azar. He says it's the nicest thing anybody's ever named after him. He eats speedily."),
        mood("tension"),
        n("Farrokh stops smiling."),
        say("farrokh", "Lee. Your lighthouse has been sending barrels of our well water north to Frostmoor."),
        say(LEE, "Their water's frozen solid, Mr Farrokh. You have to melt snow on a fire, and there's hardly any wood on the moor."),
        say("farrokh", "And our water comes from deep under the mountains, all the way along the qanat. It's Sunmarch's. Stop sending it."),
        *stakes("Sunmarch", "they want Lee to stop helping Frostmoor. Lee thinks the herders there still need the water."),
        choose("What does Lee say to Farrokh?",
            opt("Find a way to share", [
                mood("tender"),
                say(LEE, "What if Frostmoor sends you something back? Thick felt and warm wool. The desert gets freezing at night."),
                say("farrokh", "It does. No clouds to tuck the warmth in, so it all floats off into the sky. My toes know it well."),
                say("farrokh", "Fine. Water for wool. A fair trade. Speedy, we're going."),
                n("Speedy the camel takes one more fence post for the road."),
                sett(**{"riftScene.sunmarch": "talked"}),
            ]),
            opt("\"No. Frostmoor needs it\"", rifted("sunmarch", [
                say(LEE, "I'm not stopping, Mr Farrokh. Not while the herders are thirsty."),
                say("farrokh", "Then we're not friends on this, Lee. Sunmarch looks after Sunmarch."),
                n("He unties his camel and leads him away down the path."),
            ]))),
    ]

    # ---------------- Cloudspire: the yaks' summer grass on Yak Pass ----------------
    S["riftCloud"] = [
        n("An old herder in a yak-wool hat is waiting by the lighthouse door. Behind him stands an enormous shaggy yak, wearing a bell and a look of deep disappointment."),
        say("pasang", "I am Pasang, elder of the Cloudspire herders. And this is Norbu."),
        n("Norbu leans over and eats Lee's hat. Then he gives it back. It's very wet."),
        mood("tension"),
        say("pasang", "You have taken Yak Pass."),
        say(LEE, "We chased the snow bandits out. They were robbing everyone."),
        say("pasang", "Thank you for that. Truly. But every summer our yaks go up to Yak Pass to eat the high grass. Now your flag is on it, and my herds have nowhere to go."),
        n("Lee won Yak Pass fair and square. But Cloudspire's herders have grazed it every summer for ever."),
        *stakes("Cloudspire", "Lee wants to keep the pass he fought for, and the herders need their summer grass."),
        choose("What does Lee say to Pasang?",
            opt("Let the yaks graze there every summer", [
                mood("tender"),
                say(LEE, "Norbu and all his friends can graze Yak Pass every summer. My flag doesn't mind sharing."),
                say("pasang", "Then my yaks thank you. Mostly by eating."),
                n("Norbu licks Lee from chin to eyebrow. It's like being hugged by a wet carpet."),
                sett(**{"riftScene.cloudspire": "talked", "kd.grazing.cloudspire": True}),
            ]),
            opt("\"Sorry. Yak Pass is ours now\"", rifted("cloudspire", [
                say(LEE, "Sorry, Pasang. We fought the bandits for it. Yak Pass belongs to the lighthouse now."),
                say("pasang", "Then we are not friends on this, Lee. I am sad to say it."),
                n("Pasang and Norbu walk slowly away down the path."),
            ]))),
    ]

    # The envoys, at the lighthouse in their window until their scene is played (free grass tiles beside the path).
    # Windows are stages the story holds while Lee can walk the lighthouse (tests/unit/rifts.test.ts checks it):
    # g35-36 after the battle for the pass and the council gathering, g60 the week before the caravan, g70 visiting day.
    win = {"clanghammer": ["g35", "g36"], "emberglen": ["g60"], "sunmarch": ["g70"], "cloudspire": HQ}
    scene = {"clanghammer": "riftClang", "emberglen": "riftEmber", "sunmarch": "riftSun", "cloudspire": "riftCloud"}
    def norbu(beside, m, x, y, when):  # Pasang's yak stands beside him wherever he goes
        return actor(f"norbu-{beside}", m, x, y, "norbu", [n("Norbu chews thoughtfully.")], when, "Norbu")
    for key in LANDS:
        who, look, name, at, _ = LEADER[key]
        when = {"stage": win[key], "not": [f"riftScene.{key}", f"kd.broken.{key}"]}  # once they have fallen out, he comes to make amends instead
        if key == "cloudspire": when["eq"] = {"kd.own.yak-pass": "lee"}
        actors.append(actor(f"rift-{who}", LH, at[0], at[1], look, [run(scene[key])], when, name))
        if key == "cloudspire": actors.append(norbu(f"rift-{who}", LH, at[0] + 1, at[1], when))

    # ---------------- making amends: three chances once a land is broken ----------------
    HE = {"clanghammer": "he", "emberglen": "she", "sunmarch": "he", "cloudspire": "he"}
    def took(key, yes, no):
        """yes if Lee still holds a region of this land, else no."""
        r1, r2 = REGIONS[key]
        return [iff({"eq": {f"kd.own.{r1}": "lee"}}, yes, [iff({"eq": {f"kd.own.{r2}": "lee"}}, yes, no)])]
    def mend(key, gave):
        regions = {f"kd.{f}.{r}": "" for r in REGIONS[key] for f in ("own", "was", "taken", "unrest")}
        extra = {"kd.grazing.cloudspire": True} if key == "cloudspire" else {}  # the yaks get their summer grass too
        return [sett(**{f"kd.broken.{key}": False, f"kd.rift.{key}": False, f"kd.mended.{key}": True, "kd.lastNews": f"{NAME[key]} and Lee are friends again."}, **regions, **extra),
                toast(f"Friends with {NAME[key]} again." + (f" Every region of {NAME[key]} Lee held has been given back." if gave else ""))]
    def chance(key, i, gave):
        """One chance, worded for whether Lee took any of the land's regions (gave) or only sent soldiers."""
        who, he, name = LEADER[key][0], HE[key], LEADER[key][2]
        land, done = NAME[key], f"amends.{key}.{i}"
        wrong = f"you took our land" if gave else "you sent soldiers against us"
        sorry = [mood("tender"), say(LEE, f"I'm sorry. I shouldn't have marched on {land}. I want to put it right.")]
        late = [iff({"stage": "g70"}, [sett(**{f"amends.{key}.late": True})])]  # chance 1 on visiting day: chance 2 waits
        refuse = opt("Not yet", [say(who, "Then I'll go. I hope you change your mind, Lee."), sett(**{done: "no"}), *(late if i == 1 else [])])
        if i == 1:
            label = f"Say sorry, and give back every region of {land}" if gave else "Say sorry, and mean it"
            return [
                mood("sad"),
                n(f"{name} has come to the lighthouse. {he.capitalize()} looks tired, and {he} doesn't smile."),
                say(who, f"Lee. {wrong[0].upper() + wrong[1:]}. I didn't think you would. I've come to ask you one thing: why?"),
                n("This is a chance to make amends. Saying sorry is a start." + (" Giving back what was taken is how sorry becomes real." if gave else " Meaning it is how sorry becomes real.")),
                choose(f"Make amends with {land}?",
                    opt(label, [*sorry, say(who, "...Thank you. That can't have been easy."),
                        say(who, f"{land} will stand with you again."), *mend(key, gave), sett(**{done: "yes"})]),
                    refuse)]
        if i == 2:
            what = f"say sorry, give back {land}'s regions, and pay {AMENDS_COST} coin" if gave else f"say sorry and pay {AMENDS_COST} coin"
            return [
                mood("sad"),
                n(f"On visiting day, {name} comes to the lighthouse again, and waits by the path."),
                say(who, f"I've come once more, Lee. Houses in {land} still need mending since {wrong}."),
                n(f"A second chance to make amends. Lee could {what} to mend what broke."),
                choose(f"Make amends with {land}?",
                    opt(what[0].upper() + what[1:], [
                        {"pay": AMENDS_COST, "then": [*sorry, say(who, "Thank you, Lee. We'll rebuild together."), *mend(key, gave), sett(**{done: "yes"})],
                         "else": [n(f"Lee hasn't got {AMENDS_COST} coin. He promises to find it, and {name} agrees to wait a little longer.")]}]),
                    refuse)]
        label = f"Say sorry, give back {land}'s regions, and ask them to stand with you" if gave else "Say sorry, and ask them to stand with you"
        return [
            mood("sad"),
            n(f"The night before the battle, {name} walks into the camp alone."),
            say(who, f"Tomorrow you fight the Gloam, and {land} isn't with you. I came to see if that's really how it has to be."),
            n(f"This is the last chance to make amends before the battle. If Lee says no, {land} won't march with him."),
            choose(f"Make amends with {land}?",
                opt(label, [*sorry,
                    say(LEE, "We need each other. Tomorrow most of all."),
                    say(who, f"Then {land} marches with you, under your banner. Like before."), *mend(key, gave), sett(**{done: "yes"})]),
                opt("No", [say(who, "Then I'll go home. Good luck tomorrow, Lee. I mean that."), sett(**{done: "no"})]))]
    # Chance 1: any stage Lee is free at the lighthouse up to visiting day. Chance 2: visiting day, once chance 1 has
    # been played on an earlier day. Chance 3: the camp, the night before the battle.
    WINDOWS = [(LH, 1, stages(30, 70), {}), (LH, 1, ["g70"], {"flag": "amends.{k}.1", "not2": "amends.{k}.late"}), (CAMP, 4, ["g100"], {})]
    for key in LANDS:
        who, look, name, lh, camp = LEADER[key]
        for i, (m, _, st, extra) in enumerate(WINDOWS, 1):
            at = {"sunmarch": (10, 11), "emberglen": (12, 12)}.get(key, lh) if m == LH else camp  # clear of one another, of Farrokh on visiting day, and of Elsie from the lighthouse incidents at (8, 11)
            S[f"amends.{key}.{i}"] = took(key, chance(key, i, True), chance(key, i, False))
            when = {"stage": st, "flag": [f"kd.broken.{key}"], "not": [f"amends.{key}.{i}"]}
            if "flag" in extra: when["flag"].append(extra["flag"].format(k=key))
            if "not2" in extra: when["not"].append(extra["not2"].format(k=key))
            actors.append(actor(f"amends-{key}-{i}", m, at[0], at[1], look, [run(f"amends.{key}.{i}")], when, name))
            if key == "cloudspire": actors.append(norbu(f"amends-{key}-{i}", m, at[0] + 1, at[1], when))

    # Each land's leader at home: friendly, wary while a rift is open, cold and sad if Lee marched on them.
    def mood3(key, cold, wary, warm):
        return [iff({"flag": f"kd.broken.{key}"}, cold, [iff({"flag": f"kd.rift.{key}"}, wary, warm)])]
    actors.extend([
        actor("bodge-home", CH, 20, 8, "bodge", mood3("clanghammer",
            [say("bodge", "You marched on our town, Lee. We're still mending what broke. I don't have anything else to say today.")],
            [say("bodge", "We're not friends on this, Lee. Not yet.")],
            [say("bodge", "No coal for the grey ships. Snooze checked. Twice. She was up all night anyway. She always is."), n("Charlee sneezes a little black cloud. Bodge looks proud.")]),
            {"stage": after(35), "flag": "riftScene.clanghammer"}, "Foreman Bodge"),
        actor("grimma-home", EM, 7, 11, "grimma", mood3("emberglen",
            [say("grimma", "You sent soldiers into our valley, Lee. Ashfell and Steamrift both remember."),
             say("grimma", "If you ever want to say sorry, you know where the steps are.")],
            [say("grimma", "We're still not friends on this, Lee.")],
            [say("grimma", "The spring's warm on both sides. I check every morning. With my toe."), run("egSent")]),
            {"stage": after(56)}, "Chief Grimma"),
        actor("bolli-home", EM, 25, 11, "bolli", mood3("emberglen",
            [say("bolli", "I'm not angry, Lee. I'm sad. I thought we were friends.")],
            [say("bolli", "Grimma's still upset with you. I hope you two can sort it out.")],
            [say("bolli", "Bun? Baked in the hot ground all day. Grimma had three. She says she had one."), run("egSent")]),
            {"stage": after(56)}, "Chief Bolli"),
        actor("farrokh-home", SM, 15, 7, "farrokh", mood3("sunmarch",
            [say("farrokh", "My caravans don't stop for the lighthouse any more, Lee. Maybe one day. Not today.")],
            [say("farrokh", "We're not friends on this, Lee. Not while the water goes north.")],
            [say("farrokh", "Speedy says hello. Speedy also says your fence was delicious.")]),
            {"stage": after(63), "flag": "riftScene.sunmarch"}, "Farrokh the merchant"),
        actor("pasang-home", CS, 22, 10, "pasang", mood3("cloudspire",
            [say("pasang", "You marched on Cloudspire, Lee. I remember the boy who chased the bandits away. I miss him.")],
            [say("pasang", "We are not friends on this, Lee. The herds are hungry.")],
            [iff({"flag": "kd.grazing.cloudspire"},
                 [say("pasang", "Norbu is fat and happy on the Yak Pass grass. He says thank you. With his mouth full.")],
                 [say("pasang", "Hello, Lee. Norbu says hello too. He says it by chewing.")])]),
            {"stage": HQ, "flag": "riftScene.cloudspire"}, "Elder Pasang"),
        norbu("pasang-home", CS, 23, 10, {"stage": HQ, "flag": "riftScene.cloudspire"}),
    ])

    # The people in the betrayed land's own houses (and Snooze, Clanghammer's forewoman, at the lighthouse).
    COLD = {
        "clanghammer": {
            "snooze-lh": ("snooze", "I'm still your quartermaster, Lee. But you marched on my home. Give me a while. Hearts take longer to mend than pipes."),
            "in-smelter": ("smelter", "The forge is shut to the lighthouse now. I'm sorry."),
            "in-riveter": ("riveter", "We used to bang our hammers when your boat came in. Not any more."),
        },
        "emberglen": {
            "in-turf1": ("turfer", "I knitted you a scarf once, dear. It's in the drawer. It's still yours, when things are better."),
            "in-turf2": ("sneezer", "Please go, Lee. Not today."),
        },
        "sunmarch": {
            "in-windman": ("windman", "The wind still comes down my tower. It just doesn't feel as cool today."),
            "in-lute": ("luteplayer", "I had a happy song about you. I can't bring myself to play it now."),
        },
        "cloudspire": {
            "in-herder": ("herdgirl", "Dad says we're not to play with the lighthouse lot. I liked playing with you."),
            "in-monk": ("monk2", "Anger is a hot coal. I am trying to put it down. Give me time."),
            "in-teamaker": ("teamaker", "The tea is still hot. The welcome isn't, today."),
        },
    }
    by_id = {a["id"]: a for a in actors}
    for key, people in COLD.items():
        for aid, (who, line) in people.items():
            a = by_id[aid]
            assert not a.get("trader"), aid  # a stall keeper keeps the shop step at the top of their talk
            a["talk"] = [iff({"flag": f"kd.broken.{key}"}, [say(who, line)], a["talk"])]

    # ---------------- the ending: who marches, and what's said at the very end ----------------
    BANNER = {
        "cloudspire": ("sky-boats from Cloudspire", "No sky-boats came from Cloudspire. Lee looks for Pasang's banner on the ridge. It isn't there."),
        "clanghammer": ("riveters from Clanghammer", "No riveters came from Clanghammer. Snooze stands by the fire on her own, looking at the empty space where they should be."),
        "emberglen": ("both clans from Emberglen", "Nobody came from Emberglen. Not Ashfell, not Steamrift."),
        "sunmarch": ("Azar's caravan", "Azar's caravan didn't come. The desert road behind the camp stays empty all night."),
    }
    def march(left):
        came = [BANNER[k][0] for k in LANDS if k not in left] + ["sailors from Tidewhistle", "Frostmoor's hounds", "the Root Warden with a sack of seeds"]
        came = [c[0].upper() + c[1:] if i == 0 else c for i, c in enumerate(came)]
        line = "They came. Nearly all of them. " + ", ".join(came[:-1]) + ", and " + came[-1] + "."
        return [n(line), mood("sad")] + [n(BANNER[k][1]) for k in LANDS if k in left] + [mood("hope")]
    spire = S["toSpire"]
    at = next(i for i, st in enumerate(spire) if st.get("text", "").startswith("They came. All of them."))
    def tree(i=0, left=()):
        if i == len(LANDS): return march(left) if left else [spire[at]]  # nobody broken: the line as it always was
        k = LANDS[i]
        return [iff({"flag": f"kd.broken.{k}"}, tree(i + 1, left + (k,)), tree(i + 1, left))]
    spire[at:at + 1] = tree()

    END = {
        "clanghammer": "In Clanghammer the great engine still turns. Snooze writes to them every week. So far they haven't written back.",
        "emberglen": "In Emberglen the spring stays warm on both sides. But nobody there says Lee's name any more.",
        "sunmarch": "In Sunmarch, the caravans take the long way round the lighthouse now.",
        "cloudspire": "Up on Cloudspire, the herders' summer songs don't have Lee in them any more.",
    }
    MENDED = {
        "clanghammer": "And in Clanghammer, Bodge has painted a little lightning bolt on the great engine. For Lee.",
        "emberglen": "And in Emberglen, Bolli bakes Lee a bun every Lantern Night. Grimma says it's half from her.",
        "sunmarch": "And in Sunmarch, Farrokh's caravans stop at the lighthouse again. Speedy the camel still eats the fence.",
        "cloudspire": "And on Cloudspire, Norbu the yak gives Lee his hat back. It's very wet. It's the best present Lee gets all year.",
    }
    S["riftEnding"] = [sett(**{"kd.endBroken": 0})] + [
        iff({"flag": f"kd.broken.{k}"}, [mood("sad"), n(END[k]), {"add": {"kd.endBroken": 1}}],
            [iff({"flag": f"kd.mended.{k}"}, [mood("tender"), n(MENDED[k])])]) for k in LANDS
    ] + [
        iff({"atLeast": {"kd.endBroken": 2}}, [
            n("Lee broke more than one friendship on the way. Friends you fight are hard to win back. Hard. But not impossible."),
            say(LEE, "Tomorrow, Charlee. We'll start saying sorry tomorrow. One land at a time."),
            n("Charlee leans against him, warm and steady. He'll help."),
        ], [iff({"atLeast": {"kd.endBroken": 1}}, [
            n("Friends you fight are hard to win back. But Lee has a whole lifetime, a golden dog, and a lighthouse that never goes out."),
        ])]),
    ]
    hatch = S["hatch"]
    at = next(i for i, st in enumerate(hatch) if st.get("fade") == "THE END")
    hatch.insert(at, run("riftEnding"))

    # After THE END: Nan tells Lee which lands are still lost, and that the ledger can march on them now.
    nan = next(a for a in actors if a["id"] == "nan-after")
    nan["talk"] = [iff({"flag": f"kd.broken.{k}", "not": f"kd.won.{k}"}, [
        say("nan", f"{NAME[k]} never came back to us, love. It's a sad thing, but there it is. My ledger's Kingdom page will let you march on {NAME[k]} now, if you must. Or leave them be. That's allowed too."),
    ]) for k in LANDS] + nan["talk"]
