# Video Director Prompt

Turn a one-line video idea into a ready-to-paste video-generation prompt by
having the AI agent act as the director: it selects only the checklist items
that matter for the shot, fills them in, and writes the prompt for you.

## Source and attribution

This skill is a reconstruction based on a public X post by
@lucky_note_lab — "Museをプロの映像監督に変える神プロンプト（36項目）"
(https://x.com/lucky_note_lab/status/2133867574865858929, posted
2026-12-18 JST).

The original article's verbatim prompt was not publicly retrievable, so
this skill is **not** the original text. It was rebuilt from the post text
and its two checklist images, then reorganized into an operating procedure
through use in a working one-person web/video studio. Credit for the
underlying idea and the 36-item checklist goes to the original author.

## When to use

When the user gives a one-line video idea (or a script/shot) and wants a
video-generation prompt, a shot design, or a fix for a failed generation.
Works for Muse Video and other text/image-to-video models.

## Core rule

The user writes 1 line. The assistant acts as the director: select only the
checklist items that matter for this shot, fill them in, and output a
ready-to-paste English generation prompt. Never dump all 36 items into
every prompt.

## The 36-item checklist (select, don't stack)

- Design: timed action beats (per-second movement), start/end composition, one role per cut, first-1-second hook, storyboard + seconds
- Camera/framing: camera position & movement (one clear move per beat), framing, composition & negative space, foreground/background motion, lens choice
- Subject/physics/acting: pose/state to show, character consistency lock, gravity & acceleration, gaze & emotion, character reference image, face/hand distortion check
- Look: light & color, background density & contrast, texture & atmosphere, color consistency across cuts, resolution & smoothness
- Sound: sound direction (what is heard, and what stops when), sync & balance
- Format/safety/ops: aspect ratio, prevent stray text, originality & rights check, loop elements, short test first, keyword/合言葉, save the pre-read/plan, generation budget split, log prompt vs result, opening adjustment, thumbnail & posting prep, final check on a phone screen, log audience reaction

## Output format

1. Japanese: one short line confirming the intent and the items selected (name them).
2. The English generation prompt, ordered: format lock (ratio, seconds, single take) → subject/character lock → per-second action beats → camera → light/look → sound → end composition.
3. Negative/avoid notes only when a known failure mode applies (stray text, face/hand distortion).

## Failure rescue (instead of regenerating from scratch)

Ask for / infer two lists: KEEP (parts that worked) and FIX (parts to change). Re-issue the prompt with KEEP locked verbatim and only the checklist items tied to FIX changed. Log prompt vs result each round.

## Workflow around generation

Short test clip first → check on phone size → adjust the opening first → then full generation → record prompt, result, and reaction for the next shot.
