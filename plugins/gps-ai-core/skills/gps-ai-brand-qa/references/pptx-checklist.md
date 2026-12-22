# pptx-checklist.md - GPS-AI Presentation Audit Checklist (sections A to F)
Owning skill: `gps-ai-brand-qa` - loaded by MODE 3 (Presentation Audit), and by MODE 3B step 8 when auditing a freshly built deck.

## Contents
1. How to use this file
2. SECTION A - TITLE SLIDE
3. SECTION B - TYPOGRAPHY
4. SECTION C - CONTENT SLIDES
5. SECTION D - CREDENTIAL SLIDE
6. SECTION E - CTA SLIDE
7. SECTION F - VOICE
8. SECTION G - COLOUR SEMANTICS (not in this file)
9. REPORT BLOCK
10. DELIVERY GATE

---

## How to use this file

Run after `references/shared-checks.md` (V, K, N, P) and before or alongside
`references/pptx-colour-semantics.md`.

Sections in this file:

| Section | Scope |
|---|---|
| A | Title slide |
| B | Typography |
| C | Content slides |
| D | Credential slide |
| E | CTA slide |
| F | Voice |

**Section G (colour semantics) is NOT in this file.** All colour signal checks
G1 to G8 - teal versus danger separation, amber text on navy only, white
icons on light backgrounds, activity slides amber, danger icon contrast, icon
circle solidity - live in `references/pptx-colour-semantics.md`. Load that file
and run G1 to G8 after finishing section F. Do not re-audit colour signals here.

**Severity:** every check below is marked either **AUTO-FAIL** (hard standard,
blocks delivery, no exceptions) or **WARN** (best practice miss, deliverable can
go out, fix before next version). Record every check as PASS, WARN or FAIL.

**Evidence:** where a check is machine-testable against the .pptx package, the
verification command is given. Run it rather than eyeballing the slide.

---

## SECTION A - TITLE SLIDE

| ID | Check | Severity |
|---|---|---|
| A1 | Title slide background is navy `#1F3864` (DARK slide type) | AUTO-FAIL |
| A2 | Every text element on the title slide is white `#FFFFFF` (or amber on navy for the name or a key highlight only) | AUTO-FAIL |
| A3 | Deck title is set in Calibri Bold | AUTO-FAIL |
| A4 | Deck title states the specific topic, not a generic label such as "Presentation" or "AI Workshop" | WARN |
| A5 | Brand name appears as "GPS-AI" - hyphenated, both letters capitalised | AUTO-FAIL |
| A6 | "GPS-AI" is expanded to "GPS-AI (Growth & Profit Solutions AI)" on its first appearance in the deck | AUTO-FAIL |
| A7 | Presenter attribution present and canonical: "Andrew Cooke" with "Founder & Managing Director, GPS-AI" (long form) or "Founder & MD, GPS-AI" (short form) | WARN |
| A8 | Deck built on the widescreen layout (`pres.layout = 'LAYOUT_WIDE'`, 13.33in by 7.5in) | WARN |
| A9 | No amber text sits on any white or light area of the title slide (title slide is navy, so amber is permitted here - verify no white panel has been added behind it) | AUTO-FAIL |
| A10 | Title slide carries no CTA, no email address and no Calendly link - the ask belongs on the closing slide, after the credential slide | WARN |

**A1 and A2 rationale:** the title slide is the DARK slide type in
`gps-ai-document-style-system` ("PowerPoint colour system"): white text on a navy
background. This is normative, not stylistic.

**Verification for A1:**
```bash
unzip -p deck.pptx ppt/slides/slide1.xml | grep -o 'srgbClr val="[0-9A-Fa-f]*"' | sort -u
# Expect 1F3864 as the slide fill and FFFFFF for text. Any other fill on slide 1 fails A1.
```

---

## SECTION B - TYPOGRAPHY

| ID | Check | Severity |
|---|---|---|
| B1 | Body and narrative text is 20pt or larger on every content slide | AUTO-FAIL |
| B2 | No text element anywhere in the deck is below 18pt - 18pt is the absolute floor for labels, captions and source lines | AUTO-FAIL |
| B3 | Any text between 18pt and 19.9pt is genuinely a label, caption, footer or source line, not body copy | WARN |
| B4 | Heading font is Calibri Bold on every heading, slide title and card title | AUTO-FAIL |
| B5 | Body font is Calibri | AUTO-FAIL |
| B6 | `fontFace` is set explicitly on every text element (pptxgenjs falls back to Arial when it is omitted, which silently breaks B4 and B5) | AUTO-FAIL |
| B7 | No third typeface appears anywhere in the deck - Calibri only, with Arial permitted solely as an automatic fallback if Calibri is unavailable on the render machine | WARN |
| B8 | Heading sizes are consistent across slides of the same type - one slide title size, one card title size, not ad hoc per slide | WARN |
| B9 | Black `#000000` is not used for any text - body text on white slides is navy `#1F3864`, or `#2D3748` where a softer body colour is wanted | AUTO-FAIL |
| B10 | No text is set in all capitals for a run longer than a short label - sentence case for headings and body | WARN |

