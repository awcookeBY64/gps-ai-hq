# -*- coding: utf-8 -*-
"""
Builds the GPS-AI Stream Production Package (Template A) from a stream.json
file - see references/05-content-schema.md for the schema and
references/03-brand-and-document-types.md for the template this follows.

Usage:
    python build_stream_package.py <stream.json> <out_dir>
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpsai_brand as b
from docx.shared import Cm


def sign_off(doc):
    """Title, the Medium bio (read through gpsai_brand.medium_bio()) and contact line."""
    m = b.medium_bio()
    for line in (b.CONTACT_TITLE, m["credentials"], m["keynote"],
                 f"{b.CONTACT_WEBSITE} {b.CONTACT_EMAIL}"):
        b.body(doc, line, size=9.5, color=b.SECONDARY)


def build(stream, out_dir):
    prog = stream["programme"]
    pkg = stream["stream_package"]
    modules = stream["modules"]

    doc = b.new_document()
    b.add_branded_header(doc, prog["programme_name"], pkg["stream_title"], "INTERNAL | v1.0")
    b.add_branded_footer(doc)

    b.h1(doc, "GPS-AI", size=13, color=b.SECONDARY)
    b.h1(doc, prog["programme_name"], size=13, color=b.TEAL)
    b.h1(doc, pkg["stream_title"], size=20)
    b.body(doc, pkg["stream_subtitle"], size=11, color=b.SECONDARY, italic=True)
    b.body(doc, pkg["build_tag"], size=9.5, color=b.SECONDARY)
    b.spacer(doc, 6)

    b.data_table(doc, ["Module", "Title", "Companion Tool"], pkg["module_summary_rows"],
                 col_widths=[Cm(2.2), Cm(9.8), Cm(5.0)])
    b.spacer(doc, 10)

    b.body(doc, pkg["intro_paragraph"])
    b.spacer(doc, 6)
    b.field_table(doc, pkg["summary_rows"], label_w=Cm(4.4), value_w=Cm(12.6))
    b.spacer(doc, 6)
    b.body(doc, "Andrew Cooke", size=10.5)
    sign_off(doc)
    b.spacer(doc, 4)
    b.body(doc, "INTERNAL PRODUCTION DOCUMENT", bold=True, size=9.5, color=b.DANGER)

    for mod in modules:
        b.page_break(doc)
        b.h1(doc, f"{mod['module_code']} - {mod['module_title']}", size=15)
        b.body(doc, (
            f"Stage: {mod['stage']} | Maps to: {mod['board_maps']} | "
            f"C.L.A.R.I.T.Y.: {mod['clarity']}"
        ), italic=True, color=b.SECONDARY, size=9.5)

        # Artefact 1: Teleprompter script
        b.h2(doc, "ARTEFACT 1 - TELEPROMPTER SCRIPT (DESCRIPT)")
        sh = mod["script_header"]
        b.body(doc, f"Module: {mod['module_code']} | {prog['stream_name']} | "
                    f"Target: {sh['target']}", size=9.5, color=b.SECONDARY)
        b.body(doc, sh["presenter"], size=9.5, color=b.SECONDARY)
        b.spacer(doc, 4)
        for slide_no, text in mod["script_slides"]:
            b.h3(doc, f"--- {slide_no} ---", size=9.5, color=b.TEAL)
            b.body(doc, text, size=10)

        # Artefact 2: Think/Feel/Do arc
        b.h2(doc, "ARTEFACT 2 - THINK / FEEL / DO DELIVERY ARC")
        b.data_table(
            doc,
            ["Delivery Beat", "Think (Cognitive)", "Feel (Emotional)", "Do (Behavioural)"],
            mod["arc_rows"],
            col_widths=[Cm(3.0), Cm(4.6), Cm(4.4), Cm(4.6)],
        )

        # Artefact 3: Slide outline
        b.h2(doc, "ARTEFACT 3 - SLIDE OUTLINE FOR GAMMA")
        b.body(doc, "Paste-ready Gamma entries. textMode: preserve. exportAs: pptx. Adjust "
                    "theme colours in Gamma editor after generation.", size=9.5, color=b.SECONDARY)
        slide_rows = []
        for num, stype, title, bullets in mod["slide_outline"]:
            bullet_text = " | ".join(bullets)
            slide_rows.append((num, f"{stype}\n{title}", bullet_text))
        b.data_table(doc, ["Slide", "Type + Title", "Content Bullets and Visual Direction"],
                     slide_rows, col_widths=[Cm(1.2), Cm(4.0), Cm(11.4)])

        # Artefact 4: Production and speaker notes
        b.h2(doc, "ARTEFACT 4 - PRODUCTION AND SPEAKER NOTES")
        b.body(doc, mod["production_notes"])

        # Artefact 5: Companion tool spec
        ts = mod["tool_spec"]
        b.h2(doc, "ARTEFACT 5 - COMPANION TOOL (.docx)")
        tool_rows = [
            ("Tool name", ts["tool_name"]),
            ("Tool type", ts["tool_type"]),
            ("Purpose", ts["purpose"]),
            ("WHEN", ts["when"]),
            ("WHO", ts["who"]),
            ("WHAT NEXT", ts["what_next"]),
            ("Board prompt", ts["board_prompt"]),
            ("Output filename", ts["output_filename"]),
        ]
        b.field_table(doc, tool_rows, label_w=Cm(3.6), value_w=Cm(13.0))

        # Artefact 6: Knowledge checks
        b.h2(doc, "ARTEFACT 6 - SCENARIO KNOWLEDGE CHECKS")
        b.body(doc, "Standard: three scenario-based checks. Two-of-three pass threshold. "
                    "Unlimited retakes.", size=9.5, color=b.SECONDARY)
        for kc in mod["knowledge_checks"]:
            b.h3(doc, kc["title"])
            b.body(doc, "Scenario: " + kc["scenario"])
            for letter, opt_text, correct in kc["options"]:
                suffix = " - CORRECT" if correct else ""
                b.bullet(doc, f"{letter}. {opt_text}{suffix}")
            b.body(doc, "Rationale: " + kc["rationale"], italic=True, color=b.SECONDARY)

        # Artefact 7: Module outro prompt
        b.h2(doc, "ARTEFACT 7 - MODULE OUTRO PROMPT")
        outro = mod["outro"]
        outro_rows = [
            ("Outro script (spoken)", (
                f"Before you move on, open your Executive AI Implementation Log and "
                f"complete the {prog['stream_name']}, {mod['module_code']} row. Record: "
                f"{outro['action']} Name the owner. Set a target date. That is your "
                f"evidence.")),
            ("Log row reference", outro["log_row"]),
            ("Action to record", outro["action"]),
            ("Owner column", outro["owner_note"]),
            ("C.L.A.R.I.T.Y. / Stage anchor", f"{mod['stage']} | {mod['clarity']}"),
            ("Priority category", outro["priority"]),
            ("Status on completion", "Not started - record date when action is completed"),
            ("Platform lesson note", (
                f"Display below the video: \"Your {mod['module_code']} Implementation Log "
                f"action: {outro['action']} Complete this before moving to the next "
                f"module.\"")),
        ]
        b.field_table(doc, outro_rows, label_w=Cm(4.2), value_w=Cm(12.4))

        # Artefact 8: Production tracker row
        b.h2(doc, "ARTEFACT 8 - PRODUCTION TRACKER ROW")
        # tracker_row is in the schema (references/05); older stream.json
        # files may lack it, so fall back to the module's own code and title.
        tr = mod.get("tracker_row") or {"module": mod["module_code"],
                                        "title": mod["module_title"]}
        title = tr["title"]
        short_title = title[:40] + ("..." if len(title) > 40 else "")
        b.data_table(doc, ["Module", "Title", "Stream", "Script", "Arc", "Slides", "Notes",
                            "Tool", "Checks", "Outro", "QA", "Status"],
                     [[tr["module"], short_title, prog["stream_name"], "Done", "Done", "Gamma",
                       "Done", "Done", "3 of 3", "Done", "Pass", "Complete"]],
                     col_widths=[Cm(1.6)] * 12)

    # Four-pass review log
    b.page_break(doc)
    b.h1(doc, f"Four-Pass Review Log - {pkg['stream_title']}", size=15)
    b.body(doc, "Standing quality standard: source fidelity, governance precision, British "
                "English, fresh-eyes MECE.", italic=True, color=b.SECONDARY)
    b.data_table(doc, ["Pass", "Focus", "Improvements applied"], pkg["review_log"],
                 col_widths=[Cm(1.6), Cm(3.2), Cm(12.2)])

    b.h1(doc, "Version Log", size=13)
    b.data_table(doc, ["Code", "Document", "Version", "Date", "Built By"],
                 [pkg["version_log_row"]],
                 col_widths=[Cm(2.4), Cm(9.0), Cm(1.8), Cm(2.0), Cm(1.8)])
    b.spacer(doc, 8)
    b.body(doc, "INTERNAL PRODUCTION DOCUMENT", bold=True, size=9.5, color=b.DANGER)
    b.body(doc, "Andrew Cooke", size=9.5, color=b.SECONDARY)
    sign_off(doc)

    filename = f"{prog['filename_prefix']}_{prog['role_code']}_StreamProductionPackage_v1_0.docx"
    out = os.path.join(out_dir, filename)
    b.save(doc, out)
    return out


def main():
    if len(sys.argv) != 3:
        print("Usage: python build_stream_package.py <stream.json> <out_dir>")
        sys.exit(1)
    stream_path, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    with open(stream_path, "r", encoding="utf-8") as f:
        stream = json.load(f)
    out = build(stream, out_dir)
    print(out)


if __name__ == "__main__":
    main()
