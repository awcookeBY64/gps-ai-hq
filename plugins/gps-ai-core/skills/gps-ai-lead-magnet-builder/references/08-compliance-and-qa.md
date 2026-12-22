# GPS-AI Compliance and QA — Reference 08

Spam Act 2003 compliance, the funnel-side QA rubric, and the deploy checklist.
Apply after planning and writing — before going live. Code checks (page,
subscribe function, netlify.toml) belong to `netlify-diagnostic-app-builder`
(`scripts/validate_app.py` and `references/05-qa-rubric.md`); Journey checks
belong to `mailchimp-journey-builder` Mode D.

---

## SECTION A — AUSTRALIAN SPAM ACT 2003 COMPLIANCE

Three requirements. All mandatory. All non-negotiable.

### 1. CONSENT

Lead magnet sign-up provides consent to receive commercial electronic messages.
The trust line under the form (owned by `gps-ai-html-design-system`) makes the consent context explicit and must be present on every landing page.
Consent must be provable if challenged — Mailchimp's timestamp and IP capture provides this automatically.

### 2. IDENTIFICATION

Every email must clearly identify the sender.

**MANDATORY FOOTER — verbatim in every email, every variant:**

```
Andrew Cooke | Growth & Profit Solutions AI
gps-ai.com.au | andrew.cooke@business-gps.com.au
You're receiving this because you downloaded [LEAD MAGNET NAME]
at gps-ai.com.au. Unsubscribe: [Mailchimp unsubscribe link]
```

Never paraphrase this. Never abbreviate it. Copy it exactly into every email.
No phone number: contact values come from `gps-ai-contact-and-cta-standards`.
Replace `[LEAD MAGNET NAME]` with the specific lead magnet name for each funnel.
Replace `[Mailchimp unsubscribe link]` with Mailchimp's `*|UNSUB|*` merge tag.

### 3. UNSUBSCRIBE

Every commercial email must include a functional unsubscribe mechanism.
Mailchimp's built-in unsubscribe link (`*|UNSUB|*`) satisfies this requirement.
Removing it, hiding it, or making it non-functional is a legal breach of the Spam Act 2003.
Do not style the unsubscribe link to be invisible or difficult to find.

---

## SECTION B — QA RUBRIC

Run this check after building, before deploying.
5 columns: Check | Severity | File | Detection Signal | Pass Condition

### Gate Build Brief (landing copy and page rules)

| Check | Severity | File | Detection Signal | Pass Condition |
|-------|----------|------|-----------------|----------------|
| headline-outcome-not-format | Critical | Brief | Headline contains action verb + result (not format name or topic) | PASS: clear action outcome. FAIL: "Guide", "Template", "Checklist", "Free", "PDF" as the primary content |
| no-navigation | Critical | Brief | Page rules state no navigation | PASS: stated. FAIL: omitted |
| form-max-fields | Critical | Brief | Form fields listed | PASS: exactly first name, email, organisation (optional). FAIL: any other set |
| trust-line | High | Brief | Trust line under the form, as owned by `gps-ai-html-design-system` | PASS: that line present and unchanged. FAIL: absent or reworded |
| cta-not-submit | High | Brief | Button text | PASS: outcome-based CTA (Framework 3). FAIL: "Submit" or "Sign up" |
| tags-complete | Critical | Brief | Tag list | PASS: `source-[slug]`, `lead-magnet-[type]`, `prospect` and `ai-business-newsletter`. FAIL: any missing |
| social-share-copy | High | Brief | Social share title and description (Framework 6) | PASS: both present. FAIL: either missing |
| built-by-owner | Critical | Process | This skill wrote no index.html, subscribe.js or netlify.toml | PASS: Gate Build Brief handed to `netlify-diagnostic-app-builder`. FAIL: code written here |

### Email Sequence

