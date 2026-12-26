# Template — Environment, Prop & Establishing-Shot Prompt

Copy and fill for each non-character asset. Use **different prompts** for establishing plates, interiors, props, cutouts and close-up backdrops.

```text
[ASSET CLASS: establishing plate | interior backdrop | close-up backdrop | prop | foreground/midground cutout | illustrated map]

Scene / location: {{LOCATION_NAME}}, {{TIME_PERIOD}}, {{TIME_OF_DAY}}, {{WEATHER/ATMOSPHERE}}
Composition: {{EXTREME WIDE | WIDE | MEDIUM | TOP-DOWN MAP}}; vanishing point {{POSITION}};
subject/staging area {{POSITION}}; intentional empty negative space for captions at {{POSITION}}.
Layers: {{FAR BACKDROP | ARCHITECTURE | MIDGROUND | FOREGROUND FRAME ELEMENT | SINGLE ISOLATED PROP}}

Style anchor:
Cinematic hand-drawn illustrated 2D background; graphic-novel-inspired environmental detail;
confident controlled ink lines; flat cel shading with hard-edged shadow shapes; matte colour fills;
natural textures suggested with flat shapes, not photographic grain; scene-specific palette
{{WARM CORAL / DEEP COBALT / GOLDEN YELLOW / TEAL / CREAM variants from styles/zelva-studio.json}};
dramatic directional light from {{LIGHT_DIRECTION}} with {{LIGHT BEAMS / LAMP POOLS / MOONLIGHT}};
atmospheric depth separating foreground, midground and background.
Original artwork — no existing characters, no copyrighted scenes, no text, no letters, no watermark.
Avoid: anime, Pixar/Disney, glossy CGI, plastic 3D, painterly brown drift, busy texture behind
caption area, conflicting light direction.

Output: {{FULL-FRAME PLATE AT 16:9 | 9:16 | 4:5 | TRANSPARENT PNG CUTOUT}}
Continuity reference: {{PATH_TO_ENVIRONMENT_PLATE_OR_MAP}}
```

## Prop / cutout additions
- Request **transparent background** and clean alpha edges for anything that must move independently.
- Include a scale/context note (e.g. "handheld drum, ~40 cm diameter") and consistent ink weight with the character sheets.

## Illustrated map additions
- Accurate geography from the supplied reference map; flat ink-and-cel treatment; leave route paths clean for SVG `stroke-dashoffset` animation.
