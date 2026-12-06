import sys, pathlib, re, collections
sys.stdout.reconfigure(encoding="utf-8")
from clean import clean

RAW = pathlib.Path("data/processed/text")
CLEAN = pathlib.Path("data/processed/clean")

# Check 1: are ligatures gone from the cleaned text?
lig_files = 0
for f in CLEAN.glob("*.txt"):
    if any(0xFB00 <= ord(c) <= 0xFB06 for c in f.read_text(encoding="utf-8")):
        lig_files += 1
print("cleaned files still containing ligatures:", lig_files)

# Check 2: are headers being left behind?
print("---- check 2: short lines still repeating a lot ----")
suspects = []
for f in sorted(CLEAN.glob("*.txt")):
    text = f.read_text(encoding="utf-8")
    n_pages = max(1, len(text) // 2200)
    c = collections.Counter(re.sub(r"\d+", "#", l.strip())
                            for l in text.splitlines() if 0 < len(l.strip()) <= 80)
    if not c:
        continue
    line, n = c.most_common(1)[0]
    if n >= max(5, n_pages // 2):
        suspects.append((f.stem, n, n_pages, line))
print(len(suspects), "files have a short line repeating >= max(5, pages/2) times")
for s in suspects[:10]:
    print("  ", s[0], "| repeats", s[1], "| ~pages", s[2], "|", repr(s[3][:60]))

# Check 3: what is still being removed from the 4 high-cut files?
print("---- check 3: removed patterns, longest first ----")
for stem in ["2023_16_435_456_EN", "2023_16_457_483_EN",
             "2023_1_1137_1168_EN", "2023_3_345_353_EN"]:
    raw = (RAW / f"{stem}.txt").read_text(encoding="utf-8")
    _, removed, _ = clean(raw)
    print("--", stem, len(removed), "patterns")
    for p in sorted(removed, key=len, reverse=True):
        print("    ", repr(p))
        