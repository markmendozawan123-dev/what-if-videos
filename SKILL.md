---
name: what-if-videos
description: Makes LONG-FORM "What if..." animated videos for Mark's channel Noxveil (~5-10 min, 1920x1080, 16:9), end to end on this VM - checks the scenario isn't taken, writes and checks a chaptered escalation-ladder script with retention design, generates the Puck voiceover (Gemini TTS), builds the scene in 3D with three.js (real people in a real place), cuts every shot on the voice, checks every frame, lays real recorded sound effects, renders full quality in resumable chunks, writes a posting pack with chapters, and posts only with Mark's authorization. Shorts are NOT the main product: a 1080x1920 Short may only be made as an optional cutdown of a finished long form when Mark asks. Use when someone says "make a what if video about X", "/what-if-videos", "what if you...", or asks for a long-form what-if, even if they don't say "skill".
---

# What if... (Mark's channel edition, created 2026-12-21)

Mark owns this package; Muse auto-works it. Make the whole video in the order below, from this
folder (`~/workspace/projects/what-if-videos/`). Tell Mark in one line at each meaningful stage
change (not routine chunks); report verified progress (chunks done, last chunk time, labeled
estimate range) whenever he asks "Progress?" — never a firm finish time.

**LONG FORM ONLY (Mark, 2026-12-21):** this engine's main product is the long-form video —
16:9, 1920x1080, about 5-10 minutes, built in chapters with deliberate retention design.
Shorts belong to the How You Invented queue; do not produce standalone What If Shorts.
The only Short allowed here is an optional vertical cutdown of a finished long form, and
only when Mark asks for one.

The format: a question the viewer cannot leave unanswered, answered as a story they live through
over several minutes. Retention craft: hook in the first seconds, an open loop promised early
and paid off late, chapters that each end on a new question, an escalation ladder, a midpoint
hinge, and an ending that answers the title and loops back to the opening image. Never copy
another creator's content, characters, jokes, setting, or wording.

## Mark's standing rules (override anything below that conflicts)
- **Long form is the product:** ~5-10 min, 16:9, 1920x1080, chaptered. A Short is only an
  optional cutdown of a finished long form, made only if Mark asks; never plan, script, or
  render a standalone What If Short.
