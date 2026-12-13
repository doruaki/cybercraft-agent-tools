# Roadmap

Everything below is **planned**, not built, unless a tool directory says otherwise.

- **planned** — Grok Build port of the folder-queue runner, then a measured comparison on identical job files.
- **planned** — English version of the mini-agent-harness build prompt.
- **planned** — Publish the queue runner code itself after it is extracted and sanitized from the home machine (currently only the build prompt and report hook are here).
- **planned** — Design-director skill, after review of the copy that lives on another machine.
- **planned** — Sample case-state files and tests for the checker.
- **planned** — A sanitized, synthetic-data demo of cross-border e-commerce listing judgment (matching, profit, and telling fetch failure apart from zero results). No client code or data.

## In development: machine detection instead of AI patrols

Status: **in development**. Design and a draft implementation prompt exist; the detector itself is not finished or verified yet, and no token savings are claimed here because they have not been measured end to end.

The idea: most scheduled "check whether anything changed" jobs do not need a language model. A small Python script can watch local folders, queue state, and read-only APIs, compare message IDs or file timestamps, and write one small manifest JSON. The AI wakes up only when the manifest says something actually changed; on a quiet day, patrol token cost is zero by construction.

Design rules:

- Detectors hold no login credentials. Local and public information is checked mechanically; services that require login are handled through their notification email, and whatever truly cannot be mechanized stays on a minimal-frequency AI check.
- Fetch failure is never reported as "no change". The manifest separates present, absent, and error, and carries its own generation time so a stale manifest is visible.
- Message bodies and personal data stay out of the manifest; IDs, timestamps, and sizes are enough to detect change.
- Known open problem: detecting change locally is the easy half. A clean path for that change to wake the agent is still being worked out, and until it exists the saving is partial, not total.
