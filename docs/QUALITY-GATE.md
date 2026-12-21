# Quality gate

Mark's rule (2026-12-19): **render clean, SRT caption track matches the voiceover, no
bugs/freezes — fix first, never post a broken video to keep a schedule
moving.** The agent auto-checks and auto-approves against this gate; Mark
only steps in for choices only he can make (topic, voice change, posting
authorization).

## Gate 1 — Script (before voice)

```bash
python3 scripts/check_script.py videos/<topic> --long
```

Checks: word count in long-form range, line 1 hooks with "you" inside the
scenario, at least 3 escalation turns (But/Then/Until/Except), at least 3
watchable action beats ("So you ..."), payoff ending that answers the title
with no CTA in the video, science honesty (bare numbers/percents flagged —
no invented statistics), and pacing from timing when present. FAIL = fix the
script; WARN = second look, recorded in NOTES.md. Also required by SKILL.md:
taken-check done (YouTube + Facebook/Instagram), open loop promised in the
first 10-30s, 4-7 chapters each ending on a bigger question, midpoint hinge,
cost/clock across chapters.

## Gate 2 — Voice (before scene build)

- Puck only, one generation, cleaned to -16 LUFS (`docs/VOICE.md`).
- Voice starts by ~0.10s; aligned word timings exist (`words.json`).
- Checker re-run with timing: pacing ~145-165 wpm, `captions.srt` will
  match the voiceover word for word because it is cut from the alignment.
  No burned-in captions in the long-form master.

## Gate 3 — Scene (before render)

```bash
python3 scripts/doctor.py        # once per session, CHROME set; must say READY
node engine/run.mjs <topic>.html check <out.json>   # under scripts/watch.py
```

The frame checker (`engine/check.js`) poses the whole film every 0.05s and
reports only what the camera can see: `FLOOR` (below ground), `PROP`/`BODY`/
`SELF` (interpenetration), `GRIP` (held thing off the hand/lips by >2cm),
`HOLE`/`GAP` (see-through prop parts), `FACE` (blank face on an emotional
line), `TOOL` (held tool the wrong way round), `GLIDE` (planted foot
skating), `FLOAT` (prop hanging mid-air), `POP`/`VANISH` (appearing or
vanishing mid-shot), `HOOK` (first second: nothing moving, still camera, or
no early event). Intended contacts go in the film's allow list **with a
reason**; unexplained problems must be **0**.

Then review stills (contact sheets via `scripts/sheet.py` /
`scripts/shotsheet.py`) for: framing in 16:9, wind turbine easter egg
visible outdoors (or through a window indoors), physics contact, background
life (vendors at stalls, passersby — secondary, never stealing action),
no burned-in captions in the master (SRT track instead), lighting by
story state and one saturated focal colour (see `REFERENCE-LESSONS.md`). For a one-off outside an authorized
queue, show Mark stills and get his go before the long render.

## Gate 4 — Render integrity

- Engine hashed before rendering (`scripts/engine_hash.py`); **never edit
  engine files mid-render** — every chunk reloads `engine/*.js` from disk.
  Verify the hash after.
- Full quality 1920x1080, 30fps, resumable 8-frame atomic chunks
  (flock/.part/skip-finished/WATCH_STALL), concat + mux at the end.
  No upscales, no quality-for-speed trades without asking Mark.
- Progress reported as chunks done/total with a labeled estimate range,
  never a firm finish time.

## Gate 5 — Finished file (before posting)

```bash
python3 scripts/framecheck.py videos/<topic>/out/<topic>.mp4 <outdir>
```

Contact sheets at 6 fps (look at EVERY sheet, every cut), dead-shot
detection (picture barely changing >1.2s), length/cut-rate numbers. Watch
for freezes, clipping, floating props, or burned-in caption text. Passing the numbers
is the floor, not the bar.

Final checklist before any post:
- [ ] No burned-in captions in master; `captions.srt` matches voiceover word for word.
- [ ] Narration clear and louder than music/SFX; every sound matches a
      visible event; CC BY credits in the description.
- [ ] Title/thumbnail/description/chapters/tags exact from the posting pack
      (`docs/PACKAGING.md`); #usa present, #pinoy absent, no #shorts on
      long form.
- [ ] Duplicate check on Noxveil (Content > Videos) + NOTES.md — no
      double-upload races.
- [ ] Mark's authorization for this specific video (or an authorized queue).
- [ ] Post Public, not made for kids; pinned-comment question posted as a
      comment; URL recorded in NOTES.md and `topics.md`.

If any gate fails: fix, re-check, and only then proceed. A blocked gate is
reported to Mark plainly with what is needed — never worked around.
