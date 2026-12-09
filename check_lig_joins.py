# check_lig_joins.py
import re, pathlib, sys, unicodedata
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")

clean_files = sorted(pathlib.Path("data/processed/clean").glob("*.txt"))
vocab = Counter()
for f in clean_files:
    vocab.update(re.findall(r"[a-z]+", f.read_text(encoding="utf-8").lower()))

pat = re.compile(r"(?<![A-Za-z])(ffi|ffl|fi|fl)[ \t]*\n\s*([a-z]+)")
joined = Counter()
for f in sorted(pathlib.Path("data/processed/text").glob("*.txt")):
    t = unicodedata.normalize("NFKC", f.read_text(encoding="utf-8"))
    for m in pat.finditer(t):
        joined[m.group(1) + m.group(2)] += 1

print("distinct joined words:", len(joined), "| occurrences:", sum(joined.values()))
words = sorted(joined.items())
line = []
for w, c in words:
    line.append(f"{w}:{c}")
print(" ".join(line))