# The lighthouse incidents: which commit is which

- **Gentle versions of all four incidents:** `d8dd1657` on `claude/happy-allen-6mr7nh`. This is the fallback. Its audits are under way (23 December 2026, evening); whether it passed will be written here.
- **The challenges** sit on top, one commit each, not audited yet: Perrin `d9cfe5bf`, the larder thief `56a36223`, the kennel escape `04feea64`, the spoon `107f2350`.

To make one incident gentle again, take its name out of `ALL` at the end of `tools/godlee/hqchallenges.py`, then run `python3 tools/godlee/part1.py`.
