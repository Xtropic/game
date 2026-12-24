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
        for i in range(across):
            for back in range(deep): art["items"].append(dict(pic=before + ":" + (("straw", "books") if room in ("workshop", "hall") else ("straw", "veg"))[(x + i + back) % 2], x=x + 1 + i, y=y + 1 - back, w=1.0, dy=.08, when={"not": flag}))
        path = os.path.join(cities.MAPS, C.rooms[room][0] + ".json"); d = json.load(open(path)); rows = [list(r) for r in d["rows"]]
        for yy in range(y - deep + 1, y + 1) if across else ():
            for xx in range(x, x + across): assert d["legend"][rows[yy + 1][xx + 1]] == "plank", (room, pic, xx, yy); rows[yy + 1][xx + 1] = "x"; art["covered"].append([xx + 1, yy + 1])
        d["legend"]["x"] = "crate"; d["rows"] = ["".join(r) for r in rows]
        with open(path, "w") as f: json.dump(d, f, indent=1); f.write("\n")

    def home(id, room, x, y, look, *lines):
        """A friend who stays at the lighthouse, in the room that suits them."""
        a = actor(f"hq-in-{id}", *C.at(room if room.startswith("gl-") else "in:" + room, x, y), look, [say(id, t) for t in lines], None, G["cast"][id]); a["home"] = id; C.actors.append(a)

    # ---------------- the rooms ----------------
    C.room("cottage", "Nan's cottage", ["_________", "_________", "_________", "___tt____", "_________", "b_______m"], tables=["teapot", "mug"], walls=("plaster", "f0e2c4"),
           things=[("made/cottagewindow", 2.6, -1, 1.4), ("made/cottagewindow", 5.6, -1, 1.4), ("made/frame", 4.4, -1, .9), ("made/rug:a83a34", 2, 5, 5), ("made/hearth", 0, 1, 1.8, 2, 2), ("made/bookcase2", 7, 1, 2, 2, 2), ("made/armchair", 3, 2, 1.4, 1), ("made/kettle", 2, 1, .95, 1)])
    C.room("workshop", "The workshop", ["_________", "_________", "_________", "_________", "_________", "_________"], region="tide", floor="plank", walls=("brick", "b0745a"),
           things=[("made/cottagewindow", 4, -1, 1.4), ("made/frame", 2.4, -1, .9), ("made/workbench", 0, 1, 3, 3, 2), ("made/barrel", 8, 5, 1, 1), ("made/rug:3a6a90", 2.4, 4, 4)])
    grow("workshop", "hq.workshop2", "made/forge", 7, 1, 1.7, 2, 2); grow("workshop", "hq.workshop2", "made/wheel", .6, -1, 1.3)
    grow("workshop", "hq.workshop3", "made/clockwork", 0, 4, 2.0, 2, 2); grow("workshop", "hq.workshop3", "made/anvil", 7, 3, 1.8, 2)
    C.room("kennel", "The critter kennel", ["_________", "_________", "_________", "_________", "_________", "y_______y"], region="tide", floor="plank", tables=["mug"], walls=("wood", "a87848"),
           things=[("made/cottagewindow", 2, -1, 1.4), ("made/cottagewindow", 5.6, -1, 1.4), ("made/hay", 0, 1, 1.1, 1), ("made/hay", 1, 1, 1.1, 1), ("made/barrel", 8, 4, 1, 1)])
    grow("kennel", "hq.kennel2", "made/log", 5, 1, 2.6, 3); grow("kennel", "hq.kennel2", "made/cushions:4", 0, 3, 1.9, 2)
    grow("kennel", "hq.kennel3", "made/cushions", 7, 3, 1.9, 2); grow("kennel", "hq.kennel3", "made/bunting", 2, -1, 5)
    C.room("hall", "The council hall", ["___________", "___________", "___________", "____ttt____", "___________", "___________", "m_________m"], region="tide", floor="plank", tables=["pie", "mug", "book"], walls=("stone", "c8bca4"),
           things=[("made/cottagewindow", 1.2, -1, 1.4), ("made/cottagewindow", 8.4, -1, 1.4), ("made/hearth", 5, 1, 1.9, 2, 2), ("made/rug:a83a34", 2.5, 5, 6)])
    grow("hall", "hq.hall2", "made/table2:mugs-pie", 0, 3, 2, 2); grow("hall", "hq.hall2", "made/table2:pie-mugs", 9, 3, 2, 2)
    grow("hall", "hq.hall2", "made/bunting", .2, -1, 4.6); grow("hall", "hq.hall2", "made/bunting", 7.1, -1, 4.6); grow("hall", "hq.hall2", "made/candles", 0, 1, 2, 2)
    C.room("garden", "The glasshouse", ["_________", "_________", "_________", "_________", "_________", "m_______m"], region="tide", floor="sand", walls=("glass", "a8d0c4"),
           things=[("made/glasswall", 0, -1, 9), ("made/herbrow:1", 0, 1, 2.6, 3), ("made/carrotbed", 0, 3, 3, 3), ("made/houseplant:1", 8, 1, 1, 1)])
    grow("garden", "hq.garden2", "made/flowerbed:f2a82c", 6, 3, 3, 3); grow("garden", "hq.garden2", "made/herbrow:2", 4, 1, 2.6, 3)
    grow("garden", "hq.garden2", "made/hung", 1, -1, 1.6); grow("garden", "hq.garden3", "made/beehive", 7, 1, 1.2, 1); grow("garden", "hq.garden3", "made/bunting", 2, -1, 5)

    # ---------------- in and out ----------------
    C.patch(LH, {(12, 5): "door"})  # the painted door is two tiles wide, and the path leads to its left half
    for room, x, y in (("cottage", 13, 5), ("workshop", 25, 9), ("kennel", 5, 13), ("hall", 14, 14), ("garden", 22, 4)):
        mid, ex, h, _ = C.rooms[room]; C.way(mid, ex, h - 1, LH, x - (room == "cottage"), y + 1, "down"); enter = goto(mid, ex, h - 2, "up")
        if room == "cottage":  # its door has always been there: it says what it always said, once, and then it opens
            s = next(s for s in G["steps"] if s["map"] == LH and s["at"] == [x, y]); was = s["do"]
            s["do"] = [iff(OPEN, [iff({"not": "hq.cottage.in"}, was + [G["sett"](**{"hq.cottage.in": True})]), enter], was)]; G["steps"].append({**s, "at": [12, 5]})
        else:
            a = next(a for a in C.actors if a["id"] == f"hq-b-{room}"); a["talk"] = [*a["talk"], choose("Go inside?", opt("Go in", [enter]), opt("Not now", []))]

    # ---------------- things to look at, and who's in ----------------
    C.thing("chair", "in:cottage", 3, 2, "Nan's armchair", ["*A note on the armchair, in Nan's writing: GONE TO SEE ABOUT SOMETHING. KETTLE'S ON. I HAVE COUNTED THE BISCUITS."])
    C.thing("kettle", "in:cottage", 2, 1, "Nan's kettle", ["*Nan's kettle. It hasn't been off the boil since the day she moved in. Nobody is allowed to ask how."])
    C.thing("bench", "in:workshop", 1, 1, "Lee's workbench", ["*Lee's bench. Everything on it is almost finished. Some of it has been almost finished for weeks."])
    C.thing("beds", "in:kennel", 1, 1, "The critters' beds", ["*Every bed has a name chalked over it. One just says BISCUIT THIEF. Charlee looks the other way."])
    C.thing("table", "in:hall", 5, 3, "The long table", ["*Somebody has carved NO ELBOWS into the long table. Somebody else has carved an elbow."])
    C.thing("pots", "in:garden", 1, 1, "Rows of pots", ["*It's warm in here, and it smells of mint. The glass lets the sunlight in, and stops the warm air blowing away."])
    home("lhamo", "cottage", 6, 3, "rc-lhamo", "Tilly and I have been having the same argument about milk for years. We're both enjoying it very much.")
    home("fizz", "workshop", 4, 1, "rc-fizz", "I'm only up for the day. I've given all your spanners names, so they don't get lost. That one's Susan.")
    home("tock", "workshop", 5, 4, "rc-tock", "Nothing to shovel in here, so I've been sweeping. It's like shovelling, only politer.")
    for i, (x, y, look, name, line) in enumerate(((0, 5, "hq-pup", "A thornpup", "*It fetches Lee a slipper. It's the wrong slipper, and it isn't Lee's, but it's very proud."), (8, 5, "hq-doe", "A terrace doe", "*It looks at Lee's pocket. It looks at Lee. It looks at the pocket again. It knows."))): C.thing(f"sleeper{i}", "in:kennel", x, y, name, [line], look)
    home("mo", "kennel", 3, 2, "rc-mo", "Shh! We're only visiting, and Zoom's asleep in somebody's slipper. If you see anyone hopping, you don't know anything.")
    home("wren", "kennel", 5, 4, "wren", "They all like to sleep facing the door. They want to be the first to see who's come home.")
    home("crumb", "hall", 3, 2, "rc-crumb", "Sit down, love, before it goes cold. Then sit down again. There's pudding. I can't stop long, I've bread in the oven at home.")
    home("bertram", "hall", 8, 5, "bertram", "I carried this table in all by MYSELF! Then they said it was the wrong way round. So I carried it out, and I carried it in again!")
    home("roya", "garden", 3, 4, "rc-roya", "Don't pull that one up! It isn't a weed. It's a carrot with big ideas. I'm just up from Sunmarch to check on it.")
    home("hesketh", "garden", 5, 4, "rc-hesketh", "The bees do the flowers, and I do the toast. We all know our jobs. The orchard can manage without me till supper.")

    under(G, C, home)
    gulls(G, C)
    import hqincidents; hqincidents.add(G, C)  # what happens here between the big scenes

    # ---------------- written out and checked ----------------
    for m in C.maps.values(): C.tidy(m); m.write()
    p = os.path.join(cities.HERE, "interiors.json"); d = json.load(open(p)); d.update({mid: r for mid, _e, _h, r in C.rooms.values()})
    with open(p, "w") as f: json.dump(d, f, indent=1)
    with open(os.path.join(cities.HERE, "city_art", "hq.json"), "w") as f: json.dump({**{m.id: m.art for m in C.maps.values()}, **C.roomart}, f); f.write("\n")
    C.check(); print(f"The lighthouse: {len(C.rooms)} rooms, and the cove")


