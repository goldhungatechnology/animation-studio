# Template — Keyframe Plan (per continuous shot)

Project: `{{SLUG}}` · Scene: `{{SCENE_ID}}` · Shot: `{{SHOT_NUMBER}}` · Duration: `{{START}}–{{END}} s`

| Keyframe | Timestamp (s) | Camera state (`#camera`) | Layer parallax offsets | Character pose / action | Object motion | Environment / FX | Transition |
|---|---|---|---|---|---|---|---|
| Start | {{T0}} | scale {{1.00}}, x {{0}}, y {{0}}, rot {{0°}} | far {{0}}, mid {{0}}, fg {{0}} | `{{pose_a.png}}` opacity 1 | {{rest}} | dust opacity 0.2 | {{in}} |
| Intermediate | {{T1}} | scale {{1.04}}, x {{-12}}, y {{-4}} | far {{-3}}, mid {{-10}}, fg {{+22}} | `{{pose_b.png}}` cross-fade 0.25 s | prop lift +40px arc | light beam 0.7 | — |
| End | {{T2}} | scale {{1.09}}, x {{-28}}, y {{-8}} | far {{-7}}, mid {{-24}}, fg {{-45}} | `{{pose_b.png}}` opacity 1 | prop settled | dust opacity 0.5 | {{out}} |

## Constraints checklist
- [ ] Start and end states land **just before** the shot's clip end (HyperFrames seek contract).
- [ ] Deterministic GSAP tweens only; seeded PRNG for any particles; no CSS transitions or `repeat: -1`.
- [ ] Character identity, clothing, proportions and light direction unchanged across all keyframes and cuts.
- [ ] Physical action has real pose/object animation, not camera movement alone.
- [ ] Foreground/midground/background move at different rates (no uniform zoom of a single flat image).
- [ ] Timestamps match `storyboard/plan.json`, narration MP3 length and VTT subtitle timing.
