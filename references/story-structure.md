# Story structure — the TPB formula

Every TPB reel is the same shape underneath. Follow it and the output *feels*
like the channel even with a brand-new topic.

## The five beats

1. **Hook / anomaly (0–8s).** State an ordinary scene and an oddity that doesn't
   add up. Often two things that *should* be equal but aren't.
   > "Dua warung padang, satu resep. Satu laris, satu sepi. Apa yang salah?"
   > "Tiga kali Lastri mencoba kebaya pengantinnya, tiga kali calon suaminya mundur."

2. **False explanations (8–25s).** Give the gossip / superstition / obvious
   guess — and let it fail. "Kata orang, pakai penglaris." The striving
   character tries the obvious fixes; they don't work.

3. **The build (25–75s).** The character chases the mystery. Small concrete
   actions, rising cost, growing confusion. Plant the clue in plain sight (a
   dusty wooden scoop; a repeated sentence "saya yang belum siap").

4. **The twist (75–110s).** The real, human reason is revealed — usually quiet,
   kind, and about love, sacrifice, or dignity, not trickery.
   > The extra rice wasn't a charm — it was how Amak fed a labourer's children.
   > The grooms didn't flee — a lonely mother begged them to, so she wouldn't be
   > left alone.

5. **Reflection (110–150s).** Land the lesson as an **open question to the
   viewer**, never a lecture.
   > "Menurutmu, inikah rahasia nasi bungkus padang yang selalu lebih banyak?"
   > "Menurutmu ibunya pantas dimaafkan?"

## Principles

- **Show, don't moralize.** The audience should *arrive* at the lesson.
- **The overlooked person holds the truth** (a kuli, an elder, a quiet mother).
- **Clue is visible from the start**, re-read at the twist so it clicks.
- **Empathy over villainy.** Even the "wrong" act has a human reason.
- Length: aim **340–380 words** of narration for a ~2.5 min reel; fewer for a
  60–90s short.

## Shotlist (scenes.json)

Break the finished script into 8–16 scenes. One narration line → one image →
one caption. Suggested schema:

```json
{
  "title": "Rahasia Nasi Padang",
  "series": "",            // e.g. "Agus & Dimas · Part 5", or ""
  "handle": "@YourHandle",
  "scenes": [
    {
      "id": 1,
      "narration": "Dua warung padang, satu resep. Satu laris, satu sepi. Apa yang salah?",
      "action": "two side-by-side Padang food stalls at dawn, one with a queue, one empty",
      "framing": "wide establishing shot",
      "characters": []
    }
  ]
}
```

`scripts/art_prompt.py` turns each scene into an image prompt; `render_reel.py`
pairs the generated image with its narration audio + caption.

## Title & thumbnail rules

- **Title** = a curiosity teaser. Common pattern: an ALL-CAPS flag word
  (`ANEH!`, `MENCURIGAKAN!`, `MISTERIUS!`, `NYESEK!`) + the hook, ending with a
  question or an unresolved tension.
  > "ANEH! Rahasia Nasi Padang yang Laris: Kakak-Adik Tukar Warung, Antreannya Ikut Pindah"
- **Thumbnail** = the key scene image + the TPB caption box (see
  `graphics.md` §Title card): optional series pill, two-line bold title (white
  line + mustard-on-brown box), handle underneath.
- Add `#Shorts` to the title.
- Keep the title honest to the twist — curiosity, not clickbait lies.

## Series continuity

For an episodic arc (Agus & Dimas), keep: the two leads' designs identical, a
consistent "· Part N" pill, and a recap-free cold open that still works
standalone. End each part on a hook into the next where possible.
