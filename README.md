# TPB Reel — Tumbuh Paham Bersama style render skill

A reusable production skill for making short animated storytelling reels in the
style of the Indonesian YouTube channel **Tumbuh Paham Bersama** (TPB,
[@tumbuhpahambersama](https://www.youtube.com/@tumbuhpahambersama)): warm 2D
cartoon village stories, one calm narrator, a mystery hook, a quiet twist, and a
final reflective question.

> **"Supaya kamu bukan cuma tahu, tapi juga paham."**

It is organized around the three pillars the style rests on — **Karakter**
(character), **Suara** (voice), and **Grafik** (graphics) — plus the story
formula and a runnable render pipeline.

## Layout

```
skills/SKILL.md                 main skill: when to use, pipeline, hard rules
references/
  character.md                  who the people are + how to keep them consistent
  voice.md                      narrator, language, pacing, TTS settings
  graphics.md                   art direction, palette, image-gen prompt recipe, motion
  story-structure.md            the 5-beat formula, shotlist, title & thumbnail rules
scripts/
  art_prompt.py                 scenes.json -> image-gen prompts (consistent characters)
  make_voice.sh                 narrate lines with a calm Indonesian voice (ElevenLabs)
  render_reel.py                stills + voice -> 1080x1920 mp4 (Ken Burns, captions, mux)
  make_thumbnail.py             draw the TPB caption box over a key frame
  character_sheet_template.md   fill-in template for consistent faces/wardrobe
examples/
  scenes.nasi-padang.json       worked shotlist from a real TPB story
assets/thumbnails/              reference frames (style targets)
references/*.srt                reference narration transcripts (style targets)
```

## Quick start

```bash
# 1. write script -> shotlist (see references/story-structure.md), e.g. examples/scenes.nasi-padang.json
# 2. build image prompts (keeps characters consistent)
python3 scripts/art_prompt.py examples/scenes.nasi-padang.json --out prompts.txt
#    -> generate each scene image with your image model, save as img/scene_01.png ...
# 3. narrate (one audio file per line + timings)
python3 - <<'PY'
import json;d=json.load(open("examples/scenes.nasi-padang.json"))
open("lines.txt","w").write("\n".join(s["narration"] for s in d["scenes"]))
PY
ELEVENLABS_API_KEY=... VOICE_ID=... bash scripts/make_voice.sh lines.txt voice/
# 4. render
python3 scripts/render_reel.py --scenes examples/scenes.nasi-padang.json \
    --images img/ --voice voice/ --out final.mp4 --music bed.mp3
# 5. thumbnail
python3 scripts/make_thumbnail.py img/scene_01.png thumb.jpg \
    --line1 "Rahasia" --line2 "Nasi Padang" --handle "@YourHandle"
```

## Requirements

- `ffmpeg` (render + mux), `python3`, `pillow` (thumbnail)
- an image-generation model for the scene art
- a TTS provider for the narrator (ElevenLabs multilingual works for Indonesian)

## Note on originality

This skill reproduces a **style and method**, not the channel's own artwork,
voice, or scripts. The reference transcripts and thumbnails are included only as
style targets. If you publish, use **your own handle** and your own stories —
don't pass work off as the real channel's.
