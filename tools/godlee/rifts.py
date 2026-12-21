"""God Lee's rifts with allies (Mathew 21 December 2026): Lee "can only attack an allied nation at certain points in the
game when either Lee or the nation do something that is diplomatically something the other disagrees with. These
should always be story points and do not necessarily have to happen with every nation." If Lee does attack, that
nation's people speak differently, and the ending changes with the alliances he has broken.

Four story points, each an envoy at the lighthouse in a stage window, ending in a choice:
  Clanghammer (Part 3 to 4): Foreman Bodge wants to sell the engine's coal to the Armada.
  Emberglen (after Part 5): Chief Grimma wants to dam the shared spring.
  Sunmarch (Part 6): Caravan Boss Farrokh wants Lee to stop sending water to Frostmoor.
  Cloudspire (once Lee holds Yak Pass): Elder Pasang wants the yaks' summer grazing back.
Flags (src/edition/kingdom.ts reads and writes these too):
  kd.rift.<nation>     set here on the hard choice: the ledger's Kingdom page lets Lee march on that nation.
  kd.broken.<nation>   set by the rules when Lee attacks an ally; read here.
  kd.own.yak-pass      "lee" once Lee has claimed Yak Pass from the snow bandits.
  riftScene.<nation>   "talked" or "rift": the scene has been played (the envoy goes home).
  kd.grazing.cloudspire  Lee gave the Cloudspire yaks their summer grazing on Yak Pass.
Called from part1.py last, after every actor is in place (it wraps some of their talk).
"""
from company import stages

HQ = stages(30, 69) + stages(100, 110)
LH, CH, EM, SM, CS = "gl-lighthouse", "gl-clanghammer", "gl-emberglen", "gl-sunmarch", "gl-cloudspire"
NATIONS = ["clanghammer", "emberglen", "sunmarch", "cloudspire"]
def after(a): return [s for s in HQ if int(s[1:]) >= a]


