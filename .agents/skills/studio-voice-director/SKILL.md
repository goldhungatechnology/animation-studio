---
name: studio-voice-director
description: Generate and synchronize Edge TTS narration and subtitles per scene; use when producing or adjusting voiceover, voice selection, rate, pitch or subtitle timing.
---

# Voice Director

Use free local Edge TTS via the existing venv — no paid TTS API:

```bash
../nepali-documentary/.venv/bin/python -m edge_tts --list-voices
../nepali-documentary/.venv/bin/python -m edge_tts \
  --voice ne-NP-SagarNeural --rate=-6% --pitch=+0Hz --text "<narration>" --write-media <file.mp3>
```

## Rules

1. **Ask which language and voice to use after assets are ready**, listing several available languages and voices from `--list-voices` (e.g., Nepali: `ne-NP-SagarNeural`, `ne-NP-HemkalaNeural`; English: `en-US-AndrewNeural`, `en-GB-RyanNeural`; Hindi: `hi-IN-MadhurNeural`, `hi-IN-SwaraNeural`; Spanish: `es-ES-AlvaroNeural`; French: `fr-FR-HenriNeural`; Japanese: `ja-JP-KeitaNeural`).
2. **Validate the requested voice first** with `--list-voices`. If unavailable, tell the person and ask how to proceed — **never silently substitute a voice**.
2. Generate a separate audio file per scene in `projects/<slug>/audio/<scene-id>.mp3`.
3. Measure exact duration with `ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1 <file.mp3>`; align scene `duration_seconds` and root timeline so narration never clips or leaves unexpected gaps.
4. **Before generating/styling subtitles, ask which subtitle color to use**: **white** (`#ffffff`) or **bright yellow** (`#ffcc00`). Store the chosen color in `project.json` `narration.subtitle_color` and apply it in `scenes/captions.html`. **Never put a background box or border behind subtitles** (`background: transparent; border: none;`); use a crisp dark `text-shadow` for legibility instead.
5. Generate subtitles per scene (`.vtt` in `projects/<slug>/subtitles/`, or alongside audio as in the reference episode) from the narration text and measured audio timing; verify subtitle end times do not exceed scene duration.
6. Store voice, rate, pitch, subtitle color and subtitle settings in `project.json` `narration`, and record generated audio paths in `manifest.json` `scenes[].audio`.
7. If the person requests a narration speed or subtitle color change, regenerate/update the affected scene audio + subtitles, update durations if needed, then refresh the preview.

## Status

Phase 6 will add an automation script for batch generation and subtitle timing; until then, run the verified `edge_tts` CLI commands above and `ffprobe` directly. Working reference: `../nepali-documentary/episodes/ep01-tamang-damphu/audio/`.
