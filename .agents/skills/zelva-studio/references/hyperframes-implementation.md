# HyperFrames Implementation (Zelva 2.5D Scenes)

Inspect `AGENTS.md`, `studio.json`, `styles/zelva-studio.json`, and `.agents/skills/hyperframes/SKILL.md` before coding. Do not invent APIs.

## 1. Project scaffold

```bash
python3 tools/studio.py init-project <slug> --style zelva-studio \
  --title "<title>" --language <lang> --aspect <16:9|9:16|4:5>
python3 tools/studio.py asset-scan <slug>
```

`init-project` seeds local offline GSAP + MotionPathPlugin + grain + fonts and writes `project.json`, `manifest.json`, `hyperframes.json` (`paths.blocks = "scenes"`), `package.json` (pinned `hyperframes@0.10.70`) and root `index.html`.

## 2. Root composition `projects/<slug>/index.html`

One host per scene, no gaps or overlaps; root `data-duration` = sum of scene durations:

```html
<div id="root" data-composition-id="main" data-start="0" data-duration="24"
     data-fps="30" data-width="1920" data-height="1080">
  <div id="scene-s1" class="clip" data-composition-id="s1"
       data-composition-src="scenes/s1.html" data-start="0" data-duration="8"
       data-track-index="0" data-track-kind="graphics"
       data-width="1920" data-height="1080"></div>
  <!-- further scenes ... -->
  <audio id="master-mix" data-start="0" data-duration="24"
         src="audio/master_mix.m4a" preload="auto"></audio>
</div>
<script>
  window.__timelines = window.__timelines || {};
  window.__timelines["main"] = gsap.timeline({ paused: true });
</script>
```

## 3. Scene composition `projects/<slug>/scenes/<id>.html`

Wrap `<style>`, markup and `<script>` in `<template>`; style `#root`; register one paused timeline after all tweens:

```html
<template>
  <style>
    #root { position:absolute; inset:0; overflow:hidden; perspective:1200px; background:#101828; }
    #camera { position:absolute; inset:0; transform-style:preserve-3d; transform-origin:50% 50%; will-change:transform; }
    .plane { position:absolute; inset:0; transform-style:preserve-3d; }
    .plane img { width:100%; height:100%; object-fit:cover; }
    .fg { pointer-events:none; }
  </style>
  <div id="root" data-composition-id="s1">
    <div id="camera">
      <div id="layer-far" class="plane" data-depth="0.15"><img src="assets/backgrounds/..." alt="" /></div>
      <div id="layer-mid" class="plane" data-depth="0.45"><img src="assets/environments/..." alt="" /></div>
      <div id="layer-subject" class="plane" data-depth="0.8">
        <img id="char-a" src="assets/characters/..." alt="" />
        <img id="char-a-pose-b" src="assets/characters/..." alt="" />
      </div>
      <div id="layer-fg" class="plane fg" data-depth="1.3"><img src="assets/overlays/..." alt="" /></div>
    </div>
    <svg class="light-beams" ...></svg>
    <div class="caption-line">...</div>
  </div>
  <script>
    (() => {
      const tl = gsap.timeline({ paused: true });
      // Camera push-in + differential parallax from the keyframe plan
      tl.fromTo("#camera", { scale: 1, x: 0, y: 0 }, { scale: 1.08, x: -24, y: -8, duration: 8, ease: "sine.inOut" }, 0);
      tl.fromTo("#layer-fg", { x: 36 }, { x: -48, duration: 8, ease: "sine.inOut" }, 0);
      // Pose-to-pose character acting beat (transparent layers, not a .clip)
      tl.fromTo("#char-a-pose-b", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 3.2);
      tl.to("#char-a", { opacity: 0, duration: 0.25 }, 3.2);
      // Deterministic seeded dust motes / light flicker
      window.__timelines = window.__timelines || {};
      window.__timelines["s1"] = tl;
    })();
  </script>
</template>
```

## 4. Contract reminders

- `assets/...` paths with no leading slash, in sub-compositions too; local GSAP from `assets/vendor/`.
- Deterministic only: seeded PRNG for particles; no `Date.now()`, unseeded `Math.random()`, timers, fetches, CSS transitions, `repeat: -1`.
- Never animate `display`/`visibility`/`autoAlpha` on `.clip`; animate children. No CSS `transform` on an element GSAP transforms.
- Nested layers hide via opacity/autoAlpha; `<audio>` needs an `id`; never call `play()`/`pause()`/seek on media.

## 5. Verification and delivery

```bash
python3 tools/studio.py preflight <slug>
cd projects/<slug> && hyperframes check --json && hyperframes snapshot --at 0.5,2,4,6
# Render versioned preview to preview/v<N>.mp4, present it, then require
# APPROVED. EXPORT FINAL VIDEO. + fingerprint/preflight gate before final MP4.
```

Follow `studio-animation-director`, `studio-quality-inspector`, `studio-voice-director`, `studio-sound-designer` and `studio-export-manager` for the remaining production stages.
