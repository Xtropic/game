"""God Lee's recorded voices: every line the family (and Captain Ami) say is cloned from Mathew's private voice pack.

  python3 tools/godlee/voices.py            # needs: pip install omnivoice librosa soundfile; ffmpeg

The reference clips are PRIVATE family voices: they live in the project folder (REFS below, <who>.wav + <who>.txt),
never in this public repository, and so do the recordings (public-godlee/vo is git-ignored).
Lee has two voices: his calm one for most lines and his lively one when he's excited (a "!" or a shouted word).
Unchanged lines keep their file; ONLY=dad,jude limits a run; LIMIT=n stops after n new lines. Lines are recorded in
story order (Part 1 first), so a part-finished run is still useful.
"""
import json, os, re, subprocess, sys, time, hashlib
import numpy as np, soundfile as sf, torch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
REFS = os.environ.get("VO_REFS") or next((p for p in ("/mnt/project-files/god-lee/voices/refs", os.path.expanduser("~/code/god-lee-private/god-lee/voices/refs")) if os.path.isdir(p)), "/mnt/project-files/god-lee/voices/refs")
OUT = os.environ.get("VO_OUT", os.path.join(ROOT, "public-godlee", "vo"))
STEPS = int(os.environ.get("STEPS", "32"))  # 32 steps: closer to the reference voice (WORK.md M10)
torch.set_num_threads(os.cpu_count() or 4)

# speaker id in the story -> reference clip (refs/<ref>.wav)
VOICE = {"": "narrator", "rhea": "lee", "mum": "mum", "dad": "dad", "jude": "jude", "grandad": "grandad", "granny": "granny", "marisol": "marisol"}
# semitones up after generating (the approved demo recipe for Orla: Granny's cloned voice, +3 semitones, a little quicker)
PITCH = {"mum": float(os.environ.get("MUM_PITCH", "0"))}
SPEED = {"dad": 1.0, "grandad": 0.92, "granny": 0.95, "lee": 1.0, "lee_x": 1.05, "jude": 1.0, "mum": float(os.environ.get("MUM_SPEED", "1.0")), "marisol": 1.0, "narrator": 0.92}

def clean(t): return re.sub(r"\s+", " ", re.sub("[“”\"]", "", t)).strip()
def fnv(s):
    s = s.replace("Lochlann", "Loughlan")  # recorded under the old spelling; src/audio/voice.ts does the same
    h = 0x811c9dc5; b = s.encode("utf-16-le")
    for i in range(0, len(b), 2):
        h ^= b[i] | (b[i + 1] << 8); h = (h * 0x01000193) & 0xffffffff
    return format(h, "08x")
def excited(text): return "!" in text or bool(re.search(r"\b[A-Z]{3,}\b", text))

def lines():
    s = json.load(open(os.path.join(ROOT, "data", "godlee", "story.json")))
    out, seen = [], set()
    def walk(steps):
        for st in steps or []:
            if not isinstance(st, dict): continue
            if st.get("say") in VOICE and st.get("text"):
                k = (st["say"], clean(st["text"]))
                if k not in seen: seen.add(k); out.append(k)
            for o in st.get("options", []) if "choose" in st else []: walk(o.get("do"))
            if "if" in st: walk(st.get("then")); walk(st.get("else"))
            if "battle" in st: walk(st.get("win"))
            for key in ("win", "lose"):
                if ("duel" in st or "army" in st) and key in st: walk(st[key])
    for sid, steps in s["scripts"].items(): walk(steps)
    # what the family and Captain Ami say when Lee walks up to them, last; other small talk (Lee's own, the narrator's) stays text only
    def chat(x):
        if isinstance(x, dict):
            if x.get("say") in VOICE and x["say"] not in ("", "rhea") and x.get("text"): walk([{"say": x["say"], "text": x["text"]}])
            for v in x.values(): chat(v)
        elif isinstance(x, list):
            for v in x: chat(v)
    chat(s)
    return out

