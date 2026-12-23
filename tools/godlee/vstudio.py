"""Record God Lee's voiced lines with the EXACT voices and recipes from the 17-18 December voice casting (Mathew 21 Dec:
"can you not just use the exact voices from the Repository demo session?"). Uses the VoiceStudio app on this Mac and
its saved voices (`voicestudio voices list`), then each character's approved after-recipe and the house master.

  Lee         calm: clone 3bc5219c (his voice note 1); excited lines: clone 83763260 (voice note 2); both +1 semitone, x1.07 pace
  Orla (mum)  Granny's real clone b7c04f74, +3 semitones, x1.08 (the approved "Irish option 3, much younger")
  Daddy       clone 7f478e69 at speed 0.85, echo-tail expander, house master with the halved EQ (DADDY_SOFT)
  Jude        designed voice 765338a9 at speed 0.95, +7 semitones ("very posh little lord")
  Grandad     real clone 59a941b5;  Granny  real clone b7c04f74;  Captain Ami  clone 4f46d9e5 (Amy, with permission)
  Narrator    designed voice 18424317 at speed 0.92
Every line: 3 takes (seeds 7, 23, 41), each transcribed by VoiceStudio; the take that gets the most words right is kept.
Then the house master: per-character matching EQ (voices/house_eq.json from the casting), 80 Hz to 8 kHz, -18 LUFS.

Output: <VO_OUT>/<hash>.mp3 + index.json, the same names the game uses (public-godlee/vo is private and git-ignored).
Usage: ONLY=rhea,mum,dad VO_OUT=~/code/god-lee-private/vo-v3 .vo-venv/bin/python tools/godlee/vstudio.py   (LIMIT=n for a sample)
"""
import json, os, re, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from voices import lines, fnv, excited, envelope  # noqa: E402

VS = "/Applications/VoiceStudio.app/Contents/Resources/cli/voicestudio"
OUT = os.path.expanduser(os.environ.get("VO_OUT", "~/code/god-lee-private/vo-v3"))
EQ = json.load(open(os.path.expanduser(os.environ.get("HOUSE_EQ", "~/code/god-lee-private/god-lee/voices/house_eq.json"))))

def shift(semis, pace=1.0):
    f = 2 ** (semis / 12)
    return f"asetrate=24000*{f:.5f},aresample=24000,atempo={pace / f:.5f}"

# speaker in the story -> (voice id, speed, after-recipe, house EQ name)
CAST = {
    "rhea": ("3bc5219c", None, shift(1, 1.07), "LEE"),
    "rhea!": ("83763260", None, shift(1, 1.07), "LEE"),
    "mum": ("b7c04f74", None, shift(3, 1.08), "MUMMY"),
    "dad": ("7f478e69", "0.85", "agate=threshold=0.02:ratio=2.5:range=0.2:attack=3:release=80:knee=3", "DADDY_SOFT"),
    "jude": ("765338a9", "0.95", "asetrate=24000*1.49831,aresample=24000,atempo=0.66742", "JUDE"),
    "grandad": ("59a941b5", None, "", "GRANDAD"),
    "granny": ("b7c04f74", None, "", "GRANNY"),
    "marisol": ("4f46d9e5", None, "", ""),
    "": ("7c970846", None, "", "NARRATOR"),  # one fixed British voice, cloned from a line Mathew passed; the old one was only a description, so every line came out as a new speaker, some of them American (23 Dec)
}
words = lambda s: re.findall(r"[a-z']+", s.lower().replace("-", " "))

def vs(*a): return subprocess.run(["nice", "-n", "10", VS, *a], capture_output=True, text=True, timeout=900)

def master(src, dst, who):
    eq = EQ.get(who, {})
    fe = ("firequalizer=gain_entry='" + ";".join(f"entry({b},{g})" for b, g in eq.items()) + "',") if eq else ""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", f"highpass=f=80,{fe}lowpass=f=8000,loudnorm=I=-18:TP=-2",
                    "-ac", "1", "-ar", "24000", "-c:a", "libmp3lame", "-b:a", "64k", dst], check=True)

def record(who, text, out):
    vid, speed, post, eqname = CAST["rhea!" if who == "rhea" and excited(text) else who]
    best = None
    for seed in (7, 23, 41):
        raw, p = os.path.join(OUT, "raw.wav"), os.path.join(OUT, f"take{seed}.wav")
        args = ["speak", "--voice", vid, "--engine", "omnivoice", "--seed", str(seed), "-o", raw, "--overwrite"] + (["--speed", speed] if speed else []) + [text.replace("…", "...")]
        if vs(*args).returncode or not os.path.exists(raw): continue
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw] + (["-af", post] if post else []) + [p], check=True)
        heard = (vs("transcribe", p).stdout.strip().splitlines() or [""])[-1]
        w = words(text); score = sum(x in words(heard) for x in w) / max(1, len(w))
        secs = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout or 0)
        if secs < len(text) / 25: score = min(score, 0.3)  # cut off: real speech here runs about 13 letters a second (round 5 audit: 130 letters in 1.9 s)
        if not best or score > best[0]: best = (score, p)
        if score >= 0.8: break  # good enough: a second take costs two minutes
    if not best: return None
    master(best[1], out, eqname)
    return best[0]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    only = set(filter(None, os.environ.get("ONLY", "").split(",")))
    todo = [l for l in lines() if not only or l[0] in only]
    idx_path = os.path.join(OUT, "index.json")
    index = json.load(open(idx_path)) if os.path.exists(idx_path) else {}
    limit, done, t0, low = int(os.environ.get("LIMIT", "0")), 0, time.time(), []
    for i, (who, text) in enumerate(todo):
        if who not in CAST: continue
        h = fnv(f"{who}|{text}"); out = os.path.join(OUT, h + ".mp3")
        if os.path.exists(out) and h in index: continue
        s = record(who, text, out)
        if s is None: print(f"[{i + 1}/{len(todo)}] FAILED {who}: {text[:50]}", flush=True); continue
        index[h] = envelope(out); done += 1
        if s < 0.9: low.append((who, text, round(s, 2)))
        if done % 5 == 0: json.dump(index, open(idx_path, "w"), indent=0, sort_keys=True)
        print(f"[{i + 1}/{len(todo)}] {who} {s:.2f}: {text[:60]}  ({(time.time() - t0) / done:.1f}s/line)", flush=True)
        if limit and done >= limit: break
    json.dump(index, open(idx_path, "w"), indent=0, sort_keys=True)
    print("DONE", done, "lines; unclear:", low)
