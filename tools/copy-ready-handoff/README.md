# copy-ready-handoff

An agent skill for handing work back in a form the user can use as-is:
track what the user has actually sent, merge every unsent point into one
complete copyable block, and deliver files and reports in the exact final
form requested, verified from the recipient's side.

When an agent drafts messages across several turns, the drafts drift.
The user corrects one line, adds one point, and the next reply shows
only the newest fragment — leaving the user to assemble the final
message from three earlier replies, unsure whether the version they are
about to send still contains everything. The same drift hits files: a
manual requested as a PDF arrives as a Markdown draft, a meeting URL
arrives as a link card instead of copyable text, an image is missing
from the delivered file. This skill treats handoff as a state problem
first: a draft shown is not a draft sent, and a file built is not a
file delivered.

## What it does

1. Tracks the sent state of every draft. Showing a draft, approving its
   wording and sending it are three different states; until the user
   says they sent it or a sent record proves it, the draft counts as
   unsent and every point in it stays pending.
2. Merges pending points forward. When the conversation adds a point or
   a correction, the next draft carries all unsent points, not just the
   newest fragment. A delta is shown only when the earlier text is
   confirmed sent; anything deliberately left out is named.
3. Gives one complete copyable block. A message the user will paste
   stands alone in a single code block, greeting and closing included,
   with explanations and options kept outside the block. Links, meeting
   URLs and identifiers are given as plain text in a code block; a link
   card may accompany them but never replaces them.
4. Delivers the final form, verified from the recipient side. A PDF
   manual is delivered as a PDF, a file meant for a named device is
   checked to open there by default, images are embedded or bundled,
   relative references resolve, and links work. A known gap is fixed
   before the deliverable is called ready, or the partial version is
   named as partial with the missing part stated.
5. Names versions by their real referent — the current production site,
   the revised test site with its URL — instead of invented labels the
   user has to ask about.

## How to use

- Copy `SKILL.md` into your agent's skills/instructions folder, or paste
  it into the system instructions of the agent you use for drafting and
  handoffs.
- Let the agent keep the pending-points list: every draft it shows is
  unsent until you confirm the send, and the next draft must merge the
  full list.
- When you ask for a file or a report, name the final form and the
  device it must open on; the skill makes the agent verify that exact
  form before reporting it ready.

## Publication note

This is the first publication of this skill in this repository. The
published `SKILL.md` is the current version with one change: the
environment-specific connector section was rewritten in general terms.
The internal skill metadata file (`skill.yaml`, which carries
improvement-tracking handles) is not part of the method and is not
published.

## What it will not do

- It does not assume a draft was sent. If the record does not settle
  whether an earlier draft went out and the answer changes the wording,
  it asks once — and hands over the complete merged draft while waiting.
- It does not present an intermediate (an editable source, a Markdown
  draft, a lone HTML copy) as the finished deliverable.
- It does not hide a gap behind a warning. A partial deliverable is
  named as partial, with the missing part and the fix under way.
- It does not send anything itself. Sending stays with the user; the
  skill governs what the agent hands over.
