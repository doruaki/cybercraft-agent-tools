# token-efficient-monitoring

An agent skill for stopping scheduled AI patrols from burning tokens on
nothing.

If your AI agent runs recurring checks — patrol a folder, watch an inbox,
poll a status page — most runs probably find nothing, reread the same large
inputs, and cost real money anyway. This skill is the audit-and-redesign
procedure used in a working one-person web studio to fix that:

1. **Inventory and classify** every recurring check before changing
   anything: cadence, runs per day, and recent runs split into changed /
   unchanged / blocked / failed / stale.
2. **Put a mechanical detector in front of the agent.** A small script
   watches file times, hashes, counts or watermarks, and wakes the agent
   only on a real transition. No change means no agent run at all.
3. **Deduplicate by state, not by run**, so an unchanged blocked state is
   reported once instead of at full cadence forever.
4. **Prove the report reaches the user.** Detection is not monitoring:
   the chain change → identification → reading → delivered report →
   watermark advance is verified end to end.
5. **Prove the saving with a no-change test**, and claim savings only from
   measured runs per day or wake-ups before and after — never from a
   shorter prompt.

## How to use

- Copy `SKILL.md` into your agent's skills/instructions folder, or paste it
  into the system instructions of the agent that manages your scheduled
  jobs.
- Ask the agent to run the audit section first and show you the inventory
  and classification before it proposes any change.
- Approve changes as one package (job, current → proposed cadence or
  detector, accepted detection delay, measured or estimated saving).
- After the change, have the agent run the no-change test and report
  measured wake-ups before and after.

## What it will not do

- It does not claim a percentage saving in advance. Savings depend on how
  many of your checks can sit behind a detector, and the skill requires
  measuring rather than promising.
- It does not shorten prompts and call that optimization.
- It does not change, disable or retime any schedule without explicit
  approval covering that exact change.

## Status

In use. Extracted from the monitoring redesign of a live agent setup
(folder-queue job runner plus scheduled checks and change detectors), where
several AI-cron watches were replaced by mechanical change detectors that
wake the agent only on transitions.

## License

MIT. See the repository LICENSE.
