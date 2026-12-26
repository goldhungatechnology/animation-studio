---
name: studio-art-direction-stylized-3d
description: Apply the Stylized 3D art direction for expressive characters and colorful worlds; use when the person selects stylized-3d.
---

# Stylized 3D Art Direction

Load `styles/stylized-3d.json` as the art-direction source of truth.

## Direction

- Expressive characters and environments with strong, readable silhouettes and a limited, consistent palette (`#141a2e` / `#ffb35c` / `#5ec8c8` base).
- Lighting: bright soft key, colored bounce fill, clear rim separation, graphic hard-edged drop shadows.
- Motion: `back.out(1.4)` / `power3.out` for character and prop beats; `sine.inOut` for camera; springy push-in or slight arc simulation; 0.5 s wipe or scale-match transitions.
- Environmental motion: bobbing props, ambient sway, reactive callout pops, restrained particles.
- Maintain identical character proportions, costume, and color identity across every scene.

## Implementation

- Stack supplied character cutouts/poses with bold SVG shapes on a CSS 3D stage (`perspective: 1000px`), one `<template>` per scene in `scenes/<id>.html`.
- Register one paused GSAP timeline per composition via `window.__timelines["<id>"]`; deterministic motion only.
- Follow `.agents/skills/hyperframes/SKILL.md`; run `hyperframes check` and `snapshot` after edits.

## Boundary

No procedural 3D character rigging. Animation comes from supplied poses, layered SVG/CSS 3D, squash-and-stretch, translation and rotation. Never claim realistic full-body animation from one static photograph — request pose sheets or explain the limitation.