| Check | Severity | File | Detection Signal | Pass Condition |
|-------|----------|------|-----------------|----------------|
| subject-line-present | Critical | Email | `SUBJECT:` field populated in every email | PASS: all 4 emails have subject lines. FAIL: any missing |
| preview-text-present | Critical | Email | `PREVIEW:` field is 40–90 characters in every email | PASS: all 4 emails have preview text in range. FAIL: any missing or blank |
| mandatory-footer-present | Critical | Email | "Unsubscribe:" + "gps-ai.com.au" in footer of every email | PASS: all emails have verbatim footer. FAIL: any email missing footer |
| email-1-has-download-link | Critical | Email | `[DOWNLOAD LINK]` placeholder or real URL present in Email 1 body | PASS: download link present. FAIL: absent |
| email-1-word-count | High | Email | 80–130 words in Email 1 body | PASS: within range. FAIL: outside range |
| email-2-word-count | High | Email | 150–220 words in Email 2 body | PASS: within range. FAIL: outside range |
| email-3-word-count | High | Email | 180–250 words in Email 3 body | PASS: within range. FAIL: outside range |
| email-4-word-count | High | Email | 80–120 words in Email 4 body | PASS: within range. FAIL: outside range |
| emails-1-3-no-sales-offer | High | Email | No "book a call", "schedule time", or "let's connect" language in Emails 1–3 | PASS: value only. FAIL: sales language present |
| email-4-brief-and-personal | High | Email | 80–120 words; does not begin with "I" or "We" | PASS: brief + personal opening. FAIL: too long or wrong opening |
| from-name-standard | Medium | MC | From name = "Andrew Cooke, Growth & Profit Solutions AI (GPS-AI)" (`gps-ai-contact-and-cta-standards` Section 1) | PASS: exactly this From name. FAIL: any other From name |
| reply-to-correct | Medium | MC | Reply-to = andrew.cooke@business-gps.com.au | PASS: correct. FAIL: incorrect or missing |

### Mailchimp Journey (built by `mailchimp-journey-builder`)

| Check | Severity | File | Detection Signal | Pass Condition |
|-------|----------|------|-----------------|----------------|
| trigger-is-source-tag | Critical | MC | Journey trigger = "Tag added" + source tag | PASS: correct trigger. FAIL: wrong trigger type |
| email-1-delay-immediate | Critical | MC | Email 1 sent immediately | PASS: immediate. FAIL: any delay |
| active-only-after-live-test | High | MC | Green Active badge only after the live test passes | PASS: Draft until test confirmed. FAIL: Active before test |

### PDF and Deploy

| Check | Severity | File | Detection Signal | Pass Condition |
|-------|----------|------|-----------------|----------------|
| pdf-url-accessible | Critical | Deploy | Confirmed URL returns the PDF file in incognito browser | PASS: PDF opens and downloads. FAIL: 404, redirect, or wrong file |
| code-validated | Critical | Deploy | `netlify-diagnostic-app-builder` validator run on the built files | PASS: no P1 failures. FAIL: any P1 failure |

### Diagnostic Tools (Reference 09) — applies only when Q1 = "Diagnostic tool"

Not applicable to any other lead magnet type. Run in addition to (not instead
of) the relevant checks above — e.g. a diagnostic app still needs the
code checks in `netlify-diagnostic-app-builder` and the Journey checks above.

| Check | Severity | File | Detection Signal | Pass Condition |
|-------|----------|------|-----------------|----------------|
| odd-dimension-count | Critical | Brief | Number of dimensions declared at D3 | PASS: 1, 3, or 5. FAIL: any even number |
| question-framing-rules | Critical | Brief | Every question checked against Ref 09 Section C Rules 1-3 | PASS: all questions positively framed, non-binary, pass midpoint self-test. FAIL: any question fails a rule |
| instrument-parity | Critical | Word doc + App | Same questions, scoring formula, and band descriptions in both formats (when both built) | PASS: verbatim match on spot-checked questions. FAIL: any divergence |
| word-doc-no-auto-interpretation | Critical | Word doc | Document contains a band KEY only, no personalised narrative/action-plan text tied to a specific score | PASS: self-interpreted band key only. FAIL: any auto-generated interpretation present |
| standard-band-names | High | Brief/Word doc/App | Band names used are exactly "Aligning", "Proving", "Scaling" | PASS: exact match, no renaming. FAIL: invented or altered band names without a recorded D4 exception |
| gating-tier-matches-brief | Critical | App Build Brief | Gating tier stated in the Diagnostic App Build Brief matches what D2 confirmed | PASS: match. FAIL: mismatch or brief omits the tier |
| score-tier-fields-present | High | MC | `{APPCODE}SCORE` and `{APPCODE}TIER` merge fields configured for diagnostic-type automations only | PASS: present for diagnostic type, absent for all other types. FAIL: either direction wrong |
| diagnostic-type-tag | Medium | MC | `lead-magnet-diagnostic` tag applied instead of `lead-magnet-[other type]` | PASS: correct tag. FAIL: wrong or missing type tag |
| app-build-handed-off | Critical | Process | This skill did not generate index.html/subscribe.js/netlify.toml directly for the diagnostic app | PASS: Diagnostic App Build Brief produced, handoff to `netlify-diagnostic-app-builder` stated explicitly. FAIL: app files written from this skill |

