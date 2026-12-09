# check_ligature.py
import re, pandas as pd

chunks = pd.read_parquet("data/processed/chunks.parquet")
pat = re.compile(r"\b(fi|fl|ff|ffi|ffl) [a-z]{1,4}\b")
hits = chunks["text"].str.count(pat)
print("chunks with a hit:", (hits > 0).sum(), "of", len(chunks))
print("total hits:", hits.sum())
sample = chunks["text"].str.findall(pat.pattern).explode().dropna()
print(sample.value_counts().head(10))