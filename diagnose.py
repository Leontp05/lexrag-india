import pathlib, re, collections

TXT = pathlib.Path("data/processed/text")
f = sorted(TXT.glob("*.txt"))[0]
text = f.read_text(encoding="utf-8")

lines = [l.strip() for l in text.splitlines() if l.strip()]
normalised = [re.sub(r"\d+", "#", l) for l in lines]

print(f.name, "-", len(lines), "non-empty lines")
for line, n in collections.Counter(normalised).most_common(10):
    print(n, repr(line[:80]))

print("lines ending with a hyphen:", sum(l.endswith("-") for l in lines))