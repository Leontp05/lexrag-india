import re

# NEW: protects footnote lines like "1 1986 4 SCC 753"
FOOTNOTE = re.compile(r"^\s*\d{1,2}\s+(?:1[89]|20)\d{2}\s")

# NEW: matches "[2023] 10 S.C.R. 1001 : 2023 INSC 600"
CITATION_HEADER = re.compile(
    r"(?m)^\[\d{4}\]\s+\d+\s+S\.?C\.?R\.?\s+\d+\s*:\s*\d{4}\s+INSC\s+\d+\s*\n?"
)
# NEW: looser header without the INSC part (used only as a fallback)
CITATION_LOOSE = re.compile(r"(?m)^\[\d{4}\][ \t]+\d+[ \t]+S\.?C\.?R\.?[ \t]+\d+[ \t]*$")

# NEW: finds the citation, returns (text without it, the citation or None)
def pull_citation_header(text):
    m = CITATION_HEADER.search(text)
    if m:                                        # strict match: remove it and keep it
        return CITATION_HEADER.sub("", text), m.group(0).strip()
    m = CITATION_LOOSE.search(text)              # fallback: keep the text, just record it
    return text, (m.group(0).strip() if m else None)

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

# CHANGED: now returns THREE things (text, removed set, citation)
def clean(text):
    text, citation = pull_citation_header(text)   # NEW: first step
    text = remove_margin_noise(text)
    text = join_hyphenated(text)
    text, removed = remove_repeated_lines(text)
    return tidy_whitespace(text), removed, citation