#!/usr/bin/env python3
"""Summarise survey responses exported as CSV (Google Forms by default).

What it does
- Reads text answers as Google Forms exports them. Known scale labels become
  numbers (GPS-AI anchors Not at all to Fully, agreement, frequency, and
  "Not at all / Slightly / Moderately / Very / Extremely ..." scales).
  Unknown labels stay as categories and are never forced into a number.
  Two-sided labels ("Very satisfied" / "Very dissatisfied") are scored only
  from the exact label list; prefix guesses are never applied to them.
- Sorts every column into: timestamp, scale item, recommend (NPS) item,
  choice, multi-select, comment, number, empty or ignored (email addresses).
  Comments are found by answer length and share of unique answers once
  filler such as "No" and "N/A" is set aside, not by distinct count alone.
  Plain numbers (counts, years, revenue) get their own table.
- Writes CSV tables ready to load into a Sheets artifact, an optional JSON
  file, and a short plain-text summary (also printed).

Requires Python 3.8+ and pandas 2.0 or later (no other packages).

Usage
    python3 analyze_survey.py responses.csv --out-dir OUT_FOLDER
        [--segment-by "Role"] [--low-score 2.5] [--sd-threshold 1.0]
        [--min-group 5] [--json]
        [--comment-cols "Col A" ...] [--scale-cols "Col D" ...]
        [--ignore-cols "Col B" ...] [--nps-col "Col C"]

--low-score is off unless given. It is read on a 1 to 5 scale; items on
other scale lengths are compared proportionally. Set it per survey.
"""

import argparse
import json
import re
import sys
from pathlib import Path

import pandas as pd

# Exact labels (lower case) mapped to 1 to 5. Shared labels such as "Rarely"
# and "Sometimes" carry the same score in every scale listed here.
SCALE_LABELS = {
    # GPS-AI diagnostic anchors
    "not at all": 1, "rarely": 2, "sometimes": 3, "mostly": 4, "fully": 5,
    # Agreement (5-point; 7-point is detected separately)
    "strongly disagree": 1, "disagree": 2, "somewhat disagree": 2,
    "neither agree nor disagree": 3, "neither agree or disagree": 3,
    "neutral": 3, "somewhat agree": 4, "agree": 4, "strongly agree": 5,
    # Frequency
    "never": 1, "often": 4, "always": 5,
    # Impact
    "no impact": 1, "minor impact": 2, "moderate impact": 3,
    "major impact": 4, "transformative impact": 5,
    # Satisfaction
    "very dissatisfied": 1, "dissatisfied": 2, "neither satisfied nor dissatisfied": 3,
    "satisfied": 4, "very satisfied": 5,
    # Likelihood
    "very unlikely": 1, "unlikely": 2, "neither likely nor unlikely": 3,
    "likely": 4, "very likely": 5,
    # Readiness template Q2 (alignment)
    "does not align at all": 1, "aligns slightly": 2, "aligns moderately": 3,
    "aligns well": 4, "aligns completely": 5,
    # Pulse template Q16 (change over time)
    "much worse": 1, "somewhat worse": 2, "about the same": 3,
    "somewhat better": 4, "much better": 5,
}
SEVEN_POINT = {
    "strongly disagree": 1, "disagree": 2, "somewhat disagree": 3,
    "neither agree nor disagree": 4, "neither agree or disagree": 4, "neutral": 4,
    "somewhat agree": 5, "agree": 6, "strongly agree": 7,
}
# "Not at all confident", "Very clear", "Completely ready" and similar. Used only
# when every prefixed answer in the column ends in the same positive word.
PREFIX_LABELS = [
    (re.compile(r"^not at all\b"), 1),
    (re.compile(r"^slightly\b"), 2),
    (re.compile(r"^moderately\b"), 3),
    (re.compile(r"^very\b"), 4),
    (re.compile(r"^(extremely|completely)\b"), 5),
]
NEG_STEM = re.compile(
    r"^(dis|un|non|im(possible|practical|probable)|in(effective|adequate|sufficient|competent|"
    r"consistent|frequent|accurate|appropriate))|^(poor|bad|worse|worst|low|difficult|hard|negative)\b")
