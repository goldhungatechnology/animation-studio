# Visual Style Specification — Zelva-Inspired Original Animation

## 1. Research provenance (observable vs assumed)

Publicly available references consulted in December 2026: the Zelva Studio YouTube channel (`youtube.com/@ZelvaStudio`), its public video descriptions, and third-party public style breakdowns of its shorts. These establish **externally observable** characteristics only.

**Observable characteristics**
- Hand-drawn / ink-outlined 2D illustrated characters with strong expressive facial features and a slightly caricatured but grounded human presence.
- Flat colour fills with hard-edged shadow shapes and minimal smooth gradient shading; matte, non-glossy rendering.
- Rich, controlled, saturated palettes (commonly warm coral/salmon, deep cobalt blue, golden yellow, teal and cream), shifted per scene for mood.
- Dramatic light shapes: directional light beams, window/moonlight pools, strong cast shadows and atmospheric glow.
- Detailed illustrated backgrounds separated into depth planes, combined with slow spatial camera pushes and short shot lengths (often 2–4 s per shot in vertical shorts).
- Documentary/true-story narration with a hook, escalation and reveal; prominent bold yellow lower-third captions; soft musical bed plus action SFX.
- Public channel description: "Original animated true stories" — written, designed, animated and edited as a cohesive authorship.

**Assumptions — NOT verified (do not state as fact)**
- Which specific AI image or image-to-video tools, if any, are used internally.
- Any proprietary pipeline, private prompts, character rigs or software stack.
- Exact colour hex values or font families used in any specific video.

**Copyright boundary:** Do not copy existing characters, designs, scripts, frames, exact scenes, logos or channel branding. The specification below describes a *general visual language* for **original** documentaries.

## 2. Authoritative art direction (owner specification)

Default for this skill: **cinematic illustrated 2D animation with 3D spatial camera movement (2.5D)**. The owner's brief overrides any conflicting third-party style summary.

### Characters
- Hand-drawn illustrated appearance; **near-natural human proportions** (not chibi, not exaggerated anime).
- Strong, controlled ink outlines: confident variable-weight line, clean silhouette.
- Expressive faces; detailed clothing, hair and accessories with consistent identity.
- **Flat cel shading** with matte colour fills; hard-edged shadow shapes rather than airbrushed gradients.
- Avoid heavy cross-hatching unless used sparingly for archival texture.

### Environments
- Detailed illustrated backgrounds with graphic-novel-inspired treatment.
- Architectural detail, natural textures (stone, wood, cloth, paper) rendered as flat shapes with controlled line accents.
- Clear foreground / midground / background separation and atmospheric depth.
- Cinematic composition and dramatic lighting matched to the story beat.

### Colour and lighting
- Rich but controlled colours; **scene-specific palettes** chosen for the beat (warm sunset, cool night, sepia archive), while preserving a coherent film-wide identity.
- Starting palette (from `styles/zelva-studio.json`): ink `#0b1020`, cream `#f7ecd9`, coral `#d96c57`, gold `#f6c95b`, deep blue `#101828`. Adapt per scene; never drift to muddy brown/painterly defaults.
- Strong contrast, hard-edged shadows, dramatic highlights, matte rendering, atmospheric light beams and dust/embers.

### Explicitly avoid
Pixar/Disney look · anime look · generic AI cartoon style · glossy CGI · plastic-looking 3D characters · PowerPoint-style layouts · static-image slideshows.

## 3. Continuity rules

1. Lock a **show bible** per project: palette variants, ink weight, line colour, shadow hardness, texture level, typography, caption treatment, lighting direction.
2. Same ink weight and matte cel treatment on every character and prop in every shot.
3. Lighting direction stays consistent within a scene; changes only with a motivated cut/time change.
4. Caption style (bold yellow `#f6d04d`, dark outline, lower-middle, 2–4 words per beat) stays consistent when used; keep inside title-safe area.
5. All artwork is original and derived from the person's supplied assets or new prompts — never traced or copied from existing videos.

## 4. Technical boundary

This is a 2.5D camera-simulated illustrated world built in HyperFrames/GSAP/HTML/CSS/SVG — not a 3D modelling or physics engine. Blender and Three.js are not mandatory.
