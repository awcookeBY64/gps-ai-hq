# Mode A - Continuous Audio, Descript Project Available

**This is the gold-standard path.** Fully validated end-to-end on the GPS-AI
EC2 module (June 2026). Follow this sequence in order.

## Why this mode is tricky

Natural pauses inside continuous TTS narration (inserted for pacing, e.g.
". . " markers in the script) are often the SAME length as, or longer than,
the gap you're trying to detect between slides. **Silence duration alone
cannot distinguish "end of slide" pauses from "dramatic mid-sentence" pauses.**
Don't try. Use the transcript instead.

## Step-by-step

### 1. Get the script structure
Read the source Word doc / script. Identify slide boundaries - look for
explicit markers (e.g. `--- SLIDE 1 ---`) or clear paragraph/heading breaks.
Extract each slide's narration text. Count slides; cross-check against the
slide deck's actual slide count.

### 2. Find the matching Descript project
Use `Descript:search_drive` with keywords from the module or video title
(it matches names and spoken words). Andrew has standing Descript use for
exactly this purpose, so call the Descript tools directly. Confirm the
match via `Descript:get_project` - the composition duration should be
within ~0.1s of the actual audio file's duration (check with `ffprobe`).

### 3. Export the transcript with timestamps
```
Descript:export_transcript(
  project_id=..., composition_id=..., format="srt", include_markers=true
)
```
This gives you cue-level timestamps aligned to the actual TTS audio - far
more precise than guessing from raw silence detection alone.

### 4. Locate approximate boundary windows
For each slide transition, find the timestamp where the previous slide's
last cue ends and the next slide's first cue begins, using the script text
to identify which cue is which. This gives a narrow window (typically well
under 1 second) where the true cut point must fall.

### 5. Precision cut-point detection within each window
Run `ffmpeg -af silencedetect=noise=-35dB:d=0.1 -f null -` across the WHOLE
audio file once (cheap, one pass), collecting every silence interval. Then,
for each expected boundary window from step 4, find the silence interval
that overlaps or is nearest to it. The cut point is the midpoint of that
silence interval. This guarantees every cut lands in real silence, not
mid-word - verified against 7 boundaries in the validated build, all found
within expected windows with clean midpoint cuts.

If a boundary window doesn't confidently match any detected silence
(threshold: mismatch > ~1s), stop and flag it rather than guessing.

### 6. Compute the timeline
Use `scripts/compute_timeline.py` (or replicate its logic) with:
- the audio duration
- the list of cut points from step 5
- lead-in and gap: the house timing (2.5 s and 2.0 s) unless Andrew set
  other values for this project

This produces, per slide: original-audio segment bounds, new-timeline audio
bounds (after gap insertion), and slide-visible windows (switch 1 s into the gap
by default; last slide holds to the end
unless told otherwise).

### 7. Build the reassembled audio
Extract each segment precisely (`ffmpeg -ss START -t DUR -c:a pcm_s16le`),
generate silence clips (`ffmpeg -f lavfi -i anullsrc=r=44100:cl=mono -t DUR`),
concatenate in order (lead-in, seg1, gap, seg2, gap, ..., segN) via the
concat demuxer.

### 8. Build the video segments
One slide image per segment, held for its computed visible-window duration.
See `technical-notes.md` for the exact ffmpeg command and why each slide
must be its own ffmpeg call (timeout avoidance).

### 9. Captions
Use the SAME raw SRT export from step 3 as the source text. Clean it and
remap its timestamps into the new (gap-inserted) timeline using
`scripts/build_captions.py` - do not hand-roll this parsing again, it has
edge cases (cues containing internal blank lines will break naive
blank-line-delimited parsing; the script handles this via header-anchored
regex matching instead).

### 10. Logo + mux + QA
Follow the shared Branding and QA steps in the main SKILL.md.

## Known glitches to check for in captions
- Speaker-label prefixes leaking into cue text (e.g. "Andrew 2026: ...")
- Acronym-expansion substitutions colliding with the next word with no space
  (e.g. "Appetiterow" where the TTS read an acronym as a full phrase)
- Spaced-out acronyms from phonetic TTS rendering (e.g. "G AICD" instead of
  "GAICD")

These are pattern examples from one build, not an exhaustive list - always
read through the cleaned SRT once before delivering.
