# Voice pipeline — Puck

The channel voice is **Puck (Google Gemini TTS)**, chosen by Mark on
2026-12-21 after rejecting Charon (it made "oughh oughh" sounds). Never use
Charon unless Mark asks. ElevenLabs is closed unless Mark reopens it — do
not generate there, do not restart its sign-in/credit check, never report an
ElevenLabs balance as Mark's. Never built-in/system/local TTS, not even as a
placeholder. One generation per video.

## 1. Prepare `vo.txt`

Voiced lines only, one per line, from `script.txt` (strip the `[bracketed]`
shot notes). Write for the ear: short spoken sentences, no colons, dashes, or
brackets in voiced lines. Long form is ~700-1400 words (~5-10 min at Puck
pace). Run the script checker first (`docs/QUALITY-GATE.md`).

## 2. Generate (once)

```bash
python3 ~/workspace/custom-connectors/custom.gemini-tts/bin/tts.py \
  --text-file videos/<topic>/vo.txt --out videos/<topic>/voice-raw.wav --voice Puck
```

If generation needs Mark's approval card, ask once and wait. A denial or
timeout means report and wait — never fall back to another TTS. No API keys
live in this package; the helper uses Mark's connected Gemini TTS connector.

## 3. Clean (Mark's polish standard, 2026-12-21)

Every generated voice is cleaned before use: noise reduction, trim long
pauses, compression, de-esser, loudness normalize to **-16 LUFS**. The
reference chain (ffmpeg):

```bash
ffmpeg -y -i voice-raw.wav -af "highpass=f=70,afftdn=nr=8:nf=-25,\
acompressor=threshold=-18dB:ratio=3:attack=5:release=120,deesser,\
treble=g=1.5:f=8000,\
silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05:stop_periods=-1:stop_threshold=-45dB:stop_silence=0.35,\
loudnorm=I=-16:TP=-1.5:LRA=9" voice.wav
ffmpeg -y -i voice.wav voice.mp3
```

What each stage does: highpass removes rumble; `afftdn` reduces background
noise; compressor evens volume; de-esser tames harsh "s" sounds; gentle
treble lift adds clarity; `silenceremove` trims awkward pauses (keeps
natural sentence gaps); `loudnorm` lands the narration at -16 LUFS with a
-1.5 dB true-peak ceiling. Keep the original meaning, emotion, and pacing —
cleaning must never change the voice's identity or make it robotic.

Verify: mean volume ≈ -16 dB, max ≈ -1.5 dB (`ffmpeg -af volumedetect`),
and listen-check the first voice of any new series with Mark.

## 4. Align and time

```bash
python3 scripts/align.py videos/<topic>            # word timings -> words.json
python3 scripts/timing.py videos/<topic> --words videos/<topic>/words.json
python3 scripts/check_script.py videos/<topic> --long
```

- Voice must start by ~0.10s; trim leading silence and re-align if needed.
- No burned-in captions in the long-form master (see
  `docs/REFERENCE-LESSONS.md`). Cut an optional `captions.srt` track from
  the aligned words instead; it must match the voiceover word for word.
  Burned-in captions are only for Shorts / an asked-for cutdown.
- Narration pace ~145-165 wpm, second person, short sentences, motifs
  repeated; silence/pauses before reveals for emphasis.
- Shots cut on the voice timing; every chapter boundary lands on a real
  narration beat, and chapter timestamps in the posting pack come from the
  aligned timing, not estimates.

## 5. Mix order

Narration stays clear and louder than music/SFX. Sound effects are real
recorded CC0/CC BY picks laid on visible events and ducked under the voice
(`sfx/mix.py`, see SKILL.md step 6). Mix **before** the final render so
`mix.wav` exists for chunk muxing. Record voice file, duration, and word
count in the topic's `NOTES.md`.
