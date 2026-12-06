import pathlib, re
from clean import clean

SRC = pathlib.Path("data/processed/text")
DST = pathlib.Path("data/processed/clean")
DST.mkdir(parents=True, exist_ok=True)

START = re.compile(r"(?i)judgment of the court was delivered")
NAME = re.compile(r"\d{4}_\d+_(\d+)_(\d+)_EN")

report = []
total = bad = 0                                                        # NEW
print(f"{'file':24} {'raw':>7} {'clean':>7} {'%cut':>5} {'start':>5} {'pg_ok':>5}  citation")
for f in sorted(SRC.glob("*.txt")):
    raw = f.read_text(encoding="utf-8")
    cleaned, removed, citation = clean(raw)
    (DST / f.name).write_text(cleaned, encoding="utf-8")

    start = next((i for i, l in enumerate(cleaned.splitlines()) if START.search(l)), None)
    pct = 100 * (len(raw) - len(cleaned)) / max(len(raw), 1)
    first_page = NAME.match(f.stem).group(1)
    pg_ok = bool(citation) and re.search(rf"S\.?C\.?R\.?\s+{first_page}\b", citation) is not None

    total += 1                                                         # NEW
    problem = citation is None or start is None or not pg_ok or pct < 1 or pct > 10   # NEW
    if problem:                                                        # NEW: only print suspicious files
        bad += 1
        print(f"{f.stem:24} {len(raw):>7} {len(cleaned):>7} {pct:>5.1f} {str(start):>5} {str(pg_ok):>5}  {citation}")
    report.append(f"== {f.name}\n" + "\n".join(sorted(removed)) + "\n")

pathlib.Path("data/processed/removed_report.txt").write_text("\n".join(report), encoding="utf-8")
print(f"{bad} of {total} files flagged")                               # NEW