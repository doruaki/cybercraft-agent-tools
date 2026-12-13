#!/usr/bin/env python3
"""Validate a compact case-current-state file without changing it."""

from __future__ import annotations

import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

SECTIONS = ["FACT", "USER", "REPORT", "UNCONFIRMED", "DECISION", "AI_JUDGMENT", "CONSTRAINTS"]
EVIDENCE_SECTIONS = {"FACT", "USER", "REPORT"}
STATUSES = {"active", "superseded", "contested"}
FIELD_RE = re.compile(r"(?:^|[;\s])(status|actor|scope|excludes|basis|reevaluate|superseded_by)=([^;\s]+)")
SRC_RE = re.compile(r"(?:^|\s)src=([^\s;]+)")
CASE_RE = re.compile(r"#case-([A-Za-z0-9_-]+)")


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: check_case_state.py <case-state.md>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1]).expanduser()
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    meta = dict(re.findall(r"^(case_id|updated_at|last_primary_check):\s*(.+)$", text, re.MULTILINE))
    for key in ("case_id", "updated_at", "last_primary_check"):
        if not meta.get(key):
            errors.append(f"missing metadata: {key}")
    case_id = meta.get("case_id", "")

    found: dict[str, list[tuple[int, str]]] = defaultdict(list)
    current = None
    for number, line in enumerate(text.splitlines(), 1):
        heading = re.match(r"^##\s+([A-Z_]+)\s*$", line)
        if heading:
            current = heading.group(1)
            continue
        if current in SECTIONS and line.startswith("- "):
            found[current].append((number, line))

    for section in SECTIONS:
        if section not in found:
            errors.append(f"missing section: {section}")

    evidence_sources: list[str] = []
    active_keys: dict[tuple[str, str], int] = {}
    status_counts: Counter[str] = Counter()

    for section, rows in found.items():
        for number, line in rows:
            cases = CASE_RE.findall(line)
            if cases != [case_id]:
                errors.append(f"line {number}: expected only #case-{case_id}, got {cases or 'none'}")
            src_match = SRC_RE.search(line)
            if not src_match:
                errors.append(f"line {number}: missing src=")
            elif section in EVIDENCE_SECTIONS:
                evidence_sources.append(src_match.group(1))

            if section == "FACT" and "AI_JUDGMENT" in line:
                errors.append(f"line {number}: AI_JUDGMENT found in FACT")
            if section != "AI_JUDGMENT":
                continue

            fields = dict(FIELD_RE.findall(line))
            for key in ("status", "actor", "scope", "excludes", "basis", "reevaluate"):
                if not fields.get(key):
                    errors.append(f"line {number}: missing {key}=")
            status = fields.get("status", "")
            status_counts[status] += 1
            if status not in STATUSES:
                errors.append(f"line {number}: invalid status={status!r}")
            if status == "superseded" and not fields.get("superseded_by"):
                errors.append(f"line {number}: superseded judgment missing superseded_by=")
            if status == "active":
                key = (fields.get("actor", ""), fields.get("scope", ""))
                if key in active_keys:
                    errors.append(
                        f"line {number}: duplicate active judgment for actor/scope {key}; "
                        f"first at line {active_keys[key]}"
                    )
                active_keys[key] = number

    duplicate_sources = sorted(src for src, count in Counter(evidence_sources).items() if count > 1)
    print(f"case={case_id}")
    print(f"sections={','.join(f'{s}:{len(found[s])}' for s in SECTIONS)}")
    print(f"judgment_statuses={','.join(f'{s}:{status_counts[s]}' for s in sorted(STATUSES))}")
    print(f"evidence_rows={len(evidence_sources)} unique_src={len(set(evidence_sources))}")
    print(f"duplicate_src={','.join(duplicate_sources) if duplicate_sources else 'none'}")

    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
