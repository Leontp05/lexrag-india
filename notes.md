# Data quirks (2023 English judgments)
- Running headers on each page: case title (often split over 2 lines), judge name in brackets, "SUPREME COURT REPORTS", "[2023] N S.C.R. page"
- Margin letters A-H and bare page numbers on their own lines
- Footnote citations like "1 1986 4 SCC 753" look like repeated headers; protected by a regex
- 304 of 854 files contain PDF ligatures (fi, ff, ffi ...); fixed with NFKC normalisation
- Citation, neutral citation (INSC), title, judge and decision date come from the metadata parquet (`case_id` = INSC, present for every row). The citation parsed from the PDF header is only a cross-check; it agreed on every comparable file.
- The headnote (reporter's summary) comes before "The Judgment of the Court was delivered by"
- Some documents are short orders ("The Order of the Court was passed by"), not judgments

# Known limitations
- 4 files have no start marker, to be chunked as plain windows: 2023_15_44_82, 2023_1_1099_1104, 2023_1_463_472, 2023_3_175_183
- 1 scanned file needs OCR (~430 chars/page): 2023_6_992_1045_EN
- 2023_1_1045_1064_EN has 10 pages but its file name implies 20 (unexplained)
- Repeated-line header removal can delete real short lines (table fragments, repeated facts). Worst case: 2023_3_345_353_EN, about 10% of its text. A position-based rule (first lines of each page) would fix it.
- Metadata has 856 rows for 2023 but the tar has 854 English PDFs. Missing: 2023_10_160_288_EN, 2023_3_30_compressed_EN (cause unknown)
- Metadata columns `description` and `author_judge` are empty for every row

## Chunking (Day 4)
- 23,283 chunks from 854 docs: 19,512 judgment, 3,695 headnote, 76 unknown (4 docs with no start marker).
- Windows of 350 words, 50 overlap. A tail adding fewer than 50 new words is absorbed into the previous chunk, so chunks are 100-399 words. Without this, 284 chunks were near-duplicate tails.
- Chunk text is stored twice: `text` (passage only) and `index_text` (title + passage). The flag `PREFIX_TITLE` in `chunk.py` controls `index_text`. Option A vs B is an ablation to run later.
- Headnote and judgment are chunked separately, so no chunk mixes the two.

## Ligature repair
- PDF extraction split ligatures from their word with a newline, e.g. `fi\n nd`. 20% of chunks were affected.
- `clean.py` now glues a standalone fi/fl/ffi/ffl piece to the lowercase word after it: 11,001 joins.
- Known leftovers: about 6 broken one-off words (fictio, figu, firefi, filinga, fienda); 3 `fi\n  davit` cases whose cause I could not explain, with no `fidavit` in the cleaned corpus. A bare `ff` is not repaired on purpose.
- The scanned file `2023_6_992_1045_EN` still has almost no text (needs OCR).
- The scanned file `2023_6_992_1045_EN` (54 pages) yields only 10 chunks / 3,282 words; it needs OCR.