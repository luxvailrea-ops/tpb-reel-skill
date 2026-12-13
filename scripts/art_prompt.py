#!/usr/bin/env python3
"""
art_prompt.py — build TPB-style image-generation prompts from a shotlist.

Usage:
    python3 art_prompt.py scenes.json [--chars characters.json] [--out prompts.txt]

scenes.json schema: see references/story-structure.md.
characters.json (optional): { "ILHAM": "man ~35, warm brown skin, ...", ... }
Each scene may list "characters": ["ILHAM", "AMAK"] whose sheet lines get
appended verbatim to keep faces/clothes consistent across scenes.

The STYLE BLOCK is fixed (references/graphics.md). "no text, no watermark" is
always appended — titles/captions are added later in render_reel.py.
"""
import argparse
import json
import sys

STYLE_BLOCK = (
    "warm 2D storybook cartoon illustration, soft cel shading with gentle "
    "airbrush shadows, rural Indonesian kampung setting, earthy terracotta and "
    "mustard palette, pastel blue sky, golden warm light, friendly rounded "
    "character design, clean readable shapes, cinematic but cozy, "
    "vertical 9:16 composition"
)
NEGATIVE = "no text, no watermark, not photorealistic, not anime, no 3D plastic sheen"


def build_prompt(scene, chars):
    parts = [STYLE_BLOCK, scene["action"].strip().rstrip(".") + "."]
    for name in scene.get("characters", []):
        sheet = chars.get(name)
        if sheet:
            parts.append(f"{name}: {sheet.rstrip('.')}.")
    framing = scene.get("framing")
    if framing:
        parts.append(framing + ".")
    parts.append(NEGATIVE + ".")
    return " ".join(parts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scenes")
    ap.add_argument("--chars")
    ap.add_argument("--out")
    a = ap.parse_args()

    data = json.load(open(a.scenes, encoding="utf-8"))
    chars = json.load(open(a.chars, encoding="utf-8")) if a.chars else {}
    # characters can also be inlined in scenes.json under "character_sheets"
    chars = {**data.get("character_sheets", {}), **chars}

    lines = []
    for s in data["scenes"]:
        p = build_prompt(s, chars)
        lines.append(f"# scene {s['id']}  (9:16, 1080x1920)\n{p}\n")

    out = "\n".join(lines)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(out)
        print(f"wrote {len(data['scenes'])} prompts -> {a.out}", file=sys.stderr)
    else:
        print(out)


if __name__ == "__main__":
    main()
