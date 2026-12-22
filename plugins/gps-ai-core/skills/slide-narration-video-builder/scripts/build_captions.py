#!/usr/bin/env python3
"""
build_captions.py - clean a raw Descript SRT transcript export and remap its
timestamps into a gap-inserted timeline (from compute_timeline.py's output).

CONFIRMED BUG TO AVOID: do not split the raw SRT into blocks by blank lines.
Descript's transcript export sometimes puts internal blank lines INSIDE a
single cue's own text (e.g. a cue whose text is ". .\n\n\n\nThe board sets
the line."). Naive `re.split(r'\\n\\s*\\n', raw)` block-splitting will tear
that one cue into two, silently corrupting timing and losing ~1/3 of cues
(confirmed: 30 of 86 cues went missing this way on first attempt). Always
parse by finding "index\\ntimestamp --> timestamp" headers with a regex and
taking everything up to the NEXT header as that cue's text - see
_parse_srt() below.

Usage:
    from build_captions import build_captions

    build_captions(
        raw_srt_path="raw_transcript.srt",
        timeline=timeline_dict,          # from compute_timeline()
        out_path="captions.srt",
        speaker_prefix_pattern=r'^\\w+\\s*20\\d\\d:\\s*',  # e.g. "Andrew 2026: "
        known_glitches={"Appetiterow": "Appetite row", "G AICD": "GAICD"},
    )
"""
import re


def _to_seconds(ts):
    h, m, rest = ts.split(":")
    s, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000


def _to_timestamp(sec):
    if sec < 0:
        sec = 0
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = int(sec % 60)
    ms = int(round((sec - int(sec)) * 1000))
    if ms == 1000:
        ms = 0
        s += 1
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def _clean_text(txt, speaker_prefix_pattern=None, known_glitches=None):
    if speaker_prefix_pattern:
        txt = re.sub(speaker_prefix_pattern, '', txt.strip())
    txt = re.sub(r'\s*\n+\s*', ' ', txt)              # collapse newlines
    txt = re.sub(r',?\s*\.\s*\.(?:\s*\.)*', ' ', txt)    # strip pause-dot markers (and a comma just before one)
    for bad, good in (known_glitches or {}).items():
        txt = txt.replace(bad, good)
    txt = re.sub(r',\s*\.', '.', txt)                   # stray ",." -> "."
    txt = re.sub(r'\s+', ' ', txt).strip()
    txt = re.sub(r'^[\.\,\-\s]+', '', txt)               # leading stray punctuation
    return txt


def _parse_srt(raw):
    """Header-anchored parsing - see module docstring for why this matters."""
    header_re = re.compile(
        r'^\s*(\d+)\s*\n(\d{2}:\d{2}:\d{2},\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2},\d{3})\s*$',
        re.MULTILINE,
    )
    headers = list(header_re.finditer(raw))
    cues = []
    for i, hm in enumerate(headers):
        text_start = hm.end()
        text_end = headers[i + 1].start() if i + 1 < len(headers) else len(raw)
        cues.append({
            "start": _to_seconds(hm.group(2)),
            "end": _to_seconds(hm.group(3)),
            "raw_text": raw[text_start:text_end],
        })
    return cues


def _segment_index(t, cut_points):
    for i, cp in enumerate(cut_points):
        if t < cp:
            return i
    return len(cut_points)


def build_captions(raw_srt_path, timeline, out_path,
                    speaker_prefix_pattern=None, known_glitches=None):
    """
    raw_srt_path: path to the raw Descript SRT export (original, un-gapped
        timeline).
    timeline: dict from compute_timeline() - needs "segments" and
        "new_bounds".
    out_path: where to write the cleaned, remapped SRT.
    speaker_prefix_pattern: optional regex to strip a leading speaker label
        (Descript sometimes prepends e.g. "Andrew 2026: " to the first cue).
    known_glitches: optional dict of literal string replacements for
        TTS-substitution artifacts spotted on read-through (e.g. acronym
        expansions colliding with the next word, or spaced-out acronyms).
        There's no universal list - read the cleaned output once and add
        entries as you find them for this specific narration.

    Returns the list of output cue dicts (start, end, text) for inspection.
    """
    with open(raw_srt_path) as f:
        raw = f.read()

    cues = _parse_srt(raw)
    segments = timeline["segments"]
    new_bounds = timeline["new_bounds"]
    cut_points = [seg[0] for seg in segments[1:]]  # segment starts after the first

    out_cues = []
    dropped = 0
    for c in cues:
        text = _clean_text(c["raw_text"], speaker_prefix_pattern, known_glitches)
        if not text:
            dropped += 1
            continue
        seg_i = _segment_index(c["start"], cut_points)
        offset = new_bounds[seg_i][0] - segments[seg_i][0]
        out_cues.append({
            "start": c["start"] + offset,
            "end": c["end"] + offset,
            "text": text,
        })

    with open(out_path, "w") as f:
        for i, c in enumerate(out_cues, 1):
            f.write(f"{i}\n{_to_timestamp(c['start'])} --> {_to_timestamp(c['end'])}\n{c['text']}\n\n")

    print(f"Parsed {len(cues)} cues, dropped {dropped} empty after cleaning, "
          f"wrote {len(out_cues)} to {out_path}")
    return out_cues


if __name__ == "__main__":
    print(__doc__)