# Treated as "no answer" when testing whether a column is a scale or number item
SKIP_LABELS = {
    "n/a", "na", "not applicable", "prefer not to answer", "prefer not to say",
    "don't know", "dont know", "not sure", "unsure",
}
# Short non-answers that pad out comment boxes
FILLER = SKIP_LABELS | {
    "", "-", "no", "nope", "nil", "none", "nothing", "no comment", "no comments",
    "nothing to add", "good", "ok", "okay", "all good", "great", "thanks", "thank you",
}
NPS_HEADER = re.compile(r"recommend|\bnps\b", re.I)
COMMENT_HEADER = re.compile(r"comment|feedback|suggest|anything else|other thoughts|\bwhy\b|explain", re.I)
MULTI_HEADER = re.compile(r"select all|tick all|check all|all that apply", re.I)
RATING_HEADER = re.compile(r"\brate\b|rating|scale|out of|score|\bstars?\b", re.I)
NUMBER_HEADER = re.compile(
    r"how many|number of|\bno\. of|count|years|\bage\b|hours|days|weeks|months|staff|employees|"
    r"people|headcount|revenue|turnover|income|salary|cost|price|budget|\$|%|percent", re.I)
EMAIL_HEADER = re.compile(r"^e-?mail( address)?$", re.I)
EMAIL_VALUE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def norm(text):
    t = re.sub(r"\s+", " ", str(text).strip().lower())
    t = re.sub(r"^\d+\s*[-.:)]\s*", "", t)  # "5 - Strongly agree"
    return t.rstrip(".!")


def prefix_parts(t):
    """(score, rest of the label) for "Very confident" and similar, else None."""
    for pattern, score in PREFIX_LABELS:
        m = pattern.match(t)
        if m:
            return score, t[m.end():].strip()
    return None


def column_scores(answered):
    """Score a text column. Returns (scores, (lo, hi), problem)."""
    normed = answered.map(norm)
    seen = set(normed)
    seven = {"somewhat agree", "agree"} <= seen or {"somewhat disagree", "disagree"} <= seen
    table = SEVEN_POINT if seven else SCALE_LABELS
    scores = normed.map(table.get).astype(object)
    hits = normed[scores.isna()].map(prefix_parts).dropna()
    problem = None
    if len(hits):
        stems = {rest for _, rest in hits} - {""}
        if len(stems) > 1 or any(NEG_STEM.search(st) for st in stems):
            problem = "two-sided or mixed labels"
        else:
            scores.loc[hits.index] = [score for score, _ in hits]
    return scores, (1, 7 if seven else 5), problem


def scale_range(values):
    lo = 0 if values.min() == 0 else 1
    hi_seen = values.max()
    hi = 5 if hi_seen <= 5 else 7 if hi_seen <= 7 else 10
    return lo, hi


def header_range(col, values):
    m = re.search(r"\b([01])\s*(?:to|-)\s*(\d+)\b", col) or re.search(r"out of (\d+)", col)
    if not m:
        return None
    if len(m.groups()) == 2:
        lo, hi = int(m.group(1)), int(m.group(2))
    else:
        lo, hi = (0 if values.min() == 0 else 1), int(m.group(1))
    if 4 <= hi <= 10 and values.min() >= lo and values.max() <= hi:
        return lo, hi
    return None


def classify_numeric(col, nums, skipped, args):
    whole = bool((nums % 1 == 0).all())
    zero_to_ten = whole and nums.min() >= 0 and nums.max() <= 10
    likely = re.search(r"how likely", col, re.I) and nums.max() > 5
    if col == args.nps_col or (zero_to_ten and (NPS_HEADER.search(col) or likely)):
        if zero_to_ten:
            return "nps", {"values": nums}
        return "number", {"values": nums, "skipped": skipped,
                          "note": "--nps-col given but answers are not whole numbers 0 to 10"}
    rng = header_range(col, nums)
    looks_scale = whole and not NUMBER_HEADER.search(col) and (
        RATING_HEADER.search(col) or rng or (nums.min() >= 1 and nums.max() <= 7))
    if col in args.scale_cols or looks_scale:
        lo, hi = rng or scale_range(nums)
        return "scale", {"values": nums, "lo": lo, "hi": hi, "skipped": skipped}
    return "number", {"values": nums, "skipped": skipped}


