# -*- coding: utf-8 -*-
"""
Builds the role-level Executive Briefing (Template C) from stream.json's
"executive_briefing" key. The briefing is a standard output of every role
stream (SKILL.md Step 5); skip this script only when Andrew has asked for
module-level files alone. See references/03-brand-and-document-types.md
for the template and references/05-content-schema.md for the schema.

Replaces "{year}" in the credential and running header/footer fields with
the current year, so the copyright year is computed, never typed. An older
stream.json written as "(c) Andrew Cooke, {year}" (with a comma) is printed
without the comma, as the contact skill's copyright default now reads
(Andrew, 13 Nov 2026).

Usage:
    python build_executive_briefing.py <stream.json> <out_dir>

Exits with status 2 and a plain message if the "executive_briefing" key is
missing, so a missing briefing is never mistaken for a successful build.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpsai_brand as b


YEAR_FIELDS = ("credential_line_2", "running_header",
               "running_footer_left", "running_footer_right")


def build(stream, out_dir):
    prog = stream["programme"]
    eb = stream.get("executive_briefing")
    if not eb:
        return None
    eb = dict(eb)
    year = str(b.CURRENT_YEAR)
    for key in YEAR_FIELDS:
        if key in eb:
            eb[key] = (eb[key].replace("\u00a9 Andrew Cooke, {year}",
                                       "\u00a9 Andrew Cooke {year}")
                              .replace("{year}", year))
    # The running footer must start with the contact skill's copyright line.
    line = b.copyright_line()
    right = eb.get("running_footer_right", "")
    if not (right == line or right.startswith(line + " ")):
        sys.exit('STOPPED, nothing built: "running_footer_right" must start with the copyright '
                 'line "' + line + '" (gps-ai-contact-and-cta-standards Section 1), but it reads "'
                 + right + '". Fix stream.json and build again.')

    doc = b.brief_new_document()
    b.brief_setup_sections(doc, eb["running_header"], eb["running_footer_left"],
                            eb["running_footer_right"])

    b.brief_build_cover_page(
        doc,
        title_label=eb["title_label"],
        title_main=eb["title_main"],
        title_sub=eb["title_sub"],
        signature_line=eb["signature_line"],
        cluster_line=eb["cluster_line"],
        footer_brand_line=f"GPS-AI  |  {b.CONTACT_WEBSITE}",
    )

    b.brief_h1(doc, "The Gist")
    for para_text in eb["gist"]:
        b.brief_body(doc, para_text)

    b.brief_h1(doc, "Why This Matters to You")
    for para_text in eb["why_this_matters"]:
        b.brief_body(doc, para_text)
    b.brief_callout_box(doc, eb["stakes_title"], [eb["stakes_text"]])
    b.spacer(doc, 4)

    b.brief_h1(doc, "The Regulatory Anchors")
    b.brief_anchors_table(doc, [tuple(row) for row in eb["regulatory_anchors"]])
    b.spacer(doc, 4)

    b.brief_h1(doc, "Your Governance Obligation")
    for para_text in eb["governance_obligation"]:
        b.brief_body(doc, para_text)

    b.brief_h1(doc, "Self-Assessment: Are You Ready?")
    b.brief_body(doc, eb["self_assessment_intro"])
    for item in eb["self_assessment"]:
        b.brief_checkbox(doc, item)

    b.brief_h1(doc, "The Question in Both Directions")
    b.brief_h2(doc, "What the Board Will Ask You")
    b.brief_callout_box(doc, "The sharp question", [eb["board_question"]])
    b.spacer(doc, 4)
    b.brief_body(doc, eb["board_question_explainer"])

    b.brief_h2(doc, "What You Should Ask Your Team")
    for item in eb["team_questions"]:
        b.brief_checkbox(doc, item)

    b.brief_h1(doc, "Cascading This to Your Team")
    b.brief_body(doc, eb["cascade_intro"])
    for item in eb["cascade_checks"]:
        b.brief_checkbox(doc, item)
    b.brief_body(doc, eb["cascade_closing"])

    b.brief_h1(doc, "Your Action Plan")
    for label, text in eb["action_plan"]:
        p = b.brief_para(doc, space_after=8)
        b.add_run(p, f"{label}:  ", size=10.5, color=b.NAVY, bold=True)
        b.add_run(p, text, size=10.5, color=b.LESSON_TEXT)

    b.brief_h1(doc, "Your Evidence Trail")
    b.brief_body(doc, eb["evidence_intro"])
    for item in eb["evidence_checks"]:
        b.brief_checkbox(doc, item)
    b.brief_body(doc, eb["evidence_closing"])

    b.brief_callout_box(doc, "A note on this briefing", [eb["disclaimer"]])

    b.spacer(doc, 6)
    # Name and title, then the Medium bio whole (read through bio.js; never from
    # the JSON: an old credential_line_1 there is ignored), then the contact line.
    p = b.brief_para(doc, space_after=2)
    b.add_run(p, b.CONTACT_NAME, size=10.5, color=b.NAVY, bold=True)
    m = b.medium_bio()
    for line in (m["credentials"], m["keynote"]):
        pm = b.brief_para(doc, space_after=2)
        b.add_run(pm, line, size=10.5, color=b.SLATE)
    p2 = b.brief_para(doc, space_after=2)
    b.add_run(p2, eb["credential_line_2"], size=10.5, color=b.SLATE)

    filename = f"{prog['filename_prefix']}_{prog['role_code']}_ExecutiveBriefing_v1_0.docx"
    out = os.path.join(out_dir, filename)
    b.save(doc, out)
    return out


def main():
    if len(sys.argv) != 3:
        print("Usage: python build_executive_briefing.py <stream.json> <out_dir>")
        sys.exit(1)
    stream_path, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    with open(stream_path, "r", encoding="utf-8") as f:
        stream = json.load(f)
    out = build(stream, out_dir)
    if not out:
        print("No Executive Briefing built: stream.json has no 'executive_briefing' key. "
              "The briefing is a standard output - add the key (see "
              "references/05-content-schema.md), or skip this script only if Andrew "
              "asked for module-level files alone.")
        sys.exit(2)
    print(out)


if __name__ == "__main__":
    main()