**Verification for B1, B2 and B3** - PowerPoint stores font size in hundredths of
a point, so 20pt is `sz="2000"`:
```bash
unzip -p deck.pptx 'ppt/slides/slide*.xml' | grep -o 'sz="[0-9]*"' | sed 's/[^0-9]//g' | sort -un
# Any value below 2000 needs justification under B3. Any value below 1800 is an AUTO-FAIL (B2).
# Note: strip the non-numeric characters before sorting. Piping sz="2000" straight
# into `sort -un` collapses every value to a single line and hides the failures.
```

**Verification for B4, B5, B6 and B7:**
```bash
unzip -p deck.pptx 'ppt/slides/slide*.xml' | grep -o 'typeface="[^"]*"' | sort -u
# Expect only Calibri (and +mn-lt / +mj-lt theme references). Anything else fails B7.
```

**Known source conflict:** the worked pptxgenjs examples in
`presentation-architect/references/pptx-icon-integration.md` use font sizes of
11pt, 13.5pt, 14pt, 15pt and 16pt. Those examples predate the 20pt minimum in
the deck standards of `gps-ai-document-style-system` and in this skill's AUTO-FAIL
list. **The 20pt minimum wins.** Treat the icon integration
file as correct for the icon pipeline and geometry only, not for type sizing.

---

## SECTION C - CONTENT SLIDES

| ID | Check | Severity |
|---|---|---|
| C1 | Every slide in the deck is recognisably one of the three GPS-AI slide types: DARK (navy `#1F3864` background, white text), AMBER (`#F5A623` background, navy text), or WHITE (white background, navy body, teal accents) | AUTO-FAIL |
| C2 | No fourth background colour has been invented for a slide | AUTO-FAIL |
| C3 | Text colour matches the slide type: white on DARK, navy on AMBER, navy body with teal accents on WHITE | AUTO-FAIL |
| C4 | Sandwich rule applied - the deck opens DARK (title), alternates WHITE and AMBER through the body, and closes DARK (retrieval prompt and resources) | WARN |
| C5 | Section dividers, retrieval prompts and transitional or conceptual moments use the DARK slide type | WARN |
| C6 | Every timed participant activity, exercise, assumption audit or reflection prompt is built as an activity slide - it states what participants must do and how long they have | AUTO-FAIL |
| C7 | Activity slides carry the amber background required by the activity contract - **audited in full at G6 in `pptx-colour-semantics.md`; record the G6 verdict, do not duplicate the assessment here** | see G6 |
| C8 | Icon colour is assigned per background context (white icon on dark or coloured, coloured icon on light or pale) - **audited in full at G5 and G7; record those verdicts here** | see G5, G7 |
| C9 | Every framework, list or model presented on a slide has an odd number of items - 3, 5, 7 or 9. Four, six and eight item frameworks are banned | AUTO-FAIL |
| C10 | Slide titles state a point, not a topic label - a reader who sees only the titles gets the argument | WARN |
| C11 | Data, statistics and claims on slides carry a source line (18pt minimum, per B2) | WARN |
| C12 | Risk, failure, hallucination and "ISN'T" content is visually distinguished from trust and "IS" content - **the colour verdict is G1, G2 and G3; record those verdicts here** | see G1, G2, G3 |
| C13 | Slide count and density are consistent with the delivery window. Points per slide follow the rule owned by `presentation-architect` (3 or 5 points at most; 3 when screen-sharing online), and its guide of 1 to 2 minutes per content slide | WARN |

**C1 and C4 rationale:** `gps-ai-document-style-system` "PowerPoint colour system" -
the three-type palette is normative for all GPS-AI presentation builds, whether
produced via pptxgenjs, PowerPoint directly, or Canva.

**C6 rationale (the activity contract):** amber is the visual signal to
participants that something is expected of them. A white activity slide blends
into the content slides and loses the psychological trigger that shifts
participants from listening to doing.

---

## SECTION D - CREDENTIAL SLIDE