def classify_text(col, filled):
    """Choice, multi-select or comment, for answers that are not on a scale."""
    parts = filled.str.split(r",\s+")
    if MULTI_HEADER.search(col):
        return "multi", {"options": pd.Series([p for row in parts for p in row]).value_counts()}
    is_comment_header = bool(COMMENT_HEADER.search(col))
    if len(filled) < 3:  # too few answers to judge from the answers themselves
        return ("comment", {}) if is_comment_header else ("choice", {})
    if parts.map(len).mean() > 1.2:
        counts = pd.Series([p for row in parts for p in row]).value_counts()
        if (counts >= 2).sum() / len(counts) >= 0.6:
            return "multi", {"options": counts}
    filler = filled.map(norm).isin(FILLER)
    rest = filled[~filler]
    if rest.empty:
        return ("comment", {}) if is_comment_header else ("choice", {})
    unique = rest.nunique() / len(rest)
    length = rest.str.len().mean()
    # Comments rarely repeat once "No", "N/A" and similar are set aside.
    # Choice answers repeat, even long ones.
    if (is_comment_header and unique >= 0.6) or (unique > 0.6 and length >= 30) \
            or (unique >= 0.8 and length >= 15 and len(rest) >= 3) \
            or (filler.mean() >= 0.3 and unique >= 0.6 and length >= 15):
        return "comment", {}
    return "choice", {}


def classify(col, s, args):
    """Return (kind, info) for one column. s is stripped text, blanks as ''."""
    name = col.strip().lower()
    filled = s[s != ""]
    if col in args.ignore_cols:
        return "ignored", {}
    if name.startswith("timestamp"):
        return "timestamp", {}
    if EMAIL_HEADER.match(name) or (len(filled) and filled.str.match(EMAIL_VALUE).mean() >= 0.5):
        return "ignored", {"note": "email addresses, left out"}
    if filled.empty:
        return "empty", {}
    if col in args.comment_cols:
        return "comment", {}

    answered = filled[~filled.map(norm).isin(SKIP_LABELS)]
    skipped = len(filled) - len(answered)
    nums = pd.to_numeric(answered, errors="coerce")
    if len(answered) and nums.notna().all():
        return classify_numeric(col, nums.astype(float), skipped, args)
    if col == args.nps_col:
        return "choice", {"note": "--nps-col given but answers are not 0 to 10"}

    if len(answered):
        scores, (lo, hi), problem = column_scores(answered)
        if problem is None and scores.notna().all():
            return "scale", {"values": scores.astype(float), "lo": lo, "hi": hi, "skipped": skipped,
                             "order": dict(zip(answered, scores))}
        label_like = scores.notna() | answered.map(lambda a: prefix_parts(norm(a)) is not None)
        if label_like.mean() >= 0.3 and answered.nunique() <= 7:
            unknown = ", ".join(sorted(answered[scores.isna()].unique()))
            why = f"{problem}: " if problem else "unknown scale labels: "
            return "choice", {"note": "kept as categories, not scored; " + why + unknown}
    return classify_text(col, filled)


def scale_stats(col, info, n_total, args):
    v = info["values"]
    lo, hi = info["lo"], info["hi"]
    span = hi - lo
    mean = v.mean()
    sd = v.std() if len(v) > 1 else 0.0
    score = (mean - lo) / span * 100
    sd_5pt = sd * 4 / span
    flags = []
    if args.low_score is not None and score < (args.low_score - 1) / 4 * 100:
        flags.append("low score")
    if sd_5pt >= args.sd_threshold:
        flags.append("split views")
    return {
        "question": col, "scale": f"{lo} to {hi}", "answered": len(v),
        "skipped_or_na": info.get("skipped", 0), "blank": n_total - len(v) - info.get("skipped", 0),
        "mean": round(mean, 2), "median": round(v.median(), 2), "sd": round(sd, 2),
        "top_two_pct": round((v >= hi - 1).mean() * 100, 1),
        "bottom_two_pct": round((v <= lo + 1).mean() * 100, 1),
        "score_0_100": round(score, 1), "flags": "; ".join(flags),
    }


def nps_stats(col, values):
    n = len(values)
    p = (values >= 9).sum() / n * 100
    d = (values <= 6).sum() / n * 100
    return {"question": col, "answered": n, "promoters_pct": round(p, 1),
            "passives_pct": round(100 - p - d, 1), "detractors_pct": round(d, 1),
            "nps": int(round(p - d))}