def envelope(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", "8000", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    n = len(x) // 400; r = np.sqrt((x[: n * 400].reshape(n, 400) ** 2).mean(1))
    lv = np.clip(r / (np.percentile(r, 90) + 1e-6), 0, 1)
    return "".join(str(int(round(v * 9))) for v in lv)

def trim(a):
    nz = np.nonzero(np.abs(a) > 0.01)[0]
    return a[max(0, nz[0] - 480): nz[-1] + 2400] if len(nz) else a

if __name__ == "__main__":
    from omnivoice import OmniVoice
    todo = sorted(lines(), key=lambda l: l[0] == "")  # family voices first, then the narrator, in story order
    only = set(filter(None, os.environ.get("ONLY", "").split(",")))
    if only: todo = [l for l in todo if l[0] in only]
    os.makedirs(OUT, exist_ok=True)
    idx_path = os.path.join(OUT, "index.json")
    index = json.load(open(idx_path)) if os.path.exists(idx_path) else {}
    want = {fnv(f"{w}|{t}") for w, t in lines()}
    # Lochlann says "Ba!": a real baby sound from the pack (CC, credited in the pack), not a cloned voice
    baby = fnv("loughlan|" + clean('"Ba!"')); want.add(baby)
    if baby not in index:
        bout = os.path.join(OUT, baby + ".mp3")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "0", "-t", "1.37", "-i", os.path.join(REFS, "..", "pack", "samples", "Loughlan_baby_sounds.wav"), "-af", "loudnorm=I=-18:TP=-2", "-ac", "1", "-ar", "24000", "-c:a", "libmp3lame", "-b:a", "64k", bout], check=True)
        index[baby] = envelope(bout)
    model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map=os.environ.get("DEVICE", "cpu"), dtype=torch.float32)
    prompts = {}
    def prompt(ref):
        if ref not in prompts:
            prompts[ref] = model.create_voice_clone_prompt(ref_audio=os.path.join(REFS, ref + ".wav"), ref_text=open(os.path.join(REFS, ref + ".txt")).read().strip())
        return prompts[ref]
    limit, done, t0 = int(os.environ.get("LIMIT", "0")), 0, time.time()
    for i, (who, text) in enumerate(todo):
        h = fnv(f"{who}|{text}"); out = os.path.join(OUT, h + ".mp3")
        if os.path.exists(out) and h in index: continue
        ref = VOICE[who]
        if ref == "lee" and excited(text): ref = "lee_x"
        torch.manual_seed(int(hashlib.md5(h.encode()).hexdigest()[:8], 16))
        a = trim(model.generate(text=text.replace("…", "..."), voice_clone_prompt=prompt(ref), speed=SPEED.get(ref, 1.0), num_step=STEPS)[0])
        sf.write("/tmp/gl-vo.wav", a, 24000)
        st = PITCH.get(ref, 0.0); shift = f"asetrate=24000*{2 ** (st / 12):.5f},aresample=24000,atempo={1 / 2 ** (st / 12):.5f}," if st else ""
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "/tmp/gl-vo.wav", "-af", shift + "highpass=f=70,loudnorm=I=-18:TP=-2", "-ac", "1", "-ar", "24000", "-c:a", "libmp3lame", "-b:a", "64k", out], check=True)
        index[h] = envelope(out); done += 1
        if done % 5 == 0: json.dump(index, open(idx_path, "w"), indent=0, sort_keys=True)
        print(f"[{i + 1}/{len(todo)}] {ref}: {text[:60]}  ({(time.time() - t0) / done:.1f}s/line)", flush=True)
        if limit and done >= limit: break
    for h in [h for h in index if h not in want]:
        index.pop(h, None)
        p = os.path.join(OUT, h + ".mp3")
        if os.path.exists(p): os.remove(p)
    json.dump(index, open(idx_path, "w"), indent=0, sort_keys=True)
    print(len(index), "lines recorded")
