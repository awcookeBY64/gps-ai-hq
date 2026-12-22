# GPS-AI Brand QA - Shared Checks
## gps-ai-brand-qa - Reference: shared-checks.md
## Loaded by: ALL MODES (1, 2, 3, 3B, 4, 5). Run these BEFORE any
## type-specific checklist.

Four check groups that apply to every GPS-AI deliverable regardless of
format: **V** Voice, **K** Contact, **N** Brand name, **P** CTA sequence.

Severity has two levels only:

- **AUTO-FAIL** - the deliverable does not ship until it is fixed.
- **WARN** - fix if time permits; record it in the report either way.

## Contents
1. SECTION 0 - SOURCE PRECEDENCE
2. SECTION V - VOICE
3. SECTION K - CONTACT
4. SECTION N - BRAND NAME
5. SECTION P - CTA SEQUENCE
6. REPORT BLOCK

---

## SECTION 0 - SOURCE PRECEDENCE

Several GPS-AI brand sources disagree with each other. When they conflict,
apply this order and record the conflict in the audit report. Do not
silently pick one.

| Rank | Source | Authoritative for |
|---|---|---|
| 1 | `gps-ai-brand-qa/SKILL.md` House rules and Visual check values | Colour token names, font, danger-red rules |
| 2 | `gps-ai-contact-and-cta-standards/SKILL.md` Sections 1 and 2 | Email, Calendly, website, titles, session duration, the phone rule, bio and credential forms |
| 3 | `gps-ai-html-design-system/SKILL.md` | HTML component patterns, breakpoints, spacing; Section 4 is the only authority for contrast pairs and ratios (every deliverable type) |
| 4 | `gps-ai-document-style-system` (SKILL.md and `scripts/brand.js`) | Word page setup, headings, header wording, tables, callouts, footer |
| 5 | `marketing-content-engine/references/brand-standards.md` (now a pointer file; Sections 3, 5, 7 and 9 kept) | Logo, brand archetype, brand name protocol, avatar. Taglines come from rank 1; the email signature from rank 2 |

### Known conflicts (all resolved; kept for older copies) - do not resolve new ones ad hoc

1. **Colour variable names - RESOLVED (October 2026).** `marketing-content-engine/references/brand-standards.md`
   used to ship a `:root` block with `--primary`, `--accent`, `--text`, `--bg`,
   `--border`. It is now a pointer file. If an older cached copy turns up,
   rank 1 wins: `--navy`, `--teal`, `--body`, `--light`, `--rule`.
   `gps-ai-contact-and-cta-standards/references/02-email-chooser-code.md` used
   the old names until version 2.3 (11 Nov 2026), which uses current tokens.
   Pages built from older copies keep them inside their chooser CSS:
   `html-checklist.md` B2 says how to report them.
2. **Font - RESOLVED (October 2026).** The old DM Sans specification has been
   removed from rank 5. If an older copy turns up, **rank 1 wins** for HTML
   (Barlow). Word and PPTX remain Calibri.
3. **Andrew block CSS - RESOLVED (November 2026).** `gps-ai-contact-and-cta-standards/references/04-andrew-block-css.md`
   defines no tokens of its own: it uses the design system's `:root` block, and
   its blocks carry the credential forms from contact standards Section 2
   (contact standards 2.4, 12 Nov 2026). An older copy may carry the old token
   names (`--border: #D5E2EE`, `--bg: #F8FAFC`) or old credential wording:
   translate to `--rule` and `--light`, and check the wording against Section 2
   (`html-checklist.md` C7).
4. **Phone number - RESOLVED (November 2026).** The phone rule lives in
   contact standards Section 1: the number appears only in the Summary "About
   Andrew Cooke" form, or where Andrew asks for it in a specific deliverable
   (K5).
5. **Page numbers in Word - RESOLVED (November 2026).** `gps-ai-document-style-system`
   now uses `SimpleField('PAGE', '1')` and `SimpleField('NUMPAGES', '1')` and its
   published check counts `fldSimple`, so it agrees with `word-checklist.md` D4.
   D5 still guards against "fixing" a working document
   on the strength of an `instrText` count.
6. **Word footer, cover date colour and callout labels - RESOLVED (13 Nov 2026).**
   `gps-ai-document-style-system` 3.3 and `word-checklist.md` agree: the
   Block D footer line with Andrew's name, `8FB4D8` cover location and date,
   navy callout labels and the Medium form in the signature block. An older
   cached copy of consulting's old Word guide may still show the old values:
   `word-checklist.md` wins.
