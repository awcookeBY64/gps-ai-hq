---
name: "slide-narration-video-builder"
description: "Builds a narrated slide video: syncs slide images to a voiceover and exports an MP4 with captions and the GPS-AI logo, ready for review or final polish in Camtasia or Descript. Use when Andrew has slides plus narration audio, or slides plus an approved script to voice with his AI voice in Descript, for course modules, framework kits, explainers or LinkedIn video. Triggers: sync slides to audio, slide video, narrated slideshow, turn slides into a video, narrate this deck with my AI voice, narrated video for the kit, build this module's video. Four routes: one continuous file with a Descript project, a clip per slide, one continuous file without a project, or a script only. Also the assembly engine for gps-ai-report-video-pipeline. Not for editing inside Descript or recorded talking-head video (use descript-video-producer), a report or dataset turned into a video (use gps-ai-report-video-pipeline), slide design (use presentation-architect) or resuming a failed batch (use video-render-batch-recovery)."
---

# Slide-Narration Video Builder

Turns a slide deck plus narration audio into a gap-timed, captioned, branded MP4, using ffmpeg and Descript's transcript export rather than Descript's or Camtasia's own editor. The pipeline was proven end to end on the GPS-AI EC2 module (June 2026).

**Quality bar:** a draft Andrew can review frame by frame and either approve as final or take into Camtasia or Descript for last-mile polish (intro, outro, touch-ups).

**Out of scope:** recorded talking-head video and Descript in-app editing (`descript-video-producer`); deck design and content (`presentation-architect`, upstream).

## House timing (default)

GPS-AI narrated videos use the EC2 timing unless Andrew sets other values for a project:

