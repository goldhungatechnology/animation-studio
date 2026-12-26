# Quality Control — Zelva Studio Productions

**Never report a check as passed unless it actually ran and its output was inspected.**

## Automated checks (must run)

```bash
python3 tools/studio.py preflight <slug> --json
python3 tools/studio.py fingerprint <slug> [--check]
cd projects/<slug>
hyperframes check --json
hyperframes snapshot --at <timestamps>
ffprobe -v error -show_entries format=duration -show_entries stream=codec_name,width,height,r_frame_rate -of default=noprint_wrappers=1 <mp3|mp4>
```

Fix straightforward problems automatically; ask the person about creative decisions.

## Visual / art-direction inspection (inspect snapshot frames and preview video)

- [ ] Illustration style consistent: controlled ink outlines, near-natural proportions, flat cel shading, matte fills.
- [ ] No Pixar/Disney, anime, generic AI cartoon, glossy CGI, plastic 3D or painterly brown drift.
- [ ] Recurring characters keep identical identity, clothing, proportions and ink weight across every shot.
- [ ] Environments are detailed and depth-separated (foreground / midground / background); continuity preserved between connected scenes.
- [ ] Lighting direction and scene-specific palette stay coherent; hard-edged shadows and dramatic highlights read clearly.
- [ ] Camera movement is cinematic and motivated (dolly, track, pan, tilt, parallax, reveal) — not a uniform zoom on every image.
- [ ] **Characters and objects actually move**; no scene is merely a static image slideshow.
- [ ] Objects behave naturally; pose cuts and environmental motion are smooth and deterministic.
- [ ] Transitions are smooth and style-appropriate; no unexpected gaps or empty first frames.
- [ ] Captions/titles inside title-safe area, legible against the illustration.
- [ ] Narration synchronized with scene durations; subtitles correct; audio bed and SFX appropriate and ducked under speech.
- [ ] Final MP4 technically valid (H.264/AAC, correct aspect/resolution/fps/duration).

## Stop-and-ask preview gate

After scenes, narration and subtitles are built, stop and ask **"Do you want to preview before export?"**, then show or run:

```bash
cd /home/aryan/workspace/goldhunga-technology/animation-studio
python3 tools/studio.py preflight <slug>
python3 tools/studio.py fingerprint <slug>
cd projects/<slug>
hyperframes check --json
hyperframes snapshot --at 0.5,2.0,4.0,6.0
hyperframes render --quality draft -o preview/v1.mp4
```

## Gates

1. Present a **versioned preview** before any final export; skipping it is never allowed.
2. Apply revision requests to affected scenes only, then render a new preview version.
3. Final export requires explicit `APPROVED. EXPORT FINAL VIDEO.` plus matching `manifest.json` approval fingerprint (`studio-export-manager`). Any content change invalidates approval.
