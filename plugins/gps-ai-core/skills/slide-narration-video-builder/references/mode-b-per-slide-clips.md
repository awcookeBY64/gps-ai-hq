# Mode B - Per-Slide Audio Clips

Simpler than Mode A: each slide has its own dedicated audio file, so its
duration IS the slide's audio duration - no cut-point detection or
transcript alignment needed to figure out where one slide's narration ends
and the next begins. That problem doesn't exist in this mode.

## What's still needed from the person

Cutting isn't required. Use the house timing (2.5 s lead-in, 2.0 s gap,
switch 1.0 s into the gap) for a consistent pause between slides, unless
Andrew asks for clips back to back or other values. When the clips come
from `gps-ai-report-video-pipeline`, it has already set the timing and
branding; use them as given.

## Step-by-step

### 1. Confirm clip-to-slide mapping
Get the ordered list of audio clips and confirm (don't assume) which clip
maps to which slide - ask if filenames don't make it obvious.

### 2. Get each clip's duration
`ffprobe -show_entries format=duration` per clip.

### 3. Compute the timeline
Same shape as Mode A's `timeline.json`, but segment durations come directly
from clip durations rather than detected cut points. Unless Andrew asked for clips back
to back, use `scripts/compute_timeline.py` the same way - it doesn't care whether
segment durations came from cutting or from native clip length, only that
you supply per-segment durations, lead-in, and gap.

### 4. Build audio track
Concatenate: [lead-in silence] + clip1 + [gap] + clip2 + [gap] + ... + clipN
(or back to back with no gap, if Andrew asked for that).

### 5. Build video segments
Same as Mode A step 8 - one ffmpeg call per slide, held for its window
duration.

### 6. Captions
If each clip has its own Descript project, you can still export a per-clip
transcript (Mode A steps 2-3, repeated per clip) for accurate captions -
much simpler since there's no cross-clip alignment problem, just clean each
clip's transcript and offset its timestamps by that segment's new-timeline
start time.

If there's no Descript project for the clips at all, fall back to the
proportional word-count approach described in Mode C, but applied per-clip
(distribute the clip's own script text across its own known duration) -
this is actually more reliable than Mode C's whole-video version, since each
clip's duration is exact, not estimated.

### 7. Logo + mux + QA
Same as Mode A.
