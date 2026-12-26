---
name: studio-art-direction-realistic-documentary
description: Apply the Realistic Documentary art direction to archival and historical videos; use when the person selects realistic-documentary.
---

# Realistic Documentary Art Direction

Load `styles/realistic-documentary.json` as the art-direction source of truth.

## Direction

- Real photographs and historical images are the evidence. **Do not artificially stylize, recolor, or distort authentic historical photographs** — no cinematic grading, stylized filters, fabricated bokeh, or synthetic 3D reconstructions presented as archival fact.
- Camera: subtle Ken Burns zoom or slow pan, clean cuts or short cross-dissolves (0.45 s), flat/orthographic presentation.
- Information is what moves: animated SVG maps, timelines, routes, labels, callouts and source attributions.
- Natural colors with only legibility scrims (`styles/realistic-documentary.json` `palette.scrim`) and local Devanagari/Latin fonts (`assets/fonts/`).
- Sound: quiet room tone or period-appropriate bed ducked under narration; restrained SFX only.

## Implementation

- One `<template>` scene per beat in `scenes/<id>.html`, referencing supplied assets by `assets/...` paths (no leading slash).
- Keep source/license metadata in `manifest.json` asset entries (`notes`, `description`) using data from the person's supplied references.
- Follow `.agents/skills/hyperframes/SKILL.md` and `.agents/skills/media-use/SKILL.md` (media treatment rules) before altering any real photograph.

## Boundary

No fabricated motion inside an archival photograph and no single-photo full-body animation. Use crops, Ken Burns, layered annotations and verified reference inserts instead; state historical uncertainty honestly.
