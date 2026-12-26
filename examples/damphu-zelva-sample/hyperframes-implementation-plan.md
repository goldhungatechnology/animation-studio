# Worked Sample — HyperFrames Implementation Plan ("The 32 Pegs")

## 1. Scaffold (style config + production engine)

```bash
cd /home/aryan/workspace/goldhunga-technology/animation-studio
python3 tools/studio.py init-project damphu-documentary --style zelva-studio \
  --title "Damphu — The 32 Pegs" --language ne --aspect 16:9 --duration 8
python3 tools/studio.py asset-scan damphu-documentary
```

`init-project` reads `styles/zelva-studio.json` and seeds local `assets/vendor/gsap.min.js`, `assets/vendor/MotionPathPlugin.min.js`, `assets/textures/grain.png`, and `assets/fonts/` (Anek Devanagari + Mukta) with no CDN or paid API.

## 2. Root composition `projects/damphu-documentary/index.html`

```html
<div id="root" data-composition-id="main" data-start="0" data-duration="8"
     data-fps="30" data-width="1920" data-height="1080">
  <div id="scene-s2" class="clip" data-composition-id="s2"
       data-composition-src="scenes/s2.html" data-start="0" data-duration="8"
       data-track-index="0" data-track-kind="graphics"
       data-width="1920" data-height="1080"></div>
  <audio id="master-mix" data-start="0" data-duration="8"
         src="audio/master_mix.m4a" preload="auto"></audio>
</div>
<script>
  window.__timelines = window.__timelines || {};
  window.__timelines["main"] = gsap.timeline({ paused: true });
</script>
```

(In the full film, `s1`, `s2`, `s3` sit back-to-back with no gaps; root `data-duration` equals their sum.)

## 3. Scene `projects/damphu-documentary/scenes/s2.html` (shot 2 focus)

```html
<template>
  <style>
    #root { position:absolute; inset:0; overflow:hidden; perspective:1200px; background:#101828; }
    #camera { position:absolute; inset:0; transform-style:preserve-3d; transform-origin:50% 50%; }
    .plane { position:absolute; inset:0; transform-style:preserve-3d; }
    .plane img { position:absolute; width:100%; height:100%; object-fit:cover; }
    .actor { width:900px; height:1000px; left:520px; top:60px; object-fit:contain; }
    .drum { width:420px; height:420px; left:980px; top:380px; object-fit:contain; }
    .fg { pointer-events:none; }
    .caption { position:absolute; left:0; right:0; bottom:110px; text-align:center;
      font-family:'Anek Devanagari',sans-serif; font-weight:700; font-size:42px;
      color:#f6d04d; text-shadow:0 2px 0 #0b1020, 0 4px 18px rgba(0,0,0,0.85); }
  </style>
  <div id="root" data-composition-id="s2">
    <div id="camera">
      <div id="layer-far" class="plane"><img src="assets/backgrounds/himalayan-workshop-wide.png" alt="" /></div>
      <div id="layer-mid" class="plane"><img src="assets/environments/workbench.png" alt="" /></div>
      <div id="layer-subject" class="plane">
        <img id="maker-a" class="actor" src="assets/characters/damphu-maker-pegs-a.png" alt="" />
        <img id="maker-b" class="actor" src="assets/characters/damphu-maker-pegs-b.png" alt="" />
        <img id="drum" class="drum" src="assets/objects/damphu-drum.png" alt="" />
      </div>
      <div id="layer-fg" class="plane fg"><img src="assets/overlays/doorframe-fg.png" alt="" /></div>
    </div>
    <div class="caption" id="cap">बत्तीस वटा बाँसका किला</div>
  </div>
  <script>
    (() => {
      const tl = gsap.timeline({ paused: true });
      // Camera + differential parallax (shot 2: local 0.0 -> 2.8 s)
      tl.fromTo("#camera", { scale: 1, x: 0, y: 0 }, { scale: 1.06, x: -28, y: -6, duration: 2.8, ease: "sine.inOut" }, 0);
      tl.fromTo("#layer-far", { x: 0 }, { x: -8, duration: 2.8, ease: "sine.inOut" }, 0);
      tl.fromTo("#layer-mid", { x: 0 }, { x: -24, duration: 2.8, ease: "sine.inOut" }, 0);
      tl.fromTo("#layer-subject", { x: 0 }, { x: -34, duration: 2.8, ease: "sine.inOut" }, 0);
      tl.fromTo("#layer-fg", { x: 20 }, { x: -45, duration: 2.8, ease: "sine.inOut" }, 0);
      // Actual character acting: pose A -> pose B, plus independent prop beat
      tl.set("#maker-b", { opacity: 0 }, 0);
      tl.to("#maker-b", { opacity: 1, duration: 0.25, ease: "power1.inOut" }, 1.2);
      tl.to("#maker-a", { opacity: 0, duration: 0.25, ease: "power1.inOut" }, 1.2);
      tl.to("#drum", { x: -8, y: 3, duration: 0.35, ease: "power3.out" }, 1.25);
      // Caption beat
      tl.fromTo("#cap", { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35 }, 0.4);
      // Deterministic seeded dust omitted here for brevity; use seeded PRNG in production.
      window.__timelines = window.__timelines || {};
      window.__timelines["s2"] = tl;
    })();
  </script>
</template>
```

## 4. Narration, audio and verification

1. Validate voice: `../nepali-documentary/.venv/bin/python -m edge_tts --list-voices | grep ne-NP` → `ne-NP-SagarNeural` or `ne-NP-HemkalaNeural` (never silently substitute).
2. Generate `audio/s2.mp3`, measure with `ffprobe`, set scene `data-duration` to measured length + 0.4 s, generate `subtitles/s2.vtt`, mix `audio/master_mix.m4a` with ducked ambient bed + peg tap SFX (`studio-voice-director`, `studio-sound-designer`).
3. Run `python3 tools/studio.py preflight damphu-documentary`, then in project dir `hyperframes check --json` and `hyperframes snapshot --at 0.5,2.4,3.7,5.5,7.5`; visually inspect frames for identity, ink weight, motion and caption legibility.
4. Render a versioned preview `preview/v1.mp4`, present it, and **only after** `APPROVED. EXPORT FINAL VIDEO.` with a matching `fingerprint --check` export `final/damphu-final.mp4` (`studio-export-manager`).

## Limitations in the current pipeline
- No image or video generator is bundled; supplied assets or an already-configured free tool are required for the illustrated character/pose sheets.
- HyperFrames/GSAP/HTML/CSS/SVG provide 2.5D camera simulation, parallax and pose-to-pose animation — not procedural 3D or physics.
- Final approval/export CLI command is scheduled for Phase 10; `preflight` + `fingerprint --check` already enforce the gate today.
