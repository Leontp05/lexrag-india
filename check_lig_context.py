# check_lig_context.py
import re, random, pathlib, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")

random.seed(0)
pat = re.compile(r"(\S+)(\s+)(fi|fl|ff|ffi|ffl)(\s+)(\S+)")   # CHANGED: \s+ instead of a literal space
files = sorted(pathlib.Path("data/processed/clean").glob("*.txt"))

hits, gaps = [], Counter()
for f in random.sample(files, 60):
    text = f.read_text(encoding="utf-8")
    for m in pat.finditer(text):
        hits.append(m.group(0))
        gaps[(m.group(2), m.group(4))] += 1

print("hits in 60 sampled files:", len(hits))
print("gap characters (before, after):", gaps.most_common(5))
for h in random.sample(hits, min(25, len(hits))):
    print(repr(h))