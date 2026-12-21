"""Copy approved new recordings (VO_NEW, default ~/code/god-lee-private/vo-v3) into the game's voice folder
public-godlee/vo (private, git-ignored), replacing the old take of the same line. Run before a build."""
import json, os, shutil
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
NEW = os.path.expanduser(os.environ.get("VO_NEW", "~/code/god-lee-private/vo-v3"))
VO = os.path.join(ROOT, "public-godlee", "vo")
new = json.load(open(os.path.join(NEW, "index.json")))
idx_path = os.path.join(VO, "index.json"); idx = json.load(open(idx_path))
n = 0
for h, env in new.items():
    src = os.path.join(NEW, h + ".mp3")
    if not os.path.exists(src): continue
    shutil.copy2(src, os.path.join(VO, h + ".mp3")); idx[h] = env; n += 1
json.dump(idx, open(idx_path, "w"), indent=0, sort_keys=True)
print(f"merged {n} new recordings into public-godlee/vo")
