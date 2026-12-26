---
name: studio-art-direction-isometric-3d
description: Apply the Isometric 3D art direction for miniature cities, maps and geographical visualizations; use when the person selects isometric-3d.
---

# Isometric 3D Art Direction

Load `styles/isometric-3d.json` as the art-direction source of truth.

## Direction

- One consistent isometric projection across the whole film: fixed top-left key light (~45°), three consistent face values, uniform cast-shadow offset on the ground plane.
- Miniature cities, buildings, roads, terrain, animated maps and route visualizations; layered diorama depth.
- Camera: slow drift/pan across the isometric plane, iso-zoom, or route-reveal; no free orbit, no rotation beyond 0° tilt.
- Motion: animated routes, rising buildings, moving markers, traffic/particles along paths, `power2.inOut`, 0.7 s map-route or iso-pan transitions.

## Implementation

- Pre-projected SVG isometric tiles/blocks or CSS 3D transformed planes (`rotateX(55deg) rotateZ(-45deg)`) in `scenes/<id>.html`, using supplied maps/assets under `assets/maps/` and `assets/environments/`.
- Keep all scene timelines deterministic and registered on `window.__timelines["<id>"]`.
- Follow `.agents/skills/hyperframes/SKILL.md`; run `hyperframes check` and `snapshot` after edits.

## Boundary

Fixed-angle CSS 3D / SVG isometric only — no true 3D geometry or physics engine; Blender and Three.js are not mandatory.
