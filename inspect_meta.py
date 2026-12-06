import sys
sys.stdout.reconfigure(encoding="utf-8")
import pandas as pd

df = pd.read_parquet("data/raw/meta/metadata_2023.parquet")

print("rows, columns:", df.shape)
print("---- columns and types ----")
print(df.dtypes)
print("---- how many values are missing in each column ----")
print(df.isna().sum())
print("---- first 2 rows, one field per line ----")
for _, row in df.head(2).iterrows():
    for col, val in row.items():
        print(f"{col}: {str(val)[:100]!r}")
    print("-----")