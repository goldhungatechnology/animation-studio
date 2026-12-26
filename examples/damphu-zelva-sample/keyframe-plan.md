# Worked Sample — Keyframe Plan ("The 32 Pegs", Shot 2)

Project: `damphu-documentary` · Scene: `s2` · Shot: `2` · Range: `2.4–5.2 s` (local `0.0–2.8 s`)

| Keyframe | Local time (s) | Camera (`#camera`) | Layer parallax (far / mid / subject / fg) | Character pose / action | Object motion | Environment / FX | Transition |
|---|---|---|---|---|---|---|---|
| Start | 0.0 | scale 1.00, x 0, y 0, rot 0° | 0 / 0 / 0 / +20 | `damphu-maker-pegs-a.png` opacity 1, `-b.png` 0 | `damphu-drum.png` x 0, y 0 | dust opacity 0.25, beam 0.55 | shot 1 → 2 light-beam wipe (0.45 s) |
| Intermediate | 1.4 | scale 1.03, x -14, y -3, rot 0° | -4 / -12 / -18 / -12 | cross-fade to `-b.png` begins at 1.2 s (duration 0.25 s) | drum shifts x -6, y +2 (pressure beat) | beam 0.7, dust drifts | — |
| End | 2.75 | scale 1.06, x -28, y -6, rot 0° | -8 / -24 / -34 / -45 | `-b.png` opacity 1; hold 0.35 s to read | drum settled x -8, y +3 | beam 0.75, dust opacity 0.35 | shot 2 → 3 match cut on drumhead |

## Constraints verified against `references/animation-techniques.md`
- [x] Start/end states land just before the 2.8 s shot clip end (seek-safe).
- [x] Camera + three distinct parallax rates (no uniform zoom of a single flat image).
- [x] Real character animation: pose-pair cross-fade + head/prop beat; not camera-only.
- [x] Deterministic GSAP tweens; seeded PRNG for dust; no CSS transitions or `repeat: -1`.
- [x] Character identity, clothing, ink weight and light direction unchanged across keyframes.
- [x] Timestamps align with `storyboard/plan.json`, measured Edge TTS MP3 duration and VTT cues.
