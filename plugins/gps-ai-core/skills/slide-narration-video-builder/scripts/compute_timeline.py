#!/usr/bin/env python3
"""
compute_timeline.py - segment/gap/slide-window math for slide-narration-video-builder.

Usage (as a library, from a bash_tool Python invocation):

    from compute_timeline import compute_timeline
    import json

    result = compute_timeline(
        audio_duration=300.329796,
        cut_points=[31.176, 68.467, 119.135, 156.131, 185.424, 226.297, 253.075],
        lead_in=2.5,
        gap=2.0,
    )
    with open("timeline.json", "w") as f:
        json.dump(result, f, indent=2)

Works for Mode A (cut_points from silence-detection-verified boundaries),
Mode B (cut_points derived from cumulative per-slide-clip durations - see
`segments_from_durations` helper below), and Mode C (cut_points from
proportional word-count estimation).

GPS-AI house timing (the EC2 values) is lead_in=2.5, gap=2.0, switch_offset=1.0.
Use it unless Andrew sets other values for a project, and pass the values
explicitly so the timing log records exactly what was used. Keep the same
values for every video in a series.
"""


def compute_timeline(audio_duration, cut_points, lead_in, gap, switch_offset=1.0):
    """
    audio_duration: total duration of the (original, un-gapped) audio, seconds
    cut_points: list of N-1 timestamps (in the ORIGINAL audio timeline) marking
        slide boundaries, for N slides. Must be sorted ascending, all strictly
        between 0 and audio_duration.
    lead_in: silence (seconds) before slide 1's audio starts. Video starts at
        t=0 with slide 1 visible regardless of lead_in length.
    gap: manufactured silence (seconds) inserted at each slide boundary.
    switch_offset: how far into the gap (seconds) the slide switches, i.e. the
        previous slide holds this long into the gap before the next slide
        appears. The next slide's own audio resumes at (gap - switch_offset)
        seconds after that switch - i.e. exactly at the end of the gap.
        Defaults to 1.0, the house value. If Andrew sets a different gap,
        check the switch offset still makes sense for it.

    Returns a dict matching the timeline.json schema documented in
    references/technical-notes.md.
    """
    assert all(0 < c < audio_duration for c in cut_points), \
        "all cut points must be strictly inside (0, audio_duration)"
    assert cut_points == sorted(cut_points), "cut_points must be sorted ascending"
    if switch_offset > gap:
        raise ValueError("switch_offset cannot exceed gap length")

    bounds = [0.0] + list(cut_points) + [audio_duration]
    n_slides = len(bounds) - 1
    segments = [(bounds[i], bounds[i + 1]) for i in range(n_slides)]

    new_bounds = []
    cursor = lead_in
    for (s, e) in segments:
        dur = e - s
        new_bounds.append((cursor, cursor + dur))
        cursor += dur + gap
    total_new_duration = cursor - gap  # no trailing gap after the last segment

    slide_windows = []
    for i, (ns, ne) in enumerate(new_bounds):
        start_visible = 0.0 if i == 0 else new_bounds[i - 1][1] + switch_offset
        if i < n_slides - 1:
            end_visible = ne + switch_offset
        else:
            end_visible = total_new_duration
        slide_windows.append((start_visible, end_visible))

    return {
        "audio_duration": audio_duration,
        "lead_in": lead_in,
        "gap": gap,
        "switch_offset": switch_offset,
        "cut_points": list(cut_points),
        "segments": [list(s) for s in segments],
        "new_bounds": [list(b) for b in new_bounds],
        "slide_windows": [list(w) for w in slide_windows],
        "total_new_duration": total_new_duration,
    }


def segments_from_durations(durations):
    """
    Mode B helper: turn a list of per-slide-clip durations directly into
    (start, end) segments in a synthetic "original timeline" (just the clips
    laid end to end with no gaps), and the equivalent cut_points list, so you
    can feed them into compute_timeline() the same way as Mode A/C.

    Returns (audio_duration, cut_points) - pass audio_duration and cut_points
    straight into compute_timeline().
    """
    cumulative = 0.0
    cut_points = []
    for d in durations[:-1]:
        cumulative += d
        cut_points.append(cumulative)
    total = cumulative + durations[-1]
    return total, cut_points


def match_cut_points_to_silences(expected_windows, silences, max_mismatch=1.0):
    """
    Shared helper for Modes A and C: given a list of (lo, hi) expected
    boundary windows (in the original audio timeline) and a list of
    (silence_start, silence_end) tuples from ffmpeg silencedetect, find the
    best-matching silence interval for each window and return its midpoint
    as the cut point.

    Raises if no silence confidently matches a window (mismatch score above
    max_mismatch seconds) - surface this to the person rather than guessing.
    """
    cut_points = []
    for (lo, hi) in expected_windows:
        best, best_score = None, None
        for (s, e) in silences:
            score = 0.0 if (s <= hi and e >= lo) else min(abs(s - hi), abs(e - lo))
            if best_score is None or score < best_score:
                best_score, best = score, (s, e)
        if best is None or best_score > max_mismatch:
            raise ValueError(
                f"No confident silence match for window ({lo}, {hi}); "
                f"best={best} score={best_score}. Flag this boundary to the "
                f"person rather than guessing."
            )
        cut_points.append((best[0] + best[1]) / 2)
    return cut_points


if __name__ == "__main__":
    # smoke test using the validated EC2 build's real numbers
    result = compute_timeline(
        audio_duration=300.329796,
        cut_points=[31.176, 68.467, 119.135, 156.131, 185.424, 226.297, 253.075],
        lead_in=2.5,
        gap=2.0,
    )
    assert abs(result["total_new_duration"] - 316.830) < 0.01
    assert len(result["slide_windows"]) == 8
    print("Smoke test passed. total_new_duration =", result["total_new_duration"])
