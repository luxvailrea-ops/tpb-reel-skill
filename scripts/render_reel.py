#!/usr/bin/env python3
r"""
render_reel.py — assemble a TPB-style 9:16 reel from scene images + voice.

Takes the generated scene images (one per scene, in order), the per-line
narration audio (from make_voice.sh), and the shotlist, and produces a
1080x1920 H.264 mp4 with:
  - subtle Ken Burns on each still, held for its narration line's duration
  - cross-dissolves between scenes
  - burned-in captions (the narration line) in the bottom third
  - an optional title card / handle caption in the TPB box style
  - the narration (+ optional music bed) muxed in

This is a reference pipeline — tune timings/fonts to taste. Requires ffmpeg.

Usage:
  python3 render_reel.py \
      --scenes scenes.json \
      --images img_dir \        # img_dir/scene_01.png ...
      --voice  voice_dir \      # voice_dir/lines/line_01.mp3 + durations.tsv
      --out    final.mp4 \
      [--music bed.mp3] [--font /path/Fredoka-Bold.ttf]
"""
import argparse, json, os, subprocess, tempfile

W, H, FPS = 1080, 1920, 30
ZOOM = 0.06  # 6% Ken Burns


def dur_for(voice_dir, idx, fallback=4.0):
    tsv = os.path.join(voice_dir, "durations.tsv")
    if os.path.exists(tsv):
        for row in open(tsv, encoding="utf-8"):
            p = row.rstrip("\n").split("\t")
            if len(p) >= 2 and p[0] == str(idx):
                return float(p[1]) + 0.35  # + inter-line gap
    return fallback


def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\u2019")


def make_clip(img, seconds, caption, font, tmp, idx):
    out = os.path.join(tmp, f"clip_{idx:02d}.mp4")
    frames = max(1, int(seconds * FPS))
    # scale/pad to 9:16, slow zoom (Ken Burns), burn caption bottom third
    zoom = f"zoompan=z='min(zoom+{ZOOM/frames:.6f},{1+ZOOM})':d={frames}:s={W}x{H}:fps={FPS}"
    vf = (
        f"scale={W}:-2,crop={W}:{H}:'(iw-{W})/2':'(ih-{H})/2',{zoom}"
    )
    if caption:
        draw = (
            f"drawtext=fontfile='{font}':text='{esc(caption)}':"
            f"fontcolor=white:fontsize=46:line_spacing=8:"
            f"box=1:boxcolor=0x241a10cc:boxborderw=28:"
            f"x=(w-text_w)/2:y=h-h/4:borderw=2:bordercolor=black"
        )
        vf += "," + draw
    subprocess.run(
        ["ffmpeg", "-y", "-loop", "1", "-i", img, "-t", f"{seconds}",
         "-vf", vf, "-r", str(FPS), "-pix_fmt", "yuv420p",
         "-c:v", "libx264", "-preset", "medium", out],
        check=True, capture_output=True,
    )
    return out


def xfade_concat(clips, tmp):
    """Concatenate clips with 0.4s crossfades."""
    if len(clips) == 1:
        return clips[0]
    cur = clips[0]
    off = 0.0
    fade = 0.4
    for i, nxt in enumerate(clips[1:], 1):
        out = os.path.join(tmp, f"xf_{i:02d}.mp4")
        d0 = probe_dur(cur)
        off = d0 - fade
        subprocess.run(
            ["ffmpeg", "-y", "-i", cur, "-i", nxt,
             "-filter_complex",
             f"[0][1]xfade=transition=fade:duration={fade}:offset={off:.3f},format=yuv420p",
             "-c:v", "libx264", "-preset", "medium", out],
            check=True, capture_output=True,
        )
        cur = out
    return cur


def probe_dur(f):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0", f],
                       check=True, capture_output=True, text=True)
    return float(o.stdout.strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scenes", required=True)
    ap.add_argument("--images", required=True)
    ap.add_argument("--voice", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--music")
    ap.add_argument("--font", default="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    a = ap.parse_args()

    data = json.load(open(a.scenes, encoding="utf-8"))
    scenes = data["scenes"]
    tmp = tempfile.mkdtemp(prefix="tpb_")

    clips = []
    for s in scenes:
        idx = s["id"]
        img = os.path.join(a.images, f"scene_{idx:02d}.png")
        if not os.path.exists(img):
            img = os.path.join(a.images, f"scene_{idx:02d}.jpg")
        seconds = dur_for(a.voice, idx)
        clips.append(make_clip(img, seconds, s.get("narration", ""), a.font, tmp, idx))

    video = xfade_concat(clips, tmp)

    voice = os.path.join(a.voice, "voiceover.mp3")
    # mux: voice (+ optional music bed ducked under the voice)
    if a.music and os.path.exists(a.music):
        subprocess.run(
            ["ffmpeg", "-y", "-i", video, "-i", voice, "-i", a.music,
             "-filter_complex",
             "[2:a]volume=0.18[bed];[1:a][bed]amix=inputs=2:duration=first:dropout_transition=0[a]",
             "-map", "0:v", "-map", "[a]",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", a.out],
            check=True, capture_output=True,
        )
    else:
        subprocess.run(
            ["ffmpeg", "-y", "-i", video, "-i", voice,
             "-map", "0:v", "-map", "1:a",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", a.out],
            check=True, capture_output=True,
        )
    print("wrote", a.out)


if __name__ == "__main__":
    main()
