# Worked Sample — Damphu Documentary Asset Prompts (Zelva Studio style)

Test output from `.agents/skills/zelva-studio/` applied to an **original** Damphu (Tamang frame drum) documentary scene: "The 32 Pegs". This is the **AI-generated** branch of the asset-sourcing question (the alternative is providing your own assets manually). Historical references in `../../nepali-documentary/assets/references/damphu/` are for factual accuracy only; all artwork described below is original, not copied from any existing video or channel.

Shared style anchor used in every prompt: cinematic hand-drawn illustrated 2D, confident controlled black ink outlines, near-natural human proportions, flat cel shading with hard-edged shadow shapes, matte colour fills, rich but controlled scene-specific palette (warm coral, deep cobalt, golden yellow, teal, cream), dramatic directional light, graphic-novel-inspired illustration, no text, no watermark, no anime/Pixar/Disney/glossy CGI/plastic 3D/painterly brown drift.

## 1. Character turnaround — `damphu-maker.png`

```text
[ASSET CLASS: character turnaround]
Subject: Tamang craftsperson, middle-aged, weathered hands, simple woven vest over a
dark homespun tunic, cloth wrap, distinctive silver ear hoop, calm focused expression.
View / poses: four-view turnaround (front, side, three-quarter, back), full body with
consistent height marks, near-natural 7.5-head proportions.
Expression / action: neutral, hands relaxed at sides.

Style anchor: [shared style anchor above]; matte fills, 2-3 cel value steps per surface;
flat skin tone with hard-edged shadow shape; directional warm key from upper left;
original design.

Framing / output: 2x2 turnaround sheet, neutral flat off-white background for reference,
no text, no letters, no watermark.
Reference sheet to match exactly: none (this is the locked primary reference).
```

Once approved visually, lock this sheet as `assets/characters/damphu-maker/turnaround.png` and pass it with every prompt below.

## 2. Expression sheet / facial close-up — `damphu-maker-expressions.png`

```text
[ASSET CLASS: expression sheet]
Subject: same Tamang craftsperson (locked reference), head and shoulders, three-quarter view.
Expression / action: 3x2 grid — neutral, listening, concentration, quiet grief,
determination, faint smile; identical angle and light direction in every cell.

Style anchor: [shared style anchor above]; clean confident ink line, flat cel shading,
hard-edged shadow under brow and jaw, no glossy highlights, no hatching drift.
Framing / output: 3x2 grid, neutral flat background, no text inside artwork.
Reference sheet to match exactly: assets/characters/damphu-maker/turnaround.png
```

## 3. Action pose pair — `damphu-maker-pegs-a.png` / `-b.png`

```text
[ASSET CLASS: action pose pair]
Subject: same Tamang craftsperson (locked reference), three-quarter view, seated at a
low wooden workbench, both hands tightening a bamboo peg around a round drum rim.
Poses: A = hands poised above rim, drum upright; B = hands pressed down, head tilted
slightly forward, sleeve fold shifted identically to turnaround.

Style anchor: [shared style anchor above]; identical costume, ink weight and scale in
both poses; warm key from upper left, hard cast shadow on bench.
Framing / output: two separate transparent PNGs, clean alpha edges, no background,
no text, matching canvas size.
Reference sheet to match exactly: assets/characters/damphu-maker/turnaround.png
```

## 4. Establishing plate — `himalayan-workshop-wide.png`

```text
[ASSET CLASS: establishing plate]
Scene / location: Himalayan hillside village workshop at dawn, timber-framed house with
stone base, carved window frames, drying cloth, distant ridge and morning mist.
Composition: extreme wide, eye level, vanishing point left of center; clear staging area
at center-right for the craftsperson; intentional empty negative space in the lower
third for captions.
Layers: distant ridge/sky, village architecture, workshop interior opening, foreground
doorframe beam (separate transparent cutout requested alongside).

Style anchor: [shared style anchor above]; warm dawn coral/gold palette with deep cobalt
shadows, hard-edged light beams through the doorway, atmospheric depth separating
foreground, midground and background; detailed graphic-novel architectural linework;
original setting.
Framing / output: full-frame plate at 16:9 (1920x1080), no text, no letters, no watermark.
```

## 5. Hero prop — `damphu-drum.png` (transparent)

```text
[ASSET CLASS: prop]
Object: round Tamang damphu frame drum, bent koiralo wood rim, taut hide head, exactly
32 small bamboo tension pegs evenly spaced around the circumference, subtle carved
bird motif consistent with documented Tamang craft, ~40 cm diameter.
Style anchor: [shared style anchor above]; same ink weight as character sheets; 2-3 matte
cel values; warm key from upper left, hard-edged cast shadow shape; no glossy sheen.
Framing / output: isolated prop on transparent background, clean alpha edges, front
three-quarter angle, no text, no hands.
Continuity reference: ../../nepali-documentary/assets/references/damphu/ref1_damphu_musicians.jpg
(visual fact reference for proportions/peg placement only — do not trace or copy).
```

## 6. Extreme close-up backdrop + hands — `peg-closeup-a.png` / `-b.png`

```text
[ASSET CLASS: close-up + pose pair]
Subject: extreme close-up of the same craftsperson's weathered hands gripping one bamboo
peg on the drum rim; pose A = peg half-driven, pose B = peg seated taut, hide slightly
dimpled; cuff fabric matches turnaround exactly.

Style anchor: [shared style anchor above]; dramatic golden light beam across the hide,
hard-edged shadow, matte cel fills, controlled ink line, minimal background detail to
keep caption area clean.
Framing / output: two separate transparent PNGs, matching canvas size, no text.
Reference sheet to match exactly: assets/characters/damphu-maker/turnaround.png
```

## Asset manifest expectation

After placing supplied or generated files under `projects/damphu-documentary/assets/`:

```bash
python3 tools/studio.py asset-scan damphu-documentary
```

Each entry is recorded with filename, asset type, character/location association, dimensions, transparency, scenes used and status (`available` / `missing`). Never duplicate an accepted asset.
