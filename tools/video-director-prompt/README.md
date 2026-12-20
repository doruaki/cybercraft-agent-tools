# video-director-prompt

An agent skill that turns a one-line video idea into a production-ready
video-generation prompt. You write one line; the agent acts as the
director.

Video generation models take plain-English prompts, but a plain sentence
("a cat runs across a roof") leaves the camera, the timing, the sound and
the ending composition to chance. Professional shots are designed in
checklist items — per-second action beats, one clear camera move, what is
heard and what stops, the first and last frame. This skill packages a
36-item director's checklist and, more importantly, the discipline of
**selecting only the items a given shot needs** instead of stacking all 36
into every prompt.

## What it does

1. Takes your one-line idea (or an existing script/shot).
2. Selects the checklist items that matter for that shot and names them.
3. Outputs a ready-to-paste English prompt in a fixed order: format lock →
   subject lock → per-second action beats → camera → light/look → sound →
   end composition.
4. Adds negative/avoid notes only when a known failure mode applies
   (stray text, face/hand distortion).
5. On failure, it does not regenerate from scratch: it splits the result
   into KEEP and FIX, locks KEEP verbatim, and changes only the items tied
   to FIX.

## How to use

- Copy `SKILL.md` into your agent's skills/instructions folder, or paste
  it into the system instructions of the agent you use for video work.
- Give the agent a one-line idea, e.g. "shutters opening one by one in a
  shopping street on a morning after rain".
- Review the selected items and the generated prompt, run a short test
  clip first, check it at phone size, then generate the full version.

## Source and attribution

This skill is a reconstruction based on a public X post by
@lucky_note_lab — "Museをプロの映像監督に変える神プロンプト（36項目）"
(https://x.com/lucky_note_lab/status/2133867574865858929, posted
2026-12-18 JST). The original article's verbatim prompt was not publicly
retrievable; this is not the original text. It was rebuilt from the post
text and its two checklist images, and reorganized into an operating
procedure through practical use. Credit for the underlying idea and the
36-item checklist goes to the original author.

## What it will not do

- It does not guarantee generation quality or platform results; it is a
  prompt-design procedure, not a model.
- It does not reproduce the original author's prompt text (which was not
  publicly retrievable).

## License

MIT. See the repository LICENSE. The attribution note above must be kept
with the checklist material.
