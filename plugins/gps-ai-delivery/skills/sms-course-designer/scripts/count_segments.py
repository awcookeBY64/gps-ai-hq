#!/usr/bin/env python3
"""Count characters, encoding and SMS segments for course messages.

Usage:
  python3 count_segments.py messages.md        # every ~~~text block in a Markdown file
  python3 count_segments.py --text "Message"   # one message; write \n for a line break
  python3 count_segments.py --bible production-bible.md   # also compare with the Bible's stated labels

A message is the text inside a ~~~text ... ~~~ fence. Line breaks count as one character each.
GSM-7: 160 chars in one segment, otherwise 153 per segment; extended characters count 2.
UCS-2 (any character outside GSM-7): 70 in one segment, otherwise 67 per segment;
emoji and some other characters take two UCS-2 units.
Placeholders such as [SHORTLINK] or [N] are flagged: substitute realistic values and recount,
because brackets count double in GSM-7 and placeholder text differs in length from the real value.
Extended characters cannot be split across segments, which can occasionally add one segment.
"""
import argparse
import math
import re
import sys

GSM_BASIC = set(
    "@£$¥èéùìòÇ\nØø\rÅåΔ_ΦΓΛΩΠΨΣΘΞÆæßÉ !\"#¤%&'()*+,-./0123456789:;<=>?"
    "¡ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÑÜ§¿abcdefghijklmnopqrstuvwxyzäöñüà"
)
GSM_EXTENDED = set("^{}\\[~]|€\f")


def analyse(msg):
    bad = sorted({c for c in msg if c not in GSM_BASIC and c not in GSM_EXTENDED})
    if bad:
        units, single, multi, enc = len(msg.encode("utf-16-le")) // 2, 70, 67, "UCS-2"
    else:
        units = sum(2 if c in GSM_EXTENDED else 1 for c in msg)
        single, multi, enc = 160, 153, "GSM-7"
    segs = 1 if units <= single else math.ceil(units / multi)
    return len(msg), units, enc, segs, bad


def describe(n, units, enc, segs, bad, msg):
    s = f"{n:5d} chars"
    if units != n:
        s += f" ({units} units)"
    s += f" | {segs} seg | {enc:5s}"
    if bad:
        s += f" | NON-GSM: {bad}"
    if re.search(r"\[[A-Z_][^\]]*\]", msg):
        s += " | PLACEHOLDER: recount with real values"
    return s


def blocks(text):
    return re.findall(r"(?:\*\*([^*\n]+)\*\*\s*\n\s*\n)?~~~text\n(.*?)\n~~~", text, re.S)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?")
    ap.add_argument("--text")
    ap.add_argument("--bible", action="store_true", help="compare with stated 'N chars | N segs' labels")
    a = ap.parse_args()
    if a.text is not None:
        msg = a.text.replace("\\n", "\n")
        print(describe(*analyse(msg), msg).strip())
        return
    if not a.file:
        ap.error("give a file or --text")
    text = open(a.file, encoding="utf-8").read()
    mism = 0
    for title, body in blocks(text):
        n, units, enc, segs, bad = analyse(body)
        label = (title or body[:50].replace("\n", " ")).strip()
        line = describe(n, units, enc, segs, bad, body) + f" | {label[:90]}"
        if a.bible and title:
            m = re.search(r"(\d+) chars \| (\d+) segs?", title)
            if m and (int(m.group(1)) != n or int(m.group(2)) != segs):
                mism += 1
                line += f" | LABEL SAYS {m.group(1)} chars / {m.group(2)} seg"
        print(line)
    if a.bible:
        print(f"\nLabels that differ from the measured text: {mism}")


if __name__ == "__main__":
    sys.exit(main())
