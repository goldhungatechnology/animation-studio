# Template — Scene Production Brief

Project: `{{SLUG}}` · Scene ID: `{{SCENE_ID}}` · File: `projects/{{SLUG}}/scenes/{{SCENE_ID}}.html`
Style config: `styles/zelva-studio.json` · Start: `{{START}} s` · Duration: `{{DURATION}} s`

## Inputs
- Narration text: `{{...}}` · Audio: `audio/{{SCENE_ID}}.mp3` · Subtitles: `subtitles/{{SCENE_ID}}.vtt`
- Storyboard scene: `storyboard/plan.json` → `{{SCENE_ID}}`
- Shot breakdown: `{{PATH}}` · Keyframe plan: `{{PATH}}`
- Locked character refs: `{{PATHS}}` · Environment plates: `{{PATHS}}` · Props/cutouts: `{{PATHS}}`

## Layer stack (back → front)
1. `#layer-far` — `assets/backgrounds/{{...}}` (parallax factor {{0.15}})
2. `#layer-mid` — `assets/environments/{{...}}` (parallax factor {{0.45}})
3. `#layer-subject` — `assets/characters/{{...}}` + transparent pose layers (parallax factor {{0.80}})
4. `#layer-fg` — `assets/overlays/{{...}}` (parallax factor {{1.30}})
5. FX — light beams, seeded dust/embers, vignette, caption group

## Animation checklist
- [ ] Camera rig keyframed from `keyframe-plan.md`; multiple differential parallax rates.
- [ ] Character/object action animated via pose pair / separated parts / SVG path, not camera-only.
- [ ] Environmental motion deterministic and seek-safe.
- [ ] Transition in/out matches `storyboard/plan.json` and neighboring scenes.
- [ ] One paused GSAP timeline registered on `window.__timelines["{{SCENE_ID}}"]` after all tweens.
- [ ] Local `assets/vendor/gsap.min.js`; asset paths `assets/...` with no leading slash.
- [ ] Captions inside title-safe area; clean negative space preserved.
- [ ] `python3 tools/studio.py asset-scan {{SLUG}}` run; all referenced assets present.
- [ ] `hyperframes check --json` clean and `hyperframes snapshot --at {{TIMES}}` visually inspected.
