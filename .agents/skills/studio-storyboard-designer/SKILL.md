---
name: studio-storyboard-designer
description: Turn script analysis into a reviewable, style-aligned scene plan and timeline; use before writing any scene composition.
---

# Storyboard Designer

Produce `projects/<slug>/storyboard/plan.json` from `studio-script-analyzer` output and the chosen `styles/<id>.json`. Present a concise, human-readable scene table to the person **before** writing scenes.

## Plan format

```json
{
  "style": "cinematic-3d",
  "total_duration_seconds": 0,
  "scenes": [
    {
      "id": "s1",
      "title": "...",
      "start_seconds": 0,
      "duration_seconds": 0,
      "narration": "...",
      "visual_description": "...",
      "required_assets": ["filename.png"],
      "camera_direction": "...",
      "animation_direction": "...",
      "transition": "...",
      "sound_requirements": "..."
    }
  ]
}
```

## Responsibilities

- Apply the active style's `camera`, `lighting`, `motion`, `palette` and `composition` presets consistently across every scene.
- Ensure no timeline gaps or overlaps: `start_seconds` of scene N+1 equals start + duration of scene N.
- Keep visual continuity: same character assets, palette, typography, and lighting direction throughout.
- List `required_assets` as exact filenames so `python3 tools/studio.py asset-scan <slug>` can report missing assets automatically.
- Choose transitions that fit the style (e.g. clean cuts for documentary, light-leak dissolves for cinematic-3D).
- Do not start full production until the person confirms the storyboard and scene plan.
