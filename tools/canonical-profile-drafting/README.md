# canonical-profile-drafting

An agent skill for drafting a resume, career history, or professional
profile from one canonical career record — read the record first, check
coverage across every role before showing the draft, and weight strong
and weak items deliberately instead of padding everything equally.

When an agent drafts a profile from memory summaries and the current
conversation, the same corrections come back every time: a role that was
in the record never made it into the draft, current work is described
narrower than it really is, a contractor engagement is paraphrased into
something that sounds like employment, a weak dated track record gets
three paragraphs while the work that actually carries the application
sits at the bottom. This skill treats profile drafting as a
source-checking problem first: there is one canonical record, the draft
is built from it, and nothing enters the profile as fact until the
record — or the user, for the gaps — confirms it.

## What it does

1. Reads the canonical record first. It finds where the career record
   and the current-status page live and reads both in full. Summaries
   and indexes are pointers, not substitutes. The user is asked only
   about facts the record does not contain, and anything stale or
   unconfirmed in the record is marked unconfirmed until resolved.
2. Checks coverage before showing the draft. Every past role and
   engagement in the record must appear in the draft or be deliberately
   compressed — nothing drops out silently. Current work is covered in
   its actual breadth, a business or side practice running in parallel
   is included, stated strengths match what the record supports, and
   the exact engagement form (employee, contractor, freelancer) and
   relationship to each organization are preserved instead of being
   paraphrased into a vaguer or stronger claim.
3. Structures the draft so quality survives. The opening leads with the
   strongest differentiator and the current role, not a generic summary
   of years and duties. Prior approved versions are read as a format
   reference, with the canonical record winning every factual conflict.
   Major engagements get an episode shape — problem, action, result,
   with role, team and tools beside it — and a missing element is
   marked as a gap instead of being invented. The skills list stays an
   index so detail lives in one place, every number carries its
   context (baseline, scope, period), and the work matching the target
   role sits early, not after a long chronology.
4. Weights strong and weak items. Items that carry the application get
   detail and numbers; weak or dated track records are compressed to a
   brief mention, and the same compression is applied to similar weak
   items once the rule is set for one of them. Figures or claims the
   user calls unnecessary or overstated are removed even when the
   record contains them. The full draft text is shown to the user
   before it is registered or submitted anywhere, and corrections are
   folded into every version and site that reuses the text.

## How to use

- Copy `SKILL.md` into your agent's skills/instructions folder, or paste
  it into the system instructions of the agent you use for profile
  drafting.
- Keep one canonical career record and one current-status page, and let
  the agent read both before every draft — including short ones.
- When a registration site allows different lengths, ask for a short and
  a long version from the same checked material instead of redrafting
  from scratch, and keep a dated copy of each approved text with its
  source record.

## Publication note

This is the first publication of this skill in this repository. The
published `SKILL.md` is the current version with one change: the
environment-specific connector section was rewritten in general terms.
The internal skill metadata file (`skill.yaml`, which carries
improvement-tracking handles) is not part of the method and is not
published. The skill itself contains no career facts: it describes how
to draft from a record, never whose record it is.

## What it will not do

- It does not draft from a memory summary or the current conversation
  alone when a canonical record exists.
- It does not invent a missing episode element, a number, or a result
  the record does not support; gaps are marked as gaps.
- It does not strengthen an engagement form or a relationship to an
  organization beyond what the record states.
- It does not register or submit the profile anywhere by itself.
  Showing the user the full text and submitting stay separate steps,
  and submission stays with the user.
