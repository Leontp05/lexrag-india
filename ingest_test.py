import pymupdf           # PyMuPDF's import name
import pathlib

RAW = pathlib.Path("data/raw/2023")
OUT = pathlib.Path("data/processed/text")
OUT.mkdir(parents=True, exist_ok=True)

pdfs = sorted(RAW.rglob("*.pdf"))[:20]

for pdf in pdfs:
    doc = pymupdf.open(str(pdf)) 
    pages = [page.get_text("text") for page in doc]
    text = "\n".join(pages)

    out_path = OUT / (pdf.stem + ".txt")
    out_path.write_text(text, encoding="utf-8")

    n_pages = len(doc)
    print(f"{pdf.name}: {n_pages} pages, {len(text)} chars, {len(text) // max(n_pages, 1)} chars/page")
    doc.close()