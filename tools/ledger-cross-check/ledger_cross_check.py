#!/usr/bin/env python3
"""ledger-cross-check: cross-check an article ledger against its article folders.

Reads the run table in LEDGER.md (date / slug / status rows) and checks each
entry against the matching dated folder (YYYY-MM-DD-<slug>/): the folder must
exist, the required files (FACT_PACK.md, ARTICLE_DRAFT.md, QA_NOTES.md) must
be present, and the draft must mention the slug. It also checks the reverse
direction (folders with no ledger row) and prints match / mismatch counts.

The point of the tool: if work records are kept as one canonical ledger,
a small script — not a human rereading everything — can later verify that
the records and the artifacts still agree, and surface exactly where they
drifted (renamed slugs, folders kept on another machine, and so on).

Usage: python3 ledger_cross_check.py <path-to-articles-dir>
Exit code: 0 when there are no mismatches, 1 otherwise.
"""
import re
import sys
from pathlib import Path

REQUIRED_FILES = ["FACT_PACK.md", "ARTICLE_DRAFT.md", "QA_NOTES.md"]


def parse_ledger_rows(ledger_text):
    rows = []
    for line in ledger_text.splitlines():
        m = re.match(r"\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*([a-z0-9\-]+)\s*\|\s*([^|]+)\|", line)
        if m:
            rows.append({"date": m.group(1), "slug": m.group(2), "status": m.group(3).strip()})
    return rows


def main():
    base = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    ledger = (base / "LEDGER.md").read_text(encoding="utf-8")
    rows = parse_ledger_rows(ledger)

    folder_names = {p.name for p in base.iterdir() if p.is_dir() and re.match(r"\d{4}-\d{2}-\d{2}-", p.name)}

    checked = 0
    matched = 0
    problems = []

    for row in rows:
        folder = base / f"{row['date']}-{row['slug']}"
        checked += 1
        if not folder.is_dir():
            problems.append(f"台帳にあるがフォルダが無い: {row['date']} {row['slug']}（状態: {row['status']}）")
            continue
        ok = True
        for name in REQUIRED_FILES:
            if not (folder / name).is_file():
                problems.append(f"必須ファイル欠落: {folder.name}/{name}")
                ok = False
        draft = folder / "ARTICLE_DRAFT.md"
        if draft.is_file():
            text = draft.read_text(encoding="utf-8", errors="replace")
            if row["slug"] not in text:
                problems.append(f"原稿内にslug記載なし: {folder.name}")
                ok = False
        if ok:
            matched += 1

    ledger_folder_keys = {f"{r['date']}-{r['slug']}" for r in rows}
    for name in sorted(folder_names):
        checked += 1
        if name not in ledger_folder_keys:
            problems.append(f"フォルダはあるが台帳テーブルに無い: {name}")
        else:
            matched += 1

    print(f"照合対象: {checked} 件")
    print(f"一致: {matched} 件")
    print(f"食い違い: {len(problems)} 件")
    for p in problems:
        print(f"- {p}")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
