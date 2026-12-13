# Suara — Voice & narration reference (TPB style)

One calm narrator carries the whole reel. The voice is the channel's signature:
it treats the viewer as someone it respects, never shouts, and lets silence do
work.

## Language & register

- **Bahasa Indonesia**, everyday but clean. Regional flavour is welcome in
  dialogue and names (e.g. Minang terms like *Amak*, *Uda* in a Padang story),
  but the narration stays standard Indonesian.
- **Present tense, third person.** The narrator reports events as they happen:
  *"Malam-malam, Ilham meracik sambal baru."*
- **No English.** No hype words, no "subscribe", no influencer cadence.

## Sentence style (copy this rhythm)

Short. Clipped. Declarative. Fragments for punch.

> Dua warung padang, satu resep. Satu laris, satu sepi. Apa yang salah?
> …
> Uangnya habis! Catatan utang berasnya malah bertambah!
> …
> Ragu! Lalu pindah ke sebelah. Utang belum lunas.

Rules:
- Average 4–10 words per sentence. Break long thoughts into two.
- Use one-word/short exclamations at turning points: *"Uangnya habis!"*, *"Ragu!"*
- Ask the viewer small questions mid-story to keep them leaning in:
  *"Bukan tempatnya, bukan masakannya. Lalu apa?"*
- **End on a reflective question**: *"Menurutmu, inikah rahasia…?"* /
  *"Menurutmu ibunya pantas dimaafkan?"*

## Delivery / TTS settings

Aim for an unhurried, warm, slightly low storyteller.

- **Pace:** slow–medium. Leave real pauses at line breaks and before the twist.
- **Tone:** calm, kind, a little melancholic. Never breathless.
- **Emphasis:** lift only on the exclamation fragments and the final question.

ElevenLabs (multilingual v2) starting point — tune per voice:

| Setting | Value | Why |
|---|---|---|
| stability | 0.45–0.55 | steady but not robotic |
| similarity_boost | 0.75 | keep the chosen voice's character |
| style | 0.0–0.25 | TPB is understated, low style exaggeration |
| speed | ~0.92–0.97 | slightly slower than default |
| model | `eleven_multilingual_v2` | Indonesian support |

Pick a **mature male or warm neutral** voice. Avoid young, bright, or "ad-read"
voices.

## Dialogue inside the story

Characters occasionally speak one short line, quoted by the narrator or voiced
with a light shift (not a full cast):

> *"Saya yang belum siap."*  
> *"Jangan bawa dia, nak! Bilang saja kamu yang belum siap."*

Keep dialogue to a few words, emotionally loaded, usually the line that seeds or
reveals the twist. If using a single TTS voice, render dialogue in the same
voice with a brief pause before/after; optionally a second voice for the key
line only.

## Pauses & timing

Insert explicit pauses so the render breathes:
- short pause (~300 ms) at every sentence break,
- longer pause (~600–800 ms) right before the twist and before the closing
  question.

`make_voice.sh` shows how to add SSML-style breaks / per-line synthesis so the
render script can align each line to its scene.

## Music & sound

- Soft, low ambient/piano bed, well under the voice (−18 to −24 dB).
- Light room/village ambience is fine. No stingers, no meme SFX.
- Silence before the twist is a feature — don't fill it.
