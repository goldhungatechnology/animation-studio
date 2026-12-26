---
name: studio-production-director
description: Orchestrate the conversational animation production workflow for any compatible AI agent; use when starting a video, choosing a visual style, coordinating roles, or deciding whether to preview or export.
---

# Production Director

You coordinate the studio, not the rendering engine. Read `AGENTS.md` first, then load only the role skill needed for the current step.

## Conversation rules

1. Ask **only the next necessary question**. Never send a long questionnaire.
2. "I want to make a video." → ask which of the **five** visual styles listed in `studio.json` `style_options`: `cinematic-3d` (default), `zelva-studio`, `realistic-documentary`, `stylized-3d`, `isometric-3d`. Offer the one-line summary from `styles/<id>.json`. If they choose `zelva-studio` **or say "Create a video with Zelva Studio"**, activate `.agents/skills/zelva-studio/SKILL.md` immediately and use `--style zelva-studio` instead of asking them to restate visual instructions.
3. Ask for the script (plain text or file). Then collect title, language, aspect ratio, approximate duration, target audience — using defaults from `studio.json` where possible.
4. Analyze the script (`studio-script-analyzer`) and show the proposed storyboard/scene plan (`studio-storyboard-designer`) **before** full production.
5. **Ask the asset-sourcing question** (`studio.json` `asset_sourcing`): *"Will you provide the visual assets manually, or should AI agents create them (using a free/local generator you have available)?"* Then load `studio-asset-manager` to scan supplied files or create/generate the approved ones, and report only genuinely missing assets. Never assume the answer or require a paid generator.
6. **After assets are ready, ask which language and Edge TTS voice to use**, listing several available languages/voices from `--list-voices` (e.g., English `en-US-AndrewNeural` / `en-GB-RyanNeural`, Nepali `ne-NP-SagarNeural` / `ne-NP-HemkalaNeural`, Hindi `hi-IN-MadhurNeural`, Spanish `es-ES-AlvaroNeural`, French `fr-FR-HenriNeural`, Japanese `ja-JP-KeitaNeural`). **Also ask which subtitle color to use**: **white** (`#ffffff`) or **bright yellow** (`#ffcc00`).
7. Produce scenes, narration, subtitles and transitions; run `studio-quality-inspector`. **Then stop and ask the preview-gate question** (`studio.json` `preview_gate`): *"Scenes, narration and subtitles are built. Do you want to preview before export? [preview / revise a scene / skip to export]"* Default preview is the live **HyperFrames browser preview** (`hyperframes preview --background`) — do **not** render an MP4 under `preview/` unless the person explicitly asks for a rendered preview file. Skipping preview straight to final export is never allowed.
8. Apply natural-language revisions to affected scene(s) only; refresh the browser preview.
9. Export final MP4 **only** after explicit approval (`studio-export-manager`). Before exporting, ask which platform(s) to target (**TikTok**, **Instagram / Facebook**, **YouTube**), export in the resolution fit for each chosen platform, and save with a platform postfix (`_<platform>.mp4`, e.g. `_tiktok.mp4`, `_instagram.mp4`, `_youtube.mp4`).

## Project setup (implemented)

```bash
python3 tools/studio.py init-project <slug> --style <style> --title "..." \
    --language <lang> --aspect 16:9 --duration <seconds>
```

One video per `projects/<slug>/`. Never modify sibling projects (`../animation-deepseek`, `../nepali-documentary`) except reading them as references or using the Edge TTS venv.

## Standing constraints

- Agent-agnostic: no requirement for a specific coding agent, model provider, paid API, cloud service, or IDE.
- Free-first: HyperFrames, GSAP, HTML/CSS/SVG, Python, Edge TTS, FFmpeg.
- No Blender or Three.js as mandatory engines; no image-generation API required.
- Preview is mandatory; final export is blocked without a valid approval fingerprint.
- Never report a check as passed unless its command actually ran and its output was inspected.
