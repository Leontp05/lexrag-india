import re
from clean import find_start   # NEW
# chunk.py
import re

CHUNK_SIZE = 350      # words per window
OVERLAP = 50          # words shared between neighbouring windows
PREFIX_TITLE = True   # decision 2 (option B); flip to False to test option A


MIN_NEW = 50          # NEW: a tail must add at least this many new words

def window_chunks(text, size=CHUNK_SIZE, overlap=OVERLAP, min_new=MIN_NEW):  # CHANGED
    words = text.split()
    if not words:
        return []
    if len(words) <= size:
        return [" ".join(words)]
    step = size - overlap
    chunks, i = [], 0
    while True:
        end = i + size
        left = len(words) - end                 # words not yet covered after this window
        if left <= 0:                           # window reaches the end
            chunks.append(" ".join(words[i:]))
            break
        if left < min_new:                      # tail too small: absorb into this chunk
            chunks.append(" ".join(words[i:]))
            break
        chunks.append(" ".join(words[i:end]))
        i += step
    return chunks
def chunk_document(doc_id, title, text):          # NEW
    """Split one cleaned document into labelled chunks (list of dicts)."""
    lines = text.split("\n")
    idx = find_start(lines)

    if idx is None:                                # no marker: plain windows
        parts = [("unknown", text)]
    else:                                          # marker found: two sections
        head = "\n".join(lines[:idx])
        body = "\n".join(lines[idx:])
        parts = [("headnote", head), ("judgment", body)]

    rows, n = [], 0
    for section, part_text in parts:
        for passage in window_chunks(part_text):
            n += 1
            rows.append({
                "chunk_id": f"{doc_id}#{n:03d}",
                "doc_id": doc_id,
                "title": title,
                "year": int(doc_id[:4]),
                "section": section,
                "text": passage,
                "index_text": f"{title}. {passage}" if PREFIX_TITLE else passage,
                "n_words": len(passage.split()),
            })
    return rows
if __name__ == "__main__":
    demo = " ".join(f"w{i}" for i in range(1000))
    out = window_chunks(demo)
    print(len(out), [len(c.split()) for c in out])