#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Mechanical QA checks for GPS-AI branded .docx files, run against every
.docx in a folder. This is Step 6's automated first pass - it catches the
mechanical stuff (em and en dashes, a short banned-word list, American
spellings that should be British, and the OOXML page-number bug) but has
no opinion on whether the content is actually good. gps-ai-brand-qa owns
the full banned-word list, signature phrases and spelling rules; run it
afterwards as the independent check.

Usage:
    python qa_checks.py <out_dir>

Two levels of finding:
  ISSUES   - dashes, banned words, American spellings, pgNum bug. Any issue
             makes the script exit 1.
  WARNINGS - words that are correct in one word class and wrong in another
             (practice/practise, licence/license, "leverage" as a verb).
             Check each by reading the sentence; warnings alone exit 0.
Exit 1 also covers a missing folder, no .docx files or an unreadable file.
"""
import glob
import os
import re
import sys
import zipfile

from docx import Document

# A quick mechanical subset. gps-ai-brand-qa owns the full banned-word list;
# if it changes there, update this list to match.
BANNED_BUZZWORDS = [
    "game-changing", "game changing", "revolutionary", "cutting-edge",
    "cutting edge", "best-in-class", "best in class", "disruptive",
    "seamless", "synergise", "synergize",
]
# "leverage" is only banned as a verb ("leverage this tool"), not as a noun
# ("financial leverage") - reported as a warning for a manual check.
LEVERAGE_PATTERN = re.compile(r"\bleverag(e|ed|ing|es)\b", re.IGNORECASE)

# word -> correct British spelling, checked as whole words (case-insensitive)
AMERICAN_TO_BRITISH = {
    "organize": "organise", "organizes": "organises", "organized": "organised",
    "organizing": "organising", "organization": "organisation",
    "organizations": "organisations",
    "realize": "realise", "realizes": "realises", "realized": "realised",
    "realizing": "realising", "realization": "realisation",
    "program": "programme", "programs": "programmes",
    "center": "centre", "centers": "centres", "centered": "centred",
    "behavior": "behaviour", "behaviors": "behaviours",
    "color": "colour", "colors": "colours", "colored": "coloured",
    "recognize": "recognise", "recognizes": "recognises",
    "recognized": "recognised", "recognizing": "recognising",
    "analyze": "analyse", "analyzes": "analyses", "analyzed": "analysed",
    "analyzing": "analysing",
    "favor": "favour", "favors": "favours", "favored": "favoured",
    "honor": "honour", "honors": "honours", "honored": "honoured",
    "defense": "defence", "catalog": "catalogue", "catalogs": "catalogues",
    "labor": "labour", "modeling": "modelling", "traveled": "travelled",
    "fulfill": "fulfil", "fulfillment": "fulfilment",
    "practiced": "practised", "practicing": "practising",
}

# Noun/verb pairs where both spellings are correct British English in
# different word classes (licence noun / license verb; practice noun /
# practise verb). A regex cannot tell which is meant, so these are warnings.
NOUN_VERB_PAIRS = {
    "license": "licence is the noun; license is correct only as a verb",
    "practice": "practice is the noun (\"Prudential Practice Guide\"); practise is the verb",
}

EM_DASH = "\u2014"
EN_DASH = "\u2013"


def extract_all_text(doc):
    """All visible text: body paragraphs, tables (incl. nested), and every
    section's header/footer (including first-page variants)."""
    chunks = []

    def walk_table(table):
        for row in table.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    chunks.append(p.text)
                for t in cell.tables:
                    walk_table(t)

    for p in doc.paragraphs:
        chunks.append(p.text)
    for t in doc.tables:
        walk_table(t)

    for section in doc.sections:
        parts = [section.header, section.footer,
                 section.first_page_header, section.first_page_footer]
        for part in parts:
            if part is None:
                continue
            for p in part.paragraphs:
                chunks.append(p.text)
            for t in part.tables:
                walk_table(t)

    return "\n".join(chunks)


def check_dashes(text):
    issues = []
    for char, name in ((EM_DASH, "em dash"), (EN_DASH, "en dash")):
        count = text.count(char)
        if count:
            issues.append(f"{count} {name} character(s) found - house style uses "
                          f"hyphens, not em or en dashes.")
    return issues


def check_buzzwords(text):
    issues = []
    lower = text.lower()
    for word in BANNED_BUZZWORDS:
        c = lower.count(word)  # substring, so "seamlessly" is caught too
        if c:
            issues.append(f"Banned word \"{word}\" found {c} time(s).")
    return issues


