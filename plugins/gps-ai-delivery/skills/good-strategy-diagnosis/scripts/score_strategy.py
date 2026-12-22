#!/usr/bin/env python3
"""
Strategy Quality Score Calculator
good-strategy-diagnosis skill — scripts/score_strategy.py

Calculates a 0-100 Strategy Quality Score from hallmark ratings and
kernel completeness. Produces a scored report suitable for client delivery.

Usage:
    python scripts/score_strategy.py --interactive
    python scripts/score_strategy.py --json '{"h1":1,"h2":0,"h3":1,"h4":0.5,"diag":1,"policy":0.5,"action":0}'
    python scripts/score_strategy.py --help

Output: JSON score object + formatted text report
"""

import argparse
import json
import sys
from dataclasses import dataclass
from typing import Optional


# ── Scoring weights ────────────────────────────────────────────────────────
# Section 1: Bad Strategy Detection  (40 pts max, 10 per hallmark)
# Section 2: Kernel Completeness     (45 pts max, 15 per element)
# Section 3: Coherence Bonus         (15 pts max)
# Total: 100 pts

HALLMARK_WEIGHT = 10   # each of 4 hallmarks
KERNEL_WEIGHT = 15     # each of 3 kernel elements
COHERENCE_WEIGHT = 10  # actions reinforce each other
CONSTRAINT_WEIGHT = 5  # policy genuinely constrains

# Rating scale: 0=fail, 0.5=partial, 1=pass
RATINGS = {0: "Fail", 0.5: "Partial", 1: "Pass"}

HALLMARK_LABELS = [
    "H1 — No Fluff",
    "H2 — Faces the Challenge",
    "H3 — Strategy (not Goals)",
    "H4 — Objectives Quality",
]

KERNEL_LABELS = [
    "Diagnosis present and specific",
    "Guiding Policy constrains options",
    "Coherent Actions (mutually reinforcing)",
]


@dataclass
class StrategyScore:
    # Hallmarks (0, 0.5, or 1 each)
    h1_no_fluff: float
    h2_faces_challenge: float
    h3_strategy_not_goals: float
    h4_objectives_quality: float
    # Kernel elements (0, 0.5, or 1 each)
    diagnosis_present: float
    policy_present: float
    action_present: float
    # Coherence bonuses (0, 0.5, or 1)
    actions_reinforce: float
    policy_constrains: float
    # Metadata
    organisation: str = "Organisation"
    auditor: str = ""
    notes: str = ""

    def section1_score(self) -> float:
        """Bad Strategy Detection: 40 pts max."""
        return (
            self.h1_no_fluff * HALLMARK_WEIGHT
            + self.h2_faces_challenge * HALLMARK_WEIGHT
            + self.h3_strategy_not_goals * HALLMARK_WEIGHT
            + self.h4_objectives_quality * HALLMARK_WEIGHT
        )

    def section2_score(self) -> float:
        """Kernel Completeness: 45 pts max."""
        return (
            self.diagnosis_present * KERNEL_WEIGHT
            + self.policy_present * KERNEL_WEIGHT
            + self.action_present * KERNEL_WEIGHT
        )

    def section3_score(self) -> float:
        """Coherence Bonus: 15 pts max."""
        return (
            self.actions_reinforce * COHERENCE_WEIGHT
            + self.policy_constrains * CONSTRAINT_WEIGHT
        )

    def total_score(self) -> int:
        return round(self.section1_score() + self.section2_score() + self.section3_score())

    def verdict(self) -> str:
        score = self.total_score()
        if score >= 80:
            return "Good Strategy"
        elif score >= 60:
            return "Weak Strategy"
        elif score >= 40:
            return "Poor Strategy"
        else:
            return "Bad Strategy"

    def verdict_guidance(self) -> str:
        score = self.total_score()
        if score >= 80:
            return "Deploy with confidence. Monitor quarterly."
        elif score >= 60:
            return "Specific fixes needed before deployment. See critical gaps below."
        elif score >= 40:
            return "Substantial rework required. Run Mode C (Diagnosis) first."
        else:
            return "Start over with a proper diagnosis. Do not try to polish this."

    def critical_gaps(self) -> list[str]:
        gaps = []
        if self.h2_faces_challenge < 1:
            gaps.append("No challenge named — the central failure of bad strategy")
        if self.diagnosis_present < 0.5:
            gaps.append("Diagnosis absent — cannot design a guiding policy without one")
        if self.h3_strategy_not_goals < 1:
            gaps.append("Goals mistaken for strategy — replace targets with an approach")
        if self.policy_present < 0.5:
            gaps.append("Guiding policy absent — nothing to coordinate action around")
        if self.h1_no_fluff < 1:
            gaps.append("Significant fluff — strip Sunday words before proceeding")
        if self.action_present < 0.5:
            gaps.append("Coherent action absent — strategy has no 'punch'")
        if self.actions_reinforce < 0.5:
            gaps.append("Actions are a list, not a design — apply coherence test")
        if self.policy_constrains < 0.5:
            gaps.append("Policy does not constrain — it rules nothing out")
        return gaps[:3]  # top 3 only

    def to_dict(self) -> dict:
        return {
            "organisation": self.organisation,
            "total_score": self.total_score(),
            "verdict": self.verdict(),
            "section1_bad_strategy_detection": round(self.section1_score()),
            "section2_kernel_completeness": round(self.section2_score()),
            "section3_coherence_bonus": round(self.section3_score()),
            "hallmarks": {
                "h1_no_fluff": self.h1_no_fluff,
                "h2_faces_challenge": self.h2_faces_challenge,
                "h3_strategy_not_goals": self.h3_strategy_not_goals,
                "h4_objectives_quality": self.h4_objectives_quality,
            },
            "kernel": {
                "diagnosis_present": self.diagnosis_present,
                "policy_present": self.policy_present,
                "action_present": self.action_present,
            },
            "coherence": {
                "actions_reinforce": self.actions_reinforce,
                "policy_constrains": self.policy_constrains,
            },
            "critical_gaps": self.critical_gaps(),
        }


