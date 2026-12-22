#!/usr/bin/env python3
"""
GPS-AI diagnostic score analyser.

Reads a spreadsheet of client diagnostic results (CSV, or XLSX when openpyxl is
installed) and writes the numbers the analyser's written outputs are built on:
dimension scores, bands, ALIGN / PROVE / SCALE stage, transition blockers, and
for a team the group statistics, consensus levels, outliers and heat map.

It does the arithmetic only. Interpretation (tensions, FFWA, narrative) stays
with the analyser's references. It produces no prices and no profile labels.

Usage:
    python3 -I score_analyser.py --input team.csv --instrument readiness --mode group
    python3 -I score_analyser.py --input one.csv --instrument mindshop
    python3 -I score_analyser.py --input before.csv --compare after.csv --instrument readiness --mode reassessment

Instruments:
    readiness   AI Readiness diagnostic, five canonical dimensions, 1-5 scale
    mindshop    AI Readiness diagnostic on the Mindshop platform, 2-6 scale
                (dimension columns, or question columns Q1 to Q15)
    governance  AI Governance Readiness, nine drivers, 1-5 scale
    leadership  AI Strategy Leadership, Parts A to C, 1-5 scale
                (section columns such as "C1", or question columns such as "C1 Q1")

Column headers are matched loosely: case, spaces, "&" versus "and" and
punctuation are ignored, and each dimension accepts its common alternative names.
"""

import argparse
import csv
import json
import re
import statistics
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

# ---------------------------------------------------------------------------
# One band table for every client diagnostic (1-5 scale). The band is read from
# the score shown to one decimal place, halves rounding up, so 2.05 shows as 2.1
# (Emerging) and 3.75 as 3.8 (Ready): no gaps and no overlaps. Each band sets the
# ALIGN / PROVE / SCALE stage. Mindshop 2-6 scores are converted first
# (score minus 1). Keep in step with references/01-diagnostic-instruments.md.
# ---------------------------------------------------------------------------
BANDS = [
    # (lowest rounded score, band, stage)
    (Decimal("4.5"), "Leading", "SCALE"),
    (Decimal("3.8"), "Ready", "PROVE"),
    (Decimal("3.1"), "Developing", "ALIGN"),
    (Decimal("2.1"), "Emerging", "ALIGN"),
    (Decimal("1.0"), "Not Ready", "ALIGN"),
]

# Governance driver RAG (1-5, same rounding rule)
RAG = [(Decimal("3.5"), "Green"), (Decimal("2.5"), "Amber"), (Decimal("1.0"), "Red")]

# ALIGN to PROVE blockers, on the 1-5 equivalent score (strictly below)
BLOCKERS = [
    ("Governance and Risk", Decimal("3.0"), "risk without oversight"),
    ("Workforce Capability", Decimal("3.0"), "the workforce is not ready to run pilots"),
    ("Change Readiness", Decimal("3.0"), "people are likely to resist pilots"),
    ("Data Readiness", Decimal("2.5"), "pilots are likely to fail on data"),
]

REASSESS_DAYS = {"ALIGN": 90, "PROVE": 120, "SCALE": 180}


def dim(name, aliases=(), questions=(), canonical=None):
    return {"name": name, "aliases": list(aliases), "questions": list(questions),
            "canonical": canonical if canonical is not None else name}


