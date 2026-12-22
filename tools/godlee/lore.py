"""God Lee's Critter Book (Mathew 2026-12-21: "The critters also need backstories, personality types and lore").

Writes data/godlee/lore.json:
  families     each of the twelve families: its name in Haloria, its lore, and one TRUE fact about the real animals it
               is most like (Lee's "Real animals" note; facts must be true: check before changing one)
  kinds        a line of lore for every kind of critter Lee can find or breed (wild kinds written here; bred kinds from
               their description in data/kith/species.json, cleaned of The Lull's words)
  personalities  the seven personality types, what each is like and what it changes in a fight and in training
               (the numbers live in src/kith/lore.ts; keep the words in step with them)
  named        the backstory of each critter the story gives Lee (only what the player has seen happen)
Run: python3 tools/godlee/lore.py (part1.py runs it too)."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
OUT = os.path.join(ROOT, "data", "godlee", "lore.json")
SPECIES = json.load(open(os.path.join(ROOT, "data", "kith", "species.json")))["species"]

FAMILIES = {
    "reedcat": dict(name="Thornpups", lore="Small hunters with ears like autumn leaves and a row of glowing thorns down their backs that bristle up when they're cross. Haloria's oldest story says the first thornpup slept in a rose bush to keep warm, and woke up prickly. Raised kindly, they're as soft as kittens and follow their friends everywhere.",
                    real="Real cats and foxes can swivel each ear on its own, so they can listen in two directions at once."),
    "wadeskin": dict(name="Pond hoppers", lore="Smooth, damp critters of ponds, ditches and puddles. They hatch in water and climb out on legs later. Fishermen say a pond with a hopper in it never goes stagnant, because hoppers eat every bit of rotting weed.",
                     real="Real newts can grow back a lost leg or tail, bones and all, and even parts of their eyes."),
    "mistwing": dict(name="Puffwings", lore="Fluffy, cross little fliers that ride warm air up the cliffs without flapping. They nest in flocks and argue all day long. A puffwing that trusts you will ride on your hat and pretend it was its idea.",
                     real="Some real birds can sleep with half their brain at a time, keeping one eye open for danger."),
    "loftbuck": dict(name="Crag goats", lore="Sure-footed climbers with curly glass horns and a coat like a cloud, at home on cliffs where nothing else can stand. Herders on the terraces say a crag goat always knows which rock is loose, so they follow one when the path is new.",
                     real="Real mountain goats have hard-rimmed hooves with soft, grippy pads in the middle, like built-in climbing shoes."),
    "delver": dict(name="Click beetles", lore="Round, armoured diggers with a drill for a nose, and tinkerers' friends. They tunnel through soil, coal and clay, and they love anything shiny. Clanghammer miners keep one in their lunchbox for luck, and because it eats the crumbs.",
                   real="A real click beetle stuck on its back snaps a hinge in its body with a loud click and flips itself into the air."),
    "brineback": dict(name="Shell crabs", lore="Crabs of the shore, whose shells grow coral, sand and salt crystals, a little more every year. They walk sideways, pinch first and ask questions later. At low tide they hold meetings in the rock pools that nobody else is allowed to join.",
                      real="Real crabs grow by climbing out of their old shell and puffing themselves up with water before the new one hardens."),
    "hearthling": dict(name="Cinder pups", lore="Warm-bodied little dogs of the hot springs, always toasty to touch. In the old days every house in Emberglen kept one by the fire, and children took one to bed on winter nights instead of a hot-water bottle.",
                       real="Warm-blooded animals make their own heat from the food they eat, like a little stove inside."),
    "strider": dict(name="Striders", lore="Long-legged runners of dunes and snowfields. A strider can run all day across sand or snow without sinking, on wide, padded feet. Caravans use them as scouts, because a strider sees a storm coming long before anyone else.",
                    real="Ostriches are the fastest runners on two legs: they can reach about 70 kilometres an hour."),
    "bellower": dict(name="Bellowers", lore="Big, shaggy, gentle grazers with a tummy that booms like a drum. Herds call to each other across whole valleys. They hate loud noises themselves, which everyone agrees is a bit rich.",
                     real="Elephants rumble so low that people can't hear it, and other elephants can feel it through their feet."),
    "gloamer": dict(name="Glimmers", lore="Moths and night fliers that glow from the inside. Each glimmer has its own pattern of light, and they flash it to their friends in the dark. Underroot lights its tunnels with glimmers that come and go as they please.",
                    real="Fireflies make their light with almost no heat, which is why it's called cold light."),
    "treeloper": dict(name="Root lopers", lore="Long-armed climbers of deep woods and old roots. They swing from branch to branch and hang upside down to think. A loper never forgets a tree it has climbed, and some can find their way through a forest blindfolded.",
                      real="Real gibbons swing arm over arm through the treetops, faster than a person can run on the ground below."),
    "ironback": dict(name="Ironbacks", lore="Slow, heavy plodders covered in plates as hard as iron. Nothing much frightens an ironback; it just tucks in its head and waits. Frostmoor herders say one can sleep through an avalanche, and some have.",
                     real="Armadillos' armour is bony plates covered in hard scales, made of the same stuff as your fingernails."),
}

KINDS = {  # the wild kinds Lee can find (tools/godlee/critters.py KINDS)
    "mine-gloamer": "A soft gold moth from the Hurtlestone Mine. It sleeps in old lamps, and wakes up if you ask it nicely.",
    "coin-delver": "A beetle as bright as a new penny. It polishes itself all day, and is very hard to argue with.",
    "crystal-brineback": "A crab with crystals growing all over its shell. It sits very still among real ones, and thinks nobody has noticed.",
    "saltwarden": "A small crab who lives in a large boot, and keeps it beautifully polished. Boot crabs love orders, marching, and marmalade.",
    "courier-mistwing": "A loud puffwing, all red and gold and blue, from the Groaning Countess. It copies whatever it hears the most, so be careful what you say near one.",
    "canal-wadeskin": "A pink hopper of the warm lagoons. It takes one bath a day, and the bath lasts all day.",
    "reedcat": "The thornpup of the meadows: quick, brave and a little bit grumpy until it knows you.",
    "market-reedcat": "A patchwork thornpup that grew up in town. It knows every market stall, and which baker drops the most crumbs.",
    "fog-reedcat": "A round, pale thornpup of the cold moors, so soft and quiet in the fog that you only see it when it wants to be seen.",
    "fen-wadeskin": "The common pond hopper. It hums at night when the pond is happy, and sulks when it's muddy.",
    "tide-wadeskin": "A sea-going hopper that rides the tide in and out, twice a day, and naps in rock pools in between.",
    "mistwing": "The everyday puffwing: fluffy, cross, very territorial, and secretly soft.",
    "spirecrest": "A puffwing with a golden crest, proud as a queen. Spirecrests nest on the highest ledge they can find, and look down on everyone.",
    "sootwing": "A puffwing of the hot springs, black as soot. It loves warm air rising off black rock and can fly in smoke that would make anything else cough.",
    "terrace-doe": "A gentle, leaf-green crag goat of the farm terraces, with flowers growing down its back. It climbs the steps between the fields faster than the farmers, and eats their cabbages.",
    "glass-delver": "The everyday click beetle. Flip it over and it springs back up with a snap.",
    "coal-delver": "A black click beetle from the coal seams of Clanghammer, as stubborn as the rock it digs through.",
    "clay-delver": "A red-brown beetle of the clay pits. It builds little towers of clay, then knocks them down to see what happens.",
    "reef-brineback": "A pink shell crab of the reefs, bold enough to pinch a seagull.",
    "sand-brineback": "A pale shell crab that digs into the sand in a blink, leaving only its crystals sticking out.",
    "cinder-hearthling": "The cinder pup of Emberglen, warm as a teapot and just as stubborn about being moved.",
    "dune-strider": "A sandy strider of the dunes, so fast it's gone before you've finished saying 'look'.",
    "snow-strider": "A white strider of the frozen moor. It skims across the ice on wide, flat feet like little skis, so it never slips, and it knows it.",
    "cliff-bellower": "A shaggy bellower of the cold cliffs. Its boom rolls across the frozen lake and comes back three times.",
    "plateau-ironback": "An ironback of the high plateau, grey and heavy. It moves slowly, but nothing moves it.",
    "dusk-gloamer": "A glimmer that wakes at dusk and lights up purple. It visits the same flowers every night, in the same order.",
    "spire-loper": "A green root loper of Underroot. It climbs down through tree roots into the tunnels to sleep.",
}

PERSONALITIES = {
    "bold": dict(name="Bold", text="Charges in first and worries later. Loves a challenge.", fight="Hits a little harder (+10%).", train="A good drill in Might, Grit or Finesse teaches it a point extra."),
    "gentle": dict(name="Gentle", text="Calm, kind and patient. Loves being brushed.", fight="Its healing moves heal more (+20%).", train="Bonds half as fast again when Lee spends time with it."),
    "stubborn": dict(name="Stubborn", text="Does things its own way, in its own time. Very hard to push over.", fight="Takes less damage (-10%).", train="Drills the keeper runs go a bit worse: it wants Lee there."),
    "skittish": dict(name="Skittish", text="Jumpy and nervous, but very quick on its feet.", fight="Moves first more often.", train="A good Nerve drill teaches it a point extra."),
    "proud": dict(name="Proud", text="Holds its head high and expects to be admired.", fight="Hits harder while it has more than half its health (+15%).", train="Loves the show ring: a good Presence drill teaches it a point extra."),
    "curious": dict(name="Curious", text="Pokes its nose into everything and learns from all of it.", fight="Gets more experience from every fight (+20%).", train="A good Wits drill teaches it a point extra."),
    "steady": dict(name="Steady", text="Unhurried and dependable. Nothing much rattles it.", fight="Never gets Wobbly.", train="Its spirits never sink low, so drills always teach it fully."),
}

NAMED = {  # what happened in the story, from the player's side (tools/godlee/part2.py ... part10.py)
    "gl-bootle": "Bosun Bootle waited eleven years on a beach for one knock at a door. When it came, he marched forty crabs aboard the Groaning Countess, very nearly in step, and then asked Lee if the lighthouse needed a bosun.",
    "gl-flicker": "Flicker was asleep in an old lamp, deep in the Hurtlestone Mine. It landed on the end of Lee's nose, folded its wings, and has gone wherever he goes ever since.",
    "gl-starter": "Wren the creature-keeper gave this critter to Lee in the creature garden, on the day he chose which kind of creature he'd understand best.",
    "gl-puffwing": "Puff was one of three cross puffwings on the sky trail. After the fight it stayed on a branch, looked at Lee with its head on one side, and hopped onto his cap for half a bun. It has been riding there ever since.",
    "gl-crab": "Pinch came out of the shell-crab scuffle at Tidewhistle and decided Lee was worth following. It still pinches, but only people it likes.",
    "gl-steamwing": "Sizzle was the boldest of the steam puffwings in Emberglen. It flies happiest where the air is hot enough to wobble.",
    "gl-fogbeetle": "Foggy was standing on its head on the edge of the dunes, catching drops of fog on the bumps on its back. It climbed onto Lee's boot and kept doing it.",
    "gl-foxlouse": "Lantern was a gift from the Root Warden of Underroot. It nibbles the glowing mushrooms there, and a little of the glow stays in its shell, so it lights the way in the dark.",
    "gl-goldmoth": "Glim fluttered out of an empty cage on the day Charlee came home: a moth as grey as ash that landed on Lee's cap and slowly turned gold, from the wings inward.",
    "gl-starwing": "Starwing hatched from the star-stone Charlee kept warm under his paws all that time. It was never a stone at all: it was the biggest egg in the world.",
}
STARTERS = {"glass-delver": "a click beetle that flips itself up with a snap", "reedcat": "an orphan thornpup, soft as a kitten", "fen-wadeskin": "a newt that can regrow a lost leg", "mistwing": "a little flier that rides warm air without flapping"}  # by kind, so a rename keeps the story

# Secret critters (Mathew 21 Dec): only breeding makes them, only with the right parents and circumstances, and even
# then rarely. parents: two family ids (or "any"); needs: what must also be true (src/kith/kith.ts secretNeeds);
# chance: how often it happens when everything is right. coat: the colour their family's figure is painted in.
SECRETS = [
    dict(id="sx-glimmerpaw", name="Glimmerpaw", family="reedcat", parents=["reedcat", "reedcat"], needs=["bond:100"], chance=0.12, coat="#e8d8ff",
         lore="A thornpup with a coat the soft lilac of a clear winter night, whose thorns glitter like frost. Only two thornpups that love Lee completely can have one.",
         hint="Two thornpups who trust Lee with all their hearts..."),
    dict(id="sx-thunderpuff", name="Thunderpuff", family="mistwing", parents=["mistwing", "bellower"], needs=["temper:bold"], chance=0.12, coat="#9ab0e8",
         lore="A storm-blue puffwing that booms like a thunderclap when it takes off. Born to bold parents, it is never afraid of a storm.",
         hint="A puffwing and a bellower, both of them bold..."),
    dict(id="sx-goldclick", name="Goldclick", family="delver", parents=["delver", "delver"], needs=["trained:might"], chance=0.12, coat="#f0c850",
         lore="A click beetle with a shell that shines like polished gold. Miners say it only hatches to parents who worked as hard as they could.",
         hint="Two click beetles trained as strong as they can be..."),
    dict(id="sx-prismhopper", name="Prismhopper", family="wadeskin", parents=["wadeskin", "gloamer"], needs=["light:3"], chance=0.12, coat="#a8f0e0",
         lore="A pale sea-green pond hopper that shimmers like the inside of a shell. It is said to appear only once Lee's own light has grown bright.",
         hint="A pond hopper and a glimmer, once Lee's light shines in every colour..."),
    dict(id="sx-magmacrab", name="Magma crab", family="brineback", parents=["brineback", "hearthling"], needs=["level:14"], chance=0.12, coat="#ff7a3a",
         lore="A shell crab glowing orange like cooling lava. Only seasoned parents, grown big and strong, can have one.",
         hint="A shell crab and a cinder pup, both grown up and experienced (level 14 or more)..."),
    dict(id="sx-frostwhisker", name="Frostwhisker", family="reedcat", parents=["strider", "reedcat"], needs=["temper:gentle"], chance=0.12, coat="#dff4ff",
         lore="An ice-white cat that leaves a little frost wherever it sleeps. Gentle parents, they say, give it its gentle cold.",
         hint="A strider and a thornpup, both gentle souls..."),
    dict(id="sx-oakbeard", name="Oakbeard", family="treeloper", parents=["treeloper", "loftbuck"], needs=["level:18"], chance=0.12, coat="#8a6a3a",
         lore="A bark-brown root loper, as old as a tree on the day it is born, and twice as wise.",
         hint="A root loper and a crag goat, both old and wise (level 18 or more)..."),
    dict(id="sx-starplate", name="Starplate", family="ironback", parents=["ironback", "any"], needs=["item:tr-meteorite"], chance=0.15, coat="#5a5aa0",
         lore="An ironback with a deep night-blue coat, as if a piece of the sky came down with it. It is said only a piece of a fallen star can call one down.",
         hint="An ironback and anyone at all, while the lighthouse keeps a fallen star..."),
    dict(id="sx-clovercub", name="Clovercub", family="reedcat", parents=["any", "any"], needs=[], chance=0.01, coat="#7ad85a",
         lore="A tiny green cub with a four-leaf clover on its forehead. Nobody can plan for one: it comes by pure luck, about once in a hundred births.",
         hint="Nobody knows. Some say it is simply luck..."),
]

# bred kinds whose description doesn't suit God Lee, written fresh
HYBRID = {"warhorn": "Plated, booming and slow; its horn-call is the loudest sound in Haloria. Bred from a bellower and an ironback.",
          "bulwark": "The heaviest critter there is: when it sits down, it stays down. Bred from a shell crab and an ironback.",
          "roarcat": "A cat with a voice like a drum, louder than critters ten times its size. Bred from a bellower and a thornpup.",
          "burrowcat": "A short-legged cat with a drill for a nose that hunts underground. Bred from a thornpup and a click beetle.",
          "crustcat": "A shore hunter with salt crystals growing along its back; it stalks the tide pools. Bred from a shell crab and a thornpup.",
          "drumdigger": "A barrel-chested digger whose tummy booms like a drum underground; the ground hums before it surfaces. Bred from a bellower and a click beetle.",
          "hearthdrum": "A round, glowing grazer with a soft drum of a tummy; its low hum warms a whole hall. Bred from a bellower and a cinder pup.",
          "ridgecat": "A grey, horned cat that hunts along ridgelines. Bred from a crag goat and a thornpup.",
          "heronskin": "Long legs, webbed feet and short wings; it wades and fishes the shallows. Bred from a puffwing and a pond hopper.",
          "ottercat": "A sleek, swimming cat with webbed paws and ears like lily pads. Bred from a thornpup and a pond hopper.",
          "branchcat": "A spotted climber that hunts from the branches. Bred from a root loper and a thornpup.",
          "marsh-bellow": "A round wader with a drum throat that booms across the fens at dusk. Bred from a bellower and a pond hopper."}
# The Lull's words that can be in a bred kind's description, and what God Lee says instead
CLEAN = [(r"\bkith\b", "critter"), (r"\bKith\b", "Critter"), (r"\bthe Drevka\b", "soldiers"), (r"\bloftbuck's\b", "crag goat's"), (r"\bloftbucks?\b", "crag goat"), (r"\bironback's\b", "ironback's"),
         (r"\breedcats?\b", "thornpup"), (r"\bwadeskins?\b", "pond hopper"), (r"\bmistwings?\b", "puffwing"), (r"\bdelvers?\b", "click beetle"), (r"\bbrinebacks?\b", "shell crab"),
         (r"\bhearthlings?\b", "cinder pup"), (r"\bgloamers?\b", "glimmer"), (r"\btreelopers?\b", "root loper"), (r"\barmies\b", "people"), (r"\barmy's\b", "town's"), (r"\bwar\b", "the fair"),
         (r"\bOsk\b", "the north"), (r"\bVael\b", "the high peaks"), (r"\bSpire Folk\b", "mountain people"), (r"\bSalt House\b", "the salt flats"), (r"\byearlings?\b", "youngster"), (r"\bfoals?\b", "baby")]
def clean(s):
    for a, b in CLEAN: s = re.sub(a, b, s)
    return s

def build():
    kinds = dict(KINDS)
    fam_name = {k: v["name"] for k, v in FAMILIES.items()}
    for s in SPECIES:
        if s["kind"] != "hybrid" or s["id"] in kinds: continue
        p = s.get("parents") or []
        mum, dad = (fam_name.get(x, x).rstrip("s").lower() for x in p)
        an = lambda w: ("an " if w[0] in "aeiou" else "a ") + w
        kinds[s["id"]] = HYBRID.get(s["id"]) or clean(s.get("look", "")).rstrip(".") + f". Bred from {an(mum)} and {an(dad)}."
    # where each wild kind lives (critters.py SPOTS), by the map's own name
    import critters
    where = {}
    for m, _realm, _lv, sp, _kit in critters.SPOTS:
        name = json.load(open(os.path.join(ROOT, "data", "maps", m + ".json"))).get("name", m)
        for x in sp: where.setdefault(x, []).append(name) if name not in where.get(x, []) else None
    for x in SECRETS: kinds[x["id"]] = x["lore"]
    lore = dict(families=FAMILIES, kinds=kinds, personalities=PERSONALITIES, named=NAMED, starters=STARTERS, where=where, secrets=SECRETS)
    bad = [k for k, v in kinds.items() if re.search(r"\b(kith|foal|Thornwick|Drevka|Osk|Vael|yearling)\b", v)]
    assert not bad, f"Lull words left in: {bad}"
    with open(OUT, "w") as f: json.dump(lore, f, indent=1, ensure_ascii=False)
    print(f"lore: {len(FAMILIES)} families, {len(kinds)} kinds, {len(PERSONALITIES)} personalities, {len(NAMED)} named critters")

if __name__ == "__main__":
    build()
