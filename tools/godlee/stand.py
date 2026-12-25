"""Whoever the words name is standing there, and nobody stands in two places at once.
(Mathew, 24 December, about the Mayor's line: "Big Bertram doesn't exist. He's not by the well." The audit that night found the rest.)
Runs after every part has placed its people."""

def add(G):
    actors, S = G["actors"], G["S"]; actor, say, n, run, iff, sett, choose, opt = (G[k] for k in ("actor", "say", "n", "run", "iff", "sett", "choose", "opt"))
    by = {a["id"]: a for a in actors}
    def when(id, **w): by[id]["when"] = {**(by[id].get("when") or {}), **w}
    def stages(id): s = by[id]["when"]["stage"]; return [s] if isinstance(s, str) else list(s)
    def less(id, *g): when(id, stage=[s for s in stages(id) if s not in g])
    def more(id, *g): when(id, stage=[*stages(id), *(s for s in g if s not in stages(id))])
    def nots(id, *f): o = (by[id].get("when") or {}).get("not", []); when(id, **{"not": [*([o] if isinstance(o, str) else o), *f]})
    def put(*a): actors.append(actor(*a)); by[a[0]] = actors[-1]
    span = lambda a, b: [f"g{i}" for i in range(a, b + 1)]
    PB, LH, LAMP, CS, TH, EM, FM = "gl-puddlebrook", "gl-lighthouse", "gl-lamproom", "gl-cloudspire", "gl-tidewhistle", "gl-emberglen", "gl-frostmoor"

    # the end of the sky trail: Nan with her flask of tea
    less("nan", "g25"); put("nan-trail", "gl-skytrail", 30, 5, "nan", [say("nan", "Mind the edge, dear.")], {"stage": "g25"})
    # Jude's photograph of the pigeon on Kade's head
    put("kade-pigeon", CS, 17, 10, "kade", [say("kade", "Has it gone? It's gone. It hasn't gone.")], {"stage": "g27", "flag": "glFamilyCome", "not": ["glPipGone", "glClashNight"]})
    # the visit home: Kade hangs back by the east road
    put("kade-v", PB, 30, 13, "kade", [say("kade", "Take your time. I'll be on the road.")], {"stage": "g31"})
    # the lighthouse is Nan's: she is there until the raid; the council sits upstairs, not in the yard as well
    CO = {"snooze": (9, 3), "marisol": (3, 2), "brakk": (9, 5), "mayor": (3, 7)}
    when("nan-lh", stage=[*span(30, 35), *span(37, 70)])
    put("nan-table", LAMP, 3, 5, "nan", [say("nan", "Keeper's chair. Mine.")], {"stage": ["g30", "g36"]})
    for who, (x, y) in CO.items():
        less(f"{who}-lh", "g36"); put(f"{who}-table", LAMP, x, y, who, [say(who, {"snooze": "Fourteen spoons. I counted twice.", "marisol": "Which chair's mine again, mate?", "brakk": "Good chair. Strong.", "mayor": "ANNOUNCING... the council!"}[who])], {"stage": "g36", "flag": f"chair.{who}"})
    # Captain Ami jumps down out of the fog
    fog = _find(S["fog"], "A woman in a long blue coat jumps down."); fog[0].insert(fog[1], sett(glAmiLands=True))
    put("marisol-lands", LH, 15, 19, "marisol", [say("marisol", "Finest navigator in Haloria. Which way's north?")], {"stage": "g35", "flag": "glAmiLands", "not": "chair.marisol"})
    less("marisol-lh", "g110")  # she is in Puddlebrook and at the lamp room door then
    # the bell tower's two guards
    for i, x in enumerate((15, 17)): put(f"tower-guard{i}", TH, x, 7, "scout", [n("The trooper stares straight ahead. His nose is itching. You can tell.")], {"stage": ["g40", "g41", "g42"], "not": "glBellRung"}, "A grey trooper")
    # the debate: the two clan heads at the Speaking Rock, each with somebody from home
    nots("grimma", "glDebateOn"); nots("bolli", "glDebateOn")
    for id, x, y, look, who, line in (("grimma-rock", 14, 4, "grimma", "grimma", "Say your piece, boy."), ("bolli-rock", 18, 4, "bolli", "bolli", "I've brought buns. In case.")): put(id, EM, x, y, look, [say(who, line)], {"stage": "g53", "flag": "glDebateOn"})
    put("rock-ash", EM, 13, 5, "eg-shep", [n("He has come to shout. He is waiting for his turn.")], {"stage": "g53", "flag": "glDebateOn"}, "An Ashfell shepherd"); put("rock-steam", EM, 19, 5, "eg-washer", [n("She has come to shout as well. She has brought a list.")], {"stage": "g53", "flag": "glDebateOn"}, "A Steamrifter")
    # Sergeant Slag and his diggers on the lava field
    put("slag-field", EM, 24, 3, "scout", [], {"stage": "g54"}, "Sergeant Slag"); put("slag-digger", EM, 22, 3, "scout", [], {"stage": "g54"}, "A grey digger")
    # before the eastern road: Kade, on the grass by the tower
    put("kade-east", LH, 14, 10, "kade", [say("kade", "They own the sky out there. For now.")], {"stage": "g60"})
    nots("azar", "azar.meets")
    # the ice gorge: the sledges on the far side, and the troopers loading them
    for i, (x, y, look, nm, t) in enumerate(((18, 6, "scout", "A grey trooper", []), (20, 8, "scout", "A grey trooper", []), (19, 5, "fm-sled", "A grey sledge", []), (21, 7, "fm-sled", "A grey sledge", []))): put(f"gorge{i}", "gl-icegorge", x, y, look, t, {"stage": "g65"}, nm)
    put("oyun-kade", FM, 8, 12, "oyun", [say("oyun", "Sit still, Kade. Bandages don't tie themselves.")], {"stage": "g67"})
    # the patrol at the river crossing
    for i, y in enumerate((5, 8)): put(f"patrol{i}", "gl-eastroad", 21, y, "scout", [], {"stage": "g81"}, "A grey trooper")
    # the second Lantern Night: everybody the words name
    put("granny-ln2", PB, 13, 14, "granny", [say("granny", "Eat something! There's enough for the whole of Haloria. I made sure.")], {"stage": "g108"})
    put("grandad-ln2", PB, 14, 14, "grandad", [say("grandad", "Fourteenth hole, Charlee. Listen. This is the good bit.")], {"stage": "g108"})
    put("nan-ln2", PB, 13, 10, "nan", [say("nan", "Well. Look at that.")], {"stage": "g108"})
    put("pottle-ln2", PB, 21, 8, "pottle", [say("pottle", "Hmm.")], {"stage": "g108"}); put("skye-ln2", PB, 20, 8, "skye", [say("skye", "Tip. Hop, hop. Spin.")], {"stage": "g108"})
    put("pottle-after", PB, 21, 8, "pottle", [say("pottle", "Hmm!"), choose("Mr Pottle taps his cap, then points at Lee. A game?", opt("Play Mr Pottle Says", [{"minigame": "pottle"}]), opt("Not now", [say("pottle", "Hmm.")]))], {"stage": "g110"})

    def slip(script, line, *steps):  # these steps go in just before that line
        l, i = _find(S[script], line); l[i:i] = steps
    AR, QY, goto, fade = "gl-arena", "gl-quarry", G["goto"], G["fade"]
    # Daddy and Jude come down the quarry slope
    slip("star", "A lantern bobs down the quarry slope.", sett(glDadQuarry=True))
    put("dad-quarry", QY, 7, 8, "dad", [say("dad", "Home. Bed. All of you.")], {"stage": "g6", "flag": "glDadQuarry"}); put("jude-quarry", QY, 8, 9, "jude", [say("jude", "Lead on, old chap!")], {"stage": "g6", "flag": "glDadQuarry"})
    # behind the stands: Brakk with Midge, and Kade, then out on to the sand again
    slip("backstage", "Between rounds, Lee goes looking for water", fade("Behind the stands."), goto(AR, 10, 14, "left"), sett(glBackstage=True))
    put("brakk-back", AR, 8, 13, "brakk", [], {"stage": "g27", "flag": "glBackstage"}); put("midge-back", AR, 7, 14, "hg-twin1", [], {"stage": "g27", "flag": "glBackstage"}, "Midge")
    slip("backstage", "Kade appears at Lee's elbow", sett(glKadeBack=True)); put("kade-back", AR, 12, 14, "kade", [], {"stage": "g27", "flag": ["glBackstage", "glKadeBack"]})
    for way in (o["do"] for st in S["backstage"] for o in st.get("options", [])):
        i = next(i for i, st in enumerate(way) if "battle" in st or "waves his arms" in str(st.get("text"))); way[i:i] = [sett(glBackstage=False), goto(AR, 8, 9, "up")]  # clear of where Nan will walk out
    # the last joke needs its egg: Bertram comes down the path, hat off
    slip("hatch", "Then Big Bertram comes puffing", sett(glBertramBald=True)); put("bertram-q", QY, 5, 8, "bertram", [say("bertram", "Warm night, isn't it?")], {"stage": "g109", "flag": "glBertramBald"}, "Big Bertram")
    slip("hatch", "The egg splits open", sett(glHatched=True))
    # the raid: Skarra and her troopers on the sand, and Jude marching out to meet them
    slip("raid", "There you are, lightbulb boy", sett(glRaidOn=True)) if _find(S["raid"], "There you are, lightbulb boy") else slip("raid", "\"There you are, lightbulb boy", sett(glRaidOn=True))
    put("skarra-raid", AR, 10, 7, "skarra", [], {"stage": "g27", "flag": "glRaidOn", "not": "glNanDome"}, "Commander Skarra")
    for i, (x, y) in enumerate(((6, 6), (14, 6), (16, 8))): put(f"trooper-raid{i}", AR, x, y, "scout", [], {"stage": "g27", "flag": "glRaidOn", "not": "glNanDome"}, "A grey trooper")
    slip("raid", "And Jude, who has never been scared", sett(glJudeOut=True)); put("jude-raid", AR, 9, 8, "jude", [], {"stage": "g27", "flag": ["glRaidOn", "glJudeOut"], "not": "glJudeSafe"})

    for way in (o["do"] for st in S["raid"] for o in st.get("options", [])):  # beaten, they go back up their ropes
        for st in way:
            if "battle" in st: st["win"].insert(0, sett(glRaidOn=False))

    # nobody is up in the square and down in the harbour, or out in Brookside, at the same time
    for id, up in (("hb-salt", ("g1", "g2", "g3", "g8", "g9", "g10")), ("hb-mo", ("g1", "g2", "g3", "g8", "g9", "g10")), ("hb-pottle", ("g1", "g2", "g3", "g8", "g9", "g31", "g108", "g110")),
                   ("bs-granny", ("g31", "g108", "g109", "g110")), ("bs-grandad", ("g31", "g108", "g109", "g110"))):
        assert "stage" not in (by[id].get("when") or {}), id; when(id, stage=[g for g in span(1, 110) if g not in up])
    # Mrs Crumb and Old Salt keep their own faces: these people used to borrow them
    for id, look in {'in-clerk': 'hg-clerk', 'in-weaver': 'cs-dechen', 'in-pressman': 'hg-miller', 'in-turf1': 'eg-runa', 'in-hotbread': 'eg-bunner', 'in-turf2': 'eg-washer', 'in-rope': 'eg-pipes', 'bs-mill': 'ch-miller', 'liftman': 'cs-warden', 'fm1': 'fm-herder1',
                     'grey1': 'ch-gran2', 'grey2': 'ch-shopper', 'in-grey1': 'ch-tea', 'in-grey2': 'ch-carter', 'in-grey3': 'hg-bargee', 'gloam-grey1': 'ch-carter2'}.items(): by[id]["look"] = look
    # and nobody on a tile another person already has, at the same time
    seen = {}
    for a in actors:
        if a.get("look") == "glint": continue
        for g in (lambda s: [s] if isinstance(s, str) else s)((a.get("when") or {}).get("stage", [])): seen.setdefault((a["map"], a["x"], a["y"], g), []).append(a["id"])
    mine = {"nan-trail", "kade-pigeon", "kade-v", "nan-table", "marisol-lands", "grimma-rock", "bolli-rock", "rock-ash", "rock-steam", "kade-east", "oyun-kade", "granny-ln2", "grandad-ln2", "nan-ln2", "pottle-ln2", "skye-ln2", "pottle-after"}
    clash = {k: v for k, v in seen.items() if len(v) > 1 and mine & set(v)}; assert not clash, clash


def _find(steps, text):
    """The list and place of the line that starts with these words."""
    for i, st in enumerate(steps):
        if str(st.get("text", "")).startswith(text): return steps, i
        for k in ("then", "else", "do", "win", "lose"):
            if isinstance(st.get(k), list):
                r = _find(st[k], text)
                if r: return r
        for o in st.get("options", []):
            r = _find(o["do"], text)
            if r: return r
    return None
