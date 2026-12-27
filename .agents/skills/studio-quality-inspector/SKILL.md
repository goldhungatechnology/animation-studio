---
name: studio-quality-inspector
description: Run automated structural, visual and audio quality checks before presenting a preview; use after every production or revision pass.
---

# Quality Inspector

**Never report a check as successful unless it actually ran and its output was inspected.**

## Implemented checks (Phase 2)

```bash
python3 tools/studio.py doctor
python3 tools/studio.py preflight <slug> --json
python3 tools/studio.py fingerprint <slug> [--check]
```

`preflight` verifies project/style validity, root composition attributes, positive duration, clip timeline continuity (`data-start` / `data-duration` vs root `data-duration`), determinism lint (`Date.now()`, `repeat: -1`, `requestAnimationFrame()`, `window.__timelines`), resolution of composition and media references across `index.html` and `scenes/*.html`, duplicate composition IDs, manifest asset status vs files on disk, and approval gate validity (fingerprint + approved preview). Use `--strict` to fail on warnings (`Math.random()`, external HTTP URLs, timeline gaps).

## HyperFrames & Watch-Skill verification (run after every composition edit)

```bash
cd projects/<slug>
hyperframes check --json
hyperframes snapshot --at <seconds>
```

Inspect the snapshot PNG frames visually (contact sheets and per-frame captures) — a passing `check` does not prove the scene looks right. When verifying rendered preview or final MP4 files, use `the-loop` and `watch-skill` (`watching-videos` / `extracting-structure`) to check pacing, hook strength, audio/subtitle sync, and visual glitches against pass criteria.

## Full inspection checklist (expand as automation is added in Phase 9)

- Missing or broken asset references; missing scene files; missing narration files
- Invalid scene durations, unexpected gaps or overlaps, mismatched root `data-duration`
- Blank/empty first frame or blank frames mid-scene
- Incorrect aspect ratio / resolution vs `project.json`
- Broken or static (non-moving) animations under seek
- Overlapping elements, off-safe-area typography, unreadable contrast
- Subtitle timing vs audio duration; audio/video sync (`ffprobe`)
- Rendering errors, inconsistent character/environment assets across scenes

Fix straightforward issues automatically; for creative decisions, ask the person rather than making an arbitrary change.

After production, **stop and ask whether to preview before export** (`studio.json` `preview_gate`, `studio-export-manager`) and show the exact commands from `preview_gate.commands` or offer to run them.
