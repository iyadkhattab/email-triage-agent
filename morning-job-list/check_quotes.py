"""check_quotes.py FOLDER: is every quoted line in today.md really in THAT job's post? One quote per line: first to last quotation mark."""
import re, sys
from pathlib import Path
d = Path(sys.argv[1]); n = lambda s: re.sub(r"\W+", " ", s).lower().strip()
src = {p.name: n(p.read_text("utf-8")) for p in d.glob("posts/*.txt")}
raw = {p.name: p.read_text("utf-8") for p in d.glob("posts/*.txt")}
ok = wrong = bad = 0; url = None
for line in (d / "today.md").read_text("utf-8").splitlines():
    if line.startswith("#"): url = None
    if m := re.search(r"https?://\S+", line): url = m[0].rstrip(").,:")
    if not (m := re.search(r"[\"“](.{12,})[\"”]", line)): continue
    parts = [p for p in (n(x) for x in re.split(r"\.\.\.|…", m[1])) if len(p) > 8]
    hits = [f for f, s in src.items() if all(p in s for p in parts)]
    if not hits: bad += 1; print("NOT FOUND:", line[:200])
    elif url and not any(url in raw[f] for f in hits): wrong += 1; print("WRONG POST:", line[:200])
    else: ok += 1
print(f"{d}: {ok} quotes real, {wrong} from another post, {bad} not found")
