# Packaging — titles, thumbnails, posting pack

Long form only (16:9). Packaging is decided **before** the render finishes,
so the title promise, thumbnail, and opening frame all say the same thing.

## Title

Formula: **"What If You ...?"** + one emoji. No `#shorts` — this is long
form. Rules:

- A question a stranger wants answered in one breath; "you" before cosmic
  stakes ("What If You Came Back to Life to Save the World? 🌍").
- Specific rule with a cost beats a plain premise (plain premises are
  saturated — see `topics.md`). "What If You Could Fly Only While Holding
  Your Breath?" > "What If You Could Fly?"
- The video must actually answer the title; the ending pays the open loop.
  No clickbait the chapters don't deliver, no invented statistics in titles.
- Keep it readable at a glance; front-load the impossible thing.

## Thumbnail

- **3-4 words maximum**, huge bold text, readable at small size on a phone.
  Thumbnail text complements the title, never repeats it word for word
  (title: "What If You Came Back to Life to Save the World?" / thumbnail:
  "ONE MINUTE LEFT").
- One hero face with a big readable expression (shock/effort/relief from
  `face.js`), one impossible visual (the scenario happening), high contrast,
  clean background — no clutter, no tiny details.
- Build it from a real rendered still of the video where possible (same
  character, same world), so the click matches the first frame.
- Check it at thumbnail size before posting; if the words or the face don't
  read small, redo it.

## Posting pack (`videos/<topic>/posting-pack.txt`)

```
TITLE
What If You ...? <emoji>

THUMBNAIL TEXT
3-4 WORDS

DESCRIPTION
What If You ...? <emoji>            <- first line repeats the title wording
<hook: the scenario + the open loop, 1-2 lines>
<what the chapters escalate through, no spoilers of the payoff>

CHAPTERS
0:00 <chapter 1 title>
<timestamps from aligned voice timing, one per chapter>

#whatif #usa #animation <2-4 scenario tags>

TAGS
what if, <exact title phrase>, <scenario keywords>, animated story, 3d animation

PINNED COMMENT
<a question viewers can answer from their own life> 👇

CREDITS (only if CC BY assets were used)
<credit lines from scripts/sfx_pick.py / CREDITS.md>
```

Rules that never bend: **#usa always, #pinoy never** on YouTube posts;
chapter timestamps come from the aligned timing, not estimates; description
first line repeats the title wording; pinned-comment question is posted as a
comment (pinning needs Mark's one-time YouTube verification). An optional
Short cutdown, only if Mark asks after the long form passes the quality
gate, gets its own pack with `#shorts` and a link back to the long form.

## Posting

Only with Mark's authorization, to **Noxveil (@Nox_Clips3000)** unless he
says otherwise. Duplicate-check first (Content > Videos + NOTES.md), post
Public, not made for kids, exact pack title/description/tags. Record the URL
in NOTES.md and `topics.md`; report the link to Mark. Full gate:
`docs/QUALITY-GATE.md`.
