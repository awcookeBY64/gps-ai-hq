---
name: "video-render-batch-recovery"
description: "Use immediately when a multi-video batch render stalls, times out, or fails with a connection error partway through (an ECONNRESET-style failure), so only the failed videos get re-rendered instead of restarting the whole batch from the beginning. Trigger on resuming a failed render batch, a stalled batch render, re-running just the failed video(s), an ECONNRESET during video export, or restarting a cluster render from the last good file. Not for a single video that has not been rendered yet (use slide-narration-video-builder) or for editing a video in Descript (use descript-video-producer)."
---

# Video Render Batch Recovery

## Purpose

A batch render of several videos in a cluster can fail partway through: a dropped connection, a timeout, an ECONNRESET. Without this skill the only recourse is rerunning the whole batch, discarding everything that already rendered correctly. This skill finds where the batch actually failed and resumes only from there.

It is a companion to `slide-narration-video-builder` (or whatever pipeline produced the batch), not a replacement. If that pipeline has gained its own resume step by the time you read this, tell Andrew this skill is redundant rather than running both.

## Find the real last good video

A file existing in the output folder is not the same as a file that finished rendering: a batch that fails mid-write can leave a partial file with a plausible size. For every file already in the output folder:

1. Check it against the batch's own timing log (the cut points and timing values recorded when the batch started).
2. Confirm its duration matches what the timing log expects for that video, not just that a file with the right name exists.
3. Treat anything that does not match, or that you cannot verify, as not complete, and flag it to Andrew rather than assuming either way.

Only a video verified against its timing log counts as good.

## Resume

Re-run the render from the video immediately after the last verified good one, through to the end of the original batch. Use exactly the lead-in, gap and switch values the original batch used, taken from its invocation or timing log. GPS-AI's house timing (2.5 s lead-in, 2.0 s gap, switch 1.0 s into the gap) is set once per series precisely because a changed value shifts every later cut point; never re-derive or re-confirm the values mid-batch, and never swap in a different default.

## Log the recovery

Record which videos were already good and which were re-rendered, in the build's timing log and in the course's production tracker if there is one (the Production Dossier kept by `course-production-engine`). A recovered batch should not look identical to one that rendered cleanly in one pass; a later audit may need to know a recovery happened.

## What this skill does not do

It does not re-render videos that already passed verification, does not change the timing values, and does not replace a proper fix to the render pipeline if one becomes available. It is the interim, always-available recovery path.

## Skill record
- Version: 1.1 (10 October 2026)
- Optimised for: Sonnet 5.5
- Reviewed with: skill-optimiser v1.1 (Batch 12)
- Full history: Notion > Skills Register > video-render-batch-recovery
- Recent changes (last 3):
  - 1.1 (10 Oct 2026): not-for line; house timing named; "Andrew should say so" corrected to Claude telling Andrew; recovery logged to the timing log and the Production Dossier
  - 1.0 (2026): created