def format_rating_bar(score: float, max_score: float) -> str:
    """Visual bar for score display."""
    pct = score / max_score if max_score > 0 else 0
    filled = round(pct * 20)
    return f"[{'█' * filled}{'░' * (20 - filled)}] {round(score)}/{round(max_score)}"


def format_rating(val: float) -> str:
    if val >= 1:
        return "✅ Pass"
    elif val >= 0.5:
        return "⚠️  Partial"
    else:
        return "❌ Fail"


def generate_report(score: StrategyScore) -> str:
    total = score.total_score()
    lines = [
        "=" * 60,
        f"STRATEGY QUALITY SCORE REPORT",
        f"Organisation: {score.organisation}",
        "=" * 60,
        "",
        f"  TOTAL SCORE:  {total}/100",
        f"  VERDICT:      {score.verdict()}",
        f"  GUIDANCE:     {score.verdict_guidance()}",
        "",
        "-" * 60,
        "SECTION 1: Bad Strategy Detection          (40 pts max)",
        "-" * 60,
        f"  {format_rating_bar(score.section1_score(), 40)}",
        "",
    ]
    hallmark_vals = [
        score.h1_no_fluff,
        score.h2_faces_challenge,
        score.h3_strategy_not_goals,
        score.h4_objectives_quality,
    ]
    for label, val in zip(HALLMARK_LABELS, hallmark_vals):
        lines.append(f"  {format_rating(val)}  {label}")
    lines += [
        "",
        "-" * 60,
        "SECTION 2: Kernel Completeness             (45 pts max)",
        "-" * 60,
        f"  {format_rating_bar(score.section2_score(), 45)}",
        "",
    ]
    kernel_vals = [score.diagnosis_present, score.policy_present, score.action_present]
    for label, val in zip(KERNEL_LABELS, kernel_vals):
        lines.append(f"  {format_rating(val)}  {label}")
    lines += [
        "",
        "-" * 60,
        "SECTION 3: Coherence Bonus                 (15 pts max)",
        "-" * 60,
        f"  {format_rating_bar(score.section3_score(), 15)}",
        "",
        f"  {format_rating(score.actions_reinforce)}  Actions reinforce each other",
        f"  {format_rating(score.policy_constrains)}  Policy genuinely constrains options",
        "",
    ]
    gaps = score.critical_gaps()
    if gaps:
        lines += [
            "=" * 60,
            "CRITICAL GAPS (top 3 — address in this order)",
            "=" * 60,
        ]
        for i, gap in enumerate(gaps, 1):
            lines.append(f"  {i}. {gap}")
    lines += [
        "",
        "=" * 60,
        "SCORE INTERPRETATION",
        "=" * 60,
        "  80-100  Good Strategy    — deploy with confidence",
        "  60-79   Weak Strategy    — targeted fixes needed",
        "  40-59   Poor Strategy    — substantial rework required",
        "  0-39    Bad Strategy     — start over with diagnosis",
        "",
        "Next step: good-strategy-diagnosis skill",
        "  < 60: Run Mode C (Diagnosis) first",
        "  60+:  Run Mode B (Kernel Builder) to fix gaps",
        "  80+:  Run Mode D (Power Scan) to strengthen",
        "=" * 60,
    ]
    if score.notes:
        lines += ["", f"Notes: {score.notes}"]
    return "\n".join(lines)


