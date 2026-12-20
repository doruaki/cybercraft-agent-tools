# web-copy-improvement-loop

An agent skill for improving website copy in rounds: build a verified
material brief first, change one hypothesis at a time, score blind against
stable anchors, and stop on explicit conditions instead of chasing
absolute scores.

AI-written copy tends to drift. Each rewrite sounds a little different,
scores creep up or down for no clear reason, and nobody can say whether
the new version is actually better than the old one. This skill treats
copy improvement as a measurement problem first: if the ruler moves,
the numbers mean nothing. So the ruler — fixed scoring questions, a
prior-round winner and a stable anchor in every panel — is fixed before
any sentence is rewritten.

## What it does

1. Builds a material brief from facts the user supplied or a source can
   verify. Unverifiable slots are marked "needs input" instead of being
   filled with plausible-sounding copy.
2. Draws the page structure before sentences: one role per section, the
   main call to action at the hero, after the evidence, and at the close.
3. Runs one-hypothesis rounds. Each round pre-registers its hypothesis
   with pass/fail criteria, changes one thing at a time, and keeps the
   writer pass separate from the editor pass.
4. Scores blind with two scorers on fixed questions (conventional
   quality, style, trust, user experience; 160 points in the
   standardized rules). Progress is judged by the difference from the
   anchors and the spread between scorers, not by the absolute score.
5. Stops after two consecutive plateau or regression rounds, names the
   missing inputs that cap the score, and leaves the final eye and any
   production change to the user.

## How to use

- Copy `SKILL.md` into your agent's skills/instructions folder, or paste
  it into the system instructions of the agent you use for copy work.
- Start from the brief, not from a draft: page purpose, reader, the one
  action the page must produce, and the facts each section may use.
- Run rounds one hypothesis at a time, and keep the anchor-difference
  record for every round so ruler movement stays visible.
- The standardized rules at the end of `SKILL.md` (adopted 2026-12-09
  from trial rounds 1–8) are the operating defaults: structure map
  instead of a type template, swap test for stock phrases, sentence
  style pass, mechanical checks as a floor check only.

## Update note

The skill body in `SKILL.md` was already published in this repository;
this update replaces the earlier summary-only README (245 bytes) with
this usage guide. The skill body itself is unchanged: it is the current
version with only the environment-specific connector section removed.

## What it will not do

- It does not invent facts. Claims without backing in the brief are
  deleted or marked "needs input" by the editor pass.
- It does not treat a method creator's own trial run as independent
  verification that the method works.
- It does not let mechanical "AI smell" checks overrule blind scoring;
  disagreements between the two are recorded instead.
- It does not publish or deploy anything. The reached version is
  presented with its anchor differences, and production changes stay
  with the user.