7. **Word guide and Heading 3 spacing - RESOLVED (13 Nov 2026).** Rank 4 used to
   be `ai-transformation-consulting/references/word-brand-standards.md`; from
   `ai-transformation-consulting` 2.11 that file is only a pointer and
   `gps-ai-document-style-system` 3.4 is rank 4. The two disagreed on Heading 3
   spacing: the style system's 190 before / 50 after is the rule (Andrew,
   13 Nov 2026) and `word-checklist.md` B5 matches; 240 / 80 is retired.

---

## SECTION V - VOICE

Applies to every word in every deliverable, including captions, alt text,
button labels and footers.

| ID | Check | Severity |
|---|---|---|
| **V1** | **British English throughout.** organise, colour, recognise, behaviour, centre, programme, analyse, licence (noun), practise (verb), adviser. Zero `-ize` forms. Sweep: `organiz`, `recogniz`, `analyz`, `color`, `behavior`, `center`, `program` (as a noun), `license` (as a noun). Exempt: code identifiers, CSS property names, API keys, third-party product names. | AUTO-FAIL |
| **V2** | **No vendor-speak.** Banned: game-changing, revolutionary, cutting-edge, best-in-class, disruptive, seamless, synergise, and "leverage" used as a verb. | AUTO-FAIL |
| **V3** | **No FUD without mitigation.** Every risk named must be paired with an approach, a pathway or an opportunity in the same passage. "Your competitors are ahead" with no next step is a fail. | AUTO-FAIL |
| **V4** | **No overpromising.** Quantified, bounded claims only. "15 to 30% efficiency gains in targeted processes" passes; "transforms your entire operation" fails. | AUTO-FAIL |
| **V5** | **Odd-numbered frameworks only.** Count every list, every set of pillars, every set of steps. 3, 5 or 7. If you have 4, find the 5th or merge to 3. Exempt: factual enumerations that happen to be even (a 26-module programme, a two-column table). The rule governs *frameworks*, not *facts*. | AUTO-FAIL |
| **V6** | **Hyphens, never em dashes or en dashes.** Sweep the extracted text for U+2014 and U+2013. Both must return zero. | AUTO-FAIL |
| **V7** | **No generic consulting platitudes.** "drive innovation", "align stakeholders", "develop a roadmap" without a specific object attached. | WARN |
| **V8** | **Problems before platforms.** No tool, vendor or platform is named before the problem it solves has been stated. | WARN |
| **V9** | **Business outcomes lead; technology follows.** Technology-first framing ("implement machine learning algorithms") is rewritten to outcome-first ("reduce document processing time from hours to minutes"). | WARN |
| **V10** | **Archetype test.** "Would a calm, deeply informed expert with a sharp mind and a distaste for hype say this?" If it reads as a vendor, remove technology-first framing. If it reads as a cheerleader, remove overpromising. If it reads as a risk-averse committee, add the Rebel edge. | WARN |

---

## SECTION K - CONTACT

Canonical values, from `gps-ai-contact-and-cta-standards` Section 1. Never
retype these from memory; copy them.

```
EMAIL     andrew.cooke@business-gps.com.au
CALENDLY  https://calendly.com/growth-and-profit/gps-ai-discovery-session
WEBSITE   https://gps-ai.com.au
NAME      Andrew Cooke
TITLE     Founder & Managing Director, GPS-AI
LOCATION  Bunbury / Perth, Western Australia
SESSION   30 minutes
```

| ID | Check | Severity |
|---|---|---|
| **K1** | **Email is exactly `andrew.cooke@business-gps.com.au`.** Sweep for the known wrong variants: `andrew@gps-ai`, `andrew@business-gps`, `andrew.cooke@gps-ai`, `info@`, `hello@`. Any hit is a fail. | AUTO-FAIL |
| **K2** | **Calendly URL is exact**, including the `growth-and-profit` path segment and the `gps-ai-discovery-session` event slug. A truncated or guessed URL is a fail. | AUTO-FAIL |
| **K3** | **Session duration reads "30 minutes" or "30-minute"** everywhere it appears. The 45-minute value was wrong and was corrected on 28 July 2026; it still survives in older assets. | AUTO-FAIL |
| **K4** | **Website appears as `gps-ai.com.au`**, and in HTML carries `target="_blank" rel="noopener noreferrer"`. | WARN |
| **K5** | **No phone number** in client-facing output, except in the Summary "About Andrew Cooke" form or where Andrew has asked for it in that deliverable. See Section 0 conflict 4. | WARN |
| **K6** | **Credentials match a form in `gps-ai-contact-and-cta-standards` Section 2**, whole and word for word (Short, Medium, Long, Extended, Summary or Presentation bio), not an ad-hoc variation or lines spliced from two forms. Read the forms there; this file keeps no copy. | WARN |
| **K7** | **Copyright footer on a NEW document uses the copyright default** in `gps-ai-contact-and-cta-standards` Section 1 (Copyright default); read the line there, do not retype it. Exactly as written there, with nothing added to the line itself (no comma after the name, no "All rights reserved."); other footer items may sit beside it after a ` | ` or on their own line. The two differences that skill names are fine: agent reply footers carry the name only; HLA courseware keeps "All rights reserved." on its cover line and its RTO licensing wording. New documents, and documents built or reissued from 13 November 2026, only: do not fail shipped documents, existing HLA files (`hla-course-builder`), or the series that keep their footer until the series is complete (Board AI Video Series tools, the live Legal sector briefing page; see the shipped-look exception in `SKILL.md`). Who owns the document is a question for Andrew's accountant or solicitor, not a brand QA ruling. | WARN |

