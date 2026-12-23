"""Rooms inside the lighthouse's buildings (Mathew 2026-12-23: "it would be good to have places to explore and find things within the hq").

Nan's cottage opens as soon as the lighthouse is Lee's home. The workshop, the kennel, the council hall and the glasshouse open once they
are built (hq.<id>1), from the marker at each one's painted door, and fill up at hq.<id>2 and hq.<id>3. The markers and the cottage door
only work in hq.HQ_STAGES, so nothing here can be reached during the raid, on visiting day or while Lee is away in the east.
Friends found indoors (home=) are there only while they stay at the lighthouse: not travelling with Lee, not guarding a realm.
Called from part1.py after hq.py. Then: collage.py gl-in-hq-cottage gl-in-hq-workshop gl-in-hq-kennel gl-in-hq-hall gl-in-hq-garden
"""
import json, os
import cities, hq

LH = "gl-lighthouse"
OPEN = {"stage": hq.HQ_STAGES}


def add(G):
    n, say, iff, opt, choose, goto, actor = (G[k] for k in ("n", "say", "iff", "opt", "choose", "goto", "actor"))
    C = cities.City(G, "hq"); C.place("hq", "The lighthouse", land="home", region="puddle")

    def grow(room, flag, pic, x, y, w, across=0, deep=1, before="made/crate"):
        """Something that comes with a level. What stands on the floor has a crate in its place until then, so nobody walks into thin air."""
        art = C.roomart[C.rooms[room][0]]; art["items"].append(dict(pic=pic, x=x + 1, y=y + 1, w=w, dy=.1, when={"flag": flag}, **({} if across else {"flat": True})))
        for i in range(across): art["items"].append(dict(pic=before + ":" + (("straw", "books") if room in ("workshop", "hall") else ("straw", "veg"))[(x + i) % 2], x=x + 1 + i, y=y + 1, w=1.0, dy=.08, when={"not": flag}))
        path = os.path.join(cities.MAPS, C.rooms[room][0] + ".json"); d = json.load(open(path)); rows = [list(r) for r in d["rows"]]
        for yy in range(y - deep + 1, y + 1) if across else ():
            for xx in range(x, x + across): assert d["legend"][rows[yy + 1][xx + 1]] == "plank", (room, pic, xx, yy); rows[yy + 1][xx + 1] = "x"; art["covered"].append([xx + 1, yy + 1])
        d["legend"]["x"] = "crate"; d["rows"] = ["".join(r) for r in rows]
        with open(path, "w") as f: json.dump(d, f, indent=1); f.write("\n")

    def home(id, room, x, y, look, *lines):
        """A friend who stays at the lighthouse, in the room that suits them."""
        a = actor(f"hq-in-{id}", *C.at("in:" + room, x, y), look, [say(id, t) for t in lines], None, G["cast"][id]); a["home"] = id; C.actors.append(a)

    # ---------------- the rooms ----------------
    C.room("cottage", "Nan's cottage", ["_________", "_________", "_________", "___tt____", "_________", "b_______m"], tables=["teapot", "mug"], walls=("plaster", "f0e2c4"),
           things=[("made/cottagewindow", 2.6, -1, 1.4), ("made/cottagewindow", 5.6, -1, 1.4), ("made/frame", 4.4, -1, .9), ("made/rug:a83a34", 2, 5, 5), ("made/hearth", 0, 1, 1.8, 2, 2), ("made/bookcase2", 7, 1, 2, 2, 2), ("made/armchair", 2, 2, 1.4, 1)])
    C.room("workshop", "The workshop", ["_________", "_________", "_________", "_________", "_________", "_________"], region="tide", floor="plank", walls=("brick", "b0745a"),
           things=[("made/cottagewindow", 4, -1, 1.4), ("made/frame", 2.4, -1, .9), ("made/workbench", 0, 1, 3, 3, 2), ("made/barrel", 8, 5, 1, 1), ("made/rug:3a6a90", 2.4, 4, 4)])
    grow("workshop", "hq.workshop2", "made/forge", 7, 1, 1.7, 2); grow("workshop", "hq.workshop2", "made/wheel", .6, -1, 1.3)
    grow("workshop", "hq.workshop3", "made/clockwork", 0, 4, 2.2, 2); grow("workshop", "hq.workshop3", "made/anvil", 7, 3, 1.8, 2)
    C.room("kennel", "The critter kennel", ["_________", "_________", "_________", "_________", "_________", "y_______y"], region="tide", floor="plank", tables=["mug"], walls=("wood", "a87848"),
           things=[("made/cottagewindow", 2, -1, 1.4), ("made/cottagewindow", 5.6, -1, 1.4), ("made/hay", 0, 1, 1.1, 1), ("made/hay", 1, 1, 1.1, 1), ("made/barrel", 8, 1, 1, 1), ("made/rug:c08a34", 2.5, 4, 4)])
    grow("kennel", "hq.kennel2", "made/log", 5, 1, 2.6, 3); grow("kennel", "hq.kennel2", "made/cushions:4", 0, 3, 1.9, 2)
    grow("kennel", "hq.kennel3", "made/swing", 7, 3, 2.0, 2); grow("kennel", "hq.kennel3", "made/bunting", 2, -1, 5)
    C.room("hall", "The council hall", ["___________", "___________", "___________", "____ttt____", "___________", "___________", "m_________m"], region="tide", floor="plank", tables=["pie", "mug", "book"], walls=("stone", "c8bca4"),
           things=[("made/cottagewindow", 1.2, -1, 1.4), ("made/cottagewindow", 8.4, -1, 1.4), ("made/hearth", 5, 1, 1.9, 2, 2), ("made/rug:a83a34", 2.5, 5, 6)])
    grow("hall", "hq.hall2", "made/table2:mugs-pie", 0, 3, 2, 2); grow("hall", "hq.hall2", "made/table2:pie-mugs", 9, 3, 2, 2)
    grow("hall", "hq.hall2", "made/banner", 3.4, -1, 1.1); grow("hall", "hq.hall2", "made/banner", 7, -1, 1.1); grow("hall", "hq.hall2", "made/candles", 0, 1, 2, 2)
    C.room("garden", "The glasshouse", ["_________", "_________", "_________", "_________", "_________", "m_______m"], region="tide", floor="plank", walls=("glass", "a8d0c4"),
           things=[("made/potrow", 0, 1, 2.6, 3), ("made/flowerbed:b070c8", 0, 3, 3, 3), ("made/houseplant:1", 8, 1, 1, 1)])
    grow("garden", "hq.garden2", "made/flowerbed:f2a82c", 6, 3, 3, 3); grow("garden", "hq.garden2", "made/potrow", 4, 1, 2.6, 3)
    grow("garden", "hq.garden2", "made/hung", 1, -1, 1.6); grow("garden", "hq.garden3", "made/beehive", 7, 1, 1.2, 1); grow("garden", "hq.garden3", "made/bunting", 2, -1, 5)

    # ---------------- in and out ----------------
    for room, x, y in (("cottage", 13, 5), ("workshop", 25, 9), ("kennel", 5, 13), ("hall", 14, 14), ("garden", 22, 4)):
        mid, ex, h, _ = C.rooms[room]; C.way(mid, ex, h - 1, LH, x, y + 1, "down"); enter = goto(mid, ex, h - 2, "up")
        if room == "cottage":  # its door has always been there: it says what it always said, once, and then it opens
            s = next(s for s in G["steps"] if s["map"] == LH and s["at"] == [x, y]); was = s["do"]
            s["do"] = [iff(OPEN, [iff({"not": "hq.cottage.in"}, was + [G["sett"](**{"hq.cottage.in": True})]), enter], was)]
        else:
            a = next(a for a in C.actors if a["id"] == f"hq-b-{room}"); a["talk"] = [*a["talk"], choose("Go inside?", opt("Go in", [enter]), opt("Not now", []))]

    # ---------------- things to look at, and who's in ----------------
    C.thing("kettle", "in:cottage", 0, 1, "Nan's kettle", ["*Nan's kettle. It hasn't been off the boil since the day she moved in. Nobody is allowed to ask how."])
    C.thing("bench", "in:workshop", 1, 1, "Lee's workbench", ["*Lee's bench. Everything on it is almost finished. Some of it has been almost finished for weeks."])
    C.thing("beds", "in:kennel", 1, 1, "The critters' beds", ["*Every bed has a name chalked over it. One just says BISCUIT THIEF. Charlee looks the other way."])
    C.thing("table", "in:hall", 5, 3, "The long table", ["*Somebody has carved NO ELBOWS into the long table. Somebody else has carved an elbow."])
    C.thing("pots", "in:garden", 1, 1, "Rows of pots", ["*It's warm in here, and it smells of mint. The glass lets the sunlight in, and stops the warm air blowing away."])
    home("lhamo", "cottage", 6, 3, "rc-lhamo", "Tilly and I have been having the same argument about milk for years. We're both enjoying it very much.")
    home("fizz", "workshop", 4, 1, "rc-fizz", "I've given all your spanners names, so they don't get lost. That one's Susan.")
    home("tock", "workshop", 5, 4, "rc-tock", "Nothing to shovel in here, so I've been sweeping. It's like shovelling, only politer.")
    home("mo", "kennel", 3, 2, "rc-mo", "Shh! Zoom's asleep in somebody's slipper. If you see anyone hopping, you don't know anything.")
    home("wren", "kennel", 5, 4, "wren", "They all like to sleep facing the door. They want to be the first to see who's come home.")
    home("crumb", "hall", 3, 2, "rc-crumb", "Sit down, love, before it goes cold. Then sit down again. There's pudding.")
    home("bertram", "hall", 8, 5, "bertram", "I carried this table in all by MYSELF! Then they said it was the wrong way round. So I carried it out, and I carried it in again!")
    home("roya", "garden", 4, 3, "rc-roya", "Don't pull that one up! It isn't a weed. It's a carrot with big ideas.")
    home("hesketh", "garden", 5, 4, "rc-hesketh", "The bees do the flowers, and I do the toast. We all know our jobs.")

    # ---------------- written out and checked ----------------
    p = os.path.join(cities.HERE, "interiors.json"); d = json.load(open(p)); d.update({mid: r for mid, _e, _h, r in C.rooms.values()})
    with open(p, "w") as f: json.dump(d, f, indent=1)
    with open(os.path.join(cities.HERE, "city_art", "hq.json"), "w") as f: json.dump(C.roomart, f); f.write("\n")
    C.check(); print(f"The lighthouse: {len(C.rooms)} rooms")
