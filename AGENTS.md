# Animation Studio — Agent-Agnostic Production System

This is a reusable, free-first studio for turning a script and supplied visual assets into genuinely animated, narrated MP4 videos. **No particular AI coding agent, model provider, paid API, cloud service, IDE, or editor is required.**

Read this file first, then read the relevant capability under `.agents/skills/` as capabilities are added.

## Architecture — four independent layers

| Layer | Responsibility | Where it lives |
|---|---|---|
| AI agent | Understands requests, plans, writes compositions, runs tools | Any compatible agent |
| Production engine | Project state, storyboard, assets, narration, previews, approval | `tools/studio.py`, `projects/<slug>/project.json`, `manifest.json` |
| Animation engine | HyperFrames + GSAP + HTML/CSS/SVG | `projects/<slug>/index.html`, `scenes/*.html` |
| Media engine | Edge TTS + FFmpeg | `tools/` scripts and `projects/<slug>/audio/` |

Do not merge these responsibilities. An agent can be replaced without changing the engine; a style can be changed without changing the renderer.

## Hard rules

1. **One video per project** under `projects/<slug>/`. Never mix two videos in one project.
2. **Style is chosen with the person before production.** Offer all five options from `studio.json` `style_options`: `cinematic-3d` (default), `zelva-studio`, `realistic-documentary`, `stylized-3d`, `isometric-3d` — with the one-line summary from `styles/<id>.json`. Selecting `zelva-studio` (or saying **"Create a video with Zelva Studio"**) loads `.agents/skills/zelva-studio/SKILL.md` and uses `--style zelva-studio`. All are art-direction configs in `styles/*.json` over the same HyperFrames/GSAP stack.
3. **Ask only the next necessary question.** Do not send a long questionnaire. Show the proposed storyboard and scene plan before full production.
4. **Ask how assets will be sourced, then use only that source.** Before asset production, ask: *"Will you provide the visual assets manually, or should AI agents create them (using a free/local generator you have available)?"* Record all assets in `manifest.json`; report missing assets instead of silently inventing or duplicating them. Never require a paid image-generation API; if AI creation is chosen but no generator is available, say so and ask for assets or a configured free tool.
5. **Honest limitations.** A single static character photo does not yield realistic full-body animation. Use layered poses, cutouts, parallax, camera motion and SVG/CSS 3D; explain when a requested movement cannot be achieved. HyperFrames/GSAP/HTML/CSS/SVG are not a 3D modeling or physics engine; Blender and Three.js are not mandatory.
6. **Preserve authenticity.** In `realistic-documentary`, never stylize authentic historical photographs.
7. **Deterministic animation only.** Follow the HyperFrames contract: `class="clip"`, `data-start`, `data-duration`, one paused timeline registered on `window.__timelines["<id>"]`, no `Date.now()`, unseeded `Math.random()`, network fetches, timers, or `repeat: -1`. Run `hyperframes check` and inspect `snapshot` frames after edits.
8. **Edge TTS via the existing free local venv:** `../nepali-documentary/.venv/bin/python -m edge_tts`. Validate the requested voice with `--list-voices`; if unavailable, tell the person and ask — never silently substitute a voice.
9. **Stop and offer preview before export; preview is mandatory.** Right after scenes, narration and subtitles are built, **stop** and ask: *"Do you want to preview before export?"* Default preview is the live **HyperFrames browser preview** (`cd projects/<slug> && hyperframes preview --background`), **not** rendering a draft MP4 under `preview/` unless the person explicitly asks for an MP4 file. Show the exact commands from `studio.json` `preview_gate.commands` (preflight, fingerprint, `hyperframes check`, `snapshot`, `hyperframes preview --background`), or offer to run them. Skipping preview straight to final export is never allowed. Revisions update only affected scene(s), then refresh the browser preview.
10. **Final export requires explicit programmatic approval.** The person must approve the current preview and state `APPROVED. EXPORT FINAL VIDEO.` Approval is stored in `manifest.json` with timestamp, preview version, and content fingerprint. Any change to script, storyboard, scene, asset, audio or subtitle invalidates approval automatically.
11. **Quality checks must actually run.** Never report a check as passed unless the tool was executed and its output inspected. Fix straightforward failures; ask about creative decisions.

## Studio tools (stdlib Python, no installs)

```bash
python3 tools/studio.py init-project <slug> [--style cinematic-3d] [--title "..."] \
    [--language en] [--aspect 16:9] [--duration 60] [--force]
python3 tools/studio.py asset-scan <slug> [--include-tooling]
python3 tools/studio.py fingerprint <slug> [--check]
python3 tools/studio.py preflight <slug> [--json] [--strict]
python3 tools/studio.py approve <slug> --preview <version|live-browser> --phrase "APPROVED. EXPORT FINAL VIDEO."
python3 tools/studio.py doctor [--json]
```

`init-project` seeds local offline GSAP, MotionPathPlugin, grain texture and Devanagari/Latin fonts from the sibling reference projects (`../animation-deepseek`, `../nepali-documentary`) and generates a HyperFrames-ready root composition pinned to `hyperframes@0.10.70`. Empty asset subdirectories (`characters/`, `environments/`, `objects/`, `backgrounds/`, `maps/`) are created only when the first asset of that type is added — the studio does not litter projects with empty folders.

