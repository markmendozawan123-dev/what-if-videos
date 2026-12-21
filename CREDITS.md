# Credits and licences

## Engine kit (engine/*.js, engine/run.mjs, helper scripts)
Adapted for Mark's own use from the "How You Invented" skill by Tenax (@tenaxtime); see LICENSE
for its terms (use/change for your own videos; no selling; republish only on GitHub).

## This package's own work
SKILL.md, README.md, AGENTS.md, CHANGELOG.md, topics.md, docs/,
scripts/check_script.py, and the example scripts/outlines are Mark's
(Noxveil @Nox_Clips3000), created 2026-12-21 and auto-worked by his agent
Muse. See LICENSE.

## 3D people (engine/assets/youx.glb, neighbour.glb, brother.glb)
Built with MPFB (MakeHuman for Blender) from the MakeHuman system assets and the "Skins 02"
pack, released CC0 (public domain) by the MakeHuman community.

## Textures and sky (engine/assets/ph/)
Poly Haven (polyhaven.com), CC0: asphalt_02, brown_planks_05, brushed_concrete,
concrete_pavement, fabric_pattern_07, floor_tiles_06, grey_plaster, grey_roof_tiles,
kitchen_wood, laminate_floor_02, leafy_grass, long_white_tiles, red_brick_03, white_stucco,
and the sky HDRI.

## Motion capture (engine/assets/anim/)
Universal Animation Library 1 and 2 by Quaternius (quaternius.com), CC0 1.0 (public domain).
Licence files sit next to the .glb files.

## three.js (engine/vendor/three.module.js, engine/vendor/jsm/)
three.js r170, Copyright 2010-2024 three.js authors, MIT licence
(SPDX-License-Identifier: MIT in the file headers). The jsm addons are part
of the same three.js distribution under the same licence.

## Voice (not bundled)
Narration is generated per video with Google Gemini TTS, voice "Puck",
through Mark's connected helper; no voice audio or API keys are stored in
this package. See docs/VOICE.md.

## Sound effects
Not included: `sfx/mix.py fetch` downloads each video's picks from Freesound. Every pick is CC0
or CC BY; `scripts/sfx_pick.py` prints the credit line for every CC BY one, for the video
description.

## Models added later
If the agent downloads a free model for a video, it is recorded here with its licence. CC BY
models need a credit in the video description.
