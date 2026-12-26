---
name: studio-art-direction-cinematic-3d
description: Apply the Cinematic 3D (default) art direction to HyperFrames scenes; use when the person selects cinematic-3d or does not specify a style.
---

# Cinematic 3D Art Direction (Default)

Load `styles/cinematic-3d.json` as the single source of truth for palette, typography, lighting, camera, motion, composition and sound. Never hardcode conflicting values in scene files.

**Explicit override:** when the person requests the Zelva Studio visual language ("Create a video with Zelva Studio"), load `.agents/skills/zelva-studio/SKILL.md` and `styles/zelva-studio.json` instead — cinematic illustrated 2D with 2.5D spatial camera movement. This is the only override of this default style; the studio's preview and approval gates still apply.

## Direction

- Cinematic lighting: warm key, cool fill, rim separation, layered cast shadows, deep shadow roll-off.
- Atmosphere and depth: at least 3–4 parallax layers (far haze/background, midground, subject, foreground), subtle atmospheric haze, blur-based depth-of-field simulation where feasible.
- Camera: one motivated move per beat — slow push-in, pull-out, pan, or small orbit/tilt simulation (`max_rotation_deg: 3`); layers never move at identical speed.
- Grade: warm highlights, vignette, restrained grain (`assets/textures/grain.png`, opacity ~0.09).
- Motion: `power2.inOut` / `sine.inOut`, 0.8 s cross-dissolve with light leak default, drifting haze/dust particles and gentle environmental sway.
- Typography: never render scene numbers (`SCENE 01`, `SCENE 02`, etc.) or title/chapter overlays on screen unless explicitly requested.

## Implementation

- Build layered HTML/CSS/SVG inside one `<template>` per scene (`scenes/<id>.html`), with CSS 3D `perspective` on the stage and GSAP timelines registered on `window.__timelines["<id>"]`.
- Use local `assets/vendor/gsap.min.js` and `assets/vendor/MotionPathPlugin.min.js` — no CDN dependency.
- Follow the HyperFrames contract in `.agents/skills/hyperframes/SKILL.md`; run `hyperframes check` and inspect `hyperframes snapshot` frames.

## Boundary

This is 2.5D / camera-simulated 3D, not a polygon 3D or physics engine. Blender and Three.js are not mandatory. If a requested effect is impossible (e.g. true orbit around a real photograph), explain the limit and propose the closest layered alternative.
