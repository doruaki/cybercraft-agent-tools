# Token-efficient monitoring

An agent skill for auditing and redesigning recurring checks — scheduled
patrols, inbox watches, status polls — so a cheap mechanical detector does
the watching and the AI agent wakes only when something actually changed.

It was extracted from a working one-person studio where the scheduled AI
patrols themselves had become a major cost: most runs found nothing, reread
the same large inputs, and still occasionally failed to deliver the one
report that mattered. The fix was not shorter prompts. It was fewer
wake-ups, and a delivery chain that is checked end to end.

The skill is deliberately strict about evidence: a shorter instruction is
not an optimization, and no saving is claimed until runs per day or agent
wake-ups are measured before and after the change.

## Audit the wake-ups before you optimize anything

- Inventory every recurring check first: every scheduled job and every
  event hook your agent platform runs. Record each job's cadence, runs per
  day, owner, delivery destination and stop condition before proposing a
  change.

- Classify recent runs by outcome. Separate changed, changed but
  unreadable, unchanged, blocked on the same unmet condition, fetch failed,
  stale data and partial failure, because each class needs a different fix.

- Rank the jobs by agent wake-ups per day and by cost per run when run
  records show it. Fix the wake-up count before you shorten any instruction
  text.

- Never call a shorter prompt or a narrower read an optimization by itself.
  Claim a saving only from measured runs per day, agent wake-ups or
  recorded token use before and after the change.

## Put a mechanical detector in front of the agent

- Ask whether the check can be decided without judgment. Use a small script
  or other mechanical detector for state that a file time, hash, count,
  status field, watermark or new-item list can settle.

- Wake the agent only on a real transition. Treat a new item, a changed
  value, a terminal state and a failure-state change as wake events, and
  treat no change as silence with no agent run and no reread of large
  inputs.

- Keep the detector input minimal. Read the smallest state that proves
  change, store a watermark or last-seen marker, and pass only the changed
  items to the agent that wakes.

- Keep an agent-scheduled job only for work that needs judgment, tools or
  writing on every run. State why that job cannot sit behind a detector
  before you keep its cadence.

- Slow or stop a watch that is blocked on a person or an external event.
  Name the unblock signal that restarts it, so the same blocked state is
  not rechecked at full cadence until then.

## Stop identical failures from looping

- Deduplicate by state, not by run. Report an unchanged or blocked state
  once, then stay silent until the state, the error or the unblock
  condition changes.

- Back off or stop after repeated identical failures, and preserve
  rate-limit stops, account locks and denied access instead of retrying
  around them.

- Keep fetch failure distinct from no change. A failed or stale read proves
  nothing about the source, so never record it as an unchanged result or
  advance the watermark past it.

## Prove the report reaches the user

- Trace the whole chain before calling a watch working. A detected change
  must identify which item changed, read its content, deliver a readable
  report to the user, and only then advance the watermark or focus marker
  for the items actually delivered.

- Never treat a live detector, a rising revision count or an aggregate
  change signal as monitoring success by itself. Detection without
  identification, reading or delivery is a broken watch that happens to
  have a heartbeat.

- Classify changed but unidentifiable or unreadable as a degraded state,
  not as no change. Report it to the user once with the affected scope,
  what cannot be read and the step that unblocks it, then deduplicate
  repeats until that state changes.

- Answer a status question for each watch by name, with its subject,
  cadence, last report actually delivered and when, what is currently
  unreadable, and the next wake or unblock condition. Do not answer with
  the last check time, detector revision or a bare status word alone.

## Change schedules only inside the approval given

- Present the change as one package before you apply it. Name each job, its
  current and proposed cadence or detector, the detection delay the user
  accepts and the measured or estimated saving, keeping estimates labeled
  as estimates.

- Get the user's explicit approval before you create, retime, disable or
  enable a schedule or hook, unless an approval already given covers that
  exact change. A request to reduce cost is not approval for every schedule
  change it might imply.

- Read the saved configuration back after each change. Confirm the cadence,
  target and stop condition match what was approved before you report the
  change as done.

- Dry-run a detector before enabling it. Confirm a dry run does not consume
  the detection it reports.

## Prove the saving with a no-change test

- Test the detector on real unchanged data and confirm zero agent wake-ups.
  Then test one synthetic or isolated change end to end and confirm exactly
  one wake carrying only the changed item, a readable report delivered to
  the user, and the watermark advancing only for that delivered item.

- Measure again after the change has run. Report runs per day and agent
  wake-ups before and after, and separate the measured result from any
  projection.

## Alternatives for better results

- Replace polling with a source-side notification, webhook or feed when the
  source offers one. A pushed event removes both the wake-ups and the
  detection delay.

- Batch several low-urgency checks into one scheduled run when they share
  inputs. One wake that settles several questions beats several wakes that
  each reread the same state.

- Lengthen the interval instead of building a detector when the detection
  delay costs the user nothing. The cheapest mechanism that meets the delay
  the user accepted wins.
