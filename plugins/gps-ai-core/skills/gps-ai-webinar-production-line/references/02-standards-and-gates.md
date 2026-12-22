# Standards and gates

Contents: 1 Language and voice · 2 Forbidden · 3 Brand system · 4 Compliance ·
5 Verification · 6 The five quality gates · 7 The three-session rule ·
8 Currency watch

Applies to every asset without exception.

---

## 1. Language and voice

British English throughout: organise, realise, programme, licence (noun),
practise (verb), centre, behaviour, recognise, analyse.

Active voice. Third person for thought leadership and teaching copy - "leaders
face" rather than "you face". Imperative for calls to action, which avoids
second person naturally.

**Sage plus Rebel.** Calm authority with a contrarian edge. Not a vendor, not a
cheerleader, not a risk-averse committee. Test every paragraph against: would a
calm, deeply informed expert with a sharp mind and a distaste for hype say this?

**Signature phrases, used exactly, never paraphrased.** "AI that works for
people." · "Clear, safe, and usable." · "Strategy over shopping lists."

**Sequencing.** WHY, WHAT, HOW, NEXT in written assets. NOW, WHAT, WHY, HOW,
NOW in the live session.

**Philosophy.** AI is 20% technology and 80% psychology. Problems first,
platforms second. Literacy before capability, governance before deployment.

Demonstrate the philosophy rather than asserting it. A framework whose every
element turns out to be a decision rather than a technology fault proves the
claim several times over without stating it once.

---

## 2. Forbidden

**Words.** game-changing, revolutionary, cutting-edge, disruptive, seamless,
best-in-class, robust as filler, harness, unlock, and leverage as a verb.

**Punctuation.** Em dashes, en dashes and smart quotes. Use spaced hyphens or
restructure the sentence. This is the single most frequently breached standard,
and Word autocorrect reintroduces all three, which is why markdown remains the
paste source for anything destined for another platform.

**Constructions.** Fear-based messaging without a mitigation pathway - every
risk ships with its corrective action in the same breath. Any platform
recommendation without a defined problem. Even-numbered frameworks, lists,
steps or pillars.

**Never invent** a statistic, a benchmark, a client result or a case detail.

---

## 3. Brand system

Navy `#1F3864` · teal `#007C8A` (trust, affirmed) · amber `#F5A623` (activity,
gap, action) · danger red `#C0392B` (risk and consequence only).

**Amber text is permitted on navy only.** On white, light grey, pale navy or
teal it fails WCAG at every size. This is an auto-fail in brand QA. Every colour
pair is checked against `gps-ai-html-design-system` Section 4, the only GPS-AI
contrast table.

**Slides.** DARK / AMBER / WHITE on the sandwich rule: open DARK, alternate
WHITE and AMBER through the body, close DARK. Every timed audience activity uses
an AMBER slide - amber is the audience's cue that something is expected of them.
Body text 20pt minimum, 18pt absolute floor. Maximum three content items per
content slide.

**HTML.** Load `gps-ai-html-design-system` before writing any CSS. Barlow only.
Mobile-first, with the master responsive block, and body text scaling **up** on
mobile to a 14px floor. Touch targets at or above 44px.

**Word.** Full rules: `gps-ai-document-style-system`. Calibri. H1 navy 18pt, H2 teal 14pt, H3 dark slate 12pt, body 11pt
`#2D3748`. Full-bleed navy cover with the reverse logo and an amber accent bar.
Table headers navy with white text; alternate rows `#EAF0F8`; borders `#DDE3EC`.

**Logos.** See `04-brand-assets.md`. Never place the standard logo on a dark
background, and never reproduce the retired white-badge workaround.

---

## 4. Compliance

**Spam Act 2003** on every email: sender identity, physical location, stated
consent basis, functional one-click unsubscribe.

**Recording and consent notice** delivered aloud at session open. Say it; do not
put it on the slide.

**WCAG AA** contrast on all HTML and slides. Captions and a transcript on every
recording.

**Named organisations.** Where a case names a real firm or individual, state
only what is on the public record, cite the source and date, and check the
matter has not developed before each reuse. In a session about unverified AI
output, an outdated case outcome would be a difficult failure to explain.

---

## 5. Verification

Every statistic, benchmark or external claim carries a named source and a date,
or it is removed. Composites are labelled as composite **on screen**, not only
aloud.

Use an anchor statistic once, early, and do not repeat it. The session earns its
authority from the cases, not the number.

Route through `gps-ai-content-verifier` before delivery, and re-verify every
statistic before any session that reuses it.

---

## 6. The five quality gates

Run all five. Report each result.

| # | Gate | What it checks |
|---|---|---|
| 1 | `gps-ai-brand-qa` | Voice, punctuation, colour, density, odd-numbered frameworks, forbidden words |
| 2 | `gps-ai-contact-and-cta-standards` | Canonical email, Calendly link, 30-minute duration everywhere, no bare mailto in HTML tools, credential block visible; each bio is one Section 2 form whole (the build scripts read it at build time and keep no copy); no photo in Word |
| 3 | `gps-ai-content-verifier` | Every statistic and external claim sourced and dated |
| 4 | MECE check | One workstream per deliverable, no lifecycle stage unassigned |
| 5 | Reusability check | Every VARIABLE asset regenerable from the Session Spec alone; every FIXED asset free of session-specific detail |

Plus `scripts/qa_docx.py` on the Word set, and a render check on every HTML
artefact at 1100px and 390px with interactions exercised.

Documents that quote the banned-word list as a rule will trip gate 1
legitimately. The script whitelists those by filename; a human still reads the
result.

---

## 7. The three-session rule

A poor result in one session is noise. The same poor result three times is a
template problem.

| Layer | Change trigger |
|---|---|
| Session content (VARIABLE) | Freely, every session. This layer is meant to move |
| Session delivery | On a single session's evidence. Judgement, no threshold |
| Template (FIXED) | Three consecutive misses, or one failure severe enough to break the follow-up |

The rule protects comparability. Changing the survey questions, the attendance
threshold or the email cadence between sessions destroys the ability to tell
whether anything improved - and the temptation to change them peaks immediately
after a disappointing session, which is exactly when the evidence is weakest.

A session that felt flat but hit every number needs no change. That is the case
the rule protects against most.

---

## 8. Currency watch

Two things age rather than underperform, and both need an event trigger rather
than a review cycle.

**Statistics.** Replace when a materially better-sourced figure appears.
Re-verify before every reuse.

**Cases.** Check before each reuse for an appeal, a regulatory finding or a
correction.
