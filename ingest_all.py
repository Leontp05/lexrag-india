import pymupdf, pathlib, re, json
from tqdm import tqdm

RAW = pathlib.Path("data/raw/2023")
OUT = pathlib.Path("data/processed/text")
OUT.mkdir(parents=True, exist_ok=True)
NAME = re.compile(r"\d{4}_\d+_(\d+)_(\d+)_EN")

pdfs = sorted(RAW.rglob("*.pdf"))
done = skipped = 0
failed, low_text, page_mismatch = [], [], []

for pdf in tqdm(pdfs):
    out = OUT / (pdf.stem + ".txt")
    if out.exists():                       # cached: skip work already done
        skipped += 1
        continue
    try:
        with pymupdf.open(str(pdf)) as doc:
            n_pages = len(doc)
            text = "\n".join(page.get_text("text") for page in doc)
        out.write_text(text, encoding="utf-8")
        done += 1
        if len(text) / max(n_pages, 1) < 500:          # probably a scan
            low_text.append(pdf.name)
        a, b = map(int, NAME.match(pdf.stem).groups())
        if n_pages != b - a + 1:                       # name says a different length
            page_mismatch.append((pdf.name, n_pages, b - a + 1))
    except Exception as e:
        failed.append((pdf.name, str(e)))              # log, never crash the run

print(f"done {done}, skipped {skipped}, failed {len(failed)}, "
      f"low-text {len(low_text)}, page mismatch {len(page_mismatch)}")
pathlib.Path("data/processed/ingest_report.json").write_text(
    json.dumps({"failed": failed, "low_text": low_text, "page_mismatch": page_mismatch}, indent=1),
    encoding="utf-8")