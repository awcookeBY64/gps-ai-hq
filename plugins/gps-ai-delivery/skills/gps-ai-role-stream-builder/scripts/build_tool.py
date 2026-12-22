# -*- coding: utf-8 -*-
"""
Builds one companion Tool document (Template A) per module in stream.json,
using the generic block renderer so each tool's bespoke internal structure
(a charter's domain table, a register's risk table, a scorecard's value
table) is described declaratively rather than hand-coded per tool. See
references/05-content-schema.md ("Tool doc blocks") for the block JSON
shape and references/03-brand-and-document-types.md for the template.

Usage:
    python build_tool.py <stream.json> <out_dir>
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gpsai_brand as b
from docx.shared import Cm


def build_for(mod, prog):
    ts = mod["tool_spec"]
    doc = b.new_document()
    b.add_branded_header(doc, prog["programme_name"], ts["tool_name"],
                          f"{mod['module_code']} | v1.0")
    b.add_branded_footer(doc)

    b.h1(doc, ts["tool_name"], size=17)
    b.body(doc, f"{ts['tool_type']} | Companion to {mod['module_code']} - "
                f"{mod['module_title']}", italic=True, color=b.SECONDARY)
    b.spacer(doc, 4)

    b.h2(doc, "Purpose")
    b.body(doc, ts["purpose"])

    b.field_table(doc, [
        ("When to use", ts["when"]),
        ("Who completes it", ts["who"]),
        ("What happens next", ts["what_next"]),
    ], label_w=Cm(3.6), value_w=Cm(13.0))
    b.spacer(doc, 6)

    if ts.get("blocks"):
        b.render_blocks(doc, ts["blocks"])

    b.callout_box(doc, [ts["board_prompt"]], title="Board prompt")
    b.spacer(doc, 6)
    b.body(doc, f"Stream: {prog['stream_name']} | Stage: {mod['stage']} | "
                f"C.L.A.R.I.T.Y.: {mod['clarity']}", size=9, color=b.SECONDARY)

    return doc, ts["output_filename"]


def main():
    if len(sys.argv) != 3:
        print("Usage: python build_tool.py <stream.json> <out_dir>")
        sys.exit(1)
    stream_path, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    with open(stream_path, "r", encoding="utf-8") as f:
        stream = json.load(f)

    prog = stream["programme"]
    for mod in stream["modules"]:
        doc, filename = build_for(mod, prog)
        out = os.path.join(out_dir, filename)
        b.save(doc, out)
        print(out)


if __name__ == "__main__":
    main()
