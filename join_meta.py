import sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
import pandas as pd
from clean import clean

meta = pd.read_parquet("data/raw/meta/metadata_2023.parquet")
meta["doc_id"] = meta["path"] + "_EN"

TEXT = pathlib.Path("data/processed/text")
stems = {p.stem for p in pathlib.Path("data/processed/clean").glob("*.txt")}
ids = set(meta["doc_id"])

# 1. Does the join work, in both directions?
print("rows:", len(meta), "| unique doc_id:", meta["doc_id"].nunique())
print("in metadata, no text file:", sorted(ids - stems))
print("text file, not in metadata:", sorted(stems - ids))
print("empty description:", int((meta["description"].str.strip() == "").sum()))

# 2. Does the metadata agree with the citation we extracted from the PDF text?
bad_cit, bad_insc = [], []
for _, r in meta[meta["doc_id"].isin(stems)].iterrows():
    raw = (TEXT / f"{r.doc_id}.txt").read_text(encoding="utf-8")
    _, _, cit = clean(raw)
    if cit is None or not cit.startswith(r.citation.strip()):
        bad_cit.append((r.doc_id, r.citation, cit))
    insc = r.case_id.split()[-1]
    if cit and "INSC" in cit and not cit.endswith("INSC " + insc):
        bad_insc.append((r.doc_id, r.case_id, cit))
print("citation disagrees:", len(bad_cit))
for x in bad_cit[:8]:
    print("   ", x)
print("neutral citation disagrees:", len(bad_insc))
for x in bad_insc[:8]:
    print("   ", x)

# 3. Save a slimmer table that keeps only the columns we will use
keep = ["doc_id", "title", "petitioner", "respondent", "judge", "citation",
        "case_id", "decision_date", "disposal_nature", "available_languages"]
slim = meta[meta["doc_id"].isin(stems)][keep].copy()
slim["title"] = slim["title"].str.replace(r"\s+", " ", regex=True).str.strip()
slim["decision_date"] = pd.to_datetime(slim["decision_date"], format="%d-%m-%Y")
slim.to_parquet("data/processed/metadata.parquet", index=False)
print("saved:", slim.shape)