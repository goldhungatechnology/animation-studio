# Storyboard & Documentary Methodology

## 1. Subject, accuracy and script

1. Clarify subject, target audience, language, aspect ratio and approximate duration using sensible defaults from `studio.json` (ask only the next necessary question).
2. When factual accuracy matters, research the subject from credible sources and keep a fact sheet in `projects/<slug>/script/`; mark uncertain claims honestly.
3. Write or accept the narration script in `projects/<slug>/script/`. Documentary rhythm: hook in the opening line, escalation through concrete events, a reveal or reflection at the end; present tense often increases immediacy.
4. Run `studio-script-analyzer` to produce exact narration segments; run `studio-storyboard-designer` to produce `storyboard/plan.json`; **show the plan and wait for confirmation before full production**.

## 2. From narration to shots

For each narration segment:
- Identify the dramatic beat (place, person, action, revelation).
- Choose shot type and camera angle (`cinematography.md`) that *shows* the beat rather than merely illustrating words.
- Split long segments into 2–4 s shots when the action or emotional beat changes.
- Assign required assets as exact filenames so `asset-scan` can detect gaps.
- Define transition, sound bed/SFX and caption chunks (2–4 words for short-form, full readable lines for long-form).

## 3. Scene plan + shot breakdown + keyframes

- `storyboard/plan.json` — machine-readable scene list (studio schema, `studio-storyboard-designer`).
- `templates/shot-breakdown.md` — director's shot table for every scene.
- `templates/keyframe-plan.md` — start/intermediate/end visual states and timestamps for every continuous shot.
- `templates/scene-production.md` — per-scene build brief handed to the animation implementation step.

## 4. Timing and audio

Estimate speech duration, then generate Edge TTS narration per scene (`studio-voice-director`) and **adjust scene durations to measured MP3 length** plus 0.3–0.6 s breathing room. Sum scene durations into root `data-duration`; ensure no gaps or overlaps. Generate VTT subtitles from the same text and verify timing against `ffprobe`.

## 5. Editing rhythm

Alternate scale (wide → medium → close-up), alternate movement (static hold → push-in → tracking), and alternate density (detailed environment → clean close-up) so the film breathes. Avoid zooming every shot in the same direction.