def interactive_mode() -> StrategyScore:
    """Walk the user through rating each dimension interactively."""
    print("\n=== STRATEGY QUALITY SCORE — Interactive Mode ===\n")
    print("Rate each dimension: 0 = Fail, 0.5 = Partial, 1 = Pass\n")

    org = input("Organisation name: ").strip() or "Organisation"

    def get_rating(prompt: str) -> float:
        while True:
            val = input(f"  {prompt} [0 / 0.5 / 1]: ").strip()
            try:
                f = float(val)
                if f in (0, 0.5, 1):
                    return f
            except ValueError:
                pass
            print("  Enter 0, 0.5, or 1")

    print("\n── HALLMARKS ─────────────────────────────────────")
    h1 = get_rating("No fluff (clear language, no Sunday words)")
    h2 = get_rating("Faces the challenge (problem named specifically)")
    h3 = get_rating("Strategy not goals (approach described, not targets)")
    h4 = get_rating("Objectives quality (achievable, not blue-sky)")

    print("\n── KERNEL ────────────────────────────────────────")
    diag = get_rating("Diagnosis present and specific")
    policy = get_rating("Guiding policy present")
    action = get_rating("Coherent actions present")

    print("\n── COHERENCE ─────────────────────────────────────")
    reinforce = get_rating("Actions reinforce each other (not a list)")
    constrain = get_rating("Policy genuinely constrains options")

    notes = input("\nNotes (optional): ").strip()

    return StrategyScore(
        h1_no_fluff=h1,
        h2_faces_challenge=h2,
        h3_strategy_not_goals=h3,
        h4_objectives_quality=h4,
        diagnosis_present=diag,
        policy_present=policy,
        action_present=action,
        actions_reinforce=reinforce,
        policy_constrains=constrain,
        organisation=org,
        notes=notes,
    )


def main():
    parser = argparse.ArgumentParser(
        description="Strategy Quality Score Calculator — good-strategy-diagnosis skill"
    )
    parser.add_argument("--interactive", action="store_true", help="Interactive mode")
    parser.add_argument("--json", type=str, help="JSON string with rating values")
    parser.add_argument("--output-json", action="store_true", help="Output JSON instead of text")
    args = parser.parse_args()

    if args.interactive:
        score = interactive_mode()
    elif args.json:
        data = json.loads(args.json)
        score = StrategyScore(
            h1_no_fluff=data.get("h1", 0),
            h2_faces_challenge=data.get("h2", 0),
            h3_strategy_not_goals=data.get("h3", 0),
            h4_objectives_quality=data.get("h4", 0),
            diagnosis_present=data.get("diag", 0),
            policy_present=data.get("policy", 0),
            action_present=data.get("action", 0),
            actions_reinforce=data.get("reinforce", 0),
            policy_constrains=data.get("constrain", 0),
            organisation=data.get("org", "Organisation"),
            notes=data.get("notes", ""),
        )
    else:
        parser.print_help()
        print("\nExample:")
        print('  python scripts/score_strategy.py --json \'{"h1":1,"h2":0,"h3":0.5,"h4":0,"diag":0,"policy":0,"action":0,"reinforce":0,"constrain":0,"org":"Acme Corp"}\'')
        sys.exit(0)

    if args.output_json:
        print(json.dumps(score.to_dict(), indent=2))
    else:
        print(generate_report(score))
        if not args.output_json:
            print(f"\nJSON output: {json.dumps(score.to_dict())}")


if __name__ == "__main__":
    main()