| ID | Check | Severity |
|---|---|---|
| D1 | An "About Andrew" or "About GPS-AI" credential slide is present in the deck | AUTO-FAIL |
| D2 | The credential slide appears BEFORE the closing CTA slide - trust before the ask | AUTO-FAIL |
| D3 | Name and title are canonical: "Andrew Cooke" and "Founder & Managing Director, GPS-AI" ("ANDREW COOKE" in capitals, as in the 4.4 template, is styling and passes) | AUTO-FAIL |
| D4 | Email is exactly `andrew.cooke@business-gps.com.au` - no variant such as andrew@gps-ai or andrew@business-gps | AUTO-FAIL |
| D5 | Website is `gps-ai.com.au` | AUTO-FAIL |
| D6 | Credential lines match the Presentation bio in `gps-ai-contact-and-cta-standards` Section 2, word for word. Read it there; this file keeps no copy | AUTO-FAIL |
| D7 | Keynote line matches the Presentation bio's keynote line (it changes as Andrew adds events: take it from Section 2) | WARN |
| D8 | Retired 12 Nov 2026: the current Presentation bio has no "Published" line. Do not add one unless Andrew asks | - |
| D9 | Layout is two columns - left is a headshot or an "AC" initials circle, right is the credential list | WARN |
| D10 | Credential slide is the DARK type: navy background, white body text, amber for the name or key highlight, white or amber accents; never teal text on navy (2.35:1) | WARN |
| D11 | No mobile or phone number appears on the slide unless Andrew has specifically asked for it on this deck | WARN |
| D12 | Credentials are not paraphrased, padded or reordered into an ad hoc variation | AUTO-FAIL |

**D11:** the phone rule is in `gps-ai-contact-and-cta-standards` Section 1:
leave the number off the slide unless Andrew asks for it on this deck.

**Presentation bio:** `gps-ai-contact-and-cta-standards` Section 2 holds it,
and the standard intro slide master (`gps-ai-document-style-system`) shows it.
The credential slide template in `pptx-build-standards.md` 4.4 reads it at
build time through `gps-ai-document-style-system` `scripts/bio.js` and keeps
no copy.

**The standard intro slide** ("Your facilitator today", slide 2) is a fixed
brand asset built by `gps-ai-document-style-system`, not a credential slide
built from 4.4. Check its wording against the Presentation bio and its email
only. Its own layout (a white slide with labelled cards) and its website shown
as `www.gps-ai.com.au` are correct for that slide: do not fail it on D5, D9 or
D10.

---

## SECTION E - CTA SLIDE

| ID | Check | Severity |
|---|---|---|
| E1 | A closing CTA slide is present and is the DARK slide type (navy background, white text) | AUTO-FAIL |
| E2 | Calendly is the primary call to action - the most prominent action on the slide | AUTO-FAIL |
| E3 | Calendly URL is exactly `https://calendly.com/growth-and-profit/gps-ai-discovery-session` | AUTO-FAIL |
| E4 | Email is the secondary action, never the only action and never more prominent than Calendly | AUTO-FAIL |
| E5 | Email shown is exactly `andrew.cooke@business-gps.com.au` | AUTO-FAIL |
| E6 | Any stated session duration is "30 minutes" or "30-minute" - any "45 minute" reference is a known legacy error and must be corrected | AUTO-FAIL |
| E7 | The CTA slide sits after the credential slide, not before it | AUTO-FAIL |
| E8 | CTA copy is specific to this audience and this deck - a named situation plus a specific next step, not "Learn More" or "Ready to build an AI strategy?" | WARN |
| E9 | `gps-ai.com.au` appears on the closing slide | WARN |
| E10 | CTA button or panel colour is teal - teal is the GPS-AI action colour. It must not be Danger Red, which signals caution | AUTO-FAIL |
| E11 | Where a QR code is used for the Calendly link, the encoded URL is verified by scanning it, not assumed | WARN |
| E12 | The email chooser rule does not apply to .pptx - a plain text email address or a standard hyperlink is correct on a slide. Do not raise a bare-mailto finding on a presentation | informational |

**E12 rationale:** `gps-ai-contact-and-cta-standards` Section 3 scopes the
email chooser requirement to HTML pages and tools only.

---

## SECTION F - VOICE

