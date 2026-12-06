import pathlib, re
from clean import clean

SRC = pathlib.Path("data/processed/text")
DST = pathlib.Path("data/processed/clean")
DST.mkdir(parents=True, exist_ok=True)

START = re.compile(r"(?i)judgment of the court was delivered")

report = []
print(f"{'file':28} {'raw':>7} {'clean':>7} {'%cut':>5}  {'citation':32} start_line")
for f in sorted(SRC.glob("*.txt")):
    raw = f.read_text(encoding="utf-8")
    cleaned, removed, citation = clean(raw)
    (DST / f.name).write_text(cleaned, encoding="utf-8")

    start = next((i for i, l in enumerate(cleaned.splitlines()) if START.search(l)), None)
    pct = 100 * (len(raw) - len(cleaned)) / max(len(raw), 1)
    print(f"{f.stem:28} {len(raw):>7} {len(cleaned):>7} {pct:>5.1f}  {str(citation):32} {start}")
    report.append(f"== {f.name}\n" + "\n".join(sorted(removed)) + "\n")

pathlib.Path("data/processed/removed_report.txt").write_text("\n".join(report), encoding="utf-8")