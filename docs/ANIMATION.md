# Animation system

How people, faces, camera, and effects move in the What If long-form engine
(16:9, 1920x1080, ~5-10 min). Everything is a **pure function of time `t`**:
pose the world at `t`, get the same frame every time. That is what makes
resumable chunk rendering and frame-exact checking possible — never use
`Math.random()`, wall-clock time, or accumulated state in a shot. Seeded
hashes are fine (same input, same output).

Standing style (Mark): natural anatomical baseline, **big exaggerated
reactions only on story beats** so they read at a glance; realistic object
physics (natural grips/contact, weight/gravity/momentum, no floating,
clipping, or teleporting); clean living environments with background people
who never steal the action.

## The layers, bottom to top

| File | Job |
|---|---|
| `engine/rig.js` | Pose rig for the MakeHuman cast (`assets/youx.glb`, `neighbour.glb`, `brother.glb`). Every frame: `P.reset()` to rest pose, place `P.root`, then pose with world-space helpers — `rot` (about a body axis), `aim`, 2-bone IK for arms/legs, flat feet, look-at, lids, jaw, fingers, `hold()`/`touch()` grips. Body space: person faces +z, +x is their LEFT, +y up. Also skin tones (`SKIN`), hair/clothes recolouring, `attach()` for held props. |
| `engine/life.js` | The "alive" layer: `idle` (weight sway on planted feet, breathing, glances, blinks), `armsIdle`, `fidget` (scratch, neck, watch, glasses/nose, heels, tap, knuckles, sniff), `dance`, `gesture` (one/two/three fingers, point, nope, shrug, palms, chop, thumbs, facepalm), `react` (startle, doubletake, shiver, slump, nod, laugh). Per-person phase `k` so a group never moves in sync. |
| `engine/face.js` | Expressions on real face bones: `happy smug effort shock pain relief cold angry worried disgust sleepy`, or mix parts yourself (`smile frown smirk grin press sneer browUp browDown browAngry browWorry squint wide jaw puff`). `face(P, 'shock', 1, {t})` holds; `faceOn(P, t, 'shock', t0, {hold})` eases in on a word. Call AFTER the body pose. |
| `engine/motion.js` | Mocap: Quaternius Universal Animation Library clips (CC0, `assets/anim/ual1|ual2`), retargeted onto the MakeHuman cast. Rig helpers (look, arm IK, hand) can still adjust the pose after a clip. Use for walks/runs/complex actions the procedural kit can't sell. |
| `engine/moves.js` | Whole-body poses built on the rig: `stand`, `walk` (planted-feet walk/run along a path), `lieAt`, `sitAt`, `settle`, `bend`. Called inside a shot after nothing else has posed that person this frame. |
| `engine/stage.js` | Renderer, sky + sun, AO, depth of field, film grade (`sunny golden overcast cool punchy faded`), camera (`setCam` exact, `camAt` handheld drift/roll/shake/focus), `S.person(...)`, `S.film({...})` shot/caption/check wiring. Easing helpers `E.io/out/in/sio/back`, `ss` smoothstep, `lerp`. |
| `engine/street.js` / `house.js` / `props.js` / `tools.js` / `wear.js` | Sets and props: streets, houses/interiors, furniture and everyday objects, hand tools with grip metadata (`userData.hold/tool`), wearable items. Each video gets its own place matching the scenario. |
| `engine/fx.js` | Particle effects as pure functions of `t`: `sawdust splinters sparks dust splash smoke steam sparkle`. `FX.add(kind, {t0, t1, at, dir, n, speed, spread, size, color, ground, life, seed})`; call `FX.update(t)` in the film reset/shot. Marked `nocheck`. |
| `engine/check.js` / `contact.js` | Frame checker (see `docs/QUALITY-GATE.md`). |

## Call order inside a shot, per person

```js
place(P, x, y, z, ry)          // root + rest pose (or moves.stand/walk/sitAt/lieAt)
life.idle(P, t, { k })         // sway, breathing, glances, blinks
life.armsIdle(P, t, { k })     // ...or fidget / dance / gesture / your own IK
life.react(P, t, 'startle', T.crack)   // one-off reaction on a beat
faceOn(P, t, 'shock', T.crack, { hold: 1.2 })  // expression last
```

Background people get `idle`/`fidget` with different `k` phases and smaller
energy. The hero gets the big beat: anticipation, overshoot (`E.back`),
hold, settle — sized to read in a wide 16:9 frame, not just close-up.

## Adding a move, gesture, or expression

1. **Expression:** add a row to `EXPR` in `face.js` mixing existing parts
   (0..1 strengths), or a new part in `PARTS` (bone + head-frame offset,
   mirrored for `.R`). Test in a still at 1920x1080 before using it in a film.
2. **Gesture/reaction/fidget:** add a `kind` branch in `life.js`. Drive it
   from an envelope of `t` (ease in, hold, ease out — see `pulse`), pose with
   IK targets relative to the body, never absolute world guesses. Keep it a
   pure function of `t` and `k`.
3. **Whole-body pose:** add to `moves.js` on top of rig helpers; end with
   feet flat / body settled so the checker sees real contact.
4. **Mocap action:** load via `motion.js` retarget, then layer `life`/`face`
   on top; never let a clip run unadjusted through a story beat.
5. After any engine change: run the checker and stills on an existing scene
   (golden-frame sanity), and **never edit engine files mid-render** — every
   render chunk reloads `engine/*.js` from disk (see SKILL.md engine freeze).

## Camera moves

`S.setCam(pos, look, fov, roll)` is exact; `S.camAt(...)` adds handheld
drift, optional roll, shake, and focus distance. Animate camera position and
look target as functions of `t` with `E.io`/`ss` easing; cut hard on
"but / so / until" beats. Long-form pattern interrupts: vary scale per
chapter (wide establishing → close-up detail → cutaway → reveal) so no two
chapters look alike, and never let a shot sit static while narration explains.

**Drone-style reveal (compressed, at most once per video, usually the
ending):** wide approach → descent → partial orbit → close-up of the key
detail → side glide → pull-back/up reveal. Compress it into the narration
beat; never slow the story to fit the camera. Small indoor scenarios use
the room-scale version (slow push-in, arc, pull-back to the wide).

## Ghost / afterimage effect

At most **one ghost beat per video**, only where it teaches: a transparent
copy of the previous state beside the new one (before/after in one frame),
keyed to a narration word like "before", "until", "now". Implementation:
clone the prop/state mesh, render it with a transparent, depth-write-off
material at its true previous position/orientation, fade it out over the
beat. Never invent movement the object didn't make; the ghost is history,
not decoration. Mark ghost meshes `userData.nocheck` so the checker doesn't
report them as interpenetrating solids.

## Physics and contact rules

- Held things go through `P.hold()`/`attach()` with grip metadata; fingers
  wrap the handle, thumb on the correct side (checker `GRIP`/`TOOL`).
- Things rest on surfaces (`userData.restsOn`/`fixed` where legitimate);
  nothing floats, clips through hands/bodies, or teleports between shots —
  show where it comes from, or change it on a cut (checker `FLOAT`/`POP`).
- Weight reads through timing: heavy = slower anticipation, deeper settle,
  dust puff (`fx.js`) on landing.
