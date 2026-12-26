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
- **TikTok** (`9:16`, `1080x1920`) → `final/<slug>_tiktok.mp4`
- **Instagram / Facebook** (`9:16` Reels `1080x1920` or `4:5` Feed `1080x1350`, default `9:16` unless feed `4:5` is chosen) → `final/<slug>_instagram.mp4` (or `final/<slug>_facebook.mp4` if Facebook is specifically requested)
- **YouTube** (`16:9`, `1920x1080`) → `final/<slug>_youtube.mp4`

Always export each selected platform in its target resolution (adapting the composition/crop cleanly or rendering at the platform's dimensions) and include the platform postfix (`_tiktok.mp4`, `_instagram.mp4`, `_facebook.mp4`, `_youtube.mp4`) in the output filename.

Then render the final MP4 (e.g. `hyperframes render --quality delivery -o final/<slug>_<platform>.mp4`), verify with `ffprobe` (H.264/AAC, resolution, fps, duration) and record it in `manifest.json` `exports`.

Any change to script, storyboard, scenes, assets, audio or subtitles changes the content fingerprint and **invalidates approval automatically** — require fresh approval before exporting the updated video.

## Status

`preflight` and `fingerprint --check` already enforce the approval gate programmatically. The dedicated preview/approval/export CLI commands are scheduled for Phases 8 and 10; until then, use the explicit commands above.
