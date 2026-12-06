import pathlib

RAW = pathlib.Path("data/processed/text")
CLEAN = pathlib.Path("data/processed/clean")

# Check 1: why no citation in 11_73? Show lines that mention INSC or S.C.R.
print("---- check 1: header-like lines in 2023_10_11_73_EN (raw) ----")
raw = (RAW / "2023_10_11_73_EN.txt").read_text(encoding="utf-8")
shown = 0
for i, line in enumerate(raw.splitlines()):
    if "INSC" in line or "S.C.R" in line or "SCR" in line:
        print(i, repr(line))
        shown += 1
        if shown >= 12:
            break

# Check 2: how does 1196_1220 mark the start of the judgment?
print("---- check 2: 'deliver' lines in 2023_10_1196_1220_EN (clean) ----")
txt = (CLEAN / "2023_10_1196_1220_EN.txt").read_text(encoding="utf-8")
shown = 0
for i, line in enumerate(txt.splitlines()):
    if "deliver" in line.lower() or "judgment" in line.lower() and line.isupper():
        print(i, repr(line[:90]))
        shown += 1
        if shown >= 12:
            break

# Check 3: for every file, show the matched start line and the line after it
print("---- check 3: start line + next line, every file ----")
for f in sorted(CLEAN.glob("*.txt")):
    lines = f.read_text(encoding="utf-8").splitlines()
    for i, l in enumerate(lines):
        if "was delivered by" in l.lower():
            nxt = lines[i + 1] if i + 1 < len(lines) else ""
            print(f"{f.stem[:24]:24} {i:4} | {l[:45]!r} | {nxt[:40]!r}")
            break
print("---- check 4: raw lines around the first-page header, 2023_10_11_73_EN ----")
lines = raw.splitlines()
for i in range(40, 52):
    print(i, repr(lines[i]))
print("---- check 5: INSC count in raw 2023_10_11_73_EN ----")
print(raw.count("INSC"))