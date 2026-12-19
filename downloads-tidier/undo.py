"""Put files back using the tidier's undo log. Never overwrites, never deletes.

    python undo.py C:/Users/YOU/Downloads-copy              # undo every logged move, newest first
    python undo.py C:/Users/YOU/Downloads-copy --last 1     # undo only the last one
    python undo.py C:/Users/YOU/Downloads-copy --dry-run    # show what would happen
"""
import argparse
import csv
from pathlib import Path


def main():
    p = argparse.ArgumentParser()
    p.add_argument("folder")
    p.add_argument("--last", type=int, default=0, help="undo only the last N entries")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()
    root = Path(a.folder).resolve()
    rows = list(csv.DictReader(open(root / "_tidy" / "undo-log.csv", newline="", encoding="utf-8")))
    rows.reverse()
    if a.last:
        rows = rows[: a.last]
    for r in rows:
        src, dst = root / r["to"], root / r["from"]
        if not src.exists():
            print(f"skip (not there any more): {r['to']}")
            continue
        if dst.exists():
            print(f"skip (would overwrite): {r['from']}")
            continue
        print(f"{'would move' if a.dry_run else 'moved'}: {r['to']} -> {r['from']}")
        if not a.dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            src.rename(dst)


if __name__ == "__main__":
    main()
