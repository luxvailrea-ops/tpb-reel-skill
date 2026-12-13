# Grafik — Graphics & art-direction reference (TPB style)

The look is a **warm, soft 2D storybook cartoon** set in rural/kampung
Indonesia. It reads instantly as friendly, a little nostalgic, and clear enough
to follow on a muted phone screen.

## Palette

- **Warm earthy base:** terracotta brick, mustard/gold wood, cream walls, dirt
  roads, sun-washed greens of rice fields.
- **Sky:** soft pastel blue, often golden-hour warmth near the horizon.
- **Signature brand accent:** **mustard/gold (#E0A32E-ish) on dark brown**, used
  in the title box and handle caption.
- Overall low saturation, soft contrast, gentle gradient lighting. Nothing neon.

## Rendering look

- Flat cel fills with **soft airbrush shadows** and subtle ambient occlusion.
- Gentle rim/golden light to separate characters from background.
- Clean readable shapes; backgrounds detailed but not busy, foreground subject
  clearly lit.
- **No outlines screaming**, no photoreal textures, no anime, no 3D-plastic
  Pixar sheen. Think a polished Indonesian educational-cartoon (Nussa-adjacent)
  warmth.

## Composition (9:16, 1080×1920)

- Subject centered or rule-of-thirds, lots of headroom (title lives in the top
  third of the thumbnail).
- One clear emotional subject per frame; crowds pushed to mid/background.
- Establishing shots for setting (the warung, the sawah, the house), close-ish
  shots for emotional beats (a face, hands, a bowl of rice).

## Image-gen prompt recipe

Build every scene prompt as:

```
[STYLE BLOCK] + [SCENE ACTION] + [CHARACTER SHEET lines for who's in frame] + [FRAMING]
```

**STYLE BLOCK (reuse verbatim every scene):**
> warm 2D storybook cartoon illustration, soft cel shading with gentle airbrush
> shadows, rural Indonesian kampung setting, earthy terracotta and mustard
> palette, pastel blue sky, golden warm light, friendly rounded character
> design, clean readable shapes, cinematic but cozy, vertical 9:16 composition,
> no text, no watermark

**SCENE ACTION:** one sentence from the shotlist, e.g. *"a worried man in a cream
shirt stands alone in the doorway of a rice-storage shed full of grain sacks, a
truck being loaded in the sunlit field behind."*

**CHARACTER SHEET:** paste the exact one-liners from `character.md` for every
named person in the frame (keeps faces/clothes consistent).

**FRAMING:** `medium shot` / `wide establishing shot` / `close-up on face`.

`scripts/art_prompt.py` assembles this for you from `scenes.json`.

> Always include **"no text, no watermark"** in scene art — titles/captions are
> added later in the render step, never baked by the image model.

## Title card & on-frame caption (the TPB box)

The recognizable thumbnail/title treatment:

- **Series label pill** (optional): small rounded white pill, ALL-CAPS brown
  text — e.g. `AGUS & DIMAS · PART 5`.
- **Title**: two lines, bold. Line 1 white with dark outline; Line 2 in a
  **dark-brown rounded box with mustard/gold text** — e.g. `Utang 200 Juta,` /
  `Gabah Ditahan`.
- **Handle caption** under it: `@TumbuhPahamBersama` in white with a dark
  outline. (Swap to the user's own handle for their brand.)
- Font: heavy rounded sans (e.g. Baloo 2 / Fredoka / Nunito ExtraBold).

`scripts/render_reel.py` draws these boxes with ffmpeg `drawtext`/`drawbox`;
`assets/thumbnails/` holds real reference frames to match.

## Animation / motion

TPB frames are near-stills with life added in post:

- **Subtle Ken Burns** (slow 3–6% zoom / slow pan) on each scene image.
- Soft cross-dissolves (~300–500 ms) between scenes, cut harder on the twist.
- Optional light parallax if you split a layer (foreground vs background).
- Captions (burned-in subtitle of the narration) bottom third, white text, dark
  rounded background, one short line at a time, synced to the voice timing.

Keep motion gentle — the calm is the brand.

## Render spec

- Output **1080×1920, H.264, yuv420p, ~30fps**, AAC audio.
- Loudness around −14 LUFS for Shorts.
- Burned captions + title card + handle; mux the narration + music bed.