FOLK = {"hq-trapdoor": dict(made="trapdoor", h=.5), "hq-pup": dict(src="public-godlee/battle/gl-market-thornpup.webp", h=1.0, still=True), "hq-doe": dict(src="public-godlee/battle/gl-terrace-doe.webp", h=1.1, still=True)}  # drawn with hqincidents.py's people: see there


def under(G, C, home):
    """Under the tower: a trapdoor in the lamp room, a cellar, a short tunnel, and a cove at the foot of the headland."""
    n, opt, choose, goto = (G[k] for k in ("n", "opt", "choose", "goto")); LAMP = "gl-lamproom"
    C.room("cellar", "The keeper's cellar", ["_________", "_________", "_________", "###___###", "###___###"], region="tide", floor="plank", walls=("stone", "cdbf9f"),
           things=[("made/ladder", .6, 0, .9), ("made/gullrail", 2.2, -1, 6.4), ("made/barrel", 8, 0, 1, 1), ("made/barrel:apples", 7, 0, 1, 1), ("made/crate:books", 0, 2, 1, 1), ("made/lantern", 6, 2, .9, 1), ("made/bigknot", 7, 2, 1.3, 1), ("made/glow", 3.3, 4, 2.6)])
    cellar, ex, h, _ = C.rooms["cellar"]
    a = G["actor"]("hq-trapdoor", LAMP, 10, 8, "hq-trapdoor", [n("The old keeper's way down to the beach. The ladder goes all the way down inside the wall, and yes, it's as long as you'd think. It only goes to the beach."),
        choose("Climb down?", opt("Down we go", [goto(cellar, 2, 2, "down")]), opt("Not now", []))], OPEN, "A trapdoor"); C.actors.append(a)
    C.way(cellar, 2, 1, LAMP, 9, 8, "down")  # up the ladder again

    C.region = "tide"; m = C.district("gl-hq-cove", "The keeper's cove", 26, 16, clouds=False, start=(12, 6), fill="water", stone=True, grade={"sand": ((236, 212, 160), .5, 1.1), "cliff": ((186, 176, 158), .72, 1.2, .55)})
    m.rect(3, 0, 22, 4, "c"); m.rect(2, 1, 2, 4, "c"); m.rect(23, 1, 23, 3, "c"); m.land(3, 5, 22, 12, "%", 1.3, 5); m.rect(4, 5, 21, 6, "%"); m.rect(4, 5, 8, 5, ","); m.rect(18, 5, 21, 5, ",")
    m.put(12, 4, "e"); m.put(13, 4, "e"); m.flat("made/tunnel", 11.3, 4, 3.4)
    m.rect(17, 11, 18, 14, "_")
    m.prop("made/rock:2", 5, 7, 1.4, solid=1); m.prop("made/rock:3", 20, 8, 1.4, solid=1); m.prop("made/drynet", 14.6, 6, 2.6, solid=2); m.prop("made/log", 10, 8, 2.4, solid=2); m.prop("made/bench", 19, 7, 1.9, solid=2)
    m.prop("made/rowboat", 6, 10, 3, solid=3); m.flat("made/rockpool", 13, 9, 2.2); m.flat("made/rockpool", 7.2, 7, 1.8)
    m.prop("made/seaarch", 22.5, 14.4, 3.6, solid=0); m.prop("made/sailboat", 1.0, 14, 3.4, solid=0); m.prop("made/puffincliff", 15, 3, 3, solid=0)
    for x, y, i in ((4.2, 5, "grass"), (7, 5, "fern"), (18.6, 5, "daisies"), (20.4, 5, "grass")): m.prop(f"made/tuft:{i}", x, y, 1.3, solid=0)
    m.prop("made/lantern", 11, 5, 1); m.prop("made/lantern", 14, 5, 1)
    C.way(cellar, ex, h - 1, m.id, 12, 5, "down"); C.steps[-1]["at"] = [ex, h - 1]
    for x in (12, 13): C.way(m.id, x, 4, cellar, ex, h - 2, "up")
    C.thing("cellar", "in:cellar", 7, 0, "Old barrels", ["*Barrels, a very big knot, and a hundred years of dust. Somebody has left a lamp burning, so that nobody trips over the dust."])
    C.thing("pool", m.id, 13, 9, "A rock pool", ["*A rock pool. The tide comes in and fills it twice a day, like a bath that runs itself."])
    C.thing("boat", m.id, 7, 10, "An old rowing boat", ["*A little blue rowing boat. In faded white paint, along the side: PROPERTY OF THE KEEPER. HANDS OFF. THIS MEANS YOU, GULLS."])
    home("saran", m.id, 18, 13, "rc-saran", "No ice to cut through, and the fish come right up to say hello. It's almost cheating. I'm only here till the tide turns.")
    home("beachkid", m.id, 16, 9, "rc-beachkid", "I've found four shells, a boot, and another boot. They're both left ones. I'm looking for somebody very unusual. I'm on holiday.")


