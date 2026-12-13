#!/usr/bin/env python3
"""Claude Code Stop hook: extract the session's final report to a file.

Reads the hook JSON from stdin (contains transcript_path, session_id, cwd),
parses the transcript JSONL, takes the last assistant text message, and saves
it as a report under ./reports/ next to this script.

Always exits 0 so it never blocks Claude Code.
"""
import json
import os
import sys
from datetime import datetime


def last_assistant_text(transcript_path):
    last_text = None
    with open(transcript_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue
            if entry.get("type") != "assistant":
                continue
            message = entry.get("message") or {}
            content = message.get("content")
            texts = []
            if isinstance(content, str):
                texts.append(content)
            elif isinstance(content, list):
                for block in content:
                    if isinstance(block, dict) and block.get("type") == "text":
                        texts.append(block.get("text", ""))
            joined = "\n".join(t for t in texts if t.strip())
            if joined:
                last_text = joined
    return last_text


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0

    transcript_path = data.get("transcript_path")
    if not transcript_path or not os.path.exists(transcript_path):
        return 0

    try:
        report = last_assistant_text(transcript_path)
    except Exception:
        return 0
    if not report:
        return 0

    base_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(base_dir, "reports")
    os.makedirs(out_dir, exist_ok=True)

    now = datetime.now()
    header = (
        f"# Claude Code 作業報告\n"
        f"- 日時: {now.strftime('%Y-%m-%d %H:%M:%S')}\n"
        f"- セッション: {data.get('session_id', '')}\n"
        f"- プロジェクト: {data.get('cwd', '')}\n\n---\n\n"
    )
    body = header + report + "\n"

    stamped = os.path.join(out_dir, now.strftime("%Y%m%d-%H%M%S-report.md"))
    with open(stamped, "w", encoding="utf-8") as f:
        f.write(body)
    with open(os.path.join(out_dir, "latest-report.md"), "w", encoding="utf-8") as f:
        f.write(body)
    return 0


if __name__ == "__main__":
    sys.exit(main())
