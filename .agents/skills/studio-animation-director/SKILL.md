---
name: studio-animation-director
description: Build genuine animated HyperFrames/GSAP/HTML/CSS/SVG scenes from the storyboard and art direction; use when implementing or revising scenes.
---

# Animation Director

Produce actual animated scenes, not static-image slideshows. Read the active `styles/<id>.json`, the storyboard `plan.json`, `.agents/skills/hyperframes/SKILL.md`, and the relevant art-direction skill.

## Required motion vocabulary

Camera pans, zooms, push-ins, pull-outs, limited rotation, parallax, layer movement, object movement, animated maps, animated text, titles/subtitles, particles, lighting effects, masks, transitions, environmental motion, CSS 3D depth and perspective simulation.

## HyperFrames contract (non-negotiable)

- Root `index.html` mounts each scene via `class="clip" data-composition-id="..." data-composition-src="scenes/<id>.html" data-start="..." data-duration="..." data-track-kind="graphics"`; clip durations sum to root `data-duration`.
- Each scene file wraps `<style>`, markup and `<script>` in `<template>` and styles its `#root`.
- One paused timeline per composition registered **after** all tweens: `window.__timelines["<id>"] = tl`.
- Deterministic only: no `Date.now()`, unseeded `Math.random()`, network fetches, timers, CSS transitions, or `repeat: -1`. Use a seeded PRNG for particles.
- Local assets via `assets/...` (no leading slash); local GSAP in `assets/vendor/`.
- Never tween `display`/`visibility`/`autoAlpha` on a `.clip`; animate a child. No CSS `transform` on an element GSAP transforms.
- **No scene numbers or title overlays:** never render scene labels (e.g., `SCENE 01`, `SCENE 02`) or title/chapter cards on screen in the video unless explicitly requested.

## Revision discipline

For natural-language revision requests, identify the affected scene ID(s) from `plan.json`, edit only those `scenes/<id>.html` files (and root timing only if duration changed), run `hyperframes check` and `hyperframes snapshot` on the changed moments, then render a new preview version. Do not rebuild unrelated scenes.
