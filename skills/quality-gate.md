---
name: quality-gate
description: Run the five quality gates (script, voice, scene, render integrity, finished file) before any What If video posts. Fix first; never post a broken video.
---

# Quality gate

Parent rules live in `../SKILL.md`; full gate definitions, checker codes,
and the final pre-post checklist in `../docs/QUALITY-GATE.md`.

Mark's rule (2026-12-19): **render clean, SRT caption track matches the voiceover, no
bugs/freezes — fix first, never post a broken video to keep a schedule
moving.** The agent auto-checks and auto-approves against this gate; Mark
only steps in for choices only he can make (topic, voice change, posting
authorization).

## The five gates, in order
1. **Script** — `python3 scripts/check_script.py videos/<topic> --long`
   until OK; taken-check done; open loop, 4-7 chapter cliffhangers,
   midpoint hinge, cost/clock present (see `retention.md`).
2. **Voice** — Puck only, one generation, cleaned to -16 LUFS, starts by
   ~0.10s, aligned timings exist, checker re-run with timing passes.
3. **Scene** — doctor READY once per session; frame checker 0 unexplained
   problems (intended contacts allow-listed **with a reason**); stills
   reviewed for 16:9 framing, wind turbine easter egg, physics contact,
   background life, no burned-in captions in the master. One-off outside an
   authorized queue: show Mark stills, get his go before the long render.
4. **Render integrity** — engine hashed before, never edited mid-render,
   hash verified after; full quality 1920x1080, 30fps, resumable chunks;
   progress as chunks done/total with a labeled estimate range.
5. **Finished file** — framecheck contact sheets at 6 fps, look at EVERY
   sheet and cut; dead-shot detection; no freezes, clipping, floating
   props, or burned-in caption text. Passing the numbers is the floor, not the bar.

## Before any post
`captions.srt` matches voiceover word for word, master has no burned-in captions; narration clear above music/SFX;
title/thumbnail/description/chapters/tags exact from the posting pack
(#usa present, #pinoy absent, no #shorts on long form); duplicate check
done; Mark's authorization for this specific video. A failed gate is
reported plainly with what is needed — never worked around.
