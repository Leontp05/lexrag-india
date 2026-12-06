import pathlib, collections

counts = collections.Counter()
files_with = 0
for f in pathlib.Path("data/processed/text").glob("*.txt"):
    t = f.read_text(encoding="utf-8")
    lig = [ch for ch in t if 0xFB00 <= ord(ch) <= 0xFB06]
    if lig:
        files_with += 1
    counts.update(lig)

print("files with ligatures:", files_with)
print({hex(ord(k)): v for k, v in counts.items()})