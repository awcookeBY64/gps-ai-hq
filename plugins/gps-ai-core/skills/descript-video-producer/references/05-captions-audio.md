# Captions and audio (Mode 6)

**Quality bar:** captions are accurate and on-brand; audio passes a listen-through on both speakers and headphones.

## Captions

- Generate captions in Descript, then read them in the transcript view and fix errors before export: names, acronyms (GAICD, ISO/IEC 42001), and GPS-AI terms spelt exactly.
- Style: the style system's body font, white text on a navy bar, lower centre.
- Platform rules:
  - LinkedIn: always on, because most people watch with the sound off.
  - YouTube: accuracy matters for search, so check every line.
  - Client delivery: clean and minimal.

## Music

- Subtle, instrumental, professional, ducked under speech.
- Use Descript's built-in licensed library only; never import unlicensed music.
- Levels: speech at about -12 to -6 dBFS; music at about -24 to -18 dBFS under speech.

## AI voice

- Descript calls voice clones AI speakers (its former name for this was Overdub). With Andrew's clone set up, Regenerate can re-say a corrected word or line in his voice.
- Use it for small fixes only (an updated statistic, a mispronounced name), never to replace a whole section; re-record those.
- Two exceptions, each run by its own skill:
  - a whole article or report narrated through `gps-ai-podcast-producer` (Mode 4), which carries a spoken and written AI disclosure (Andrew, 22 Nov 2026);
  - a framework kit's narrated video, voiced from its approved script through `slide-narration-video-builder` ("Script only" route). It carries no disclosure inside the video; the AI & Business Growth Hub members' area carries a short note that some videos may be narrated with an AI version of Andrew's voice (Andrew, 27 Nov 2026).
- If his clone isn't set up yet, say so and suggest re-recording the line instead.

**With the connector:** ask `prompt_project_agent` to add captions or fix audio, naming the composition; summarise what changed. Ask first before regenerating many lines (credits).

**Output:** captions and audio done, with a short checklist of what was checked.

**Next:** Mode 7 (repurpose) or Mode 8 (publish).
