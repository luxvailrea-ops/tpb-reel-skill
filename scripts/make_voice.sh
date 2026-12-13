#!/usr/bin/env bash
# make_voice.sh — narrate TPB lines with a calm Indonesian voice (ElevenLabs).
#
# Synthesizes ONE audio file per narration line so render_reel.py can align
# each line to its scene and measure durations. Produces lines/line_NN.mp3 and
# a timing.json with each line's duration (seconds).
#
# Requires: ELEVENLABS_API_KEY, curl, ffprobe (ffmpeg), jq, python3.
# Voice: pick a mature/warm neutral voice id; model eleven_multilingual_v2.
#
# Usage:
#   ELEVENLABS_API_KEY=... VOICE_ID=... ./make_voice.sh lines.txt out_dir
#   (lines.txt: one narration line per row, in order)
set -euo pipefail

LINES_FILE="${1:?usage: make_voice.sh lines.txt out_dir}"
OUT="${2:?usage: make_voice.sh lines.txt out_dir}"
VOICE_ID="${VOICE_ID:?set VOICE_ID to a warm mature voice}"
MODEL="${MODEL:-eleven_multilingual_v2}"
: "${ELEVENLABS_API_KEY:?set ELEVENLABS_API_KEY}"

mkdir -p "$OUT/lines"
i=0
: > "$OUT/durations.tsv"
while IFS= read -r line || [ -n "$line" ]; do
  [ -z "${line// }" ] && continue
  i=$((i+1))
  f="$OUT/lines/line_$(printf '%02d' "$i").mp3"
  # TPB delivery: steady, low style, a touch slow. Tune to taste.
  curl -sf -X POST \
    "https://api.elevenlabs.io/v1/text-to-speech/${VOICE_ID}" \
    -H "xi-api-key: ${ELEVENLABS_API_KEY}" \
    -H "Content-Type: application/json" \
    -d "$(python3 -c 'import json,sys;print(json.dumps({
      "text": sys.argv[1],
      "model_id": sys.argv[2],
      "voice_settings": {"stability":0.5,"similarity_boost":0.75,"style":0.15,"use_speaker_boost":True,"speed":0.95}
    }))' "$line" "$MODEL")" \
    -o "$f"
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  printf '%s\t%s\t%s\n' "$i" "$dur" "$line" >> "$OUT/durations.tsv"
  echo "line $i  ${dur}s  $f" >&2
done < "$LINES_FILE"

# concat all lines into one voiceover.mp3 with small gaps between lines
python3 - "$OUT" <<'PY'
import os,sys,subprocess
out=sys.argv[1]; d=os.path.join(out,"lines")
files=sorted(f for f in os.listdir(d) if f.endswith(".mp3"))
# 0.35s silence between lines; longer gaps can be inserted manually before the twist
sil=os.path.join(out,"sil.mp3")
subprocess.run(["ffmpeg","-y","-f","lavfi","-i","anullsrc=r=44100:cl=mono","-t","0.35",sil],check=True,capture_output=True)
lst=os.path.join(out,"concat.txt")
with open(lst,"w") as w:
    for i,f in enumerate(files):
        w.write(f"file '{os.path.join(d,f)}'\n")
        if i!=len(files)-1: w.write(f"file '{sil}'\n")
subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c","copy",os.path.join(out,"voiceover.mp3")],check=True,capture_output=True)
print("wrote",os.path.join(out,"voiceover.mp3"))
PY
echo "done: $OUT/voiceover.mp3 + per-line in $OUT/lines + durations.tsv" >&2