INSTRUMENTS = {
    "readiness": {
        "title": "AI Readiness diagnostic",
        "scale": (1, 5),
        "offset": 0,
        "dimensions": [
            dim("Strategic Clarity", ["Strategy and Direction", "Strategy"]),
            dim("Data Readiness", ["Data and Technology", "Data"]),
            dim("Workforce Capability", ["Capability and Skills", "Workforce"]),
            dim("Governance and Risk", ["Risk Ethics Governance", "Governance", "Governance Risk"]),
            dim("Change Readiness", ["Change"]),
        ],
    },
    "mindshop": {
        "title": "AI Readiness diagnostic (Mindshop)",
        "scale": (2, 6),
        "offset": 1,
        # Locked question mapping: Mindshop does not ask questions in dimension order
        "dimensions": [
            dim("Strategy and Direction", ["Strategic Clarity"], ["Q1", "Q2", "Q3"], "Strategic Clarity"),
            dim("Capability and Skills", ["Workforce Capability"], ["Q4", "Q5", "Q6"], "Workforce Capability"),
            dim("Risk Ethics Governance", ["Governance and Risk", "Risk Ethics and Governance"],
                ["Q7", "Q8", "Q9"], "Governance and Risk"),
            dim("Data and Technology", ["Data Readiness"], ["Q10", "Q11", "Q12"], "Data Readiness"),
            dim("Use Case Maturity and Value", ["Use Case Maturity", "Use Case"], ["Q13", "Q14", "Q15"], ""),
        ],
    },
    "governance": {
        "title": "AI Governance Readiness diagnostic",
        "scale": (1, 5),
        "offset": 0,
        "dimensions": [
            # Every driver is part of the canonical Governance and Risk dimension
            dim(n, a, canonical="Governance and Risk") for n, a in [
                ("Leadership Commitment", ["Leadership Commitment and AI Vision"]),
                ("Policy and Compliance", ["Policy and Regulatory Compliance"]),
                ("Risk Management", ["Risk Identification and Management"]),
                ("Data Governance", ["Data Governance and Quality"]),
                ("Transparency", ["Transparency and Explainability"]),
                ("Human Oversight", ["Human Oversight and Control"]),
                ("Ethics and Fairness", []),
                ("Change Management", ["Change Management and Training"]),
                ("Monitoring and Improvement", ["Monitoring Review and Continuous Improvement"]),
            ]
        ],
        "rag": True,
    },
    "leadership": {
        "title": "AI Strategy Leadership diagnostic",
        "scale": (1, 5),
        "offset": 0,
        "dimensions": (
            [dim(f"Level {n}", [], [f"Level {n} Q{q}" for q in (1, 2, 3)], "") for n in range(1, 6)]
            + [dim("B1 Substitution Indicators", ["B1"], [f"B1 Q{q}" for q in (1, 2, 3)], ""),
               dim("B2 Augmentation Indicators", ["B2"], [f"B2 Q{q}" for q in (1, 2, 3)], ""),
               dim("B3 Intent Clarity", ["B3"], [f"B3 Q{q}" for q in (1, 2, 3)], "")]
            + [dim(name, [code], [f"{code} Q{q}" for q in (1, 2, 3)], canon) for code, name, canon in [
                ("C1", "C1 Strategic Vision and Clarity", "Strategic Clarity"),
                ("C2", "C2 Change Leadership", "Change Readiness"),
                ("C3", "C3 AI Literacy and Judgement", "Workforce Capability"),
                ("C4", "C4 Governance and Risk Management", "Governance and Risk"),
                ("C5", "C5 Culture and Psychological Safety", "Change Readiness"),
                ("C6", "C6 Operational and Data Readiness", "Data Readiness"),
                ("C7", "C7 Learning Experimentation and Adaptation", "Workforce Capability"),
            ]]
        ),
        "combinations": [
            ("C1 Strategic Vision and Clarity", "C2 Change Leadership",
             "Vision-Execution Gap: leaders see the destination but cannot yet move people there"),
            ("C3 AI Literacy and Judgement", "C5 Culture and Psychological Safety",
             "Capability-Culture Mismatch: knowledge without permission; caution blocks use"),
            ("C6 Operational and Data Readiness", "C4 Governance and Risk Management",
             "Data-Governance Paradox: infrastructure without oversight; liability building"),
        ],
    },
}

PRIORITY_ORDER = ["Governance and Risk", "Change Readiness", "Strategic Clarity"]


# ---------------------------------------------------------------------------
# Rounding, bands and stage
# ---------------------------------------------------------------------------

def d2(x):
    """Round to two decimals, halves up, as shown in reports."""
    return Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def to_1_5(score, offset):
    return d2(score) - Decimal(offset)


