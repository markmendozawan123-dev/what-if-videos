# Reference lessons — applied to Mark's What If long form

Reference studied 2026-12-21 at Mark's request:
**"What If You Were the ONLY SOLDIER in Your Country?"** by **Niko and Miko** —
23:51 long, ~82K views in its first 16 hours.

This file records the *techniques* worth applying to Mark's own long-form
what-if videos. It is an original application of general craft lessons —
never copy the reference's content, story, characters, jokes, setting, or
wording. Mark's videos stay original: his topics (`topics.md`), his Puck
voice, his world, his rules in `SKILL.md` (which win on any conflict).

## The headline lesson: no burned-in captions, narration carries it

- The reference long-form master has **no captions burned into the video**,
  but it **does have a voiceover narrator** throughout. The picture and the
  voice tell the story together; nothing competes with the image.
- **Applied rule for Mark's long form:** the 1920x1080 master is rendered
  **without burned-in captions**. Accessibility/search text ships as an
  **optional SRT caption track** (`captions.srt`, cut from the aligned word
  timing) uploaded alongside the video on YouTube, where viewers can toggle
  it. The SRT must match the voiceover word for word — that is the quality
  gate now, not on-screen text.
- Burned-in word-synced captions (bold white, black outline, yellow key
  words) remain the style for the How You Invented Shorts queue and for an
  optional vertical cutdown of a finished long form, if Mark asks for one.
  Long-form master: clean picture.

## Voiceover narration

- **Second person, always "you".** The viewer is the protagonist; every
  consequence lands on them personally before it lands on the world.
- **Pace ~145-165 words per minute** — brisk documentary pace, faster than
  casual speech, never rushed. Check the aligned timing against this band;
  trim pauses in the cleaning step to stay in it.
- **Short sentences.** One idea per sentence, spoken cadence, hard cuts on
  "but / so / until". If a sentence needs a comma to survive, split it.
- **Motifs repeated.** A phrase, object, or question from the opening
  returns at chapter boundaries and at the payoff, slightly changed each
  time, so the ending feels earned and loops to the start.
- **Silence and pauses for emphasis.** Before a reveal or after a cost
  lands, let a beat of near-silence sit. Do not fill every second with
  voice, music, or SFX.
- **Voice in front.** Narration stays clear and louder than music/SFX at
  all times (Mark's standing rule); duck everything else under it.

## Lighting by story state

Light is a story signal, not decoration. Pick the state, then light it:

| Story state | Lighting |
|---|---|
| Public / normal world | Bright daylight, open sky, honest shadows |
| Private / food / safety / home | Warm orange practicals, soft falloff |
| Secrets / danger / night truth | Deep blue and black, low key, pools of light |
| Moral conflict / two loyalties | Split light — one side lit, one side in shadow |
| Iconic / heroic / reveal | Rim light / backlight separating hero from background |

Keep one lighting logic per chapter so a change of light itself tells the
viewer the state has changed. (Engine grades in `engine/stage.js`:
`sunny golden overcast cool punchy faded` — choose per state, stay
consistent within a chapter.)

## Colour as a narrative label

- **Desaturated backgrounds, one saturated focal colour.** The world sits
  muted; the one thing the viewer must track (the object, the danger, the
  hero's marker) carries the saturated colour.
- Colour means something and keeps meaning it: assign a colour to a faction,
  place, or idea early and never reuse it for something else.
- When the story state flips, the palette flips with it (see lighting
  table) — the viewer should feel the turn before the narration names it.

## Camera economy

A small set of moves, each with a job; no move without a reason:

- **Establishing wide** — new place/chapter: show the whole world and
  where the hero sits in it, once, then get closer.
- **Low angle** — threat, authority, scale: the opponent/world towers.
- **Extreme close-up** — turning points only: the hand, the object, the
  face at the moment of decision. Reserve it so it still shocks.
- **Over-shoulder** — isolation: hero's shoulder/foreground, world beyond,
  nobody looking back.
- **Push-in** — rising stakes/realisation; **pull-out** — consequence,
  loneliness, scale of what just happened.
- **Foreground blur** — depth and voyeurism: blurred foreground element
  frames the sharp action; also hides set edges cheaply.
- Mark's compressed drone reveal still applies at the ending (wide
  approach, descent, partial orbit, key-detail close-up, pull-back/up).
  Camera never slows the story.

## Composition

- **Small hero vs large opponent/crowd.** Scale contrast is the cheapest
  stakes-raiser: one small figure, a wall of people/world against them.
- **Negative space** around the hero for isolation and dread; fill the
  frame for pressure and chaos. Choose per beat, do not default.
- **Centre frame for iconic moments** — the poster shot. Off-centre for
  everyday life; dead centre when the moment must be remembered.

## Structure: chapters every 40-90 seconds

- A new chapter beat every **40-90 seconds**, each built as
  **question → reversal → cost**: pose the chapter's question, flip what
  the viewer expected, make the hero pay something for it.
- This sits inside Mark's existing spine (open loop, midpoint hinge,
  cost/clock, payoff ending — see `SKILL.md` step 3): the 40-90s beats are
  the pulse; the open loop is the promise.
- **Reuse one main location.** Return to the same place transformed by the
  story instead of building a new set per chapter: cheaper to render,
  stronger motifs, and the change in the place shows the change in the
  hero. New locations are for genuine state changes only.

## Effects: simple and readable

- Glow, shadow, dust, vignette, darkness. Each effect must read at a
  glance on a phone and serve the beat; if it needs explaining, cut it.
- Mark's one ghost/afterimage beat per video still applies, only where it
  teaches (before/after in one frame).
- No effect may hide faces, hands, contact points, or the focal colour.

## Checklist (per long-form build)

- [ ] Master rendered with **no burned-in captions**; `captions.srt`
      generated from alignment and matching the voiceover word for word.
- [ ] Narration second-person, ~145-165 wpm, short sentences, motif set
      in the opening and paid off at the end.
- [ ] Each chapter: lighting state chosen, palette label consistent,
      question → reversal → cost, 40-90s beat.
- [ ] Camera moves each have a job; extreme close-ups reserved for turns.
- [ ] One main location reused and transformed; small-hero scale contrast
      used where stakes rise.
- [ ] Silence/pauses placed before reveals; voice in front of music/SFX.
- [ ] Effects simple/readable; ghost beat at most one; wind turbine
      easter egg visible outdoors (Mark's rule).
