# Contact Constants Register
## gps-ai-contact-and-cta-standards - Reference 01

Single authoritative source for all GPS-AI contact values, the JavaScript
constants block and the booking-link tracking tags. Update this file (and
`SKILL.md` Section 1) when any value changes. All other files reference here.

## Contents
1. Current values
2. JavaScript constants block
3. UTM tracking standard (conventions, templates, tool slug register)
4. Credentials (pointer to `SKILL.md` Section 2)
5. Social and publishing handles
6. Version history (pointer)
7. How to update, and the deployed tools log

---

## CURRENT VALUES

| Constant | Value | Notes |
|----------|-------|-------|
| `EMAIL` | `andrew.cooke@business-gps.com.au` | Primary contact. |
| `CALENDLY` | `https://calendly.com/growth-and-profit/gps-ai-discovery-session` | GPS-AI Discovery Session booking page. |
| `WEBSITE` | `https://gps-ai.com.au` | Main GPS-AI site. |
| `BRAND` | `GPS-AI` | Always hyphenated. Full form: Growth & Profit Solutions AI. |
| `NAME` | `Andrew Cooke` | No middle name or initial in client-facing materials. |
| `TITLE_SHORT` | `Founder & MD, GPS-AI` | For compact contexts (hero cards, footers). |
| `TITLE_LONG` | `Founder & Managing Director, GPS-AI` | For formal documents, proposals, results screens. |
| `LOCATION` | `Bunbury / Perth, Western Australia` | Both cities, slash-separated, no comma between them. |
| `LOGO_FILE` | `GPS_AI_Logo.png` | 475×334px JPEG. Black background renders transparent on navy via mix-blend-mode:screen. |

---

## JAVASCRIPT CONSTANTS BLOCK

Copy this verbatim to the top of the `<script>` block in every HTML tool.
Note: `calendlyBase` is the clean URL without UTM. Each tool appends its
own UTM string - see UTM Standard section below.

```javascript
/* ── GPS-AI Contact Constants ────────────────────────────────────────────
   Source of truth: gps-ai-contact-and-cta-standards skill, Reference 01
   Update here only - never hardcode these values elsewhere in this file.  */
const CONTACT = {
  email:       'andrew.cooke@business-gps.com.au',
  calendlyBase:'https://calendly.com/growth-and-profit/gps-ai-discovery-session',
  website:     'https://gps-ai.com.au',
  name:        'Andrew Cooke',
  titleShort:  'Founder & MD, GPS-AI',
  titleLong:   'Founder & Managing Director, GPS-AI',
  location:    'Bunbury / Perth, Western Australia',
  brand:       'GPS-AI'
};

/* Build the Calendly URL for THIS tool - replace tool-name with the tool slug */
const CALENDLY = `${CONTACT.calendlyBase}?utm_source=tool&utm_medium=web&utm_campaign=tool-name`;
```

Use `CALENDLY` (with UTM) in all CTA buttons and links.
Use `CONTACT.calendlyBase` only when you want a clean URL with no UTM
(e.g. in email signatures or print materials where tracking is not applicable).

---

## UTM TRACKING STANDARD

All GPS-AI digital CTAs must include UTM parameters to enable attribution.
Never use the bare Calendly URL in an HTML tool - always append UTM.

### UTM Parameter Conventions

| Parameter | Values | Notes |
|---|---|---|
| `utm_source` | `tool`, `landing`, `email`, `linkedin`, `word` | Where the click originated |
| `utm_medium` | `web`, `newsletter`, `social`, `print` | The medium type |
| `utm_campaign` | Slug of the specific tool, page, or post | Use kebab-case, no spaces |

### UTM Templates by Source

| Source | Template | Example |
|---|---|---|
| Diagnostic / assessment tools | `?utm_source=tool&utm_medium=web&utm_campaign={tool-slug}` | `?utm_source=tool&utm_medium=web&utm_campaign=ai-readiness-diagnostic` |
| Landing pages | `?utm_source=landing&utm_medium=web&utm_campaign={page-slug}` | `?utm_source=landing&utm_medium=web&utm_campaign=iso-42001-governance` |
| Email newsletters | `?utm_source=email&utm_medium=newsletter&utm_campaign={issue-slug}` | `?utm_source=email&utm_medium=newsletter&utm_campaign=april-2026` |
| LinkedIn posts | `?utm_source=linkedin&utm_medium=social&utm_campaign={post-topic}` | `?utm_source=linkedin&utm_medium=social&utm_campaign=hollow-pipeline` |
| Word reports and briefings (proposals carry no booking ask) | Not applicable - link to Calendly without UTM | Plain Calendly URL acceptable in print |

### Tool Slug Register

Update this table each time a new GPS-AI tool is deployed:

| Tool | Slug | Full UTM campaign value |
|---|---|---|
| AI Strategy Orientation Matrix v1 | `ai-strategy-matrix-v1` | `utm_campaign=ai-strategy-matrix-v1` |
| AI Strategy Orientation Matrix v2 | `ai-strategy-matrix-v2` | `utm_campaign=ai-strategy-matrix-v2` |
| AI Readiness Diagnostic | `ai-readiness-diagnostic` | `utm_campaign=ai-readiness-diagnostic` |
| ISO 42001 Gap Assessment | `iso-42001-gap` | `utm_campaign=iso-42001-gap` |

---

## CREDENTIALS

`SKILL.md` Section 2 holds the master copy of the six bio and credential forms; Reference 04's blocks carry exact copies. This file keeps none.

---

## SOCIAL / PUBLISHING HANDLES

| Platform | Handle / URL | Notes |
|----------|-------------|-------|
| LinkedIn | Search "Andrew Cooke GPS-AI" | Do not hardcode - URL may change |
| Accountants Daily | Published contributor | Reference by name, not URL |

---

## VERSION HISTORY

Kept in the skill's Register row and the GitHub vault (`gps-ai-skills-backup`). The email address changed from andrew@gps-ai.com.au to andrew.cooke@business-gps.com.au in April 2026: an old address on any page is an error.

---

## HOW TO UPDATE

When any value above changes:
1. Update the table in this file and `SKILL.md` Section 1
2. Update the JavaScript constants block
3. Update every other place the value is written out in this skill: the Summary "About Andrew Cooke" form in `SKILL.md` Section 2 (email, website, phone), the email text in Reference 04's buttons and Block D, and the standard intro slide (rebuild it, `SKILL.md` Section 2)
4. Record the change in the Skill record at the end of `SKILL.md` (version raised)
5. Search all active GPS-AI HTML tools for the old value and update
6. Note which deployed tools need redeployment in the maintenance log below

### Deployed tools using these constants (maintenance log)

| Tool | Deployed URL | Last updated | Next check |
|------|-------------|--------------|------------|
| AI Strategy Orientation Matrix v1 | TBD (Netlify) | April 2026 | On next constants change |
| AI Strategy Orientation Matrix v2 | TBD (Netlify) | April 2026 | On next constants change |
