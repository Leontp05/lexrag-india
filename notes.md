# Data quirks (2023 English judgments)
- Running headers on each page: case title (often split over 2 lines), judge name in brackets, "SUPREME COURT REPORTS", "[2023] N S.C.R. page"
- Margin letters A-H and bare page numbers on their own lines
- Footnote citations like "1 1986 4 SCC 753" look like repeated headers; protected by a regex
- 304 of 854 files contain PDF ligatures (fi, ff, ffi ...); fixed with NFKC normalisation
- The citation header appears on page 1 only. Some files have no INSC neutral citation (2023_10_11_73_EN), some have no volume number (2023_13_724_742_EN)
- The headnote (reporter's summary) comes before "The Judgment of the Court was delivered by"
- Some documents are short orders ("The Order of the Court was passed by"), not judgments

# Known limitations
- 4 files have no start marker, to be chunked as plain windows: 2023_15_44_82, 2023_1_1099_1104, 2023_1_463_472, 2023_3_175_183
- 1 scanned file needs OCR (~430 chars/page): 2023_6_992_1045_EN
- 2023_1_1045_1064_EN has 10 pages but its file name implies 20 (unexplained)
- Repeated-line header removal can delete real short lines (table fragments, repeated facts). Worst case: 2023_3_345_353_EN, about 10% of its text. A position-based rule (first lines of each page) would fix it.