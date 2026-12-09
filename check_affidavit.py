# check_affidavit.py
import pathlib, re, sys
sys.stdout.reconfigure(encoding="utf-8")

text = "\n".join(f.read_text(encoding="utf-8")
                for f in pathlib.Path("data/processed/clean").glob("*.txt"))
for w in ["affidavit", "fidavit", "affidavits", "fidavits"]:
    print(w, len(re.findall(rf"(?<![A-Za-z]){w}(?![A-Za-z])", text.lower())))