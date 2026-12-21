---
name: script-writing
description: Write the chaptered escalation-ladder script (~700-1400 words) for a long-form What If video and pass the script checker. Use after the hook is scored and taken-checked.
---

# Script writing

Parent rules live in `../SKILL.md`. Start from
`../templates/script-template.md` and `../templates/chapter-outline-template.md`;
reference example: `../examples/come-back-save-the-world/`.

## Shape (the long-form spine)
- **Open on the scenario already happening.** "You", the impossible thing,
  first frame shows it. Stack two questions where it fits.
- **Open loop in the first 10-30s:** promise the biggest consequence, pay it
  off only near the end; restate it briefly at chapter boundaries.
- **4-7 chapters**, each with its own mini-hook and payoff, each ending on
  the next, bigger question — a cliffhanger beat, not a summary.
- **Escalation ladder:** at least 3 major turns ("But / Then / Until ..."),
  each a visible consequence that follows logically from the last beat, and
  watchable action beats ("So you ...") in every chapter. Hard cuts on
  "but", "so", "until"; the picture keeps changing every few seconds.
- **A cost or clock** that runs out, fades, or gets closer across chapters.
- **Midpoint hinge:** a fake ending broken by a consequence scene that
  launches the second half at higher stakes.
- **Pattern interrupts:** vary location, scale, and camera per chapter
  (wide, close-up, cutaway/x-ray where it teaches, the one ghost beat,
  compressed drone reveal) so no two chapters look alike.
- **Ending** answers the title, pays the open loop, loops to the opening
  image transformed. No summary, no CTA in the video itself.

## Craft rules
- ~700-1400 words (~5-10 min at Puck pace). One voiced line per row in
  `script.txt`; shot notes in `[brackets]` on their own rows above the line.
- Write for the ear: short spoken sentences, no colons, dashes, or brackets
  in voiced lines.
- Sense + hook: every beat serves the ladder or the hook; cut the rest.
- Science what-ifs: defensible claims only, speculation labelled, no
  invented statistics. Story what-ifs: original characters/situations.
- Run `python3 scripts/check_script.py videos/<topic> --long` until OK
  before voice generation. Never copy another creator's wording or jokes.