---

## SECTION C — DEPLOY CHECKLIST

Fill in values for each new funnel before going live.

```
GPS-AI LEAD MAGNET DEPLOY CHECKLIST
====================================
Lead magnet name:      [NAME]
Netlify site name:     gps-ai-[topic]-[type]
Source tag:            source-[topic-slug]
Type tag:              lead-magnet-[type]
PDF URL:               [URL]
Mailchimp list ID:     [ID]
Mailchimp DC:          [DC]
Journey name:          [NAME — Nurture Sequence]

PRE-DEPLOY:
[ ] Gate Build Brief handed to netlify-diagnostic-app-builder; its
    validator shows no P1 failures on the built files
[ ] PDF URL accessible in incognito browser — confirmed PDF downloads
[ ] Netlify env vars set: MAILCHIMP_API_KEY, MAILCHIMP_LIST_ID, MAILCHIMP_DC
[ ] Journey hand-off given to mailchimp-journey-builder; Journey built
    with the source tag as its trigger
[ ] All 4 emails loaded into the Journey with correct delays
[ ] Mandatory footer verbatim in all 4 emails
[ ] From name: Andrew Cooke, Growth & Profit Solutions AI (GPS-AI) - from `gps-ai-contact-and-cta-standards` Section 1
[ ] Reply-to: andrew.cooke@business-gps.com.au
[ ] Journey status: Draft (do not activate until test passes)

LIVE TEST:
[ ] Form submitted with test email address
[ ] Contact appears in Mailchimp with correct tags (source + type + prospect
    + ai-business-newsletter)
[ ] Email 1 arrives within 60 seconds
[ ] Download link in Email 1 opens the correct PDF
[ ] Netlify Functions logs: no errors

POST-TEST:
[ ] Journey status: set to Active (green Active badge confirmed)
[ ] Landing page URL shared / published
[ ] Measurement benchmarks noted (Ref 07 Section H)
```

**Diagnostic Tool addendum** — use alongside the checklist above, not instead
of it. Word-doc-only builds skip the app-related lines entirely (no Netlify
site, no deploy).

```
GPS-AI DIAGNOSTIC TOOL ADDENDUM
====================================
Delivery format:        [Word doc / App / Both]
Dimensions:              [N — odd number] | Questions: [5 x N]
Gating tier:              [Open / Partial / Full-3a / Full-3b]
Type tag:                 lead-magnet-diagnostic
SCORE / TIER fields:      [Configured — App/Both only; n/a Word-doc-only]

WORD DOC (if built):
[ ] No auto-generated interpretation, narrative, or action plan present
[ ] Band key present with topic-specific descriptions under Aligning/Proving/Scaling
[ ] Matches the app's questions and scoring exactly, if an app also exists

APP (if built — technical deploy owned by netlify-diagnostic-app-builder):
[ ] Diagnostic App Build Brief (Ref 09 Section H) handed off — confirm
    netlify-diagnostic-app-builder has built and deployed from it
[ ] Gating tier in the live app matches what D2 confirmed
[ ] {APPCODE}SCORE and {APPCODE}TIER merge fields confirmed present for this
    automation (Ref 09 Section I) — NOT the plain lead-magnet pattern
[ ] Netlify site name uses the -diagnostic suffix (Ref 07 Section G)

BOTH (if both built):
[ ] Instrument parity re-confirmed after any post-launch edit to either format
```