def add(G):
    say, n, sett, toast, iff, opt, choose, actor, run = (G[k] for k in ("say", "n", "sett", "toast", "iff", "opt", "choose", "actor", "run"))
    S, actors, cast = G["S"], G["actors"], G["cast"]
    LEE, CHARLEE = G["LEE"], G["CHARLEE"]
    cast.update({"bodge": "Foreman Bodge", "pasang": "Elder Pasang", "farrokh": "Caravan Boss Farrokh"})  # Farrokh, not Speedy Azar: Azar may already have joined Lee by Part 6

    def stakes(nation, what):
        return [
            n(f"This is a disagreement. {nation} is Lee's friend, but {what}"),
            n(f"If Lee digs his heels in, {nation} and the lighthouse fall out. Then Nan's ledger, on its Kingdom page, would let Lee march on {nation}'s lands."),
            n("But friends you fight are very, very hard to win back."),
        ]

    def rifted(key, nation, leave):
        return [*leave, sett(**{f"kd.rift.{key}": True, f"riftScene.{key}": "rift"}),
                toast(f"A rift with {nation}. Nan's ledger, Kingdom page: you could march on them now. Or make peace.")]

    # ---------------- Clanghammer: coal for the grey ships ----------------
    S["riftClang"] = [
        n("A big man in a leather apron is waiting by the lighthouse door. Every bit of him is black with coal dust, except two very white eyeballs."),
        n("Charlee sniffs his boots and sneezes a little black cloud."),
        say("bodge", "Foreman Bodge, from Clanghammer. With Snooze up here at your lighthouse, the guild put me in charge of the coal."),
        say("bodge", "Good news, lad! The grey ships want coal. Heaps of it. And they'll pay in gold. Heaps of THAT."),
        say(LEE, "The Armada? Bodge, coal is what makes their ships go! They turned Greyford grey!"),
        say("bodge", "Gold's gold. Clanghammer needs new pipes. And I need a bath. Gold buys baths."),
        n("Charlee sneezes again. Another little black cloud. Bodge waves it away and makes it worse."),
        *stakes("Clanghammer", "selling coal to the Armada would help the grey ships come back."),
        choose("What does Lee say to Bodge?",
            opt("Talk him out of it", [
                say(LEE, "If the grey ships get your coal, they'll fly straight back to Clanghammer. Then who's going to buy your pipes?"),
                say("bodge", "...Hm. I hadn't thought of that bit."),
                say("bodge", "All right. No coal for the grey ships. Snooze would have clipped my ear anyway. She can do it in her sleep. Literally."),
                n("Bodge shakes Lee's hand. Hard. Lee's hand comes back black. Charlee licks it clean, and sneezes."),
                sett(**{"riftScene.clanghammer": "talked"}),
            ]),
            opt("\"Then we're not friends on this\"", rifted("clanghammer", "Clanghammer", [
                say(LEE, "If you sell coal to the Armada, Bodge, then we're not friends on this. Not one bit."),
                say("bodge", "Then we're not. Clanghammer sells to who it likes."),
                n("Bodge stomps off down the path in a huff. Literally: a little puff of coal dust follows him all the way to the jetty."),
            ]))),
    ]

    # ---------------- Emberglen: a dam on the shared spring ----------------
    S["riftEmber"] = [
        n("Chief Grimma of Ashfell comes up the lighthouse path, red as a beetroot. She stops every ten steps to puff."),
        say("grimma", "Two hundred and... HUFF... twelve steps. Who builds a lighthouse on a mountain?"),
        say(LEE, "Lightkeepers. Three hundred years ago. Hello, Chief Grimma!"),
        say("grimma", "Emberglen's chiefs take turns to decide things. It's my turn. So: we're putting the fence back across the great spring. And a dam on our half."),
        say(LEE, "But we proved it's ONE spring! One reservoir of water underground, warmed by one magma chamber. If you dam your half, Steamrift's half goes cold."),
        say("grimma", "Their half going cold is not my problem. It's their problem. That's what halves are FOR."),
        n("Charlee lies down on Grimma's foot, like a big warm draught excluder. She pretends not to like it."),
        *stakes("Emberglen", "Lee thinks a dam on the shared spring is unfair to Steamrift. That's taking, not sharing."),
        choose("What does Lee say to Grimma?",
            opt("Talk her round", [
                say(LEE, "Remember how cross you were when you thought Steamrift was stealing YOUR heat? A dam would make Bolli feel exactly like that."),
                say("grimma", "...Hmph. That's a sneaky good point. I hate sneaky good points."),
                say("grimma", "No dam. But Bolli owes me a bun. A big one. With the crunchy bits."),
                n("Grimma stomps back down all two hundred and twelve steps, counting them out loud. Charlee walks her to the bottom."),
                sett(**{"riftScene.emberglen": "talked"}),
            ]),
            opt("\"Then we're not friends on this\"", rifted("emberglen", "Emberglen", [
                say(LEE, "If you dam the spring, Chief Grimma, then we're not friends on this. Steamrift is my friend too."),
                say("grimma", "Then we're not. And I'm not climbing those steps again. Ever. HUFF."),
                n("Charlee has to get off her foot. He looks very sorry about it."),
            ]))),
    ]

    # ---------------- Sunmarch: water for Frostmoor ----------------
    S["riftSun"] = [
        n("Caravan Boss Farrokh ties his camel to the lighthouse fence. The camel starts eating the fence."),
        say("farrokh", "Lee. Your lighthouse has been sending barrels of our well water north to Frostmoor."),
        say(LEE, "Their water's frozen solid, Mr Farrokh. You have to melt snow on a fire, and there's hardly any wood on the moor."),
        say("farrokh", "And our water comes from deep under the mountains, all the way along the qanat. It's Sunmarch's. Stop sending it. That's not a question."),
        n("Crunch. The camel has eaten a whole fence post. It looks at Lee as if to say: what?"),
        say(LEE, "Your camel's eating my fence."),
        say("farrokh", "He's called Speedy. Like the runner. He eats speedily."),
        *stakes("Sunmarch", "they want Lee to stop helping Frostmoor. Lee thinks the herders there still need the water."),
        choose("What does Lee say to Farrokh?",
            opt("Find a way to share", [
                say(LEE, "What if Frostmoor sends you something back? Thick felt and warm wool. The desert gets freezing at night."),
                say("farrokh", "It does. No clouds to tuck the warmth in, so it all floats off into the sky. My toes know it well."),
                say("farrokh", "Fine. Water for wool. A fair trade. Speedy, we're going."),
                n("Speedy the camel takes one more fence post for the road."),
                sett(**{"riftScene.sunmarch": "talked"}),
            ]),
            opt("\"No. Frostmoor needs it\"", rifted("sunmarch", "Sunmarch", [
                say(LEE, "I'm not stopping, Mr Farrokh. Not while the herders are thirsty."),
                say("farrokh", "Then we're not friends on this, Lee. Sunmarch looks after Sunmarch."),
                n("She unties the camel. The camel keeps the bit of fence it was chewing. Lee decides not to argue about that as well."),
            ]))),
    ]

    # ---------------- Cloudspire: the yaks' summer grass on Yak Pass ----------------
    S["riftCloud"] = [
        n("An old herder in a yak-wool hat is waiting by the lighthouse door. Behind him stands an enormous shaggy yak, wearing a bell and a look of deep disappointment."),
        say("pasang", "I am Pasang, elder of the Cloudspire herders. And this is Norbu. You have taken Yak Pass."),
        say(LEE, "We chased the snow bandits out! They were pinching everyone's stuff."),
        say("pasang", "Thank you for that. Truly. But every summer our yaks go up to Yak Pass to eat the high grass. Now your flag is on it."),
        say("pasang", "Norbu does not know what a flag is. Norbu only knows he is hungry."),
        n("Norbu leans over and eats Lee's hat. Then he gives it back. It's very wet."),
        n("Lee won Yak Pass fair and square. But Cloudspire's herders have grazed it every summer for ever."),
        *stakes("Cloudspire", "Lee wants to keep the pass he fought for, and the herders want their summer grass."),
        choose("What does Lee say to Pasang?",
            opt("Let the yaks graze there every summer", [
                say(LEE, "Norbu and all his friends can graze Yak Pass every summer. My flag doesn't mind sharing."),
                say("pasang", "Then my yaks thank you. Mostly by eating."),
                n("Norbu licks Lee from chin to eyebrow. It's like being hugged by a wet carpet."),
                sett(**{"riftScene.cloudspire": "talked", "kd.grazing.cloudspire": True}),
            ]),
            opt("\"Sorry. Yak Pass is ours now\"", rifted("cloudspire", "Cloudspire", [
                say(LEE, "Sorry, Pasang. We fought the bandits for it. Yak Pass belongs to the lighthouse now."),
                say("pasang", "Then we are not friends on this, Lee. Norbu will be sad. So will I."),
                n("Norbu gives a long, sad MMMRRF and plods away. He does not give back the hat this time."),
            ]))),
    ]

    # The envoys, at the lighthouse in their window until their scene is played (free grass tiles beside the path).
    actors.extend([
        actor("rift-bodge", LH, 5, 9, "riveter", [run("riftClang")], {"stage": ["g37", "g38", "g39"], "not": "riftScene.clanghammer"}, "Foreman Bodge"),
        actor("rift-grimma", LH, 8, 11, "grimma", [run("riftEmber")], {"stage": ["g56", "g57", "g58", "g59"], "not": "riftScene.emberglen"}, "Chief Grimma"),
        actor("rift-farrokh", LH, 11, 11, "sunny", [run("riftSun")], {"stage": stages(64, 69), "not": "riftScene.sunmarch"}, "Caravan Boss Farrokh"),
        actor("rift-pasang", LH, 18, 8, "fisher", [run("riftCloud")], {"stage": HQ, "eq": {"kd.own.yak-pass": "lee"}, "not": "riftScene.cloudspire"}, "Elder Pasang"),
    ])

    # Each nation's leader at home: friendly, wary while a rift is open, cold and sad if Lee marched on them.
    def mood3(key, cold, wary, warm):
        return [iff({"flag": f"kd.broken.{key}"}, cold, [iff({"flag": f"kd.rift.{key}"}, wary, warm)])]
    actors.extend([
        actor("bodge-home", CH, 20, 8, "riveter", mood3("clanghammer",
            [say("bodge", "You marched on our town, Lee. We're still sweeping up. Even the soot is sad, and soot is never sad."),
             n("Bodge turns his back. A small black cloud drifts off him and droops.")],
            [say("bodge", "Not friends on this, lad. Not yet. Mind the coal dust on your way out.")],
            [say("bodge", "No coal for the grey ships. Snooze checked. Twice. In her sleep."), n("Charlee sneezes a little black cloud. Bodge looks proud.")]),
            {"stage": after(37), "flag": "riftScene.clanghammer"}, "Foreman Bodge"),
        actor("grimma-home", EM, 7, 11, "grimma", mood3("emberglen",
            [say("grimma", "You sent soldiers into our valley, Lee. Ashfell and Steamrift agree about one thing now. It isn't a happy thing."),
             say("grimma", "Go on home. Maybe one day you'll climb back up here and say sorry. I'll count your steps.")],
            [say("grimma", "Still cross, Lee. HUFF. Very cross. I'm huffing on purpose this time.")],
            [say("grimma", "The spring's warm on both sides. I check every morning. With my toe.")]),
            {"stage": after(56)}, "Chief Grimma"),
        actor("bolli-home", EM, 25, 11, "bolli", mood3("emberglen",
            [say("bolli", "No bun today, Lee. Sorry. I don't feel like sharing with you just now."), n("He eats the bun himself, very slowly and very sadly.")],
            [say("bolli", "Half a bun. That's all you get while you and Grimma are cross. It's a small half.")],
            [say("bolli", "Bun? Baked in the hot ground all day. Grimma had three. She says she had one.")]),
            {"stage": after(56)}, "Chief Bolli"),
        actor("farrokh-home", SM, 15, 7, "sunny", mood3("sunmarch",
            [say("farrokh", "My caravans don't stop for the lighthouse any more, Lee. Maybe one day. Not today."),
             n("Speedy the camel turns round and shows Lee his bottom. It's the rudest thing a camel can do, and he knows it.")],
            [say("farrokh", "Not friends on this. Speedy agrees. He's eaten your name off the sign.")],
            [say("farrokh", "Speedy says hello. Speedy also says your fence was delicious.")]),
            {"stage": after(63)}, "Caravan Boss Farrokh"),
        actor("pasang-home", CS, 22, 10, "fisher", mood3("cloudspire",
            [say("pasang", "You marched on Cloudspire, Lee. My yaks have forgotten your name. I haven't. Not yet."),
             n("Norbu is wearing Lee's old hat. He won't look at Lee. He's very good at not looking.")],
            [say("pasang", "Not friends on this, Lee. Norbu is sulking. Yaks sulk for a long time. So do old men.")],
            [say("pasang", "Norbu is fat and happy on the Yak Pass grass. He says thank you. With his mouth full.")]),
            {"stage": HQ, "flag": "riftScene.cloudspire"}, "Elder Pasang"),
    ])

    # The people in the betrayed nation's own houses (and Snooze, Clanghammer's forewoman, at the lighthouse).
    COLD = {
        "clanghammer": {
            "snooze-lh": ("snooze", "I'm still your quartermaster, Lee. But you marched on my home. Give me a while. Hearts take longer to mend than pipes."),
            "in-smelter": ("smelter", "The forge is shut to the lighthouse. Sorry. I'm only allowed to say sorry quietly."),
            "in-riveter": ("riveter", "We used to bang our hammers when your boat came in. Today we're just... holding them."),
        },
        "emberglen": {
            "in-turf1": ("turfer", "I knitted you a scarf once, dear. I'm keeping it in the drawer for now. It's still yours. Just not today."),
            "in-turf2": ("sneezer", "ACHOO. Even my sneezes are cross with you. That one was very cross."),
        },
        "sunmarch": {
            "in-windman": ("windman", "The wind still comes down my tower. It just doesn't feel as cool today."),
            "in-lute": ("luteplayer", "I had a happy song about you. Now I can only remember the sad verse. It's mostly humming."),
        },
        "cloudspire": {
            "in-herder": ("herdgirl", "Dad says we're not to play with the lighthouse lot. I liked playing with you. Even when you lost."),
            "in-monk": ("monk2", "Anger is a hot coal. I am trying to put it down. It is taking a while. Ouch."),
            "in-teamaker": ("teamaker", "The tea is still hot. The welcome isn't, today. Here. Have a lukewarm biscuit."),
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
        "cloudspire": ("sky-boats from Cloudspire", "No sky-boats came from Cloudspire. Somewhere far off, Lee hears a yak go MMMRRF. It sounds a lot like \"no\"."),
        "clanghammer": ("riveters from Clanghammer", "No riveters came from Clanghammer. Snooze stands by the fire on her own, and for once she doesn't nod off."),
        "emberglen": ("both clans from Emberglen", "Nobody came from Emberglen. Not Ashfell, not Steamrift. Not even one bun."),
        "sunmarch": ("Farrokh's caravan", "Farrokh's caravan didn't come. Out on the ridge there's one lonely fence post with camel teeth marks in it."),
    }
    def march(left):
        came = [BANNER[k][0] for k in NATIONS if k not in left] + ["sailors from Tidewhistle", "Frostmoor's hounds", "the Root Warden with a sack of seeds"]
        came = [c[0].upper() + c[1:] if i == 0 else c for i, c in enumerate(came)]
        line = "They came. " + "Nearly all of them. " + ", ".join(came[:-1]) + ", and " + came[-1] + "."
        return [n(line)] + [n(BANNER[k][1]) for k in NATIONS if k in left]
    spire = S["toSpire"]
    at = next(i for i, st in enumerate(spire) if st.get("text", "").startswith("They came. All of them."))
    def tree(i=0, left=()):
        if i == len(NATIONS): return march(left) if left else [spire[at]]  # nobody broken: the line as it always was
        k = NATIONS[i]
        return [iff({"flag": f"kd.broken.{k}"}, tree(i + 1, left + (k,)), tree(i + 1, left))]
    spire[at:at + 1] = tree()

    END = {
        "clanghammer": "In Clanghammer the great engine still purrs. Snooze writes to them every week. So far they've written back once. It said \"Hm\". That's a start.",
        "emberglen": "In Emberglen the spring stays warm on both sides. One day, Bolli says, he'll bake Lee a bun again. A small one. With crunchy bits.",
        "sunmarch": "In Sunmarch, Farrokh's caravans go the long way round the lighthouse. But Speedy the camel still stops to look. Camels don't hold grudges for long. Only fence posts.",
        "cloudspire": "Up on Cloudspire, Norbu the yak is still wearing Lee's hat. Pasang says that means he hasn't forgotten Lee. Not quite.",
    }
    S["riftEnding"] = [sett(**{"kd.endBroken": 0})] + [
        iff({"flag": f"kd.broken.{k}"}, [n(END[k]), {"add": {"kd.endBroken": 1}}]) for k in NATIONS
    ] + [
        iff({"atLeast": {"kd.endBroken": 2}}, [
            n("Lee broke more than one friendship on the way. That's the thing about friends: they're hard to win back. Hard. Not impossible."),
            say(LEE, "Tomorrow, Charlee. We'll start saying sorry tomorrow. One realm at a time."),
            n("Charlee wags his tail so hard he falls over. He thinks that's a brilliant plan."),
        ], [iff({"atLeast": {"kd.endBroken": 1}}, [
            n("Friends you fight are hard to win back. But Lee has a whole lifetime, a golden dog, and a lighthouse that never goes out."),
        ])]),
    ]
    hatch = S["hatch"]
    at = next(i for i, st in enumerate(hatch) if st.get("fade") == "THE END")
    hatch.insert(at, run("riftEnding"))
