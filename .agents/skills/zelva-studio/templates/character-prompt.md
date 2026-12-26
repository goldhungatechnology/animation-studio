# Template — Character / Pose Asset Prompt

Copy and fill for each character asset. **Pass the locked character turnaround reference with every prompt.**

```text
[ASSET CLASS: turnaround | expression sheet | close-up | action pose | pose pair | sprite sheet]

Subject: {{CHARACTER_NAME}}, {{AGE}}, {{ROLE/OCCUPATION}}, {{DISTINCTIVE SILHOUETTE & COSTUME}}
View / poses: {{FRONT | SIDE | THREE-QUARTER | BACK | FULL BODY | EXPRESSION GRID | START+END POSE}}
Expression / action: {{NEUTRAL | GRIEF | DETERMINATION | SPEAKING | WALK | PLAY INSTRUMENT | ...}}

Style anchor:
Cinematic hand-drawn illustrated 2D animation; confident controlled black ink outlines;
near-natural human proportions; expressive grounded facial features; flat cel shading with
hard-edged shadow shapes; matte colour fills, no airbrushing; {{PALETTE_NOTES: skin, hair,
clothing colours from the locked show bible}}; dramatic directional light from {{LIGHT_DIRECTION}};
graphic-novel-inspired illustration, original design.

Framing / output:
{{FULL BODY, FEET VISIBLE | HEAD & SHOULDERS | 3x2 EXPRESSION GRID | TWO SEPARATE POSES}}
{{TRANSPARENT BACKGROUND, CLEAN EDGES | NEUTRAL FLAT OFF-WHITE BACKGROUND FOR TURNAROUND}}
No text, no letters, no watermark, no border.
Avoid: anime, Pixar/Disney, generic AI cartoon, glossy CGI, plastic 3D, painterly brown drift,
heavy cross-hatching, inconsistent costume, extra limbs, changed identity.

Reference sheet to match exactly: {{PATH_TO_LOCKED_CHARACTER_REFERENCE}}
```

## Per-class notes
- **Turnaround:** keep identical height marks and head-to-body ratio across front/side/3-quarter/back.
- **Expression sheet:** same angle and lighting for every cell; label cells only in the contact sheet, not in the art.
- **Pose pair / sprite sheet:** keep every pose on transparent background with identical scale, costume and ink weight.
- **Close-up:** match hair, eyebrows, age marks and eye shape from the full-body reference.
