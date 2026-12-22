# Mode C - Continuous Audio, No Descript Project Available

**This is the lowest-confidence mode.** Without a Descript project there's no
word/cue-level transcript to align against, and this skill has no
speech-to-text capability of its own (no audio-transcription tool, no model
access for it). Be upfront with the person that slide-boundary timing in
this mode is an *estimate*, not a measurement, and will likely need manual
nudging after review - don't present it with false confidence.

## When you land here
- Continuous single audio file
- `Descript:search_drive` turns up nothing matching, OR Andrew confirms
  there's no Descript project for this audio
- No per-slide script markers with independently known timing

## Step-by-step

### 1. Get the script text, segmented by slide
Same as Mode A step 1 - find slide markers or paragraph breaks, extract each
slide's narration text, count words per slide.

### 2. Get total audio duration
`ffprobe -show_entries format=duration`.

### 3. Estimate slide boundaries proportionally
Distribute total duration across slides in proportion to each slide's word
count (not equal time-per-slide - a 200-word slide should get roughly twice
the screen time of a 100-word slide, assuming roughly constant speaking
pace, which is a reasonable assumption for TTS-generated narration
specifically, less so for human-recorded narration with variable pacing).

If natural pauses ARE detectable via `silencedetect` near the estimated
boundary points, use them to nudge the estimated cut point to the nearest
plausible silence - this improves on pure proportional guessing without
requiring transcript alignment. But flag remaining uncertainty either way.

### 4. Decide on gaps
Use the house timing unless Andrew set other values. Note to Andrew that because cut points are estimated, the gap insertion
will be less precise than Mode A's - there's a real chance a manufactured
gap lands slightly before or after the actual narration boundary.

### 5. Build the timeline, audio, video
Same mechanics as Mode A steps 6-8, using the estimated cut points from
step 3.

### 6. Captions
No transcript exists to clean and remap. Build the SRT directly from the
script text: distribute each slide's text across its estimated visible
window, splitting into caption-length chunks (roughly 6-10 words or 1-2
sentences per cue) using the same word-count-proportional timing logic as
step 3, applied within each slide's window.

### 7. Strongly recommend a review pass
Tell the person this build is timing-estimated, not transcript-verified, and
that they should watch the whole thing (not just spot-check transitions)
before treating it as final. Offer to nudge specific cut points if they spot
a slide switching too early/late relative to what's being said.

### 8. Logo + mux + QA
Same as Mode A, but the transition spot-checks matter even more here since
you can't rely on the timeline math being exact.
