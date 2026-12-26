# Asset Generation & Prompt Strategy

## Sourcing decision (ask before generating)

Ask once: **"Will you provide the visual assets manually, or should AI agents create them using an available free/local generator?"** (`studio.json` `asset_sourcing`).

- **Manual:** the person places their files under `assets/<category>/`; run `asset-scan`, enrich `manifest.json`, and report only genuinely missing assets. Do not generate substitutes.
- **AI-generated:** check which image/video generator is actually available (already-configured tool, local free model, or harness image tool). Fill the templates below with **distinct prompts per asset class**, lock character references, generate, visually inspect each result, save accepted files into `assets/<category>/`, and run `asset-scan`. If no generator is available, **say so honestly** — ask the person to supply assets or configure a free tool rather than claiming images were created.
- **Mixed:** combine both for explicitly agreed assets; keep ink weight, palette and lighting consistent between supplied and generated assets.

**Never make a paid API, subscription or cloud service mandatory, and do not invent proprietary Zelva tools or a private pipeline.**

## One prompt class per asset class

Never use one generic prompt for every visual. Each brief below maps to a template in `templates/`:

| Asset class | Template / file | Distinct requirements |
|---|---|---|
| Character turnaround | `character-prompt.md` | Front/side/3-quarter/back, full body, near-natural proportions, controlled ink outlines, flat cel shading, matte fills, neutral background, no text |
| Facial close-up / expression sheet | `character-prompt.md` | Same locked character reference, expression grid, clean ink line, consistent skin/costume |
| Environment establishing plate | `environment-prompt.md` | Wide composition, graphic-novel detail, depth planes, clear light direction, empty caption area, no text |
| Interior / medium backdrop | `environment-prompt.md` | Architectural detail, light beams, hard-edged shadows, perspective matched to shot |
| Prop / object | `environment-prompt.md` (prop section) | Transparent background, consistent ink weight, 2–3 cel values, scale reference |
| Foreground / midground cutout | `environment-prompt.md` | Transparent PNG, clean edges, correct parallax depth |
| Action pose pair / sprite sheet | `character-prompt.md` (action section) | Locked character ref, two or more poses, identical costume and proportions, transparent background |
| Animated map / diagram | `environment-prompt.md` + SVG overlay | Flat illustrated map, clean vector paths for route drawing, accurate geography |

## Shared style anchor (append to every prompt, adapted per class)

> Cinematic hand-drawn illustrated 2D animation frame; confident controlled black ink outlines; near-natural human proportions; flat cel shading with hard-edged shadow shapes; matte colour fills (no gloss, no plastic 3D, no airbrush); rich but controlled scene-specific palette (warm coral, deep cobalt, golden yellow, teal, cream); dramatic directional light shapes and atmospheric depth; graphic-novel-inspired illustration; original character and setting; no text, no letters, no watermark, no anime or Pixar/Disney look.

## Prompt hygiene

- Pass the **locked character reference sheet** with every character/pose prompt; pass environment plates for continuity when deriving new angles.
- Explicitly request **flat colour fills, minimal shading, clean ink lines** — image generators often drift toward brown, painterly textures and heavy hatching.
- Request **transparent backgrounds** for anything that must move independently.
- Request an **empty negative-space area** where code will draw captions, titles or vector overlays.
- Inspect every generated asset before use; reject drift in anatomy, ink weight, palette or lighting and regenerate against the reference rather than forcing it into the scene.
- Record every accepted asset in `manifest.json` with `filename`, `asset_type`, `description`, `related_character`/`related_location`, `scenes_used`, `dimensions`, `has_transparency`, `status`.