def band_for(score, offset=0):
    """Band and stage for a native score. Reads the score at one decimal place."""
    s = to_1_5(score, offset).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    for low, band, stage in BANDS:
        if s >= low:
            return band, stage
    return "Below scale - check input", "ALIGN"


def rag_for(score, offset=0):
    s = to_1_5(score, offset).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    for low, colour in RAG:
        if s >= low:
            return colour
    return "Red"


def num(x):
    return float(d2(x))


def one_dp(x, offset=0):
    """The 1-5 equivalent score as clients see it: one decimal, halves up."""
    return float(to_1_5(x, offset).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def stage_note(stage):
    if stage == "SCALE":
        return "Scores support SCALE; confirm a documented pilot outcome and an oversight body before saying so."
    return ""


# ---------------------------------------------------------------------------
# Reading the spreadsheet
# ---------------------------------------------------------------------------

def norm(text):
    text = str(text).lower().replace("&", " and ")
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return " ".join(text.split())


def read_rows(path):
    p = Path(path)
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        try:
            import openpyxl
        except ImportError:
            sys.exit("This is an Excel file and openpyxl is not installed. Save it as CSV and run again.")
        ws = openpyxl.load_workbook(p, read_only=True, data_only=True).active
        rows = list(ws.iter_rows(values_only=True))
        headers = [str(h) if h is not None else "" for h in rows[0]]
        return [dict(zip(headers, ["" if v is None else str(v) for v in r])) for r in rows[1:]
                if any(v not in (None, "") for v in r)]
    with open(p, newline="", encoding="utf-8-sig") as f:
        return [r for r in csv.DictReader(f) if any((v or "").strip() for v in r.values())]


def parse(path, key):
    inst = INSTRUMENTS[key]
    lo, hi = inst["scale"]
    rows = read_rows(path)
    if not rows:
        sys.exit(f"No data rows found in {path}.")
    headers = {norm(h): h for h in rows[0].keys()}
    notes = []
    label_col = next((headers[h] for h in ("respondent", "role", "participant", "name", "id")
                      if h in headers), None)

    plan = {}
    for d in inst["dimensions"]:
        found = next((headers[norm(n)] for n in [d["name"]] + d["aliases"] if norm(n) in headers), None)
        if found:
            plan[d["name"]] = ("column", found)
            continue
        qcols = [headers[norm(q)] for q in d["questions"] if norm(q) in headers]
        if qcols:
            plan[d["name"]] = ("questions", qcols)
            if len(qcols) < len(d["questions"]):
                notes.append(f"{d['name']}: only {len(qcols)} of {len(d['questions'])} question columns found.")
        else:
            plan[d["name"]] = None
            notes.append(f"{d['name']}: no matching column found; treated as not assessed.")

    def value(raw, where):
        raw = (raw or "").strip()
        if not raw:
            return None
        try:
            v = float(raw)
        except ValueError:
            notes.append(f"{where}: '{raw}' is not a number; ignored.")
            return None
        if not lo <= v <= hi:
            notes.append(f"{where}: {v} is outside the {lo}-{hi} scale; ignored.")
            return None
        return v

    respondents = []
    for i, row in enumerate(rows, start=1):
        label = (row.get(label_col) or "").strip() if label_col else ""
        label = label or f"Respondent {i}"
        scores = {}
        for d in inst["dimensions"]:
            how = plan[d["name"]]
            if how is None:
                scores[d["name"]] = None
            elif how[0] == "column":
                scores[d["name"]] = value(row.get(how[1]), f"{label}, {d['name']}")
            else:
                vals = [v for v in (value(row.get(c), f"{label}, {c}") for c in how[1]) if v is not None]
                scores[d["name"]] = statistics.mean(vals) if vals else None
        respondents.append({"label": label, "scores": scores})
    return respondents, notes


# ---------------------------------------------------------------------------
# Analysis
# ---------------------------------------------------------------------------

def canonical_of(key, name):
    return next(d["canonical"] for d in INSTRUMENTS[key]["dimensions"] if d["name"] == name)


def blockers_for(key, scores):
    inst = INSTRUMENTS[key]
    by_canon = {}
    for name, s in scores.items():
        c = canonical_of(key, name)
        if s is not None and c:
            by_canon.setdefault(c, []).append(s)
    found = []
    for canon, limit, why in BLOCKERS:
        if canon in by_canon:
            s = to_1_5(statistics.mean(by_canon[canon]), inst["offset"]).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
            if s < limit:
                found.append({"dimension": canon, "score_1_to_5": float(s),
                              "threshold": float(limit), "why": why})
    return found


def stage_with_blockers(band_stage, blockers):
    if band_stage in ("PROVE", "SCALE") and blockers:
        return "ALIGN"
    return band_stage


def analyse_individual(resp, key):
    inst = INSTRUMENTS[key]
    off = inst["offset"]
    scores = {k: v for k, v in resp["scores"].items() if v is not None}
    missing = [k for k, v in resp["scores"].items() if v is None]
    if not scores:
        return {"respondent": resp["label"], "error": "No valid scores."}
    overall = statistics.mean(scores.values())
    band, band_stage = band_for(overall, off)
    blockers = blockers_for(key, scores)
    stage = stage_with_blockers(band_stage, blockers)
    total = len(inst["dimensions"])
    confidence = ("Full" if not missing else "Partial" if len(scores) >= total / 2 else "Low")
    ranked = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
    bottom = sorted(ranked[-3:], key=lambda kv: (
        PRIORITY_ORDER.index(canonical_of(key, kv[0])) if canonical_of(key, kv[0]) in PRIORITY_ORDER else 9,
        kv[1]))
    result = {
        "respondent": resp["label"],
        "instrument": inst["title"],
        "scale": f"{inst['scale'][0]}-{inst['scale'][1]}",
        "overall_score": num(overall),
        "overall_1_to_5": float(to_1_5(overall, off)),
        "overall_shown_as": one_dp(overall, off),
        "band": band,
        "stage_from_band": band_stage,
        "stage": stage,
        "stage_note": stage_note(stage),
        "transition_blockers": blockers,
        "reassess_in_days": REASSESS_DAYS[stage],
        "reassess_target_range": [num(min(overall + x, inst["scale"][1])) for x in (0.5, 0.8)],
        "confidence": confidence,
        "not_assessed": missing,
        "dimensions": [{"dimension": k, "canonical": canonical_of(key, k) or "no direct equivalent",
                        "score": num(v), "band": band_for(v, off)[0]} for k, v in ranked],
        "top_3_strengths": [k for k, _ in ranked[:3]],
        "bottom_3_priorities": [k for k, _ in bottom],
    }
    if inst.get("rag"):
        result["rag"] = {k: rag_for(v, off) for k, v in scores.items()}
    if key == "leadership":
        result.update(leadership_extras(scores))
    return result


def leadership_extras(scores):
    out = {"section_scores": {}}
    for part, pattern in (("Part A Five Levels", r"Level \d"), ("Part B Strategic Orientation", r"B\d "),
                          ("Part C Leadership Capabilities", r"C\d ")):
        vals = [v for k, v in scores.items() if v is not None and re.match(pattern, k)]
        if vals:
            out["section_scores"][part] = num(statistics.mean(vals))
    b1, b2 = scores.get("B1 Substitution Indicators"), scores.get("B2 Augmentation Indicators")
    if b1 is not None and b2 is not None:
        gap = round((b2 - b1) * 12 / 5, 2)  # on a 0-12 scale
        if gap <= -5:
            reading = "Substitution-dominant: talent and culture risk"
        elif gap <= -1:
            reading = "Substitution-leaning: reorientation needed"
        elif gap <= 3:
            reading = "Balanced: healthy tension; monitor"
        elif gap <= 8:
            reading = "Augmentation-leaning: strong human-led orientation"
        else:
            reading = "Augmentation-dominant: check operational alignment"
        out["orientation_gap"] = {"value": gap, "reading": reading}
    alerts = []
    for high, low, text in INSTRUMENTS["leadership"]["combinations"]:
        h, lw = scores.get(high), scores.get(low)
        if h is not None and lw is not None and h >= 3.5 and lw <= 3.0:
            alerts.append({"alert": text, "high": [high, num(h)], "low": [low, num(lw)]})
    for name in ("C5 Culture and Psychological Safety", "C7 Learning Experimentation and Adaptation"):
        s = scores.get(name)
        if s is not None and s < 3.0:
            alerts.append({"alert": f"Low {name.split(' ', 1)[1]}: a ceiling on progress whatever the other scores",
                           "low": [name, num(s)]})
    if alerts:
        out["critical_combination_alerts"] = alerts
    return out


def consensus(sd, rng):
    by_sd = 0 if sd < 0.5 else 1 if sd < 1.0 else 2 if sd < 1.5 else 3
    by_rng = 0 if rng < 1.0 else 1 if rng < 2.0 else 2 if rng < 3.0 else 3
    return ["High", "Moderate", "Low", "Absent"][max(by_sd, by_rng)]


def analyse_group(respondents, key):
    inst = INSTRUMENTS[key]
    off = inst["offset"]
    total = len(inst["dimensions"])
    notes, kept = [], []
    for r in respondents:
        missing = sum(1 for v in r["scores"].values() if v is None)
        if missing > 0.3 * total:
            notes.append(f"{r['label']} left out: {missing} of {total} dimensions missing.")
        else:
            kept.append(r)
    if len(kept) < 3:
        notes.append(f"Only {len(kept)} usable respondents; a group reading needs at least 3. "
                     "Treat as individual results.")
    stats = {}
    for d in inst["dimensions"]:
        vals = [(r["label"], r["scores"][d["name"]]) for r in kept if r["scores"][d["name"]] is not None]
        if not vals:
            continue
        nums = [v for _, v in vals]
        mean = statistics.mean(nums)
        sd = statistics.stdev(nums) if len(nums) > 1 else 0.0
        rng = max(nums) - min(nums)
        outliers = [lab for lab, v in vals if sd and abs(v - mean) > 1.5 * sd]
        stats[d["name"]] = {
            "canonical": d["canonical"] or "no direct equivalent",
            "n": len(nums), "mean": num(mean), "median": num(statistics.median(nums)),
            "sd": num(sd), "min": num(min(nums)), "max": num(max(nums)), "range": num(rng),
            "consensus": consensus(float(d2(sd)), float(d2(rng))),
            "band": band_for(mean, off)[0],
            "outliers_over_1_5_sd": outliers,
        }
        if sd == 0 and len(nums) >= 3:
            notes.append(f"{d['name']}: every respondent gave the same score; check the "
                         "diagnostic was completed independently.")
    if not stats:
        return {"instrument": inst["title"], "error": "No valid scores.", "notes": notes}
    group_overall = statistics.mean(s["mean"] for s in stats.values())
    person_overall = [statistics.mean(v for v in r["scores"].values() if v is not None) for r in kept]
    band, band_stage = band_for(group_overall, off)
    dim_means = {k: s["mean"] for k, s in stats.items()}
    blockers = blockers_for(key, dim_means)
    stage = stage_with_blockers(band_stage, blockers)
    heat = [{"respondent": r["label"],
             **{k: (None if v is None else f"{rag_for(v, off)[0]} {num(v)}") for k, v in r["scores"].items()}}
            for r in kept]
    result = {
        "instrument": inst["title"],
        "scale": f"{inst['scale'][0]}-{inst['scale'][1]}",
        "respondents_used": len(kept),
        "group_overall_mean": num(group_overall),
        "overall_shown_as": one_dp(group_overall, off),
        "respondent_overall_median": num(statistics.median(person_overall)),
        "band": band,
        "stage_from_band": band_stage,
        "stage": stage,
        "stage_note": stage_note(stage),
        "transition_blockers": blockers,
        "reassess_in_days": REASSESS_DAYS[stage],
        "dimension_statistics": stats,
        "widest_disagreement": max(stats, key=lambda k: stats[k]["sd"]),
        "absent_consensus": [k for k, s in stats.items() if s["consensus"] == "Absent"],
        "heat_map_rag": heat,
        "heat_map_key": "Cells show the native score; colour from the 1-5 equivalent at one decimal: G green 3.5 and above, A amber 2.5 to 3.4, R red below 2.5",
        "notes": notes,
    }
    if key == "leadership":
        result.update(leadership_extras(dim_means))
    return result


def analyse_reassessment(before, after, key):
    a = analyse_group(before, key) if len(before) > 1 else analyse_individual(before[0], key)
    b = analyse_group(after, key) if len(after) > 1 else analyse_individual(after[0], key)

    def overall(x):
        return x.get("overall_score", x.get("group_overall_mean"))

    def dims(x):
        if "dimension_statistics" in x:
            return {k: s["mean"] for k, s in x["dimension_statistics"].items()}
        return {d["dimension"]: d["score"] for d in x.get("dimensions", [])}

    def direction(delta):
        return "up" if delta > 0.1 else "down" if delta < -0.1 else "steady"

    da, db = dims(a), dims(b)
    deltas = {k: {"before": da[k], "after": db[k], "change": num(db[k] - da[k]),
                  "direction": direction(db[k] - da[k])} for k in da if k in db}
    change = num(overall(b) - overall(a))
    return {
        "instrument": INSTRUMENTS[key]["title"],
        "before_overall": overall(a), "after_overall": overall(b),
        "overall_change": change, "overall_direction": direction(change),
        "band_before": a.get("band"), "band_after": b.get("band"),
        "stage_before": a.get("stage"), "stage_after": b.get("stage"),
        "dimension_changes": deltas,
        "most_improved": max(deltas, key=lambda k: deltas[k]["change"]) if deltas else None,
        "most_declined": (min(deltas, key=lambda k: deltas[k]["change"])
                          if deltas and min(d["change"] for d in deltas.values()) < 0 else None),
        "blockers_after": b.get("transition_blockers", []),
    }


# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description="GPS-AI diagnostic score analyser")
    ap.add_argument("--input", required=True, help="CSV or XLSX of results, one row per respondent")
    ap.add_argument("--compare", help="Second file (the later run) for a re-assessment")
    ap.add_argument("--instrument", required=True, choices=list(INSTRUMENTS))
    ap.add_argument("--mode", choices=["individual", "group", "reassessment"], default="individual")
    ap.add_argument("--output", default="analysis.json", help="Where to write the JSON result")
    args = ap.parse_args()

    respondents, notes = parse(args.input, args.instrument)
    if args.mode == "reassessment":
        if not args.compare:
            sys.exit("Re-assessment needs --compare with the later results.")
        later, notes2 = parse(args.compare, args.instrument)
        result = analyse_reassessment(respondents, later, args.instrument)
        notes += notes2
    elif args.mode == "group" or len(respondents) > 1:
        if args.mode != "group":
            notes.append("More than one row found, so a group analysis was run.")
            args.mode = "group"
        result = analyse_group(respondents, args.instrument)
    else:
        result = analyse_individual(respondents[0], args.instrument)
    result["input_notes"] = notes

    Path(args.output).write_text(json.dumps(result, indent=2, ensure_ascii=True), encoding="utf-8")
    print(f"{INSTRUMENTS[args.instrument]['title']} - {args.mode} - {len(respondents)} row(s) read")
    for n in notes:
        print(f"  note: {n}")
    for k in ("overall_score", "group_overall_mean", "overall_change", "band", "stage", "band_after", "stage_after"):
        if k in result:
            print(f"  {k}: {result[k]}")
    print(f"Written to {args.output}")


if __name__ == "__main__":
    main()
