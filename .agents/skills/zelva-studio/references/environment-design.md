# Environment & Layered Asset Design

A cinematic Zelva-style shot is **not one flat picture**. It is a stack of independent illustrated planes placed at different spatial depths.

## Layer stack (back to front)

| Layer | Content | Asset format | Motion |
|---|---|---|---|
| Sky / far backdrop | Sky gradient, distant mountains, horizon haze | Full-frame illustrated plate | Slowest parallax drift |
| Background architecture | Towns, temples, streets, rooms, walls, windows | Full-frame or wide plate | Slow parallax, light-beam overlays |
| Midground | Buildings, trees, crowds, furnishings, terrain | Transparent PNG / SVG | Medium parallax, environmental sway |
| Subject layer | Characters, hero props | Transparent PNG / separated parts | Acting/pose animation, keyframed movement |
| Foreground | Door frames, branches, pillars, cloth, dust motes | Transparent PNG / SVG | Fastest parallax, foreground-to-background reveals |
| Atmosphere / FX | Light beams, haze, embers, rain, dust, vignette | SVG/CSS overlays | Deterministic GSAP tweens |

## Requirements

- Prepare **transparent PNG/SVG assets** whenever an element must move independently of the background. Record `has_transparency` via `asset-scan`.
- Keep perspective, vanishing point, ink weight and palette consistent across every layer in a shot and across connected shots.
- Design a **clean empty area** in plates where captions, titles or animated vector overlays will sit; avoid busy texture behind subtitles.
- Use distinct prompts for establishing shots, interiors, close-up backdrops and props (`templates/environment-prompt.md`, `references/asset-generation.md`).
- Reuse the same environment plate/asset across connected scenes with reframing or lighting changes rather than redrawing it inconsistently.
- For authentic historical photographs in documentary work, never stylize or fake motion inside the photograph — treat those shots under `studio-art-direction-realistic-documentary` instead of fabricating illustration over evidence.

## Asset organization

`projects/<slug>/assets/backgrounds/`, `environments/`, `objects/`, `characters/`, `maps/`, `overlays/`. Every file is indexed by `python3 tools/studio.py asset-scan <slug>`; avoid duplicate variants of the same asset.
