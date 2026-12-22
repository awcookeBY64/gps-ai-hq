# Technical Notes

Contents: Environment check; timeline.json schema; ffmpeg command templates;
Critical: avoid tool timeouts; Logo choice and construction; Logo placement
safe-zone check; Spot-check before delivering.

## Environment check (do this first, once per session)
```bash
which ffmpeg soffice pdftoppm
```
LibreOffice/pdftoppm are only relevant if you ever need to fall back to
PPTX rendering - which per standing instruction you should avoid by asking
for PNGs instead. Confirm ffmpeg is present; if any tool is missing, tell
the person you need network/tooling access rather than silently failing.

## timeline.json schema

Produced by `scripts/compute_timeline.py`. All times in seconds, floats.

```json
{
  "audio_duration": 300.329796,
  "lead_in": 2.5,
  "gap": 2.0,
  "cut_points": [31.176, 68.467, ...],
  "segments": [[0.0, 31.176], [31.176, 68.467], ...],
  "new_bounds": [[2.5, 33.676], [35.676, 72.967], ...],
  "slide_windows": [[0.0, 34.676], [34.676, 73.967], ...],
  "total_new_duration": 316.830
}
```
- `segments`: original-audio (start, end) per slide
- `new_bounds`: reassembled-audio (start, end) per slide, after gap insertion
- `slide_windows`: on-screen visible (start, end) per slide - switches
  1s into the gap after the previous slide's audio ends (house timing, or
  the values Andrew set for the project); last slide holds to
  `total_new_duration` unless told otherwise

## ffmpeg command templates

**Render one slide segment (static image, held for a duration):**
```bash
ffmpeg -y -loop 1 -i "slide.png" -t DURATION \
  -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30" \
  -pix_fmt yuv420p -c:v libx264 -preset ultrafast -tune stillimage -crf 18 \
  slideN.mp4
```
If slide images are already the exact target aspect ratio (e.g. 1280x720
for a 16:9 canvas), scale+pad is still safe to include - it becomes a
no-op pad, clean upscale, no distortion. Confirm image dimensions with PIL
before assuming this.

**Extract an audio segment precisely:**
```bash
ffmpeg -y -i "source.mp3" -ss START -t DUR -ar 44100 -ac 1 -c:a pcm_s16le seg.wav
```

**Generate a silence clip:**
```bash
ffmpeg -y -f lavfi -i anullsrc=r=44100:cl=mono -t DURATION -c:a pcm_s16le sil.wav
```

**Concatenate (audio or video) via concat demuxer:**
```bash
# build a list file first, one "file '/abs/path'" per line, then:
ffmpeg -y -f concat -safe 0 -i list.txt -c copy output.mp4
```

**Overlay the logo onto ONE slide segment** (use that slide's own logo PNG):
```bash
ffmpeg -y -i slideN.mp4 -i logo_standard.png \
  -filter_complex "[0:v][1:v]overlay=x=X:y=Y:format=auto" \
  -c:v libx264 -preset ultrafast -tune stillimage -crf 18 -pix_fmt yuv420p \
  slideN_logo.mp4
```

**Final mux (video + reassembled audio):**
```bash
ffmpeg -y -i silent_video.mp4 -i final_audio.wav \
  -c:v copy -c:a aac -b:a 192k -shortest draft_output.mp4
```

## Critical: avoid tool timeouts

Confirmed failure mode: a single ffmpeg pass rendering or filtering a full
5+ minute 1080p video **can exceed the tool's execution time limit** and
fail with no partial output. Always:
- Do slide rendering per-segment (one ffmpeg call per slide), not one pass
  over the whole timeline.
- Do the logo overlay per-segment too, BEFORE concatenation - not as one
  filter pass over the already-concatenated video.
- Concatenation itself (`-c copy`, no re-encode) is cheap and fine to do in
  one pass.
- Do not try to background a long ffmpeg job with `&` and poll for it across
  multiple separate tool calls - each tool call may start in a fresh shell,
  which can kill the orphaned background process silently (confirmed: a
  `sleep 90` in a follow-up call found the job already dead with a
  truncated, invalid output file). If a job must run long, keep the
  wait/poll inside the SAME call that launched it, or better, keep individual
  calls short by segmenting as above.

## Logo choice and construction

See `scripts/build_logo_overlay.py`. Recipe:
1. `corner_tones()` samples the target corner (about 260 x 150 px) on every
   slide and labels it light, dark or busy. Also look at the busiest slides
   yourself; an average can hide a small piece of text in the corner.
2. `choose_treatment()` gives one treatment per slide: light corner, standard
   logo (`assets/GPS_AI_Logo.png`); dark corner, reverse logo
   (`assets/gpsai-logo-reverse-tight.png`); busy corner, try another corner for
   the whole video, then the white badge on that slide only.
   `build_overlays()` makes just the PNGs the plan needs.
3. `prepare_logo()` trims the transparent padding (an untrimmed logo renders
   too small) and resizes to the agreed width. `build_badge()` does the same
   on a white rounded plate with a soft shadow, for the last-resort case.
4. `preview_on_backgrounds()` saves crops on a light and a dark or busy slide.
   Look at them before committing size and margin with Andrew.

## Spot-check before delivering

Grab frames a few tenths of a second either side of at least 2-3 slide
transitions (`ffmpeg -ss TIME -i video.mp4 -frames:v 1 check.png`) and
actually view them before delivering the files. This caught nothing
wrong in the validated build, but it's the step that would have caught it
if the timeline math had been off by a slide.
