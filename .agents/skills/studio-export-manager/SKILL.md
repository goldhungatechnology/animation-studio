---
name: studio-export-manager
description: Stop and offer preview after production, render versioned previews, and enforce programmatic approval before exporting the final MP4; use at preview, revision and final export stages.
---

# Export Manager

## 1. Mandatory post-production stop-and-ask

Immediately after scenes, narration and subtitles are built, **stop** and ask (`studio.json` `preview_gate`):

> "Scenes, narration and subtitles are built. Do you want to preview before export? [preview / revise a scene / skip to export]"

Show these exact commands (from `studio.json` `preview_gate.commands`), or offer to run them if the person says "run preview":

```bash
cd /home/aryan/workspace/goldhunga-technology/animation-studio
python3 tools/studio.py preflight <slug>
python3 tools/studio.py fingerprint <slug>
cd projects/<slug>
hyperframes check --json
hyperframes snapshot --at 0.5,2.0,4.0,6.0
hyperframes preview --background
```

Optional draft MP4 render (only if the person explicitly requests a preview MP4 file):

```bash
cd projects/<slug>
hyperframes render --quality draft -o preview/v1.mp4
```

Response handling:
- **preview** → execute `preflight`, `fingerprint`, `hyperframes check`, `snapshot`, and open the live **HyperFrames browser preview** (`hyperframes preview --background`), then give the person the local preview URL. Do **not** render `preview/v<N>.mp4` unless explicitly requested.
- **revise a scene** → edit only the named `scenes/<id>.html`, re-run `preflight` / `check` / `snapshot`, then refresh the browser preview.
- **skip to export** → **refuse**. `studio.json` `preview_gate.skip_preview_before_export` is `false`; a reviewed preview is mandatory before any final export. Explain briefly and offer to open the browser preview.

## 2. Final export protection & platform selection (mandatory)

Final MP4 export to `projects/<slug>/final/` is **blocked** until all of these are true:

1. A preview was presented to and reviewed by the person.
2. The person explicitly approves that preview and states the exact phrase `APPROVED. EXPORT FINAL VIDEO.` (from `studio.json` `approval.phrase`).
3. `manifest.json` `approval.status == "approved"` with timestamp, `approved_preview_version`, and `content_fingerprint`.
4. `python3 tools/studio.py fingerprint <slug> --check` succeeds and `python3 tools/studio.py preflight <slug>` passes.

**Before exporting the final video, ask which platform(s) to export for:**
- **TikTok** (`9:16`, `1080x1920`, `30 fps`, H.264 `yuv420p`, AAC `48000 Hz`) → `final/<slug>_tiktok.mp4`
- **Instagram Reels / YouTube Shorts** (`9:16`, `1080x1920`, `30 fps`, H.264 `yuv420p`, AAC `48000 Hz`) → `final/<slug>_reels.mp4` / `final/<slug>_shorts.mp4` / `final/<slug>_instagram.mp4`
- **YouTube** (`16:9`, `1920x1080`) → `final/<slug>_youtube.mp4`

### Full-screen vertical export rule (mandatory for 9:16)

Vertical exports (`1080×1920`) must **fill the entire 9:16 screen**:
- **Strictly forbidden:** blurred background copies, centered landscape video over a blurred fill, duplicate video layers, black bars/letterboxing, or stretched/distorted footage.
- **For portrait sources:** preserve composition and scale cleanly to `1080×1920` (`lanczos`).
- **For landscape sources:** render natively at `9:16` when possible, or use subject-aware reframing via `tools/studio.py export-vertical` (`--focus left|center|right|<0..1>` or `--pan-from`/`--pan-to`), never blind center-cropping that damages the subject.

```bash
python3 tools/studio.py export-vertical <slug> --input final/<slug>_16x9.mp4 --platform tiktok --focus center
```

Always verify the output with `ffprobe` (`1080x1920`, `30/1` fps, `h264`/`yuv420p`, `aac` `48000 Hz`) and record it in `manifest.json` `exports`.

Any change to script, storyboard, scenes, assets, audio or subtitles changes the content fingerprint and **invalidates approval automatically** — require fresh approval before exporting the updated video.

## Programmatic approval command

Once the person approves the preview and states `APPROVED. EXPORT FINAL VIDEO.`, record the approval and fingerprint programmatically:

```bash
python3 tools/studio.py approve <slug> --preview live-browser --phrase "APPROVED. EXPORT FINAL VIDEO."
# or for a rendered draft MP4:
python3 tools/studio.py approve <slug> --preview v1 --phrase "APPROVED. EXPORT FINAL VIDEO."
python3 tools/studio.py fingerprint <slug> --check
python3 tools/studio.py preflight <slug>
```
