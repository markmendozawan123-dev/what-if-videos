---
name: voice
description: Generate, clean, align, and time the Puck voiceover for a long-form What If video. One generation per video; never fall back to another TTS.
---

# Voice — Puck

Parent rules live in `../SKILL.md`; full pipeline and exact ffmpeg chain in
`../docs/VOICE.md`.

## Rules that never bend
- **Puck (Google Gemini TTS) only.** Mark chose Puck 2026-12-21 after
  rejecting Charon ("oughh oughh" sounds); never Charon unless Mark asks.
  ElevenLabs is closed unless Mark reopens it. Never built-in/system/local
  TTS, not even as placeholder. No API keys live in this package.
- **One generation per video.** If generation needs Mark's approval card,
  ask once and wait; denial/timeout = report and wait, never fall back.

## Steps
1. `vo.txt`: voiced lines only, one per line, from `script.txt` (strip
   `[bracketed]` shot notes). Checker passes first (`quality-gate.md`).
2. Generate:
   ```bash
   python3 ~/workspace/custom-connectors/custom.gemini-tts/bin/tts.py \
     --text-file videos/<topic>/vo.txt --out videos/<topic>/voice-raw.wav --voice Puck
   ```
3. Clean into `voice.wav` (noise reduction, pause trim, compression,
   de-esser, loudness normalize to **-16 LUFS**; chain in `../docs/VOICE.md`),
   export `voice.mp3`. Cleaning must not change the voice's identity or
   make it robotic. Verify mean ≈ -16 dB, max ≈ -1.5 dB.
4. Align and time; voice must start by ~0.10s (trim leading silence and
   re-align if needed):
   ```bash
   python3 scripts/align.py videos/<topic>
   python3 scripts/timing.py videos/<topic> --words videos/<topic>/words.json
   python3 scripts/check_script.py videos/<topic> --long
   ```
5. No burned-in captions in the long-form master; cut an optional
   `captions.srt` track from the alignment so it matches the voiceover
   word for word (see `../docs/REFERENCE-LESSONS.md`). Pace ~145-165 wpm. Narration stays clear and louder than
   music/SFX; mix before the final render. Record voice file, duration, and
   word count in the topic's `NOTES.md`.
