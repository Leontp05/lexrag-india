# check_lig_repair.py
import re, pathlib, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")

files = sorted(pathlib.Path("data/processed/clean").glob("*.txt"))
texts = [f.read_text(encoding="utf-8") for f in files]

vocab = Counter()
for t in texts:
    vocab.update(re.findall(r"[a-z]+", t.lower()))

pat = re.compile(r"([A-Za-z]+)\s+(ffi|ffl|fi|fl|ff)\s+([a-z]+)")

cats, examples = Counter(), {}
for t in texts:
    for m in pat.finditer(t):
        prev, lig, nxt = m.group(1).lower(), m.group(2), m.group(3)
        right = lig + nxt
        both = prev + lig + nxt
        key = (vocab[right] > 0, vocab[both] > 0)
        cats[key] += 1
        examples.setdefault(key, []).append(m.group(0).replace("\n", "\\n"))

print("(right-join is a word, both-join is a word): count")
for k, v in cats.most_common():
    print(k, v)
print()
for k, ex in examples.items():
    print(k, ex[:8])