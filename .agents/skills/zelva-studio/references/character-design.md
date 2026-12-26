# Character Design & Consistency

## Character bible (create once per recurring character)

Store in `projects/<slug>/assets/characters/<character-id>/` and record every file in `manifest.json` with `related_character`, `description`, `dimensions`, `has_transparency` and `scenes_used`.

Required references:
1. Front view (full body, neutral)
2. Side view (profile)
3. Three-quarter view (the primary acting angle)
4. Back view
5. Full-body proportion reference (height marks, head-to-body ratio)
6. Facial close-up (eyes, nose, mouth, brows, age marks)
7. Expression sheet (neutral, curiosity, grief, determination, joy, fear, speak)
8. Clothing & accessories reference (separate detail sheet)
9. Action poses (walk cycle key poses, turn, gesture, sit, pick up, play instrument, dance beat)

## Design rules

- Near-natural human anatomy and proportions; expressive but grounded features.
- Controlled, confident ink outlines of consistent weight; no wobbly sketch lines in final assets.
- Flat cel shading and matte colour fills; 2–3 value steps per surface (base, shadow, highlight shape).
- Distinct silhouette and a fixed costume/prop signature so the character reads instantly at any scale.
- Same skin tone, hair, eye shape, clothing and ink weight in every view and every scene.

## Consistency workflow

1. Generate or prepare the **turnaround once**, inspect it visually, and lock it as the character reference.
2. Pass that reference with **every subsequent character/pose prompt** (`templates/character-prompt.md`).
3. For acting beats, generate **pose pairs** (start and end pose on transparent backgrounds) and dissolve or swap between them on the GSAP timeline.
4. Record `character_ref` path in `storyboard/plan.json` scenes and in `manifest.json` entries.
5. Before preview, compare frames across scenes: if identity drifts, regenerate the offending pose against the locked reference — do not paper over it with filters.

## Honest limitation

A single static character photograph or portrait **does not** supply realistic full-body animation, turnarounds or natural facial acting. Use supplied pose sheets, separated transparent parts, layered cutouts and camera/parallax motion; if the requested action cannot be achieved honestly, tell the person and propose the closest practical alternative (e.g. silhouette transition, limited 2D pose-to-pose animation, or an optional free/generated motion clip they provide).
