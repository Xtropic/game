"""Lists the recorded lines that are new or changed since the commit the voices were recorded from.

  python3 tools/godlee/vochanges.py <recorder's commit> [newer commit]     # writes docs/voices-to-record.md; default: the files here now

It reads which lines count from voices.py itself, so the two can't disagree: the recorder's own voices.py for the old
story (a line it never listed was never recorded), today's for the new one.
"""
import ast, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
STORY = "data/godlee/story.json"

def rule(commit):
    """voices.py's own lines(), without loading the voice maker (which only runs on the Mac)."""
    tree = ast.parse(subprocess.check_output(["git", "show", f"{commit}:tools/godlee/voices.py"], cwd=ROOT) if commit else open(os.path.join(HERE, "voices.py")).read())
    keep = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in ("clean", "fnv", "lines"))
            or (isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "VOICE")]
    return compile(ast.Module(keep, []), "voices.py", "exec")

def lines(commit):
    story = at(commit)
    class Json:  # hands lines() this story instead of the file on disk
        load = staticmethod(lambda f: story)
    space = {"json": Json, "os": os, "re": re, "ROOT": ROOT}
    exec(rule(commit), space)
    return space["lines"](), space["VOICE"]

def at(commit):
    if not commit: return json.load(open(os.path.join(ROOT, STORY)))
    return json.loads(subprocess.check_output(["git", "show", f"{commit}:{STORY}"], cwd=ROOT))

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    base, new = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ""
    (was, _), (now, voice) = lines(base), lines(new)
    add = [l for l in now if l not in set(was)]; gone = [l for l in was if l not in set(now)]
    out = ["# Voices still to record", "", f"Made by `tools/godlee/vochanges.py {base}{' ' + new if new else ''}`: lines added or changed since the voices were recorded from `{base}`.",
           f"{len(add)} to record, {len(gone)} no longer used, {len(now)} in all.", "", "## To record", ""]
    out += [f"- **{voice[w]}**: {t}" for w, t in add] or ["Nothing."]
    out += ["", "## No longer used", ""] + ([f"- {voice[w]}: {t}" for w, t in gone] or ["Nothing."])
    open(os.path.join(ROOT, "docs", "voices-to-record.md"), "w").write("\n".join(out) + "\n")
    print(f"{len(add)} to record, {len(gone)} no longer used, {len(now)} in all")