---

## SECTION N - BRAND NAME

| ID | Check | Severity |
|---|---|---|
| **N1** | **Always hyphenated: `GPS-AI`.** Never "GPS AI", "GPSAI", "Gps-Ai" or "gps-ai" in prose. The hyphen is part of the name. Exempt: domain names, file names, URL slugs, CSS classes. | AUTO-FAIL |
| **N2** | **Expanded on first mention** in any written document: `GPS-AI (Growth & Profit Solutions AI)`. Subsequent mentions are `GPS-AI` alone. Expand once per document, not once per section. | AUTO-FAIL |
| **N3** | **Programme attribution.** Where a named programme is attributed to the practice, the form is `<Programme name> from Growth & Profit Solutions AI (GPS-AI)`. This reverses the N2 order and is correct for programme attribution only. Recorded 6 August 2026. | WARN |
| **N4** | **GPS-AI is not bolded in body copy** unless the whole sentence is bold. | WARN |
| **N5** | **Programme names match their assets.** The board programme is the `Board AI Governance Development Programme (BAIG)`; the executive programme is the `Executive AI Implementation Programme (EAII)`; the cyber programme is the `AI & Cyber Governance Programme (ACGP)`. File prefixes (`BAIG-`, `EAII-`, `ACGP-`) are owned by `module-asset-naming-linter`. British "Programme", never "Program". | WARN |

---

## SECTION P - CTA SEQUENCE

Encodes the placement rules from `gps-ai-contact-and-cta-standards`
Section 5. These apply to any deliverable that asks the reader to act.

| ID | Check | Severity |
|---|---|---|
| **P1** | **Trust before the ask.** Andrew's credentials appear BEFORE the CTA, never after it. Correct sequence: content, then Andrew block, then CTA. In a file, verify by line order. **One exception, GPS-AI blog articles only** (`gps-ai-contact-and-cta-standards` Section 5; Andrew, 12 Nov 2026): an article for GPS-AI's own blog may put the booking CTA before the Summary bio at the end, as long as Andrew's first-person authority line (content check D8) comes before the CTA; that line counts as the credentials. A blog article without it fails. Any other page, tool, document or deck: the strict order. If unsure whether the piece is a GPS-AI blog article, apply the strict order. | AUTO-FAIL |
| **P2** | **Calendly is the primary CTA**; email is always secondary. Never reversed, never email-only for a booking ask. | AUTO-FAIL |
| **P3** | **No bare `mailto:` in HTML tools.** Every email link opens the email chooser (`gps-ai-contact-and-cta-standards` Section 3 and Reference 02). Word documents, plain-text emails and .pptx files are exempt - their native handling is appropriate. | AUTO-FAIL (HTML only) |
| **P4** | **CTA copy is specific to the reader's situation.** No generic "Learn More" or "Ready to build an AI strategy?". Heading names the situation; body states what GPS-AI offers for it; button is an action verb plus a specific next step. | WARN |
| **P5** | **Three touchpoints** in any multi-stage tool: Block A at welcome, Block C during, Block B at results before the CTA. | WARN (HTML only) |

---

## REPORT BLOCK

Every mode's report opens with the shared result before the type-specific
sections:

```
SHARED: [V] Voice   [K] Contact   [N] Brand name   [P] CTA sequence
        Passed: n   Failed: n   Warnings: n
```

List every AUTO-FAIL in priority order before any WARN. If a Section 0
conflict was encountered, state which one and which source was applied.
