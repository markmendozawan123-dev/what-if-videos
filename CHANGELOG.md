# Changelog

## Unreleased — 2026-12-21 (reference lessons)

- Added `docs/REFERENCE-LESSONS.md` from Mark's reference study
  ("What If You Were the ONLY SOLDIER in Your Country?" by Niko and Miko,
  23:51, ~82K views in 16h) — original application, no copying.
- Caption rule changed for long form: **no burned-in captions in the
  master**; narration + picture carry the story, with an optional
  `captions.srt` track cut from the aligned timing. Burned-in captions
  remain for Shorts / an asked-for cutdown only. Updated `SKILL.md`,
  `AGENTS.md`, `README.md`, `docs/VOICE.md`, `docs/QUALITY-GATE.md`,
  `skills/voice.md`, `skills/quality-gate.md`, scene-plan template.
- Craft baked in: second-person narration ~145-165 wpm, short sentences,
  repeated motifs; lighting by story state; colour as narrative label
  (desaturated backgrounds, one saturated focal colour); camera economy;
  small hero vs large opponent/crowd; chapters every 40-90s
  (question-reversal-cost); reuse one main location; simple readable
  effects; silence/pauses for emphasis, voice in front.

## Unreleased — 2026-12-21 (doctor fix)

- Fixed `scripts/doctor.py`: it test-rendered `shorts/hammock`
  (`hammock.html`), which is not in this package, so doctor could never
  pass on a fresh install. It now renders the bundled test scene
  `engine/doctor.html`/`engine/doctor.js` (one cast member on a plain
  lawn, one wide still) to `videos/doctor/v_wide.png`. Also fixed the
  missing-assets hint to name what-if-videos.zip. Verified by fresh
  unzip + `npm install` + doctor run: READY.

## Unreleased — 2026-12-21 (structure)

- Restructured like the reference layout Mark approved (skills/ +
  templates/ + hook formulas); all content original to this engine.
- `skills/`: hook-scoring, script-writing, packaging, retention, voice,
  quality-gate — one SKILL-style file per job, distilled from `SKILL.md`
  and `docs/` (which remain the parent rules).
- `templates/`: script-template.md, chapter-outline-template.md,
  posting-pack-template.txt, scene-plan-template.md.
- `docs/HOOK-FORMULAS.md`: 21 original what-if hook formulas (rule-with-a-
  cost, clock/deadline, body/senses, world rules, social stakes, story
  promise) plus a /25 scoring rubric.
- Long-form-only, Puck voice, and the quality gate unchanged.

## v1.0 — 2026-12-21

First release of Mark's What If Engine, published on GitHub
(markmendozawan123-dev/what-if-videos).

- **Long-form only** (Mark's direction, 2026-12-21): ~5-10 min, 16:9,
  1920x1080, chaptered escalation-ladder scripts with retention design
  (hook, open loop, chapter cliffhangers, midpoint hinge, cost/clock,
  payoff ending). Shorts are only an optional cutdown of a finished long
  form, when Mark asks.
- `SKILL.md` agent instructions: taken-check (YouTube + Facebook/Instagram),
  script checker, Puck voice (Gemini TTS) with cleaning chain, 3D scene
  build, CC0/CC BY sound effects, resumable chunked full-quality render,
  posting pack with chapters, quality gate, posting only with Mark's
  authorization to Noxveil (@Nox_Clips3000).
- `engine/`: three.js scene kit — MakeHuman cast rig, life/face/motion/moves
  animation layers, stage/lighting/grades, street/house/props sets, particle
  FX, frame checker. Adapted from Tenax's How You Invented kit under its
  licence (see LICENSE/CREDITS.md).
- `topics.md`: 36 open what-if topics with hooks, web-checked 2026-12-21,
  plus a taken list.
- `examples/come-back-save-the-world/`: Mark's "come back to life and save
  the world" premise with reference script and long-form chapter outline.
- Docs: `docs/ANIMATION.md`, `docs/VOICE.md`, `docs/QUALITY-GATE.md`,
  `docs/PACKAGING.md`.
- Standing rules baked in: Puck voice (Charon rejected), #usa and never
  #pinoy, wind turbine easter egg, one ghost beat max, compressed drone
  reveal, clean living environments, science honesty, alternate
  Short/long-form schedule with the How You Invented queue.