def distribution(col, s, kind, info):
    rows = []
    if kind == "multi":
        counts = info["options"]
        base = (s != "").sum()
    else:
        filled = s[s != ""]
        counts = filled.value_counts()
        base = len(filled)
    for answer, count in counts.items():
        rows.append({"question": col, "answer": answer, "count": int(count),
                     "pct_of_answers": round(count / base * 100, 1)})
    if kind == "scale":
        order = info.get("order", {})
        rows.sort(key=lambda r: answer_order(r["answer"], order))
    return rows


def answer_order(answer, order):
    if answer in order:
        return order[answer]
    try:
        return float(answer)
    except ValueError:
        return 99  # "Not applicable" and similar go last


def number_stats(col, info):
    v = info["values"]
    return {"question": col, "answered": len(v), "skipped_or_na": info.get("skipped", 0),
            "mean": round(v.mean(), 2), "median": round(v.median(), 2),
            "min": v.min(), "max": v.max()}


def find_column(df, wanted):
    if wanted in df.columns:
        return wanted
    hits = [c for c in df.columns if wanted.lower() in c.lower()]
    return hits[0] if len(hits) == 1 else None


def main():
    ap = argparse.ArgumentParser(description="Summarise survey responses from a CSV export")
    ap.add_argument("input_file")
    ap.add_argument("--out-dir", required=True, help="Folder for the output tables")
    ap.add_argument("--segment-by", help="Column to compare groups by, e.g. Role")
    ap.add_argument("--low-score", type=float, help="Flag items below this mean (1 to 5 scale); off if not given")
    ap.add_argument("--sd-threshold", type=float, default=1.0, help="Flag split views at this spread (5-point equivalent)")
    ap.add_argument("--min-group", type=int, default=5, help="Smallest group shown in segment results")
    ap.add_argument("--comment-cols", nargs="*", default=[], help="Force these columns to comments")
    ap.add_argument("--scale-cols", nargs="*", default=[], help="Force these numeric columns to scale items")
    ap.add_argument("--ignore-cols", nargs="*", default=[], help="Leave these columns out")
    ap.add_argument("--nps-col", help="Treat this column as a 0 to 10 recommend question")
    ap.add_argument("--json", action="store_true", help="Also write analysis.json")
    args = ap.parse_args()

    df = None
    for encoding in ("utf-8-sig", "cp1252"):  # cp1252: CSVs saved from Excel on Windows
        try:
            df = pd.read_csv(args.input_file, dtype=str, keep_default_na=False, encoding=encoding)
            break
        except UnicodeDecodeError:
            continue
        except Exception as e:  # missing file, empty file
            sys.exit(f"Could not read {args.input_file}: {e}")
    if df is None:
        sys.exit(f"Could not read {args.input_file}: unknown text encoding")
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    n = len(df)

    columns, scale_rows, nps_rows, dist_rows, comment_rows, number_rows = [], [], [], [], [], []
    scale_values, dates = {}, None
    for col in df.columns:
        s = df[col].fillna("").astype(str).str.strip()
        try:
            kind, info = classify(col, s, args)
            if kind == "scale":
                scale_rows.append(scale_stats(col, info, n, args))
                scale_values[col] = info["values"]
            elif kind == "nps":
                nps_rows.append(nps_stats(col, info["values"]))
            elif kind == "number":
                number_rows.append(number_stats(col, info))
            elif kind == "timestamp":
                stamps = s[s != ""].str.replace(r"\s*(GMT|UTC)[+-]?[\d:]*$", "", regex=True)
                yearfirst = stamps.str.match(r"^\d{4}").all()
                parsed = pd.to_datetime(stamps, errors="coerce", format="mixed", dayfirst=not yearfirst)
                if parsed.notna().any():
                    dates = (parsed.min(), parsed.max())
            elif kind == "comment":
                for i, text in s[s != ""].items():
                    comment_rows.append({"question": col, "row": i + 2, "comment": text, "length": len(text),
                                         "filler": "yes" if norm(text) in FILLER else ""})
            if kind in ("scale", "choice", "multi", "nps"):
                dist_rows += distribution(col, s, kind, info)
        except Exception as e:  # never stop on one awkward column
            kind, info = "error", {"note": str(e)}
        columns.append({"column": col, "type": kind, "answered": int((s != "").sum()),
                        "note": info.get("note", "")})

    seg_rows, seg_col, suppressed = [], None, []
    if args.segment_by:
        seg_col = find_column(df, args.segment_by)
    if seg_col:
        groups = df[seg_col].fillna("").astype(str).str.strip()
        for g in sorted(groups[groups != ""].unique()):
            mask = groups == g
            if mask.sum() < args.min_group:
                suppressed.append(f"{g} ({int(mask.sum())})")
                continue
            for col, v in scale_values.items():
                gv = v[v.index.isin(mask[mask].index)]
                if len(gv):
                    seg_rows.append({"question": col, "segment": g, "answered": len(gv), "mean": round(gv.mean(), 2)})

    tables = {"columns": columns, "scale_summary": scale_rows, "distributions": dist_rows,
              "nps": nps_rows, "numbers": number_rows, "segments": seg_rows, "comments": comment_rows}
    for name, rows in tables.items():
        if rows:
            pd.DataFrame(rows).to_csv(out / f"{name}.csv", index=False)

    lines = [f"Survey summary: {n} responses, {len(df.columns)} columns."]
    if dates:
        lines.append(f"Responses from {dates[0]:%d %b %Y} to {dates[1]:%d %b %Y}.")
    kinds = pd.Series([c["type"] for c in columns]).value_counts()
    lines.append("Column types: " + ", ".join(f"{k} {v}" for k, v in kinds.items()) + " (see columns.csv; fix any wrong type with --comment-cols, --scale-cols, --nps-col or --ignore-cols).")
    if scale_rows:
        sr = pd.DataFrame(scale_rows).sort_values("score_0_100")
        if len(sr) < 7:
            lines.append("Scale items, lowest first (mean on their own scale):")
            lines += [f"  {r.question}: {r.mean} ({r.scale})" for r in sr.itertuples()]
        else:
            lines.append("Lowest three scale items (mean on their own scale):")
            lines += [f"  {r.question}: {r.mean} ({r.scale})" for r in sr.head(3).itertuples()]
            lines.append("Highest three scale items:")
            lines += [f"  {r.question}: {r.mean} ({r.scale})" for r in sr.tail(3).iloc[::-1].itertuples()]
        if args.low_score is None:
            lines.append("Low-score flag off (no --low-score given).")
        flagged = sr[sr["flags"] != ""]
        lines += [f"  Flag - {r.question}: {r.flags}" for r in flagged.itertuples()]
    for r in nps_rows:
        lines.append(f"Recommend score (NPS) for '{r['question']}': {r['nps']:+d} "
                     f"({r['promoters_pct']}% promoters, {r['passives_pct']}% passives, {r['detractors_pct']}% detractors).")
    if number_rows:
        lines.append("Number questions (see numbers.csv):")
        lines += [f"  {r['question']}: mean {r['mean']}, median {r['median']}, range {r['min']:g} to {r['max']:g} ({r['answered']} answered)"
                  for r in number_rows]
    if args.segment_by and not seg_col:
        lines.append(f"Segment column '{args.segment_by}' not found, or matches more than one column.")
    shown = {r["segment"] for r in seg_rows}
    if len(shown) >= 2:
        piv = pd.DataFrame(seg_rows).pivot_table(index="question", columns="segment", values="mean")
        gaps = (piv.max(axis=1) - piv.min(axis=1)).sort_values(ascending=False)
        lines.append(f"Biggest gaps between {seg_col} groups:")
        lines += [f"  {q}: {g:.2f}" for q, g in gaps.head(3).items()]
    elif seg_col:
        lines.append(f"Too few groups of {args.min_group} or more in {seg_col} to compare.")
    if suppressed:
        lines.append(f"Groups under {args.min_group} hidden to protect anonymity: " + ", ".join(suppressed))
    for col in [c["column"] for c in columns if c["type"] == "comment"]:
        cs = [r for r in comment_rows if r["question"] == col]
        real = [r for r in cs if not r["filler"]]
        avg = sum(r["length"] for r in real) / len(real) if real else 0
        lines.append(f"Comments for '{col}': {len(real)} real comments out of {len(cs)} answers "
                     f"(the rest are 'No', 'N/A' or similar); average {avg:.0f} characters. "
                     "Read them all in comments.csv before naming themes.")
    summary = "\n".join(lines)
    (out / "summary.txt").write_text(summary + "\n", encoding="utf-8")
    if args.json:
        (out / "analysis.json").write_text(json.dumps({"summary": lines, **tables}, indent=2, default=str), encoding="utf-8")
    print(summary)


if __name__ == "__main__":
    main()
