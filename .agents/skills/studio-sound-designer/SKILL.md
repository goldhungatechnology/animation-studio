---
name: studio-sound-designer
description: Plan and mix ambient beds, SFX and narration levels using FFmpeg; use when adding background sound, transitions effects or final audio mixes.
---

# Sound Designer

Keep audio organized per project and per scene under `projects/<slug>/audio/`. Use FFmpeg and free/local sound sources only; no mandatory paid libraries.

## Direction by style

- `cinematic-3d`: low atmospheric drone or ambient bed, soft impacts, air movement, gentle transition whooshes.
- `realistic-documentary`: quiet room tone or period-appropriate bed, heavily ducked under narration; restrained paper/map/pencil accents only.
- `stylized-3d`: playful melodic pulse or warm groove, soft pops and clicks matched to motion beats.
- `isometric-3d`: gentle rhythmic ambient bed, light map clicks and route whooshes.

## Mixing

- Narration must stay intelligible: duck the bed under speech (e.g. FFmpeg `sidechaincompress` or keyframed `volume` automation).
- Produce `audio/master_mix.m4a` (or `.wav`) aligned to root `data-duration`; verify with `ffprobe` that duration matches the video and no clipping occurs (`astats`/`volumedetect`).
- Attach the master mix in `index.html` as `<audio id="master-mix" data-start="0" data-duration="..." src="audio/master_mix.m4a" preload="auto"></audio>` (every `<audio>` must have an `id`).
- Never call `play()`, `pause()` or seek media from script.

## Status

Phase 7 will integrate the master mix into multi-scene production. Working reference: `../nepali-documentary/episodes/ep01-tamang-damphu/audio/master_mix.m4a`.