| ID | Check | Severity |
|---|---|---|
| F1 | British English throughout - organise, colour, recognise, centre, prioritise, analyse. Any US spelling (optimize, color, organize, prioritize) is a fail | AUTO-FAIL |
| F2 | No vendor-speak - cutting-edge, best-in-class, leverage as a verb, synergise, game-changing, seamless | AUTO-FAIL |
| F3 | No fear, uncertainty and doubt without a stated mitigation on the same slide or the next one | AUTO-FAIL |
| F4 | No overpromising - "revolutionise your entire operation", "eliminate manual work completely", guaranteed savings figures | AUTO-FAIL |
| F5 | Every framework or list is odd-numbered (mirrors C9, checked here as a voice and structure rule for speaker notes and narrative too) | AUTO-FAIL |
| F6 | "GPS-AI" is hyphenated everywhere - no GPS AI, GPSAI or gps-ai in body copy | AUTO-FAIL |
| F7 | Hyphens only. No em dashes and no en dashes anywhere in slide text, speaker notes or footers | AUTO-FAIL |
| F8 | Speaker notes carry the same voice standard as the slides - they are client-facing whenever the deck is shared as a file | WARN |
| F9 | Taglines, where used, are quoted exactly: "AI that works for people." / "AI is 20% technology, 80% psychology." / "Clear, safe, and usable." | AUTO-FAIL |
| F10 | Positioning line "AI is 20% technology, 80% psychology" appears where the deck makes an adoption or change argument | WARN |
| F11 | Claims about regulation, standards or legislation name the instrument and are current - route to `gps-ai-content-verifier` if unverified | WARN |
| F12 | Tone is plain, specific and Australian-market appropriate - no hype, no jargon that a board member would need to decode | WARN |

**Verification for F1, F2, F6 and F7** - extract all slide text first:
```bash
mkdir -p /tmp/deckqa && unzip -o -q deck.pptx -d /tmp/deckqa
grep -rho '<a:t>[^<]*</a:t>' /tmp/deckqa/ppt/slides /tmp/deckqa/ppt/notesSlides 2>/dev/null \
  | sed 's/<[^>]*>//g' > /tmp/deckqa/text.txt
grep -nE 'optimiz|color|organiz|prioritiz|analyz|behavior|center' /tmp/deckqa/text.txt   # F1
grep -niE 'cutting.edge|best.in.class|leverag|synergi|game.chang|seamless' /tmp/deckqa/text.txt  # F2
grep -nE 'GPS AI|GPSAI|gps ai' /tmp/deckqa/text.txt                                      # F6

# F7 - em and en dashes. Use Python; grep -P rejects \x{2014} on some builds.
python3 - <<'PY'
lines = open('/tmp/deckqa/text.txt', encoding='utf-8').read().split('\n')
DASHES = ('\u2013', '\u2014')   # en dash, em dash
bad = [(i + 1, l) for i, l in enumerate(lines) if any(d in l for d in DASHES)]
print(bad if bad else 'F7 PASS - no en or em dashes found')
PY
```

---

## SECTION G - COLOUR SEMANTICS (not in this file)

Load `references/pptx-colour-semantics.md` and run G1 to G8 now. Those checks
cover teal versus danger separation, Danger Red on risk slides, IS versus ISN'T
contrast, amber text on navy only, white icons on light backgrounds,
activity slides amber, danger icon contrast, and icon circle solidity. Record
their verdicts in the report block below.

---

## REPORT BLOCK

```
GPS-AI PRESENTATION BRAND AUDIT
Presentation: [name]   Date: [today]   Mode: 3

SHARED: [V] Voice  [K] Contact  [N] Brand name  [P] CTA

PPTX:
  [A] Title slide       A1-A10   PASS / WARN / FAIL
  [B] Typography        B1-B10   PASS / WARN / FAIL
  [C] Content slides    C1-C13   PASS / WARN / FAIL
  [D] Credential slide  D1-D12   PASS / WARN / FAIL
  [E] CTA slide         E1-E12   PASS / WARN / FAIL
  [F] Voice             F1-F12   PASS / WARN / FAIL

COLOUR SEMANTICS (from pptx-colour-semantics.md):
  [G1]-[G8]  see that file's reporting block

SUMMARY
Passed: N   Failed: N   Warnings: N
Status: READY TO DELIVER / NEEDS FIXES

REQUIRED FIXES (AUTO-FAIL, priority order):
1.
2.

RECOMMENDED IMPROVEMENTS (WARN):
-
```

---

## DELIVERY GATE

Any AUTO-FAIL in sections A to F blocks delivery. Fix, rebuild, and re-run the
full audit including G1 to G8 before the deck goes to a client.

Remediation priority when several AUTO-FAILs are open:

1. Colour signal violations (G1, G4, G5) - these mislead the audience
2. Body text below 20pt (B1) and any text below 18pt (B2) - unreadable at distance
3. Font violations (B4, B5, B6)
4. Contact errors (D3, D4, D5, E3, E5, E6)
5. CTA sequence (D2, E7) and CTA primacy (E2, E4)
6. Slide type and text colour violations (A1, A2, C1, C2, C3)
7. Voice and language (F1 to F7, F9)
8. Even-numbered frameworks (C9, F5)