def check_warnings(text):
    warnings = []
    lev_matches = LEVERAGE_PATTERN.findall(text)
    if lev_matches:
        warnings.append(
            f"\"leverage\" (or a variant) found {len(lev_matches)} time(s) - "
            f"check each use is not a verb (\"leverage this tool\" is banned; "
            f"\"financial leverage\" as a noun is fine).")
    for word, note in NOUN_VERB_PAIRS.items():
        matches = re.findall(rf"\b{re.escape(word)}\b", text, re.IGNORECASE)
        if matches:
            warnings.append(f"\"{word}\" found {len(matches)} time(s) - {note}.")
    return warnings


def check_british_spelling(text):
    issues = []
    for american, british in AMERICAN_TO_BRITISH.items():
        pattern = re.compile(rf"\b{re.escape(american)}\b", re.IGNORECASE)
        matches = pattern.findall(text)
        if matches:
            issues.append(
                f"American spelling \"{american}\" found {len(matches)} time(s) - "
                f"should be \"{british}\".")
    return issues


def check_pgnum_bug(docx_path):
    """Flags any raw <w:pgNum element anywhere in the package - the known
    python-docx PageNumberElement({}) bug emits this outside a run, which
    LibreOffice tolerates but can corrupt the file in Microsoft Word.
    See references/03-brand-and-document-types.md."""
    issues = []
    with zipfile.ZipFile(docx_path) as z:
        for name in z.namelist():
            if name.startswith("word/") and name.endswith(".xml"):
                content = z.read(name).decode("utf-8", errors="ignore")
                count = content.count("<w:pgNum")
                if count:
                    issues.append(
                        f"{count} occurrence(s) of <w:pgNum in {name} - verify "
                        f"this is not the known bare-pgNum corruption bug; use "
                        f"gpsai_brand.add_page_number_field() instead of "
                        f"python-docx's PageNumberElement({{}}).")
    return issues


def check_file(path):
    issues = {}
    doc = Document(path)
    text = extract_all_text(doc)

    dash_issues = check_dashes(text)
    if dash_issues:
        issues["dashes"] = dash_issues

    buzzword_issues = check_buzzwords(text)
    if buzzword_issues:
        issues["buzzwords"] = buzzword_issues

    spelling_issues = check_british_spelling(text)
    if spelling_issues:
        issues["spelling"] = spelling_issues

    pgnum_issues = check_pgnum_bug(path)
    if pgnum_issues:
        issues["pgNum-bug"] = pgnum_issues

    return issues, check_warnings(text)


def main():
    if len(sys.argv) != 2:
        print("Usage: python qa_checks.py <out_dir>")
        sys.exit(1)
    out_dir = sys.argv[1]
    if not os.path.isdir(out_dir):
        print(f"Folder not found: {out_dir}")
        sys.exit(1)
    files = sorted(glob.glob(os.path.join(out_dir, "*.docx")))
    if not files:
        print(f"No .docx files found in {out_dir}")
        sys.exit(1)

    any_issues = False
    any_warnings = False
    for path in files:
        name = os.path.basename(path)
        try:
            issues, warnings = check_file(path)
        except Exception as e:
            print(f"[ERROR] {name}: could not open/check - {e}")
            any_issues = True
            continue

        if not issues and not warnings:
            print(f"[OK] {name}")
            continue

        any_issues = any_issues or bool(issues)
        any_warnings = any_warnings or bool(warnings)
        print(f"[{'ISSUES' if issues else 'WARNINGS ONLY'}] {name}")
        for category, items in issues.items():
            print(f"  {category}:")
            for item in items:
                print(f"    - {item}")
        if warnings:
            print("  warnings (check by reading the sentence; do not fail the run):")
            for item in warnings:
                print(f"    - {item}")

    print()
    if any_issues:
        print("QA checks found issues - fix them before delivery. This is the "
              "mechanical pass only; also run the four-pass content review (Step 4) "
              "and gps-ai-brand-qa before calling anything finished.")
        sys.exit(1)
    if any_warnings:
        print("No issues; warnings listed above need a quick read to confirm the "
              "word class. Then run gps-ai-brand-qa and visually inspect the PDFs.")
    else:
        print("All mechanical QA checks passed. Still run gps-ai-brand-qa as the "
              "independent check, and visually inspect the rendered PDFs.")
    sys.exit(0)


if __name__ == "__main__":
    main()
