# -*- coding: utf-8 -*-
"""
Builds one Lesson_and_KnowledgeCheck.docx (Template B) per module in
stream.json. See references/03-brand-and-document-types.md for the
template and references/05-content-schema.md for the schema.

Usage:
    python build_lesson.py <stream.json> <out_dir>
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpsai_brand as b

TEXT = b.LESSON_TEXT


def outcomes_for(mod):
    for num, stype, title, bullets in mod["slide_outline"]:
        if title.strip().lower().startswith("by the end of this module"):
            return bullets
    return []


def build_for(mod, prog, module_code_no_hyphen):
    doc = b.new_document()
    b.h1(doc, mod["module_title"], color=b.NAVY, size=17)
    b.body(doc, (
        f"Multimedia teaching lesson and knowledge check for {mod['module_code']}, part of "
        f"the {prog['programme_name']} ({prog['stream_name']})."
    ), color=TEXT, italic=True)

    b.h2(doc, "Multimedia teaching lesson", color=b.NAVY, size=13)
    b.body(doc, f"Lesson name: {mod['module_title']}", color=TEXT)
    b.body(doc, f"Stream: {prog['stream_name']}. Module: {mod['module_code']}. "
                f"Stage: {mod['stage']}.", color=TEXT)
    b.rule(doc)

    lx = mod["lesson_extra"]

    b.h2(doc, "Module introduction", color=b.NAVY, size=12.5)
    b.body(doc, lx["module_intro"], color=TEXT)
    b.rule(doc)

    b.h2(doc, "In this module", color=b.NAVY, size=12.5)
    b.body(doc, "By the end of this module you will be able to:", color=TEXT)
    for item in outcomes_for(mod):
        b.bullet(doc, item, color=TEXT)
    b.rule(doc)

    b.h2(doc, "Your resources", color=b.NAVY, size=12.5)
    ts = mod["tool_spec"]
    b.body(doc, (
        f"This module includes a downloadable transcript, slide deck, audio version, and "
        f"an executive-ready companion tool - the {ts['tool_name']}. {ts['purpose']} The "
        f"companion tool stands on its own and can be taken into an executive team or "
        f"board meeting independently of the video."
    ), color=TEXT)
    b.rule(doc)

    b.h2(doc, "Executive AI Implementation Log prompt", color=b.NAVY, size=12.5)
    outro = mod["outro"]
    b.callout_box(doc, [
        f"Open your Executive AI Implementation Log and complete the {mod['module_code']} row.",
        "",
        f"Implementation action: {outro['action']}",
        "",
        "Priority: set High, Medium or Low for your organisation",
        "",
        "Status: Not started, In progress, or Complete",
        "",
        "Target date: [insert date]",
    ])
    b.rule(doc)

    b.h2(doc, "Glossary", color=b.NAVY, size=12.5)
    b.body(doc, "Key terms from this module:", color=TEXT)
    for term, definition in lx["glossary"]:
        b.bullet(doc, f"{term} - {definition}", color=TEXT)
    b.rule(doc)

    b.h2(doc, "Leadership Takeaway", color=b.NAVY, size=12.5)
    b.body(doc, lx["takeaway"], color=TEXT)
    b.rule(doc)

    b.h2(doc, "Knowledge check call to action", color=b.NAVY, size=12.5)
    b.body(doc, "You are ready for the knowledge check. It is three short scenario "
                "questions. You need two of three to continue, and you can retake it as "
                "many times as you need.", color=TEXT)
    b.rule(doc)

    b.h2(doc, "Next step", color=b.NAVY, size=12.5)
    b.body(doc, lx["next_step"], color=TEXT)

    b.page_break(doc)
    b.h1(doc, "Knowledge check (draft for review)", color=b.NAVY, size=15)
    b.body(doc, f"Lesson name: {mod['module_code']} Knowledge Check", color=TEXT)
    b.body(doc, "Settings: two-of-three pass threshold, unlimited retakes.", color=TEXT)
    b.spacer(doc, 4)

    for kc in mod["knowledge_checks"]:
        lines = [f"Scenario: {kc['scenario']}", ""]
        for letter, opt_text, correct in kc["options"]:
            lines.append(f"{letter}. {opt_text}")
        lines.append("")
        correct_letter = next(l for l, _, c in kc["options"] if c)
        lines.append(f"Correct answer: {correct_letter}")
        lines.append("")
        lines.append("Explanation")
        lines.append(kc["rationale"])
        b.callout_box(doc, lines, title=kc["title"])
        b.spacer(doc, 8)

    filename = f"{prog['filename_prefix']}_{module_code_no_hyphen}_Lesson_and_KnowledgeCheck_v1_0.docx"
    return doc, filename


def main():
    if len(sys.argv) != 3:
        print("Usage: python build_lesson.py <stream.json> <out_dir>")
        sys.exit(1)
    stream_path, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    with open(stream_path, "r", encoding="utf-8") as f:
        stream = json.load(f)

    prog = stream["programme"]
    for mod in stream["modules"]:
        module_code_no_hyphen = mod["module_code"].replace("-", "")
        doc, filename = build_for(mod, prog, module_code_no_hyphen)
        out = os.path.join(out_dir, filename)
        b.save(doc, out)
        print(out)


if __name__ == "__main__":
    main()
