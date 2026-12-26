# Animation Techniques — Real Motion, Not Slideshows

Every continuous shot needs a **keyframe plan** (`templates/keyframe-plan.md`) with start composition, intermediate states, end composition, timestamps, camera/character/object/environment motion and transition.

## Technique selection matrix

| Required motion | Preferred technique (free / local) | When to escalate |
|---|---|---|
| Camera push-in, pull-out, pan, tilt, orbit-sim | GSAP tween on `#camera` + differential parallax per layer | — |
| Blink, breathe, slight head turn, talk beat | Pose pair A/B (transparent) cross-faded or swapped on timeline; subtle scale/rotation on a child element | Supplied short generated clip if available |
| Walking, running, turning, dancing, playing an instrument | Pose sequence / sprite sheet stepped via timeline; separated transparent limbs rotated around pivots; SVG path tracing | Short user-supplied or locally generated video clip composited as a timed `<video>` layer |
| Gesture, picking up / opening doors, moving props | Start/end pose pair plus independently animated transparent prop layer; MotionPathPlugin for arcs | — |
| Looking / eye-line change | Expression sheet frames + eye/mask layer shifts | — |
| Atmospheric motion (dust, embers, smoke, cloth, foliage) | Seeded deterministic GSAP particle loop (no `Math.random()`), SVG sway, light flicker opacity tweens | — |
| Maps, routes, dates, titles, callouts | SVG `stroke-dashoffset` path draws, masked reveals, animated typography | — |
| Transitions | Match cut, whip pan, light-beam wipe, short dissolve on scene hosts | — |

## Rules

1. **Never rely exclusively on camera movement over static illustrations** when the narration describes a physical action. If the person supplied only one static portrait, explain the limitation (`character-design.md`) and agree on a reduced, honest motion plan.
2. Animate a **child element**, never `.clip` visibility/display/autoAlpha; register one paused root timeline per scene on `window.__timelines["<id>"]`.
3. All motion is deterministic and seekable: no `Date.now()`, unseeded `Math.random()`, CSS transitions, `setInterval`, `repeat: -1`, or network fetches. Use a seeded PRNG for particles so frame N is identical on every render.
4. Match pose cuts to SFX/narration beats; hold a pose long enough to read (typically ≥ 0.35 s).
5. Preserve character identity, clothing, lighting direction and object positions across every keyframe and across scene cuts.
6. Optional generated video clips: use only when the person supplies or explicitly authorizes a free/local generator; no paid API is mandatory, and every clip must be deterministic when placed (fixed `data-start`/`data-duration`, `muted` unless it carries its own sound with `data-has-audio="true"`).
