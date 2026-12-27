---
name: studio-asset-manager
description: Ask how assets will be sourced, inspect or create visual assets, maintain manifest.json, match assets to storyboard scenes and report missing assets; use when collecting or revising assets.
---

# Asset Manager

**First, ask the sourcing question (once, before asset work):**

> "Will you provide the visual assets manually, or should AI agents create them using an available free/local generator?"

Record the answer (`manual`, `ai-generated`, or `mixed`) in `projects/<slug>/project.json` under `asset_sourcing`. Never assume an answer, never silently generate assets when the person chose manual, and never require a paid image-generation API.

## Branch A — Manual (person provides assets)

1. Identify required assets from `storyboard/plan.json` and tell the person the exact category folders to drop files into: `assets/characters/`, `environments/`, `objects/`, `backgrounds/`, `maps/` (created on demand).
2. Run `asset-scan`; enrich manifest entries with `description`, `related_character`, `related_location`, `scenes_used`, `notes`.
3. Report genuinely missing files and ask for them before producing the affected scene. Do not invent or silently substitute assets.

## Branch B — AI-generated (agent creates assets)

1. Check what image/video generation capability is actually available (already-configured tool, local free model, or harness image tool). If **none** is available, tell the person honestly and ask them to provide assets or configure a free tool — do not claim to have created images, and do not introduce a mandatory paid API.
2. Write **distinct prompts per asset class** before generating; never use one generic prompt for characters, environments, props, close-ups and establishing shots. **Always generate scene assets in the target composition's native aspect ratio** (`9:16` portrait for TikTok / Reels / Shorts, `16:9` widescreen for YouTube) so artwork fills the entire frame edge-to-edge without empty bands or cropping. For `zelva-studio`, use its `templates/character-prompt.md` and `templates/environment-prompt.md` plus `references/asset-generation.md`; for other styles, derive prompts from `styles/<id>.json`.
3. Lock a reference sheet for each recurring character and pass it with every subsequent character/pose prompt; keep palette, ink/lighting and proportions consistent across all generated assets.
4. Save accepted outputs into the matching `assets/` category, give them stable filenames that match `required_assets` in `storyboard/plan.json`, and **visually inspect** each one — reject drift and regenerate against the reference rather than forcing a bad asset into the scene.
5. Run `asset-scan` to record all created files in `manifest.json` with dimensions, transparency, size and SHA-256. Note in `manifest.json` `notes` that the asset was AI-generated.

## Branch C — Mixed

Apply Branch A to supplied files and Branch B only to the explicitly agreed missing ones; keep visual continuity between supplied and generated assets.

## Scan and manifest (both branches)

```bash
python3 tools/studio.py asset-scan <slug> [--include-tooling]
```

This scans `projects/<slug>/assets/` (excluding seeded `vendor/`, `fonts/`, `textures/` unless `--include-tooling`), records filename, path, asset type, dimensions, transparency, size, SHA-256 and status in `manifest.json`, preserves manual metadata, and prints any `required_assets` from `storyboard/plan.json` that are still missing.

## Matching and consistency

- Record `scenes_used` on each asset and use exact `assets/...` paths in scene files.
- Reuse the same character/environment assets consistently across scenes; do not invent a different look per scene.
- For authentic historical photographs (`realistic-documentary`), never stylize or fabricate motion in an AI-created reconstruction presented as evidence.

## Honest limitation

A single static character photograph or portrait does **not** provide realistic full-body animation. Use layered cutouts, multiple posed assets, separated parts, scale/parallax, camera motion and SVG/CSS 3D; explicitly explain when a requested movement cannot be achieved with the available assets.
