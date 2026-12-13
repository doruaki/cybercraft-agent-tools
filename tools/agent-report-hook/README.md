# Agent Report Hook

Status: in use in the author's queue setup. `extract_report.py` is a stop-hook style script that reads hook JSON on stdin, extracts the final assistant report from a transcript JSONL, and writes a dated report plus `latest-report.md`. It always exits 0 so it never blocks the agent. Reports may contain local paths from your own sessions; do not commit them.
