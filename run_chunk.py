# run_chunk.py
import sys
import pathlib
import pandas as pd
from chunk import chunk_document

sys.stdout.reconfigure(encoding="utf-8")

CLEAN_DIR = pathlib.Path("data/processed/clean")
OUT = "data/processed/chunks.parquet"

meta = pd.read_parquet("data/processed/metadata.parquet")

rows, missing = [], []
for doc_id, title in zip(meta["doc_id"], meta["title"]):
    path = CLEAN_DIR / f"{doc_id}.txt"
    if not path.exists():
        missing.append(doc_id)
        continue
    text = path.read_text(encoding="utf-8")
    rows.extend(chunk_document(doc_id, title, text))

chunks = pd.DataFrame(rows)
chunks.to_parquet(OUT, index=False)

# ---- sanity stats ----
per_doc = chunks.groupby("doc_id").size()
print("docs with chunks:", per_doc.shape[0], "of", len(meta))
print("missing clean files:", missing)
print("total chunks:", len(chunks))
print("\nchunks per doc:\n", per_doc.describe())
print("\nwords per chunk:\n", chunks["n_words"].describe())
print("\nsection counts:\n", chunks["section"].value_counts())
print("\nunknown-section docs:", sorted(chunks.loc[chunks.section == "unknown", "doc_id"].unique()))
print("\nshortest 5 chunks:")
for _, r in chunks.nsmallest(5, "n_words").iterrows():
    print(r.n_words, r.section, r.chunk_id, "|", r.text[:80])
print("\nlongest 3 chunks:")
for _, r in chunks.nlargest(3, "n_words").iterrows():
    print(r.n_words, r.section, r.chunk_id)
print("\nchunks under 100 words:", (chunks.n_words < 100).sum())
SCANNED = "2023_6_992_1045_EN"                       # NEW
scan = chunks[chunks.doc_id == SCANNED]
print(f"\nscanned file {SCANNED}: {len(scan)} chunks, "
      f"{scan.n_words.sum()} words total (needs OCR, left as a known limitation)")