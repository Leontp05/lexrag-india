import re
import unicodedata
# NEW: protects footnote lines like "1 1986 4 SCC 753"
FOOTNOTE = re.compile(r"^\s*\d{1,2}\s+(?:1[89]|20)\d{2}\s")

CITATION_HEADER = re.compile(
    r"(?m)^[ \t]*\[\d{4}\][ \t]+(?:\d+[ \t]+)?S\.C\.R\.[ \t]+\d+[ \t]*:[ \t]*\d{4}[ \t]+INSC[ \t]+\d+[ \t]*\n?"
)
CITATION_LOOSE = re.compile(
    r"(?m)^[ \t]*\[\d{4}\][ \t]+(?:\d+[ \t]+)?S\.C\.R\.[ \t]+\d+[ \t]*$\n?"
)

def pull_citation_header(text):
    m = CITATION_HEADER.search(text)
    if m:
        return CITATION_HEADER.sub("", text), m.group(0).strip()
    m = CITATION_LOOSE.search(text)
    if m:                                           # CHANGED: now also removes the first match
        return CITATION_LOOSE.sub("", text, count=1), m.group(0).strip()
    return text, None

def remove_margin_noise(text):
    return re.sub(r"(?m)^[ \t]*(?:[A-H]|\d{1,4})[ \t]*$\n?", "", text)

def join_hyphenated(text):
    # CHANGED: only join lowercase letters; keep the hyphen in number ranges
    text = re.sub(r"([a-z])-\n([a-z])", r"\1\2", text)
    return re.sub(r"(\d)-\n(\d)", r"\1-\2", text)

def remove_repeated_lines(text, min_count=3, max_len=80):
    lines = text.splitlines()
    norm = [re.sub(r"\d+", "#", l.strip()) for l in lines]
    counts = {}
    for n in norm:
        counts[n] = counts.get(n, 0) + 1
    kept, removed = [], set()
    for line, n in zip(lines, norm):
        # CHANGED: added "and not FOOTNOTE.match(line)"
        if n and len(n) <= max_len and counts[n] >= min_count and not FOOTNOTE.match(line):
            removed.add(n)
        else:
            kept.append(line)
    return "\n".join(kept), removed

def tidy_whitespace(text):
    text = re.sub(r"[ \t]+\n", "\n", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()

LIG_SPLIT = re.compile(r"(?<![A-Za-z])(ffi|ffl|fi|fl)[ \t]*\n\s*(?=[a-z])")   # NEW

def repair_ligature_splits(text):                                             # NEW
    """'to fi\\n nd' -> 'to find': glue a stray ligature piece to the word after it."""
    return LIG_SPLIT.sub(r"\1", text)
# CHANGED: now returns THREE things (text, removed set, citation)
def clean(text):
    text = unicodedata.normalize("NFKC", text)
    text = repair_ligature_splits(text)       # NEW  (use the variable name your function uses)   # NEW: ﬁ -> fi, etc.
    text, citation = pull_citation_header(text)   # NEW: first step
    text = remove_margin_noise(text)
    text = join_hyphenated(text)
    n_pages = max(1, len(text) // 2200)           # rough page count: your files average ~2,200 chars/page
    text, removed = remove_repeated_lines(text, min_count=max(3, n_pages // 3))
    return tidy_whitespace(text), removed, citation

DELIVERED = re.compile(
    r"(?i)^(?:the\s+)?(?:following\s+|two\s+)?(?:judgments?|orders?)\W*\s+of\s+the\s+court\s+(?:was|were)\s+(?:delivered|passed)"
)

def find_start(lines):
    """Index of the line where the court's own text begins, or None."""
    for i, l in enumerate(lines):                       # pass 1: "Judgment of the Court was delivered"
        if DELIVERED.match(l.strip()):
            return i
    for i, l in enumerate(lines):                       # pass 2: a bare ORDER / JUDGMENT heading
        if l.strip() in ("ORDER", "JUDGMENT", "J U D G M E N T", "O R D E R"):
            return i
    return None