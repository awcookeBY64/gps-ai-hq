# Reference: Brand pack

The brand pack is the operator's identity. It is captured once per operator and reused across all of
that operator's courses. The engine applies it everywhere appropriate, so no brand is ever
hard-coded. If the operator is GPS-AI, the built-in default instance (section E) is used.

Contents:
- A. When captured and reuse
- B. Schema
- C. Intake questions
- D. Application rules (where each field is used)
- E. GPS-AI default instance

---

## A. When captured and reuse

Captured during intake (engine step 2.3), before stage 2 standards are locked. If the operator has
produced a course before, offer to reuse their stored brand pack rather than re-asking. Store as a
file the operator keeps, named `<operator>_brandpack.md`, and reference it from the Dossier
`course.brand_pack` field.

---

## B. Schema

```yaml
brand:
  operator_name: ""        # the organisation producing the course
  brand_name: ""           # the brand the course carries (may differ from operator)
  logo:
    primary: ""            # path or description
    wordmark: ""
  colours:
    primary: ""            # hex, no hash
    secondary: ""
    accent: ""
    surface_light: ""      # light background tint
    rules: ""              # for example: accent only on dark surfaces, never on white
  typography:
    document_font: ""      # font for Word and PDF outputs
    web_font: ""           # font for HTML and app outputs
    slide_font: ""         # font for decks
  contact:
    email: ""
    booking_link: ""
    website: ""
  cta:
    standard_copy: ""      # default call to action wording
    email_convention: ""   # how email links are implemented (for example a chooser modal, no bare mailto)
  footer:
    accreditation: ""      # accreditation, RTO or compliance footer text
  voice:
    language: ""           # for example British English
    house_style: ""        # for example hyphens not em-dashes, no bold for emphasis
    tone: ""               # tone notes
  document_conventions: "" # page geometry or house document standards, if any
```

---

## C. Intake questions

Ask one at a time. Skip any the operator's stored pack already answers.

1. What is your organisation name, and what brand name should the course carry?
2. Do you have a logo and wordmark to apply, and where are they?
3. What are your brand colours (primary, secondary, accent, light surface), and any rules about
   where colours may and may not be used?
4. What fonts should documents, web pages and slides use?
5. What contact details should appear (email, booking link, website)?
6. What is your standard call to action, and how should email links behave?
7. Is there an accreditation, RTO or compliance footer that must appear?
8. What language and house style apply (for example British English, hyphens not em-dashes), and any
   tone notes?
9. Do you have house document standards (page geometry, margins) the engine should follow?

---

## D. Application rules (where each field is used)

- Colours and fonts: applied to every document, slide, diagnostic, capture page and certificate.
  Colour rules are enforced by the programmatic checks.
- Logo and wordmark: cover pages, certificates, lower thirds, headers and footers.
- Contact and CTA: course-level lesson pages, the action log what-comes-next block, certificates and
  capture pages. Email links follow the email convention; never a bare mailto link.
- Footer: document footers and any accreditation-bearing output.
- Voice and house style: the third pass of the five-pass review checks every artefact against it.
- Document conventions: applied by the document layer when producing Word and PDF outputs.

The programmatic checks read the brand pack and fail any artefact that uses off-brand colours, the
wrong footer, a bare contact link, or banned characters.

---

## E. GPS-AI default instance

Used when the operator is GPS-AI. This is one operator instance of the schema, not a hard-coded
engine default.

```yaml
brand:
  operator_name: "GPS-AI"
  brand_name: "GPS-AI"
  colours:               # copies: gps-ai-html-design-system (web, contrast) and gps-ai-document-style-system (Word, slides) own them and win if they differ
    primary: "1F3864"        # navy
    secondary: "007C8A"      # teal
    accent: "F5A623"         # amber
    surface_light: "EAF0F8"  # navy-light
    rules: "Amber text on navy only; amber as a fill carries navy text. Never amber on white, light surfaces or teal"
  typography:
    document_font: "Calibri"
    web_font: "Barlow"
    slide_font: "Calibri"
  contact:              # taken at build time from gps-ai-contact-and-cta-standards (single owner; copies drift)
    email: "see gps-ai-contact-and-cta-standards"
    booking_link: "see gps-ai-contact-and-cta-standards"
    website: "see gps-ai-contact-and-cta-standards"
  cta:
    standard_copy: "Book a discovery session"
    email_convention: "Email chooser modal (Gmail, Outlook, Yahoo, Apple Mail, default). Never a bare mailto link. Plain-text contact details in Word outputs."
  voice:
    language: "British English"
    house_style: "Hyphens, never em-dashes or en-dashes. No bold for emphasis in body text."
    tone: "Practitioner authority, governance-first, lead with the human dimension. AI is 20% technology, 80% psychology."
  document_conventions: "A4 portrait. Detailed page geometry held by the GPS-AI document layer."
```
