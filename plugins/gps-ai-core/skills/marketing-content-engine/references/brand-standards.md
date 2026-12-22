# GPS-AI Brand Standards - pointer file

## marketing-content-engine - Reference: brand-standards.md

This file used to hold a full copy of the GPS-AI brand standards. The copy drifted out of date (old CSS names, the retired DM Sans font, an old tagline and old contrast figures), so most of it has been replaced by pointers to the skills that now own each standard. Read the owner, not this file, for anything marked "moved".

Section numbers are kept so that other skills that cite "brand-standards.md Section N" still land on the right answer.

## Contents
- Section 1 Colour system (moved)
- Section 2 Typography (web moved; Word and PowerPoint kept)
- Section 3 Logo (kept)
- Section 4 Tagline system (moved)
- Section 5 Brand archetype (kept)
- Section 6 Voice quick reference (moved)
- Section 7 Brand name protocol (kept)
- Section 8 Email signature (moved)
- Section 9 Avatar and headshot (kept)

---

## Section 1 - Colour system (moved)

Colour tokens, the CSS root block, usage rules and contrast ratios live in `gps-ai-html-design-system`. Word and PowerPoint colour rules live in `gps-ai-document-style-system`. Load the one that matches what is being built. Never define colours by hand, and never introduce a fifth brand colour without changing the design system first. Black (#000000) is not used; body text is the design system's body colour.

## Section 2 - Typography

**2.1 Web and HTML (moved).** `gps-ai-html-design-system` owns the font (Barlow) and the type scale.

**2.2 Word documents.** Primary font Calibri; fallback Arial. Heading hierarchy, colour mapping, callouts and every other Word rule are in `gps-ai-document-style-system`.

**2.3 PowerPoint (moved).** Fonts, the 20pt body minimum, slide types and colour signals are in `gps-ai-document-style-system` ("PowerPoint colour system" and deck standards).

## Section 3 - Logo

- File: `GPS_AI_Logo.png`, 475 x 334 px, PNG. On navy backgrounds use `mix-blend-mode: screen` so the black renders transparent; on white or light backgrounds use it as is.
- Word covers and slides on navy use the reverse logo `gpsai-logo-reverse-tight.png` (white lockup, transparent background), with `gpsai-logo-tight.png` for white and light backgrounds; both are in `gps-ai-document-style-system/assets/` (Andrew, 13 Nov 2026).
- Always use the logo file; never recreate it as text or a shape. Do not stretch, recolour, rotate or add effects.
- Minimum width: 120px digital, 30mm print.
- When the file is not available, use "GPS-AI" in Calibri Bold navy as a wordmark, never a placeholder shape.
- Lockup with tagline: the tagline sits below the logo, left-aligned, 8px below, in regular weight muted grey.
- On carousels, the logo sits bottom-right on every slide (`branded-carousel-generator`).

## Section 4 - Tagline system (moved)

The three-tier tagline system and the exact wording are owned by `gps-ai-brand-qa` (content checklist, Section A). Quote taglines exactly. The positioning line, "AI is 20% technology, 80% psychology.", stands alone as a callout or its own paragraph and is never embedded in body copy.

## Section 5 - Brand archetype

**Primary: the Sage.** GPS-AI brings clarity, truth and wisdom, and helps clients see through confusion to make confident, informed decisions. The Sage explains with authority rather than shouting, and is trusted because it does not oversell. Signals in content: clear frameworks, honest assessments, myth-busting backed by evidence, calm confidence, practical over theoretical.

**Secondary edge: the Rebel.** This gives GPS-AI its contrarian voice, as in "Problems first, platforms second." and "Strategy over shopping lists." It separates GPS-AI from the consulting firm that agrees with everyone and says nothing, and from the tech vendor that disrupts without wisdom.

**Archetype test, before publishing:** would a calm, deeply informed expert with a sharp mind and a distaste for hype say this? If it sounds like a vendor, remove the technology-first framing. If it sounds like a cheerleader, remove the overpromising. If it sounds like a risk-averse committee, add the Rebel edge.

## Section 6 - Voice quick reference (moved)

Voice rules, the banned-word list, odd-numbered frameworks, "no fear without a way forward", no overpromising and the signature phrases (exact wording, two at most per piece) are owned by `gps-ai-brand-qa`. The full voice guide is `ai-transformation-consulting/references/voice-and-tone.md`. Structure for long-form content stays WHY, WHAT, HOW, NEXT.

## Section 7 - Brand name protocol

- First mention in a written document: GPS-AI (Growth & Profit Solutions AI). Later mentions: GPS-AI.
- Spoken, in a keynote or workshop: "GPS-AI, that's Growth and Profit Solutions AI".
- Character-limited social bio: GPS-AI, AI Transformation Consulting, WA Australia.
- Domain: gps-ai.com.au.
- The hyphen is part of the name: never "GPS AI", "GPSAI" or "Gps-Ai". Do not bold GPS-AI in body copy unless bolding the whole phrase.

## Section 8 - Email signature (moved)

The email signature, contact details, bio forms and credentials are owned by `gps-ai-contact-and-cta-standards`. Do not retype them here. Which form goes where is set in two places, not here:
- Email sign-offs (Journey, newsletter and announcement emails): the three-line Short sign-off in `mailchimp-journey-builder` `references/06-gps-ai-defaults.md` Section 4, filled by its `scripts/fill_signoff.py`.
- Articles, blog author blocks, publications, keynote abstracts and pitches: the table in `thought-leadership-writer` Step 6 (the Summary form on GPS-AI's own blog).

## Section 9 - Avatar and headshot

The "AC" monogram is the avatar placeholder in GPS-AI HTML tools: navy background with amber text on light backgrounds (Block B), amber background with navy text on dark backgrounds (Block A). Block CSS is in `gps-ai-contact-and-cta-standards/references/04-andrew-block-css.md`.

**Headshot specification** (when a photo is supplied): square 1:1 crop, at least 400 x 400px for web (600 x 600px recommended), neutral or navy (#1F3864) background used consistently, professional attire and a natural expression. LinkedIn uses 400 x 400px of the same photo. Word documents use no headshot. When a headshot exists it replaces the monogram in Blocks A and B, and the monogram stays only as the fallback when the image fails to load.
