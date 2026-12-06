import pathlib, re
from clean import clean

RAW = pathlib.Path("data/processed/text")
CLEAN = pathlib.Path("data/processed/clean")

print("==== A: no start line (looking at clean text) ====")
for stem in ["2023_10_289_367_EN", "2023_10_368_371_EN", "2023_10_493_501_EN"]:
    lines = (CLEAN / f"{stem}.txt").read_text(encoding="utf-8").splitlines()
    print("--", stem, "|", len(lines), "lines")
    shown = 0
    for i, l in enumerate(lines):
        if "deliver" in l.lower() or l.strip() in ("JUDGMENT", "ORDER", "J U D G M E N T", "O R D E R"):
            print("  ", i, repr(l[:80]))
            shown += 1
            if shown >= 8:
                break

print("==== B: citation problems (raw text, first 120 lines) ====")
for stem in ["2023_1_1009_1014_EN", "2023_1_1015_1020_EN", "2023_1_1029_1034_EN",
             "2023_13_724_742_EN", "2023_1_1021_1028_EN"]:
    raw = (RAW / f"{stem}.txt").read_text(encoding="utf-8")
    _, _, citation = clean(raw)
    print("--", stem, "| clean() found:", citation)
    shown = 0
    for i, l in enumerate(raw.splitlines()[:120]):
        if re.search(r"S\.?\s?C\.?\s?R|INSC", l):
            print("  ", i, repr(l[:80]))
            shown += 1
            if shown >= 6:
                break