def gulls(G, C):
    """Ten little brass gulls, hidden long ago by a keeper who was bored. Each has a note scratched under it; they go back on a rail in the
    cellar (flags hq.gull1..10, counted in hq.gulls), and the last one opens a little door."""
    n, iff, sett, toast, actor = (G[k] for k in ("n", "iff", "sett", "toast", "actor")); N = 10; cellar = C.rooms["cellar"][0]; COVE = "gl-hq-cove"
    C.charm("gl-brassgull", slot="charm", name="The keeper's brass gull", mods={"grit": 2, "wits": 1}, note="It sat out the wettest winter anybody can remember, and never once complained.")
    said = {1: ("gl-lighthouse", 23, 15, "Behind the rock there's a little brass gull. Scratched under its feet: GULL ONE. IT IS RAINING."),
            2: ("in:cottage", 8, 2, "There's a little brass gull holding up the end of Nan's bookcase. Scratched under it: GULL TWO. STILL RAINING."),
            3: ("gl-lamproom", 1, 8, "A little brass gull, under the end of the bed. Scratched under it: GULL THREE. POLISHED THE LAMP. RAINING."),
            4: ("in:workshop", 7, 5, "The builders dug up a little brass gull, and used it to stop a barrel rolling. GULL FOUR. TAUGHT A REAL GULL TO SIT."),
            5: ("in:kennel", 1, 5, "Something in the straw. A little brass gull, slightly chewed. GULL FIVE. THE REAL GULL HAS TAUGHT ME TO SIT."),
            6: ("in:hall", 9, 6, "Somebody's been using a little brass gull as a doorstop. GULL SIX. HAVE EATEN ALL THE BISCUITS. RAINING."),
            7: ("in:garden", 7, 5, "A little brass gull, up to its neck in a watering can. GULL SEVEN. TRIED TO GROW A TOMATO. IT DROWNED."),
            8: ("in:cellar", 8, 2, "A little brass gull on the cellar floor. It must have fallen off its peg. GULL EIGHT. HID THE REST, FOR SOMETHING TO DO."),
            9: (COVE, 20, 9, "A little brass gull, wedged behind the rock. GULL NINE. IS THAT THE SUN? NO. IT WAS A MAN IN A YELLOW HAT."),
            10: (COVE, 17, 14, "Right at the end of the jetty, a little brass gull looks out to sea. GULL TEN. IT CAN'T RAIN FOR EVER.")}
    count = [toast(f"Brass gulls: {N} of {N}. Take them back to the rail, under the tower.")]
    for k in range(N - 1, 0, -1): count = [iff({"atLeast": {"hq.gulls": k + 1}}, count, [toast(f"Brass gull found: {k} of {N}")])]
    for i, (m, x, y, text) in said.items():
        mid, x, y = C.at(m, x, y); C.actors.append(actor(f"hq-gull{i}-find", mid, x, y, "glint", [n(text), sett(**{f"hq.gull{i}": True}), {"add": {"hq.gulls": 1}}, *count], {**(OPEN if m.startswith("gl-l") else {}), "not": f"hq.gull{i}"}, "Something glinting"))
        C.roomart[cellar]["items"].append(dict(pic="made/brassgull", x=1 + 2.29 + (i - 1) * .626, y=0, w=.6, dy=-.17, flat=True, when={"flag": f"hq.gull{i}"}))
    def left(more):
        out = [toast(f"Brass gulls: none of {N} yet{more}")]
        for k in range(1, N): out = [iff({"atLeast": {"hq.gulls": k}}, [toast(f"Brass gulls: {k} of {N}{more}")], out)]
        return out
    left = [iff({"flag": [f"hq.{r}1" for r in ("workshop", "kennel", "hall", "garden")]}, left(""), left(". Some are in rooms that aren't built yet."))]
    end = [n("Lee sets the last gull on its peg. Click. Behind the rail, a little door swings open."), n("Inside there's a purse, one more gull, no bigger than a thumb, and one more note. TOLD YOU IT WOULD STOP."), sett(**{"hq.gulls.done": True}), *C.gives([100, "gl-brassgull"])]
    C.actors.append(actor("hq-gullrail", *C.at("in:cellar", 5, 0), "glint", [iff({"flag": "hq.gulls.done"}, [n("Ten brass gulls in a row, all shining. One of them looks a bit smug.")], [iff({"atLeast": {"hq.gulls": N}}, end,
        [n("A brass rail with ten little pegs. Scratched into the stone above it: TEN GULLS. HID THEM ALL MYSELF. IT WAS RAINING AND I WAS BORED."), *left])])], None, "The gull rail"))
