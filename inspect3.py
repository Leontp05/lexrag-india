import sys
sys.stdout.reconfigure(encoding="utf-8")
import pathlib
from clean import clean, find_start

RAW = pathlib.Path("data/processed/text")

no_start, high_cut = [], []
for f in sorted(RAW.glob("*.txt")):
    raw = f.read_text(encoding="utf-8")
    cleaned, removed, citation = clean(raw)
    pct = 100 * (len(raw) - len(cleaned)) / max(len(raw), 1)
    if find_start(cleaned.splitlines()) is None:
        no_start.append((f.stem, cleaned))
    if pct > 10:
        high_cut.append((f.stem, pct, removed))

print("==== A: no start line:", len(no_start), "files ====")
for stem, cleaned in no_start:
    lines = cleaned.splitlines()
    print("--", stem, "|", len(lines), "lines")
    shown = 0
    for i, l in enumerate(lines):
        low = l.lower()
        if "delivered" in low or (len(l) < 40 and ("order" in low or "judgment" in low)):
            print("    ", i, repr(l[:80]))
            shown += 1
            if shown >= 5:
                break

print("==== B: cut over 10% ====")
for stem, pct, removed in high_cut:
    print("--", stem, f"{pct:.1f}%", "|", len(removed), "patterns removed")
    for p in sorted(removed, key=len, reverse=True)[:8]:
        print("    ", repr(p[:75]))