## Project layout (populated directories only)

```text
projects/<slug>/
  project.json        # title, style, language, aspect, fps, settings, status
  manifest.json       # assets, scenes, previews, approval, exports
  index.html          # HyperFrames root composition
  hyperframes.json    # paths.blocks = "scenes", paths.assets = "assets"
  package.json        # pinned hyperframes CLI scripts
  script/             # supplied script and source notes
  storyboard/         # structured scene plan (plan.json)
  assets/             # vendor/, textures/, fonts/, plus supplied media by category
  scenes/             # one HTML sub-composition per scene
  audio/              # per-scene Edge TTS narration + master mix
  subtitles/          # VTT/SRT subtitle files
  preview/            # versioned preview MP4s
  final/              # approved final MP4 only
```

## Production workflow

1. Person: "I want to make a video." → ask which of the five visual styles (including `zelva-studio`); if they say "Create a video with Zelva Studio", skip the question and activate the skill.
2. Ask for the script (plain text or file).
3. Collect essential settings with sensible defaults: title, language, aspect ratio, approximate duration, target audience.
4. Analyze the script; present the storyboard and scene plan; wait to proceed.
5. Ask whether assets will be provided manually or created by AI agents (`studio.json` `asset_sourcing`). Then scan/generate and match them to scenes, reporting anything still missing.
6. **Ask which language and Edge TTS voice to use**, listing several available languages/voices from `edge_tts --list-voices` (e.g., English, Nepali, Hindi, Spanish, French, Japanese), **and ask which subtitle color to use** (**white** or **bright yellow `#ffcc00`**) before generating narration and subtitles.
7. Build animated scenes, generate Edge TTS narration and subtitles, connect scenes with transitions.
8. **Stop and ask whether to preview before export** (`studio.json` `preview_gate`); if yes, run `preflight`, `fingerprint`, `hyperframes check`, `snapshot` and open the live **HyperFrames browser preview** (`hyperframes preview --background`) — do not render `preview/v<N>.mp4` unless explicitly requested.
9. Apply natural-language revisions to affected scenes; refresh the browser preview.
10. On explicit approval phrase, verify the approval fingerprint programmatically; ask which platform(s) to export for (**TikTok**, **Instagram / Facebook**, **YouTube**), render in the resolution fit for each platform, and name the final MP4 with the platform postfix (`*_tiktok.mp4`, `*_instagram.mp4`, `*_youtube.mp4`).

## Zelva Studio skill (explicit opt-in)

When the person says **"Create a video with Zelva Studio"**, automatically load `.agents/skills/zelva-studio/SKILL.md` and use `--style zelva-studio`. This applies cinematic illustrated 2D with 2.5D spatial camera movement, character turnarounds, layered environments, shot/keyframe plans, distinct asset prompts and animation techniques. It overrides the default art direction for that video but **never** overrides the free-first sourcing rule, preview requirement, or explicit final-export approval gate. Explicit requests for another visual style override the Zelva default.

## Integrated skill ecosystem (optional, non-mandatory)

- **Reel & specialized visual styles** (`.agents/skills/<name>/SKILL.md`): When the person asks for a specific reel/explainer format (`breakdown`, `dan-koe`, `graph`, `kurzgesagt`, `map-route`, `minecraft`, `minimalistic-graphics`, `ps2`, `roblox`, `sims`, `stick-figure`, `vox`, `zach-3d-films`, `zach-d-films`), activate that skill alongside the studio preview, narration, and approval gates.
- **Three.js 3D pipeline** (`threejs-*`): Optional (never mandatory). When a scene or reel style uses Three.js, load `threejs-fundamentals` plus relevant sub-skills (`threejs-animation`, `threejs-materials`, `threejs-lighting`, `threejs-performance`, etc.) and drive rendering deterministically from `window.__timelines["<id>"]` (no `requestAnimationFrame` or `Date.now()`).
- **Watch Skill** (`watch`, `watching-videos`, `extracting-structure`, `asking-with-evidence`, `video-memory`, `the-loop`): Use `watching-videos` / `extracting-structure` to analyze supplied reference videos before storyboarding, and use `the-loop` + `watch-skill` during quality inspection to verify rendered previews/MP4s against pass criteria.
- **REA** (`reverse-engineer-anything`): Use when building product/software explainers or demos from a live web app, capture, or packaged target; use `reverse-any-video` when recreating an existing video file.

## References

- HyperFrames contract and CLI: `.agents/skills/hyperframes/`, `.agents/skills/hyperframes-cli/`
- Studio role skills: `.agents/skills/studio-*/SKILL.md`
- Style art direction: `styles/*.json` (including `styles/zelva-studio.json`)
- Worked Zelva example: `examples/damphu-zelva-sample/`
- Working reference compositions: `../animation-deepseek/compositions/little-seed.html`, `../nepali-documentary/episodes/ep01-tamang-damphu/`
