# Mini Agent Harness — English summary

`HARNESS_PROMPT.ja.md` is the full build prompt, in Japanese. This page explains what it builds and why, so an English reader can judge it before translating or adapting it. It is a summary, not a replacement for the prompt.

## The problem

A small always-on computer can run coding agents unattended, but unattended is where the damage happens: jobs run with nobody watching, reports claim success nobody checked, approvals get blurred, and state ends up scattered across chats. The harness is the set of rails that makes unattended work boring.

## What it sets up

1. **Roles first.** One agent plans, one implements, a human approves categories of work. The prompt starts by fixing who may decide what.
2. **One source of truth.** Project state lives in an Obsidian vault (plain Markdown), not in chat history. Every task writes its result back and reads the file again to verify the write. A report without the write-back counts as partial, not done.
3. **A folder queue.** Approved job files are dropped into an inbox folder and run one at a time. Placing a file is the approval, so the text is reviewed before it is placed, and changing the text means re-approval. A STOP file halts the queue. Unattended permissions and silent notifications are treated as explicit trade-offs, not defaults.
4. **Dated reports.** A stop hook extracts each run's final report into a timestamped file, so later runs cannot overwrite the evidence for earlier ones.
5. **Approval categories.** Read-only diagnosis, verification, and record-keeping may be issued automatically and logged. Deletion, external sending, spending, settings changes, new scheduled jobs, and production releases always need explicit human approval.
6. **Scheduled jobs with freshness rules.** A job that finds no input, or stale input, records a failure instead of recycling yesterday's data as today's result.
7. **Private test servers.** Preview servers stay resident on the mini and bind only to the private network, so a closed desktop does not take previews down and nothing is exposed publicly by accident.
8. **Verification discipline.** Premises are checked against real files before work starts, and results are checked against real files after. Documented, adopted, implemented, and verified are different states and are never merged.

## How adoption works

The build is staged: inventory the machine, propose a plan, get approval, run a small smoke test, then move to production use. Reports follow a fixed shape — conclusion, premise check, what changed, verification counts, permission differences, remaining human gates, and the write-back result.

No credentials, addresses, or site-specific values are included. Each adopter supplies their own locally.
