---
name: tpb-reel
description: >
  Produce short animated storytelling reels in the style of the Indonesian
  YouTube channel "Tumbuh Paham Bersama" (TPB, @tumbuhpahambersama): warm 2D
  cartoon village stories told by a single calm narrator, built on a
  mystery hook, a slow build, a twist, and a final reflective question.
  Use this skill whenever the user asks for a TPB-style reel / short, an
  "animasi singkat cerita", a moral village story video, or a 9:16 narrated
  explainer in this look. Covers the three pillars: Character, Voice (Suara),
  and Graphics (Grafik), plus the story formula and the render pipeline.
license: For the user's own content. Reproduces a *style*, not the channel's assets.
---

# TPB Reel — Tumbuh Paham Bersama style render skill

A reusable production pipeline that turns one idea into a finished vertical
short in the TPB look and feel. TPB's tagline is the north star of every
output:

> **"Supaya kamu bukan cuma tahu, tapi juga paham."**
> (So you don't just *know* — you *understand*.)

Everything below exists to serve that: an ordinary situation, an anomaly that
makes you lean in, a human reason underneath, and a question that lands the
lesson without preaching.

## When to use this

- "Bikinin reel ala Tumbuh Paham Bersama / TPB"
- "Animasi cerita singkat 9:16 tentang [topik], ada twist-nya"
- "Cerita desa yang ada pelajarannya, gaya kartun hangat"
- A recurring-character episode (TPB runs series like **Agus & Dimas**)

## The three pillars (read these before producing)

Load the matching reference file for the pillar you are working on. Do not
improvise the look or voice from memory — the references hold the exact knobs.

| Pillar | File | What it governs |
|---|---|---|
| **Karakter** (Character) | `references/character.md` | Who the people are, how they're drawn, the cast archetypes, consistency sheets |
| **Suara** (Voice) | `references/voice.md` | The narrator, language, pacing, TTS settings, how dialogue is handled |
| **Grafik** (Graphics) | `references/graphics.md` | Art direction, palette, composition, the image-gen prompt recipe, the animation/render pipeline |
| Story formula | `references/story-structure.md` | Hook → build → turn → twist → reflective question; title + thumbnail rules |

## Pipeline at a glance

```
1. STORY     write the script (Indonesian) using references/story-structure.md
             → output: script.md  (hook, beats, twist, closing question)
2. SHOTLIST  break the script into 8–16 scenes, one image + one narration line each
             → output: scenes.json
3. CHARACTER lock a character sheet so faces/clothes stay identical across scenes
             → references/character.md  (feed the sheet into every image prompt)
4. GRAPHICS  generate each scene image, 9:16, TPB art style
             → scripts/art_prompt.py builds the prompt; render with your image model
5. VOICE     narrate the script with a calm Indonesian voice
             → scripts/make_voice.sh (ElevenLabs example) → voiceover.mp3 + timing
6. RENDER    animate stills (subtle Ken Burns), add captions, title card, handle watermark, mux audio
             → scripts/render_reel.py → final 1080x1920 mp4
7. PACKAGE   title (ALL-CAPS teaser word + hook), thumbnail with the TPB caption box
             → references/story-structure.md §Title & thumbnail
```

## Hard style rules (never break these)

1. **Aspect ratio 9:16, 1080×1920.** TPB is Shorts-first.
2. **One narrator, Indonesian, calm.** No hype voice, no English VO. See voice.md.
3. **Warm storybook 2D cartoon**, soft gradient shading, Indonesian rural/kampung
   setting. Never photoreal, never anime, never flat-corporate-vector.
4. **Twist + reflective closing question.** Every reel ends on "Menurutmu…?"
   or an equivalent open question. No moralizing paragraph.
5. **Length 60–165s.** Tight. Cut anything that isn't hook, build, or payoff.
6. **Handle watermark** `@TumbuhPahamBersama` style caption box on the thumbnail
   and a small on-frame handle. (If producing for the user's own brand, swap the
   handle — do not pass work off as the real channel's.)

## Dependencies

- `ffmpeg` (render + mux). Required.
- An image generation model for the scene art (prompt recipe in graphics.md).
- A TTS provider for the narrator. ElevenLabs multilingual works well for
  Indonesian; make_voice.sh has a ready curl. Gladia etc. are STT, not TTS.
- `python3` for the helper scripts.

See `references/` for the full detail of each pillar and `scripts/` for the
runnable helpers.
