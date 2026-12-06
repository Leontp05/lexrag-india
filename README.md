LexRAG-India

Evaluated hybrid retrieval and citation-grounded answers over Indian Supreme Court judgments.

Status: work in progress. Data ingestion and cleaning are done; retrieval, evaluation and the demo are next. No results are reported yet, and this README will only show numbers I have measured.

Disclaimer: this is a research aid for law students and junior lawyers. It is not legal advice.

The problem

Keyword search misses relevant precedents that use different wording for the same idea, and general chatbots can invent case names and citations that do not exist. LexRAG-India aims to find relevant passages in real judgments, answer only from those passages, cite them, and say "insufficient evidence" when retrieval is weak.

Plan
OFFLINE:  PDFs -> text -> clean -> section-aware chunks -> BM25 index + dense (BGE-M3) index
ONLINE:   question -> BM25 + dense -> RRF fusion -> cross-encoder rerank
                   -> LLM answer with [n] citations -> citation check -> abstain if evidence is weak

What makes it more than a PDF chatbot is the evaluation: every retrieval choice should be justified by a metric (Recall@10, nDCG@10, MRR) on a citation-graph benchmark, with an ablation table and per-stage latency.

Progress
[x] Download and extract one year (2023, English): 854 judgments
[x] PDF to text (PyMuPDF), with logging of failures and scan-like files
[x] Cleaning: running headers, margin letters, page numbers, hyphenation, PDF ligatures (NFKC)
[x] Extraction of each judgment's reporter citation, checked against the page range in its file name
[ ] Metadata table (case title, date, bench)
[ ] Section-aware chunking
[ ] Citation parser and citation graph
[ ] BM25 baseline and evaluation set
[ ] Dense retrieval, fusion, reranker
[ ] Grounded generation, verifier, abstain rule
[ ] API, UI and free-tier deployment
Results

Not measured yet.

System	Recall@10	nDCG@10	MRR
BM25 only	TBD	TBD	TBD
Dense only	TBD	TBD	TBD
BM25 + dense (RRF)	TBD	TBD	TBD
+ reranker	TBD	TBD	TBD
Data

Indian Supreme Court judgments from the AWS Open Data Registry, licensed CC-BY-4.0.

Vanga (2025). Indian Supreme Court Judgments [Data set]. AWS Open Data Registry. https://registry.opendata.aws/indian-supreme-court-judgments/

Raw and processed data are not committed to this repo.

Known limitations so far

See NOTES.md for the full list. In short: one scanned file needs OCR, a few files have no detectable start of judgment, and the header-removal rule can delete some real short lines in a handful of files.

Reproduce the data steps (Windows PowerShell)
powershell
python -m venv .venv
.venv\Scripts\activate
pip install pymupdf pandas pyarrow tqdm regex

mkdir data\raw\2023
aws s3 cp s3://indian-supreme-court-judgments/data/tar/year=2023/english/english.tar data\raw\2023\ --no-sign-request
cd data\raw\2023; tar -xf english.tar; cd ..\..\..

python ingest_all.py
python clean_all.py
Tech

Python, PyMuPDF, pandas. Planned: bm25s, BGE-M3, bge-reranker-v2-m3, Qdrant, FastAPI, Gradio, Hugging Face Spaces.