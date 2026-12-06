import pathlib, re
from clean import clean

f = sorted(pathlib.Path("data/processed/text").glob("*.txt"))[0]
raw = f.read_text(encoding="utf-8")
cleaned, removed, citation = clean(raw)          # CHANGED: three values now

print(len(raw), "->", len(cleaned), "chars")
print("removed patterns:", removed)
print("citation found:", citation)               # NEW
print("lone letters left:", len(re.findall(r"(?m)^[A-H]$", cleaned)))
print("number-only lines left:", len(re.findall(r"(?m)^\d{1,4}$", cleaned)))
print("hyphen line-ends left:", len(re.findall(r"\w-\n\w", cleaned)))

# NEW: footnotes should now survive
print("---- footnote lines in cleaned text ----")
for line in cleaned.splitlines():
    if "SCC" in line:
        print(repr(line))

# NEW: the hex check (strange characters in the RAW text)
print("---- non-ASCII characters in raw text ----")
print({hex(ord(c)) for c in raw if ord(c) > 127})

# NEW: where do the sections start?
print("---- section markers (line number, text) ----")
for i, line in enumerate(cleaned.splitlines()):
    if any(k in line for k in ("HELD", "JUDGMENT", "CIVIL APPELLATE", "CASE LAW REFERENCE")):
        print(i, line[:70])

print("---- hyphen fix check ----")
print("range intact:", "9697-9698" in cleaned, "| bad merge:", "96979698" in cleaned)
print("---- lines 100-120 of cleaned text ----")
print("\n".join(cleaned.splitlines()[100:120]))