| Setting | Value |
|---|---|
| Lead-in (silence before slide 1's narration) | 2.5 s |
| Gap between slides | 2.0 s |
| Slide switch | 1.0 s into the gap (narration resumes at the end of the gap) |

Use these without asking. If Andrew gives different values, use his for that project and record them in the timing log. Once a series starts, keep its values for every video in it: a changed value shifts every later cut point.

## Intake

Ask what's missing, one question at a time; skip anything already known.

1. **Slide images.** Ask for clean PNGs, one per slide, exported directly from Gamma, PowerPoint or Canva. Do not render slides from a raw .pptx with LibreOffice: it breaks complex layouts (overlapping text, wrong fonts), a confirmed failure. If Andrew only has a .pptx, explain why PNGs are needed and ask him to export them. A Claude Slides deck needs no export: render each slide's own source file to a 1920 by 1080 PNG in a headless browser, with the deck's fonts and images, and look at every image before building.
   **Click-by-click decks** (shapes named `bN_`, as framework kit decks are): make a stepped copy of the deck, one slide per click step that has narration, with later click groups removed and the slide number kept as the original's. Andrew exports it to PDF from PowerPoint (File > Export > PDF); render it with `pdftoppm -scale-to-x 1920 -scale-to-y 1080 -png`. Each step's picture changes in the silence just before its `[click n]` line.
2. **Audio.** "Is this one continuous audio file, or a separate clip per slide? If continuous, is there a Descript project for it?" That answer picks the mode. If there is no audio yet, only a script, use the Script only route below. For a clip per slide, ask for file names that pair each clip with its slide image (V1-S01: video 1, slide 1), so nothing is matched by guesswork.
3. **Timing.** Only if Andrew mentions wanting something different from the house timing.

**Incoming from `gps-ai-report-video-pipeline`:** it supplies the mode (B, per-slide clips), the timing and `audience_brief.branding`. Skip questions 2 and 3, honour the branding exactly (white-label means no GPS-AI logo), and go straight to the build. For logo size and margin, reuse the series values if they are set; otherwise confirm them once.

## Modes

| Mode | Audio | Reference |
|---|---|---|
| **A - Continuous, aligned** | One continuous file; a Descript project exists | `references/mode-a-continuous-aligned.md` |
| **B - Per-slide clips** | A separate audio file per slide | `references/mode-b-per-slide-clips.md` |
| **C - Continuous, fallback** | One continuous file; no Descript project | `references/mode-c-continuous-fallback.md` |

**Script only** (no audio yet): make one continuous narration in Descript (section below), export its WAV and SRT, then follow Mode A from step 4.

Say the mode in one sentence, then read its reference file. Mode A is the fully validated path. B and C use the same technique but need more judgement; flag any approximation rather than presenting it as exact.

## Script only: narration made in Descript with Andrew's AI voice

Proven on the seven framework kit videos (batch 5, 27 Nov 2026).

1. **Script.** Write the narration from the slides' speaker notes, one paragraph per click step under `## Slide n:` headings, with `[click n]` at the start of each click's paragraph. Show Andrew one script as the pattern and get his approval before writing the rest. Make a plain paste file (the spoken paragraphs only) from the approved script.
2. **Descript, through Claude in Chrome.** In Andrew's Drive (Personal workspace): New project > Audio project, name it with filing-system naming (for example `2026-11-27_P26-052_Customers-Narration`), then Write AI speech. Check the speaker reads **Andrew 2026** before typing.
3. **Type in batches of six paragraphs**, Return between them. Before each batch, put the cursor at the end of the text with a small page script (find the largest editable area, focus it, collapse the selection to its end); lost focus turns typed letters into playback shortcuts. After each batch, compare each paragraph's length with the paste file and fix any difference before going on.
4. **Done writing**, then wait until the activity button reads "No recent activity".
5. **Export** both files to Downloads. First run `window.showSaveFilePicker=undefined` in the page, so the files download normally instead of waiting in a Save dialog that does not show. Export > Audio: Lossless WAV, Local export. Then Export > Subtitles: SubRip (.srt).
6. **File the audio** in the project's source folder (`.../narrated-video/<label>/audio/`), check the copies match, then ask Andrew before deleting the Downloads copies (Descript sometimes downloads a file twice, so check for repeats).

**Keep the Descript project safe.** Work in one project at a time and open a new tab for the next one. Never navigate away, close the tab or open another project while it says "Saving your changes": that lost a project's data in batch 5. If a tab says "Unable to export document" after a successful export, ignore it.

**AI voice disclosure:** a framework kit's narrated video carries no disclosure line, spoken or on screen; the AI & Business Growth Hub members' area carries a short note instead (Andrew, 27 Nov 2026). For any other use of Andrew's AI voice, ask him how to disclose it.

## Shared pipeline (all modes)

Every build produces:
1. A `timeline.json` of segment boundaries, gaps and slide visible windows (`scripts/compute_timeline.py`; schema in `references/technical-notes.md`).
2. Slide video segments: one ffmpeg call per slide, never one long pass (see timeouts below).
3. A muxed draft MP4, a plain-text timing log (cut points, slide windows, the timing values used) and an SRT caption file.
4. The logo overlay (below).
5. Cuts that clip no words: place each cut in the middle of the longest stretch below -60 dB within its boundary window (plus or minus 0.1 s), not just the middle of the silencedetect interval, and report the loudest cut edge in the check (it should be below -60 dB).
6. A spot-check: grab frames just before and after at least two or three transitions and look at them, confirming no overlap, misalignment or cut-off content, before delivering.

## Avoiding tool timeouts

Long ffmpeg passes over a full 5-minute-plus 1080p video time out in this environment (confirmed). So:
- Render each slide as its own short ffmpeg call (`-preset ultrafast -tune stillimage`), then concatenate with `-c copy`.
- Apply the logo overlay per segment, before concatenation.
- Never background a long ffmpeg job with `&` across separate tool calls: each call may start in a fresh shell and kill it. Keep calls short instead.

If a multi-video batch fails partway (a timeout or connection reset), use `video-render-batch-recovery` to resume from the last good video with the same timing values.

Command templates: `references/technical-notes.md`.

## Logo

Assets in this skill: `assets/GPS_AI_Logo.png` (standard logo, navy on transparent) and `assets/gpsai-logo-reverse-tight.png` (reverse logo, white lockup with navy lettering, for dark backgrounds; the same file as `gps-ai-webinar-production-line`'s). The standard logo here is `GPS_AI_Logo.png`, not the webinar line's `gpsai-logo-tight.png`: that file has a white background and would show as a box on coloured slides. The script trims `GPS_AI_Logo.png`'s padding. For white-label or client-branded work, ask which logo to use, or none.

1. **Check the corner on every slide** with `scripts/build_logo_overlay.py` (`corner_tones`): it reports each slide's target corner as light, dark or busy, and flags real content sitting there.
2. **Pick the logo slide by slide** (`choose_treatment`, then `build_overlays`):
   - light corner: standard logo;
   - dark corner: reverse logo;
   - busy corner (a photo, text or graphics): try another corner for the whole video first; if a slide is still busy, use the white badge (`build_badge`) on that slide only.
   - a slide that already carries the logo (often the opening slide): no overlay, so it never shows twice.
   Most decks mix navy title and closing slides with white content slides, so most videos use both logos. The white badge is a retired workaround elsewhere in GPS-AI; on video it is the last resort for busy corners only.
3. **Confirm size and margin with Andrew** before finalising (about 9% of frame width is a fair start, for example 170 px on a 1920 px frame). Preview each logo used on a slide where it appears (`preview_on_backgrounds`).
4. **Composite per segment**, not as one long overlay pass.

## Captions

Every mode produces an SRT. Never present Descript's raw transcript export as captions: it contains pause-marker artefacts (". . .") and occasional voice glitches (acronym expansions colliding with the next word). Clean and re-time with `scripts/build_captions.py`; its docstring lists the known glitch patterns. When an approved script exists (the slides' speaker notes or a Descript paste-in script), take the caption words from it, timed within each clip, so names and legal lines read exactly as approved. Write GPS-AI in full on first mention (pass `{"GPS-AI, Growth and Profit Solutions AI": "GPS-AI (Growth & Profit Solutions AI)"}` as `known_glitches`). With an approved script, check that the caption words match it word for word, and fix any line that differs. Read the cleaned SRT through once before delivering. Camtasia's own captions are a fair alternative if Andrew prefers; the SRT is still the starting point.

## Output

- Deliver the draft MP4, `captions.srt` and `timing_log.txt` to Andrew with whichever file-sharing tool this surface has (SendUserFile or present_files).
- Never overwrite a previous output: version each iteration (`_v2`, `_v3`).
- During a build session: `[Topic]_DRAFT_v[N]_[change].mp4`, for example `EC2_Operationalising_Risk_Appetite_DRAFT_v3_with_logo.mp4`. When the final is saved to Andrew's workspace, rename it to `gps-ai-filing-system` naming.

## Hand-offs

| Skill | Relationship |
|---|---|
| `presentation-architect` | Upstream: the usual source of the slides |
| `gps-ai-report-video-pipeline` | Upstream: hands over per-slide voice clips, timing and branding for Mode B |
| `course-production-engine` | Upstream: routes course-module slide videos here |
| `gps-ai-framework-kit-builder` | Upstream: a framework kit's narrated video, one per edition. The slides are the kit's click-by-click deck as a stepped PDF from PowerPoint, the narration goes through the Script only route, and the files go in each kit's `03_Assets/00_Shared/Source/narrated-video/<label>/`. The batch 5 tools (stepped deck, build, check and typing batches) are in P26-050's `narrated-video/_tools` and the Claude Project's `claude/narrated-video/tools/`. The short animated video the kit builds itself is a separate output |
| `thought-leadership-writer` | Upstream: narration source for thought-leadership video |
| `descript-video-producer` | Adjacent: recorded video and Descript editing; its script pacing and AI voice conventions apply to narration |
| `video-render-batch-recovery` | Resumes a failed multi-video batch with the same timing |
| `linkedin-content-optimizer` | Downstream: post copy for the finished video |
| `sms-course-designer` | SMS micro-courses are text only; if one later adds video, it is built here |
| `gps-ai-brand-qa` | Downstream: pre-delivery check for client-facing output |

## Skill record
- Version: 2.4 (27 November 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for Mode C or a multi-video series
- Reviewed with: skill-optimiser v1.1 (Batch 12); v1.5 for 2.3 (batch 5 lessons)
- Full history: Notion > Skills Register > slide-narration-video-builder
- Recent changes (last 3):
  - 2.4 (27 Nov 2026): `scripts/build_captions.py` keeps a real comma at the end of a caption line (it now removes a comma only before a pause marker; tested on 542 real cues, none changed); the interim caption workaround removed
  - 2.3 (27 Nov 2026): Script only route (Andrew's AI voice in Descript through Claude in Chrome: typing in batches, the Downloads export fix, keeping projects safe while saving); stepped decks for click-by-click slides; cuts in the quietest stretch below -60 dB; GPS-AI in full and a word-for-word caption check; no in-video AI disclosure for framework kit videos; caption words from the raw cue text until `build_captions.py` keeps end-of-line commas (kit narrated videos, batch 5)
  - 2.2 (25 Nov 2026): Claude Slides decks rendered to PNGs by Claude (no export); per-slide clips named to pair with their slide images (V1-S01); no logo overlay on slides that already carry it; captions from the approved script where one exists (P26-044 weekly videos, decision 122)