- **Voice: Puck (Google Gemini TTS), auto-generated.** Mark chose Puck 2026-12-21 after rejecting
  Charon (it made "oughh oughh" sounds); never use Charon unless Mark asks. ElevenLabs is closed
  unless Mark reopens it — do not generate voices there, do not restart its sign-in/credit check,
  never report an ElevenLabs balance as his. Never built-in/system/local TTS, not even as placeholder.
  Clean every generated voice before use: noise reduction, trim long pauses, compression, de-esser,
  loudness normalize to -16 LUFS (Mark's polish standard, 2026-12-21).
- **Full quality render always:** long form 1920x1080 (an optional cutdown, if Mark asks for
  one, is 1080x1920). Never trade quality for speed (no upscales) without asking.
- **Quality gate before posting** (Mark, 2026-12-19): render clean, SRT caption track matches
  the voiceover, no bugs/freezes. Fix first; never post a broken video to keep a schedule moving.
- **No burned-in captions in the long-form master** (reference lesson, 2026-12-21; see
  `docs/REFERENCE-LESSONS.md`): narration + picture carry the story. Ship an optional
  `captions.srt` track cut from the aligned timing instead. Burned-in word-synced captions
  are only for Shorts / an asked-for vertical cutdown.
- **Reference craft** (`docs/REFERENCE-LESSONS.md`): second-person narration ~145-165 wpm,
  short sentences, repeated motifs; lighting by story state; colour as narrative label
  (desaturated backgrounds, one saturated focal colour); camera economy; small hero vs
  large opponent/crowd; chapters every 40-90s as question-reversal-cost; reuse one main
  location; simple readable effects; silence/pauses for emphasis, voice in front.
- **Hashtags:** always **#usa**, never **#pinoy** on YouTube posts (bigger audience).
- **Wind turbine easter egg:** a slowly turning wind turbine silhouette in the background of every
  outdoor video, and through a window indoors where it fits. Verify it is visible in the stills.
- **Big reactions on story beats, natural baseline otherwise:** believable anatomy/eyes/hands,
  natural behaviour, realistic object physics (natural grips/contact, weight/gravity/momentum, no
  floating/clipping/teleporting), exaggerated shock/stagger/celebration only where the beat needs
  to read clearly at a glance.
- **Clean, living environments:** each video in its own place matching the scenario (a market has
  stalls AND vendors; a street has passersby). Detailed, organised, no clutter or visual noise;
  background people stay secondary and never steal the action.
- **Sense + hook:** every scenario must make sense and hook viewers — a real, instantly relatable
  stake, each escalation logically follows the last, nothing random or confusing. Cut any beat,
  gag, or effect that does not serve the ladder or the hook.
- **Ghost/afterimage beat, at most one per video,** only where it teaches: a transparent ghost of
  the previous state beside the new one (before/after in one frame), keyed to a narration word
  like "before", "until", "now". Never invented movement.
- **Drone-style reveal, compressed:** wide approach, descent, partial orbit, close-up of the key
  detail, pull-back/up ending reveal. Never slow the story to fit camera moves; small indoor
  scenarios use the room-scale version.
- **Taken means taken anywhere:** a matching what-if video on YouTube, Facebook, or Instagram
  disqualifies the exact scenario angle. A different angle on the same topic is fine; note the
  check in the topic's NOTES.md.
- **Posting boundary:** auto-post ONLY with Mark's authorization — a specific video he tells you to
  post, or a queue he explicitly authorizes for this series. Finishing a video or connecting an
  account is never permission by itself. Destination: **Noxveil (@Nox_Clips3000)** unless Mark says
  otherwise. If the channel name/destination looks changed, stop and confirm before publishing.
- **Alternate schedule (Mark, 2026-12-21):** Short one day, long form next, repeat. The Shorts
  in that rotation are the How You Invented queue; this engine fills the long-form slot. A
  5-minute long form render takes 2-4 days on this VM (a 10-minute one proportionally longer),
  so expect roughly 2 Shorts + 1 long form per week across both series. The CPU does one render
  at a time: never start a render while another series' render is running.

## This VM (read SETUP-NOTES.md; these facts are load-bearing)
- No GPU: SwiftShader software rendering. A 5-minute long form takes 2-4 days; plan a
  10-minute one as a multi-day render and tell Mark the labeled estimate range up front. Renders run as resumable 8-frame atomic chunks under a foreground keeper plus a watch
  cron; detached renders die on VM restart. Never end a watch run after merely confirming a
  process is alive — monitor until at least 2 more chunks complete or ~50 min pass.
- Playwright's Chromium is not installed; doctor/render commands need the Remotion
  chrome-headless-shell:
  `export CHROME=$HOME/workspace/projects/pinoy-animated-shorts/code/node_modules/.remotion/chrome-headless-shell/linux64/chrome-headless-shell-linux64/chrome-headless-shell`
- yt-dlp is not installed: do taken-checks with web search (step 2).
- **Before the first step, once per session:** `python3 scripts/doctor.py` (with CHROME set).
  Proceed when it says READY (a no-GPU warning is expected here).
- **Engine freeze:** every render chunk reloads `engine/*.js` from disk. Never edit engine files
  mid-render. Hash before rendering (`scripts/engine_hash.py`), verify after.
- Paths under the watchdog: `scripts/watch.py` runs its command from `engine/`, so paths INSIDE
  the command start from `engine/` (`../videos/<topic>/...`), while the log path before `--`
  starts from the project root.

Per-job skills in `skills/` (hook-scoring, script-writing, packaging,
retention, voice, quality-gate) distill the steps below; fill-in templates
in `templates/`; hook patterns and scoring in `docs/HOOK-FORMULAS.md`;
reference craft lessons in `docs/REFERENCE-LESSONS.md`.
This file remains the parent rulebook if anything conflicts.

## 1. Pick the scenario
Good picks pass three tests: (a) the title is a question a stranger wants answered in one breath;
(b) the scenario can be SHOWN, not just told — a visible world that changes; (c) the stakes are
personal ("you") before they are cosmic. Two families, both welcome:
- **Science what-ifs:** real physics, honest consequences ("What if gravity was half for one day?").
  Every claim must be defensible; distinguish established science from speculation in NOTES.md,
  and never invent statistics. Qualify anything that varies or is uncertain.
- **Story what-ifs:** a fictional premise with emotional stakes ("What if you came back to life
  and had to save the world from ending?"). Original characters and situations; the science
  honesty rule applies to any real-world claim the story makes.
Read `topics.md` for used/open scenarios. Never favour a scenario because the kit already has its
set or props.

## 2. Taken check (YouTube + Facebook/Instagram)
Web-search the exact title phrase plus the scenario keywords, and check Facebook/Instagram results
too. A matching animated what-if with the same angle anywhere = taken; pick a new angle or topic
and note it. General articles or differently-angled videos do not disqualify.

## 3. Write videos/<topic>/script.txt
Folder name: topic in lowercase with dashes. One voiced line per row; shot notes in `[brackets]`
on their own rows, above the line they belong to. Read
`examples/come-back-save-the-world/script.txt` first (the reference example).

The escalation ladder, structured as chapters with retention design (this is the long-form
spine; the example in `examples/come-back-save-the-world/` shows the premise voice — expand
that kind of premise into chapters, do not produce it as a standalone Short):
- **Open on the scenario already happening.** "You", the impossible thing, first frame shows it.
  No logo, no title card, no "did you know". Where it fits, open with an A/B demo (same action,
  two opposite outcomes) and stack two questions so answering one leaves a reason to stay.
- **Open loop in the first 10-30 seconds:** promise the biggest consequence ("...and by the end,
  it will cost you the one thing you came back for") and pay it off only near the end. Restate
  the open loop briefly at chapter boundaries so late joiners and drifters re-hook.
- **Chapters, each with its own mini-hook and payoff:** every chapter answers its opening
  question, then ends on the next, bigger question (a cliffhanger beat, not a summary). Chapter
  titles go in the posting pack with timestamps. A typical 5-10 min video runs 4-7 chapters.
- **Each turn raises the stakes physically.** "But / Then / Until ..." — a consequence the viewer
  can see, following logically from the last beat. At least 3 major turns across the video, each
  chapter carrying watchable action beats ("So you ..."). Hard cuts on "but", "so", "until";
  keep the picture changing every few seconds — never let a long-form shot sit static while the
  narration explains.
- **A cost or clock:** something runs out, fades, or gets closer across chapters, so the viewer
  feels time passing and a deadline approaching.
- **Midpoint retention hinge:** a fake ending ("We're done" / "You made it") near the middle,
  broken by a consequence scene that launches the second half at higher stakes.
- **Pattern interrupts for the long haul:** vary location, scale, and camera per chapter (wide
  establishing, close-up detail, cutaway/x-ray where it teaches, the one ghost beat, the drone
  reveal) so no two chapters look alike.
- **The ending answers the title, pays the open loop, and loops to the opening image** (same
  place/person, transformed), or lands a threshold/edge-case test. No summary, no CTA in the
  video itself.
- Length: ~700-1400 words (~5-10 min at Puck pace). Write for the ear: second person,
  ~145-165 wpm, short spoken sentences, repeated motifs, no colons, dashes, or brackets
  in voiced lines. Chapter beats every 40-90s: question, reversal, cost.
- Run `python3 scripts/check_script.py videos/<topic> --long` until OK.
- Optional cutdown (only if Mark asks, after the long form is finished): derive a 115-140 word
  vertical Short from the strongest chapter; it is a trailer for the long form, never a
  replacement for it, and it needs its own go-ahead to post.

## 4. Voice (Puck, one generation per video)
```bash
python3 ~/workspace/custom-connectors/custom.gemini-tts/bin/tts.py \
  --text-file videos/<topic>/vo.txt --out videos/<topic>/voice-raw.wav --voice Puck
```
`vo.txt` is the voiced lines only, one per line. If generation needs Mark's approval card, ask
once and wait; a denial or timeout means report and wait, never fall back to another TTS.
Then clean (noise reduction, pause trim, compression, de-esser, -16 LUFS) into `voice.wav`,
export `voice.mp3`, align and time:
```bash
python3 scripts/align.py videos/<topic>
python3 scripts/timing.py videos/<topic> --words videos/<topic>/words.json
python3 scripts/check_script.py videos/<topic>
```
Voice must start by ~0.10s; trim leading silence if needed and re-align. Mark has heard Puck and
approved it; still surface the first voice of any new series plainly in the stage report.

## 5. Build the scene (engine/)
One scene file per video (`engine/<topic>.js` + `<topic>-shots.js` + `<topic>.html`), built on
the shared kit: `rig.js` (MakeHuman cast), `life.js` (idle/blink/gaze), `face.js`, `motion.js`
(mocap clips), `moves.js`, `stage.js` (lighting/camera), `street.js`/`house.js`/`props.js`
(sets), `fx.js`, `check.js` (frame checker). Cut every shot on the voice timing. The
long-form master has NO burned-in captions; generate `captions.srt` from the aligned
timing as the optional caption track. Light by story state, colour as narrative label,
camera economy, small hero vs large opponent/crowd (see `docs/REFERENCE-LESSONS.md`).
The scenario's world must visibly change as the ladder
climbs — each rung looks different from the last, not the same set with extras bolted on.
Run the checker until 0 unexplained problems; review stills for framing, the wind turbine
easter egg, physics contact, and background life. For a one-off video outside an authorized
queue, show Mark stills and get his go before the long render.

## 6. Sound effects
Real recorded CC0/CC BY effects only (`scripts/sfx_hunt.py`, `sfx_pick.py`, `sfx/mix.py`).
Every sound must match a visible event; narration stays clear and louder than music/SFX.
Record picks and any CC BY credit lines in NOTES.md for the description. Mix BEFORE the final
render so `mix.wav` exists for chunk muxing.

## 7. Posting pack
`videos/<topic>/posting-pack.txt`: title ("What If You ...? <emoji>", no #shorts — this is long
form), thumbnail text (3-4 words, readable at small size), description (first line repeats the
title wording, then the hook, then chapter timestamps, then hashtags with #usa and no #pinoy),
tags, pinned-comment question, CC BY credits if any. An optional cutdown, if Mark asked for
one, gets its own pack with #shorts and a link back to the long form.

## 8. Render (full quality, resumable chunks)
Long form 1920x1080, 30fps (an optional cutdown, only if Mark asked, renders separately at
1080x1920 after the long form passes the quality gate). 8-frame atomic chunks with flock/.part/
skip-finished/WATCH_STALL, concat + mux at the end, foreground keeper + watch cron. Hash the
engine first (`scripts/engine_hash.py`); never edit engine files mid-render. Report progress as
chunks done/total with a labeled estimate range, never a firm finish time.

## 9. Quality gate
Framecheck the finished file; watch for freezes, clipping, floating props. Confirm no
burned-in captions in the master and that `captions.srt` matches the voiceover word for
word. Fix first; never post a broken video.

## 10. Post (only with Mark's authorization)
Duplicate-check the channel first (Content > Videos, plus NOTES.md and any queue file)
to avoid double-upload races. Post Public, not made for kids, exact pack title/description/tags; upload `captions.srt`
as the caption track when available.
Post the pinned-comment question as a comment (pinning needs Mark's one-time YouTube
verification). Record the URL in NOTES.md and `topics.md`; report the link to Mark.

## 11. NOTES.md handoff record (every build)
Topic, taken-check result, script word count, voice file/duration, scene files, checker result,
SFX picks/credits, render chunks, quality-gate result, posting pack path, posted URL or blocker.
The next run must be able to resume from NOTES.md alone.
