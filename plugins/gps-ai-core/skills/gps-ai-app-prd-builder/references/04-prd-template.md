# 04 - PRD template (and visuals)

The PRD is the architect's plans: what the app must do, for whom, and how everyone will know it
does it. Write it for two readers at once: Andrew (plain English, decisions visible) and Claude
the builder (precise, testable, nothing left to guess). Conditional sections appear only when
they apply; say "Not applicable - <reason>" rather than silently omitting a numbered section, so
the numbering stays stable across every GPS-AI PRD.

**Contents:** 1. File header · 2. The 15 sections · 3. Change-mode PRDs · 4. Writing the requirement checks well · 5. Writing style · 6. Visuals (Phase 4)

## 1. File header

```
# PRD - <App name>
Project: <P26-0xx> · Code: <ABC> · Mode: <New build/Change/Retrofit> · Tier: <n>
Version: v0.1 · Status: DRAFT - awaiting Andrew's approval · Last updated: <YYYY-MM-DD>
Owner and approver: Andrew Cooke<, plus client approver if client-owned>
Related: Build_Plan.md · Decision_Log.md · <existing materials>
```

Status line moves through: `DRAFT - awaiting Andrew's approval` → `APPROVED v1.0 <date>` →
`IN BUILD - Stage <n>` → `BUILT - awaiting go-live` → `LIVE <date>`.

## 2. The 15 sections

**1. Summary and purpose** - the problem, who it's for, what success looks like (observable
measures), in under 150 words. A busy reader should be able to stop here.

**2. Users and roles** - table: role · what they can do · what they must not see or do.

**3. Scope** - what this version does (short list), and an explicit **Out of scope** list. Out of
scope is the best defence against projects quietly growing; always include at least three items,
including "native App Store / Google Play app" unless requested.

**4. Requirements** - numbered `R1, R2…`, grouped by journey step. Each requirement:

```
R4. When someone submits the form with a valid email, they are added to the Mailchimp audience
    with the tag `ovh-pdf-download`.
    How we'll know it works: Andrew downloads the PDF using his clean Mailchimp test address;
    within one minute that contact in Mailchimp shows the tag.
    Priority: Must / Should / Could
```

Rules: one behaviour per requirement; written as what a user or the system does, not how the
code does it; the check is something Andrew can do in about 10 minutes without code; include the
unhappy paths (wrong input, duplicate entry, service down, empty states). **Every requirement
gets a written check, including conditional, deferred or "if Andrew chooses X" requirements.**
Write the check for the recommended option and mark it provisional; never write "check to
follow".

**5. Quality standards** - speed (e.g. main screen usable within 3 seconds on 4G), reliability,
mobile-browser behaviour, accessibility (WCAG 2.2 AA baseline: keyboard use, contrast, labelled
form fields, screen-reader text), branding standard, print behaviour if relevant.

**6. Screens and flows** - numbered screens with a one-line job each, linked to the approved
visuals (Appendix C), plus the flow between them.

**7. Data** - table: data item · why collected · where stored (provider and country) · who can
see it · how long kept · how deleted. "None stored" is a valid and welcome answer.

**8. Technology choices** - table: job · choice · plain-English reason · alternatives considered
· consistent with existing apps? (`09-stack-and-costs.md`)

**9. Integrations** - each connected service: what flows in or out, the trigger, and what
happens if that service is down.

**10. AI features and governance** *(conditional)* - per `08-ai-governance.md`.

**11. Security, privacy and cyber risk** - privacy baseline, the seven-area assessment, the risk
register and remediation plan, per `07-security-cyber-privacy.md`.

**12. Running costs** - per `09-stack-and-costs.md`.

**13. Client ownership and handover** *(conditional)* - per `10-handover-map.md`.

**14. Definition of done and sign-off** - the checklist that must all be true before the build is
finished: every requirement check passed; every "Must fix before launch" risk closed; go-live live
test passed; documents current; Andrew's sign-off (and the client's, with the handover pack, if
client-owned). Include a sign-off block: name · role · date · "approved / approved with notes".

**15. Open questions and assumptions** - high-stakes items awaiting Andrew's call first (marked
PROVISIONAL), then Claude defaults to review, then (Retrofit) the improvement backlog.

**Appendices:** A. Current State Summary *(Change, Retrofit)* · B. Project glossary (only the
terms used in this PRD, from `11-plain-english-glossary.md`, plus new ones) · C. Visuals (links or
embedded diagrams).

## 3. Change-mode PRDs

For a change to an app that has a PRD: update that PRD in place (new version number, change
history entry, requirements added as new numbers, removed ones struck through with the reason) and
add a short "Change summary" box at the top: what's changing, why, and which requirements and
risks it touches. For an app without a PRD and no retrofit: write a change PRD with Appendix A
carrying the Current State Summary.

**Mini PRD** for a small self-contained fix: summary · current behaviour · the change · how we'll
know it works · what stays untouched · rollback point. One page.

## 4. Writing the requirement checks well

- Observable: something seen on screen, in Mailchimp, in an inbox, in an admin page.
- Specific: exact wording, tag names, timings ("within one minute").
- Independent: Andrew can do it without Claude interpreting code.
- Independent evidence beats "did it work?": check in a second place (the Mailchimp contact,
  the admin list), not just the success message.
- **Test email addresses:** for anything that touches Mailchimp, use a clean test address that has
  never been permanently deleted from Mailchimp and has no `+alias` (the rule in
  `netlify-diagnostic-app-builder`; Mailchimp handles these badly). For sign-in and invitation
  tests that don't touch Mailchimp, a plus-address in a private browser window is fine (the rule
  in `founder-guided-golive`). Where a specialist skill sets a test rule, it wins.

## 5. Writing style

Plain sentences, British English, no hype words, odd-numbered lists for frameworks. Explain each
technical term once with an analogy and add it to Appendix B. Put builder-only detail (field
names, function names, table names) in clearly marked "For the builder" notes beneath the
plain-English requirement, never in place of it.

## 6. Visuals (Phase 4)

Pictures reveal misunderstandings that words hide: reading "a results page with recommendations"
can mean three different screens to three people.

| Tier | Produce | Approve before |
|---|---|---|
| 1 | Wireframe of the main screen | Writing requirements |
| 2 | Wireframe of every screen + a flow diagram | Writing requirements |
| 3 / client-facing | Wireframes and flow first; once approved, clickable branded mockups | Writing requirements, then the build plan |

- **Wireframes** are deliberately plain (grey boxes, real headings and button wording, no colour)
  so the conversation stays on layout and flow. Include an empty state and an error state for the
  main screen.
- **Flow diagrams:** inline diagram (boxes and arrows) showing screens and decision points.
- **Clickable mockups:** use the Design artifact type where available; otherwise a single
  self-contained HTML artifact. GPS-AI apps use `gps-ai-html-design-system` tokens; client apps
  use the client's captured branding (logo, colours, fonts, tone). Check at phone width and in a
  screenshot before showing Andrew.
- For a change spanning several screens of an existing app, hand the UX plan and clickable
  wireframe to `app-ux-integration-plan` and reference its output here.
- Accessibility and mobile: WCAG 2.2 AA baseline, layout that adapts to a phone.
- Wireframes before mockups, always, so flow is settled before anyone debates colours.
