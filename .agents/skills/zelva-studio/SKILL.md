---
name: zelva-studio
description: Activate when the user says "Create a video with Zelva Studio", asks for a "Zelva Studio" video, or requests the Zelva visual style. Applies a complete cinematic illustrated 2D / 2.5D art direction, character and environment design system, cinematography, keyframe animation, asset-prompt generation and HyperFrames production workflow to original documentary videos.
---

# Zelva Studio — Cinematic Illustrated 2D (2.5D) Production Skill

Activate automatically for **"Create a video with Zelva Studio"** (or any explicit request for the Zelva visual language). Do not ask the user to restate these instructions. An explicit request for a different visual style overrides this skill.

This skill is a **visual-language and production-methodology override** inside the Animation Studio. It uses the same free, agent-agnostic infrastructure — HyperFrames, GSAP, HTML/CSS/SVG, Python, Edge TTS, FFmpeg — and the same mandatory preview and approval gates in `AGENTS.md`.

## Default style (while this skill is active)

**Cinematic illustrated 2D animation with 3D spatial camera movement (2.5D).**
Use `styles/zelva-studio.json` as the machine-readable art-direction config:

```bash
python3 tools/studio.py init-project <slug> --style zelva-studio --title "..." --aspect <16:9|9:16|4:5>
```

Hand-drawn illustrated characters with controlled ink outlines, near-natural proportions, expressive faces, flat cel shading and matte colour fills; detailed graphic-novel-inspired backgrounds separated into foreground/midground/background planes; strong contrast, hard-edged shadows, dramatic highlights and scene-specific palettes; spatial camera moves through the layered planes.

**Avoid:** Pixar/Disney aesthetics, anime aesthetics, generic AI cartoon styles, glossy CGI, plastic-looking 3D characters, PowerPoint-style scenes, static slideshow animation, copyrighted characters/scripts/exact scenes from any existing channel. All artwork and stories must be **original**, inspired only by the general visual language.

## Core rules (never break)

1. **Art direction before assets.** Establish visual identity, character language, environment language, palette, lighting, line art, texture, composition and continuity rules before generating or sourcing any asset.
2. **Distinct prompts per asset class.** Never use one generic image prompt for characters, environments, props, close-ups and establishing shots. Use `templates/character-prompt.md`, `templates/environment-prompt.md` and `references/asset-generation.md`.
3. **Character consistency.** Every recurring character gets a persistent reference/turnaround (front, side, three-quarter, back, full body, facial close-up, expression sheet, clothing, action poses) reused across all scenes. Appearance must not change between shots.
4. **Layered scenes, transparent assets.** Separate backgrounds, midground objects, foreground objects, characters, props and atmospheric effects. Export transparent layers whenever independent movement is needed.
5. **Director's shot plan.** Every scene defines shot type, angle, position, movement, subject placement, lighting, duration and transition (`templates/shot-breakdown.md`). Camera movement serves storytelling — do not simply zoom every image.
6. **Keyframes for every continuous shot.** Define start composition, intermediate states, end composition, timestamps, camera/character/object/environment motion and transition (`templates/keyframe-plan.md`).
7. **Real character and object animation.** Never rely exclusively on camera motion over static illustrations. Animate walking, turning, talking, gesturing, looking, interacting, playing instruments, handling props using pose pairs, cutouts, separated parts, animated SVG or optional generated motion clips when available.
8. **Honest capabilities.** A single static portrait does not provide realistic full-body animation. HyperFrames/GSAP/HTML/CSS/SVG produce 2.5D/camera-simulated 3D, not a full 3D or physics engine. Never introduce Blender or Three.js as mandatory; explain limitations and propose the closest practical alternative.
9. **Ask how assets will be sourced, then stay free-first.** Before asset work, ask whether the person will provide assets manually or wants AI agents to create them using a free/local generator they already have (`studio.json` `asset_sourcing`). `zelva-studio` supplies reusable *prompts* and briefs for either path; if AI creation is chosen, generate distinct prompt classes, lock character references, inspect outputs and never claim to have created images without a real working tool. **No paid API, subscription or cloud service is a mandatory dependency.**
10. **Studio gates still apply.** Show the storyboard/scene plan before full production; render a versioned preview; revisions target affected scenes only; **final MP4 export requires explicit approval** (`APPROVED. EXPORT FINAL VIDEO.`) and a passing fingerprint check. Never bypass these gates even when asked to "render the final video" directly.

## Production workflow

1. Understand subject, target audience, factual accuracy; research when the story is historical/documentary.
2. Write or receive the script; store it in `projects/<slug>/script/`.
3. Establish the visual direction from `references/visual-style.md` + `styles/zelva-studio.json`.
4. Design recurring characters (`references/character-design.md`) and layered environments/props (`references/environment-design.md`); produce distinct prompts via `templates/`.
5. Ask the asset-sourcing question (`studio-asset-manager`): manual vs AI-generated (or mixed). Execute that branch — scan supplied files or generate distinct, reference-locked prompts and assets — then run `python3 tools/studio.py asset-scan <slug>` and report only genuinely missing assets.
6. Build the storyboard (`studio-storyboard-designer`), shot breakdown and keyframe plans (`references/cinematography.md`, `references/storyboard-methodology.md`); show the plan before full production.
7. Implement scenes in HyperFrames/GSAP (`references/hyperframes-implementation.md`, `studio-animation-director`); animate characters, objects, environments and camera using `references/animation-techniques.md`.
8. Generate Edge TTS narration and synchronized subtitles (`studio-voice-director`), add bed/SFX (`studio-sound-designer`).
9. **Stop and ask whether to preview before export** (`studio.json` `preview_gate`, `studio-export-manager`): show the exact QC + versioned-preview commands and offer to run them. Skipping preview straight to export is never allowed.
10. After preview review, revisions to affected scenes only, and explicit `APPROVED. EXPORT FINAL VIDEO.`, enforce the fingerprint gate (`studio-export-manager`) and export the final MP4.

## References (all inside this skill folder)

| File | Use for |
|---|---|
| `references/visual-style.md` | Observable style research, visual identity, palette, lighting, avoid-list |
| `references/character-design.md` | Turnarounds, expressions, consistency bible, honest limits |
| `references/environment-design.md` | Layered illustrated environments, transparency, continuity |
| `references/cinematography.md` | Shot types, camera angles/movements, lighting, composition |
| `references/animation-techniques.md` | Keyframing, character/object/environment motion technique matrix |
| `references/storyboard-methodology.md` | Documentary research, scriptwriting, shot timing, editing rhythm |
| `references/asset-generation.md` | Distinct prompt strategies and free-first asset sourcing |
| `references/hyperframes-implementation.md` | Executable HyperFrames/GSAP scene mapping and CLI workflow |
| `references/quality-control.md` | Visual + technical QC checklist and approval gate |

## Templates (fill per production, inside this skill folder)

`templates/character-prompt.md`, `templates/environment-prompt.md`, `templates/shot-breakdown.md`, `templates/keyframe-plan.md`, `templates/scene-production.md`.

## Activation check

Phrase: **"Create a video with Zelva Studio"** → load this skill, set `--style zelva-studio`, and follow the workflow above without asking for the visual instructions again.
