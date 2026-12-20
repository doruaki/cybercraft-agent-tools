# Implementation Prompt Handoff

Status: in use. An agent skill for issuing implementation prompts to another agent or machine: verify the premises against the canonical sources first, package one self-contained prompt, and read back the real artifact instead of trusting a success signal.

This is the current version of the skill we use in our own work, published as-is apart from removing environment-specific tool names. An earlier, shorter version of this skill was published in this repository before; this update adds the vantage-point rules and the scoped stop conditions described below.

## What it does

The skill is a checklist in four parts:

1. **Verify the premises before you issue.** List every premise the prompt depends on (file and skill locations, status flags, approval state, versions, prior results), read the canonical source for each one in the same turn, and record the vantage point of every check — a path that is invisible from a remote workspace may be present on the host that actually holds it. Report "not visible from here" as exactly that, never as unreachable or deleted.
2. **Package one deliverable prompt.** One self-contained prompt by default: goal, verified premises with sources, scope exclusions, stop conditions, verification steps, report format. Stop conditions are scoped to the surface where the risk can actually occur, and a gate the executor cannot verify is never issued — an impossible precondition is reported once, not retried across executors.
3. **Read back the result, not the success signal.** An exit code or a "succeeded" status is a signal to check, not the outcome. Read the dated report or artifact the work produced, check its freshness and its changed-file list against the agreed scope, and verify at least one load-bearing outcome on the real file before reporting completion.
4. **Alternatives for better results.** Let the executor verify premises first and stop on a mismatch, pre-register pass thresholds before trial work, and send one short harmless test job through a new unattended route before the first production job.

## How to use

Copy `SKILL.md` into your agent environment's skill folder (for example a Claude Code / agent skills directory), or paste its contents into your agent's instructions. No configuration, credentials or external services are required.

## Files

- `SKILL.md` — the skill itself.
- `README.md` — this file.

## License

MIT (see the repository LICENSE).
