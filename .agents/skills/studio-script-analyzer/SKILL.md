---
name: studio-script-analyzer
description: Analyze a supplied narration script into story, beats and structured scene definitions; use after receiving the script and before creating a storyboard or scenes.
---

# Script Analyzer

Input: plain text or a file under `projects/<slug>/script/`. Save the original script unchanged; write analysis to `projects/<slug>/storyboard/analysis.json` (and a readable `storyboard/plan.json` with the scene list).

## Identify from the script

- Main story, introduction and conclusion
- Important events and historical periods
- Characters, locations, objects/props, environments
- Narration segments (exact text, verbatim)
- Implied transitions, visual effects, camera movements
- Estimated scene durations (from narration length and pacing)
- Background sound requirements

## Scene definition schema

Every scene must define:

```json
{
  "id": "s1",
  "title": "...",
  "narration": "exact narration text",
  "visual_description": "...",
  "characters": [],
  "environment": "...",
  "required_assets": [],
  "camera_direction": "...",
  "animation_direction": "...",
  "duration_seconds": 0,
  "transition": "...",
  "sound_requirements": "..."
}
```

## Duration guidance

Do not guess blindly: estimate speech duration from language and word/character count, then verify against actual Edge TTS audio length in Phase 6 and adjust `duration_seconds` to match (with 0.3–0.6 s breathing room). Keep root `data-duration` equal to the sum of scene durations.

## Honest limits

Flag any requested physical action that cannot be achieved with supplied static images plus layered HTML/CSS/SVG/GSAP motion. Propose the closest practical alternative (posed cutouts, parallax, camera simulation, SVG vectors) instead of claiming full-body animation. Show the plan to the person and wait for confirmation before production.
