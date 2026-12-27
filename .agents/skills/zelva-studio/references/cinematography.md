# Cinematography — Director's Shot Language

Camera movement serves the story. **Do not simply zoom every image.** Choose the shot and move from the dramatic beat, then express it as a keyframed GSAP camera rig over layered illustrated planes.

## Shot types

| Shot | Use |
|---|---|
| Establishing / extreme wide | Place the viewer in time and geography; hold long enough to read |
| Wide | Show character in environment; begin or end a sequence |
| Medium | Dialogue, gestures, craft, interaction with props |
| Over-the-shoulder | Point of view, tension, conversation, revealing an object |
| Close-up | Emotion, facial acting, decisive detail (hands, eyes, tool) |
| Extreme close-up | Sensory beat: a tear, a drumhead, a flame, a date on a map |

## Camera angles and positions

Eye level (neutral/empathetic), low angle (monumental/heroic), high angle (vulnerable/overview), Dutch tilt ≤ 4° ( unease only ), over-the-shoulder, top-down for maps/objects.

## Camera movements (implemented as GSAP tweens on a `#camera` wrapper + per-layer `#layer-*`)

- **Dolly-in / push-in**: scale 1.0 → 1.06–1.14 with subtle XY reframe; foreground layers scale slightly faster.
- **Dolly-out / pull-back**: reveal scale/context, often ending a scene.
- **Pan / tracking**: horizontal translate of camera + differential parallax on each plane.
- **Tilt**: vertical translate, e.g. ground → sky or face → light source.
- **Orbit-like simulation**: small opposing XY shifts of near/far layers plus ≤ 4° rotation; never a true 360° orbit.
- **Foreground-to-background reveal**: foreground element translates out of frame while camera pushes toward the subject plane.
- **Match cut / whip pan / directional-blur cut / light-beam wipe / short dissolve** (0.20–0.35 s for short-form whip cuts; 0.35–0.55 s for dissolves).

## Lighting per shot

Hard-edged directional keyboard shadows, warm light beams through windows/trees, lamp pools, moonlight, atmospheric haze, subtle dust/embers. Lock light direction within a scene; motivate any change with a cut or time progression. Never add glossy specular highlights or plastic sheen.

## Composition

- Content inside the 90% action-safe box; for `9:16` Shorts/Reels/TikTok, keep captions in the lower-middle safe zone (`bottom: 20%–28%`) so platform UI overlays do not cover them.
- Lead the eye with light shapes, strong silhouettes, and shallow depth-of-field blur (`2px–6px` on out-of-focus background/foreground planes) to isolate the acting character.
- Leave intentional negative space for captions and animated vector overlays.
- Typical Zelva-inspired pacing: **a new shot every 1.5–3.5 s** for short-form, or longer motivated holds for documentary narration — always driven by narration beats, never arbitrary rapid cutting.

## Output

Record every shot in `templates/shot-breakdown.md` and its start/intermediate/end states in `templates/keyframe-plan.md` before writing `scenes/<id>.html`.
