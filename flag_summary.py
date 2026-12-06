import pathlib, re, json, collections, statistics
from clean import clean

SRC = pathlib.Path("data/processed/text")
START = re.compile(r"(?i)judgment of the court was delivered")
NAME = re.compile(r"\d{4}_\d+_(\d+)_(\d+)_EN")

reasons = collections.defaultdict(list)   # reason -> list of file stems
pcts = []

for f in sorted(SRC.glob("*.txt")):
    raw = f.read_text(encoding="utf-8")
    cleaned, removed, citation = clean(raw)
    pct = 100 * (len(raw) - len(cleaned)) / max(len(raw), 1)
    pcts.append(pct)
    start = next((i for i, l in enumerate(cleaned.splitlines()) if START.search(l)), None)
    first_page = NAME.match(f.stem).group(1)
    pg_ok = bool(citation) and re.search(rf"S\.?C\.?R\.?\s+{first_page}\b", citation) is not None

    if citation is None:  reasons["no citation"].append(f.stem)
    elif not pg_ok:       reasons["citation page mismatch"].append(f.stem)
    if start is None:     reasons["no start line"].append(f.stem)
    if pct < 1:           reasons["cut under 1%"].append(f.stem)
    if pct > 10:          reasons["cut over 10%"].append(f.stem)

print("---- flags by reason ----")
for r, files in sorted(reasons.items(), key=lambda kv: -len(kv[1])):
    print(f"{len(files):4}  {r}")
    for s in files[:3]:
        print("        e.g.", s)

pcts.sort()
q = lambda p: pcts[int(p * (len(pcts) - 1))]
print("---- %cut distribution ----")
print(f"min {pcts[0]:.1f} | p10 {q(.1):.1f} | median {statistics.median(pcts):.1f} | p90 {q(.9):.1f} | max {pcts[-1]:.1f}")

print("---- ingest report ----")
rep = json.loads(pathlib.Path("data/processed/ingest_report.json").read_text(encoding="utf-8"))
print("low_text:", rep["low_text"])
print("page_mismatch:", rep["page_mismatch"])
print("failed:", rep["failed"])