# What If Videos — Long Form Engine

An animated "What if..." **long-form** video-making package owned by **Mark** (YouTube:
**Noxveil @Nox_Clips3000**), built to be auto-worked by his AI agent Muse.

**Long form only (Mark, 2026-12-21):** the main product is a ~5-10 minute, 16:9,
1920x1080 video built in chapters with retention design — hook in the first seconds, an
open loop promised early and paid off late, each chapter ending on a bigger question, a
midpoint hinge, and an ending that answers the title. Shorts belong to Mark's How You
Invented queue; the only Short this engine makes is an **optional vertical cutdown** of a
finished long form, and only when Mark asks for one.

Two families of scenarios: **science what-ifs** (real physics, honest consequences) and
**story what-ifs** (fictional premise, emotional stakes — e.g. "What if you came back to life
and had to save the world from ending?").

## How it works

The agent reads `SKILL.md` and follows it end to end: taken-check the scenario, write and check
the chaptered script (~700-1400 words), generate the Puck voiceover (Google Gemini TTS), build
the 3D scene with three.js (real people in a real place), cut every shot on the voice, lay
recorded sound effects, render full quality in resumable chunks, write a posting pack with
chapter timestamps, and post **only with Mark's authorization**. In Mark's alternate schedule
(Short one day, long form next), this engine fills the long-form slot.

## Install

1. Unzip anywhere, e.g. `~/workspace/projects/what-if-videos/`.
2. Requirements: Python 3.12+, Node.js, FFmpeg, and a Chromium/Chrome binary for headless
   rendering. On Mark's VM, see `SETUP-NOTES.md` for the exact `CHROME=` prefix (no GPU;
   SwiftShader software rendering, so a 5-minute long form takes 2-4 days and a 10-minute
   one proportionally longer).
3. Install engine dependencies once:
   ```bash
   cd engine && npm install
   ```
4. Verify:
   ```bash
   python3 scripts/doctor.py
   ```
   Proceed when it says READY (a no-GPU warning is expected on Mark's VM).
5. Voice generation uses Mark's connected Gemini TTS helper
   (`~/workspace/custom-connectors/custom.gemini-tts/bin/tts.py --voice Puck`). No API keys are
   stored in this package.

## Use

Tell the agent, for example:

> Make a long form what if: you came back to life and had to save the world.
> Make a what if video about gravity being half for one day, about 7 minutes.
> (Optional, after a long form is done) Cut a Short from the strongest chapter.

Or pick from `topics.md` (checked open topics with hooks). Each video gets its own folder under
`videos/<topic>/` with script, voice, timing, NOTES.md handoff record, and posting pack.

Check a script by hand any time:

```bash
python3 scripts/check_script.py videos/<topic> --long
```

## Folder layout

```
what-if-videos/
├── README.md        this file
├── SKILL.md         agent instructions (the brain) — read first
├── AGENTS.md        pointer for coding agents
├── topics.md        checked open/taken scenarios with hooks
├── CHANGELOG.md     release history
├── SETUP-NOTES.md   Mark's VM specifics
├── CREDITS.md       third-party asset licences
├── LICENSE          ownership and terms
├── skills/          hook-scoring, script-writing, packaging, retention,
│                    voice, quality-gate (one skill file per job)
├── templates/       script, chapter-outline, posting-pack, scene-plan
├── docs/            ANIMATION.md, VOICE.md, QUALITY-GATE.md, PACKAGING.md,
│                    HOOK-FORMULAS.md (21 formulas + scoring rubric),
│                    REFERENCE-LESSONS.md (reference craft, SRT captions)
├── engine/          three.js scene kit (cast, sets, motion, checker, renderer)
├── scripts/         checker, align, timing, doctor, SFX tools
├── sfx/             sound-effect mixer
├── examples/        reference example topic with script, outline + posting pack
└── videos/          one folder per produced video (created as you go)
```

## Rules that never bend

- Long form is the product (~5-10 min, 16:9); a Short is only an optional cutdown Mark asks for.
- Puck voice only (Charon rejected by Mark; ElevenLabs closed unless he reopens it).
- Full quality render, no burned-in captions in the long-form master (optional SRT
  caption track instead), #usa and never #pinoy.
- Quality gate before posting; never post a broken video.
- Auto-post only with Mark's authorization, to Noxveil.
- Science honesty: no invented facts or statistics; speculation is labelled as speculation.
