# Setup notes (Mark's VM)

- No GPU: SwiftShader software rendering. A Short takes most of a day; a 5-minute long form
  takes 2-4 days. One render at a time across all of Mark's series (How You Invented queue
  shares the CPU).
- Playwright's Chromium is not installed; doctor/render commands need the Remotion
  chrome-headless-shell:
  `export CHROME=$HOME/workspace/projects/pinoy-animated-shorts/code/node_modules/.remotion/chrome-headless-shell/linux64/chrome-headless-shell-linux64/chrome-headless-shell`
- `cd engine && npm install` once (playwright-core). Node modules are not shipped in the zip.
- yt-dlp is not installed: taken-checks use web search.
- Voice: Mark's connected Gemini TTS helper,
  `python3 ~/workspace/custom-connectors/custom.gemini-tts/bin/tts.py --voice Puck`.
  Charon is rejected; ElevenLabs is closed unless Mark reopens it.
- Detached renders die on VM restart: resumable 8-frame atomic chunks, foreground keeper,
  watch cron. Never edit engine files mid-render (chunks reload engine JS from disk);
  hash with `scripts/engine_hash.py` before rendering.
- Alternate schedule (Mark, 2026-12-21): Short one day, long form next, repeat.
