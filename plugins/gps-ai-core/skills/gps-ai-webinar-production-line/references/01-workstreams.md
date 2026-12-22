# The nine workstreams

Contents: A Session architecture · B Slide script · C Facilitator runbook ·
D Participant toolkit · E Pre-event marketing · F Post-event follow-up ·
G Repurposing engine · H Systems integration · I Measurement

Every deliverable belongs to exactly one workstream. Together the nine cover
the lifecycle from idea to evergreen reuse. Before final delivery, confirm no
deliverable appears twice and no lifecycle stage is unassigned.

---

## A. Session architecture *(gate - confirm before proceeding)*

**Deliver.** Three verb-led learning outcomes on the pattern name / detect /
apply. The minute-by-minute timing map for the full sixty minutes. One
framework, odd-numbered, each element named and defined. Verified case material
with named sources and dates. The Q&A design. The one action.

Map the framework onto an existing GPS-AI model wherever the fit is genuine.
The strongest result comes from new, memorable element names sitting on a
familiar spine: the session stands alone for first-time attendees while every
existing asset built on that spine still carries over, and it reinforces the
flagship framework rather than competing with it.

**Case material.** A mix of verified public incidents and clearly labelled
composites outperforms either alone. Weight toward Australian cases; it removes
the "that is an American problem" objection. Where a case exists at two scales,
present the larger organisation first and the smaller second - it answers the
"we are not them" objection before it forms.

**Acceptance.** One framework only. Every minute accounted for. The Q&A half
designed rather than left to chance. Every external claim sourced and dated.
Composites labelled as composite.

---

## B. Slide script

**Deliver.** A paste-ready script for Gamma (built by `presentation-architect`), one block per
slide, heading levels and list structure intact. Per slide: number, type
(DARK / AMBER / WHITE), minimal on-screen text, full spoken narration, a
graphic direction brief, a build note.

Plus, for every custom graphic, a copy-paste generator prompt naming the target
tool, dimensions, palette hex values, style and text content. **Every visual
asset ships with the prompt that produces it.** This is what makes the package
reusable rather than a one-off.

**Target 15 to 18 slides.** Include a title slide with Andrew's credential
slide straight after it as slide 2 (the Presentation bio, 1 minute; Andrew,
13 Nov 2026: the same position as the standard intro slide in
`presentation-architect`, and this deck's credential slide takes its place),
agenda and outcomes, at least two AMBER activity slides, a framework slide
designed as a reusable motif, a recap, a toolkit slide, and a closing CTA
carrying the Calendly QR code on a white card.

The framework graphic is the one worth building carefully: it recurs reduced in
the corner of every subsequent content slide with the active element
highlighted, and it is reused in the carousel, the one-page tool and the
infographic.

**Acceptance.** No slide carries more than three content items, with any
exception flagged in place and justified. Narration reads as speech, not prose.
Every graphic has a generator prompt.

---

## C. Facilitator runbook

**Cross-reference B for narration. Carry only the operational layer.** If this
document contains spoken content, the boundary has drifted.

**Deliver.** Transition language between sections, written to be said. Timing
checkpoints with a specific correction for running behind and for running
ahead. The engagement design with poll wording and chat prompts verbatim. Zoom
live configuration including the registration form (Zoom route), pre-built polls and their
launch points, chat and reaction settings, waiting room message, recording and
captions, and the co-host brief. A thirty-minute pre-flight checklist. A
dry-run checklist. Contingency scripts for the four likely failures: silent
room, technical failure, hostile or off-topic question, running over.

**Acceptance.** Andrew could hand this to a co-host and they would know exactly
what to do and when.

---

## D. Participant toolkit

**Deliver.** Seven artefacts: the primary one-page tool tied to the framework;
a one-page quick-reference card; a third artefact that **closes the framework's
highest-consequence element**; the slide deck as PDF; the recording; the
five-question feedback survey; and the Mini-Diagnostic and Discovery Session
invitation. Plus a generator prompt for each buildable artefact.

**Every artefact stands alone.** All seven are sent to people who never
attended, as an evergreen asset, so none may depend on having heard the
session. That constraint is why each carries its own short framing rather than
a reference back to "as we discussed".

The primary tool must be genuinely usable in ten minutes and must fit one page.
Prefer binary marking over a one-to-five score: a scored version invites
generosity, and the whole value is honesty.

**Acceptance.** The primary tool is one page. Nothing requires attendance to
make sense. One primary tool only.

---

## E. Pre-event marketing

**Deliver.** The registration page brief and copy brief: who arrives, what they
should do, the route from the Session Spec, and the words (drafted with
`gps-ai-landing-page-copy-specialist`). On a GPS-AI site
`gps-ai-public-site-builder` builds the page from them; a standalone page, only
when Andrew asks for one, is built as self-contained HTML for Netlify (Skill
integrations in `SKILL.md`). One long-form LinkedIn announcement. Three further
LinkedIn posts across the fortnight, each teaching something complete. One
carousel of nine to eleven slides with per-slide copy and a design brief. The
four pre-event emails.

**Two parts on every registration page** (Correction 4 in `SKILL.md`): the
page's own registration form, followed on the Zoom route by the "Nearly done:
please register on Zoom too" step; and the "Get the recording" form for people
who cannot make the date. On a GPS-AI site the template words the Zoom step and
the recording form itself, so the copy brief does not rewrite them. On the
Zoom route the T-1 reminder carries the Zoom registration link for anyone who
stopped after the first step, worded so people already registered on Zoom use
Zoom's own email. On the Zoom route the confirmation email repeats the
Register on Zoom link. Two notes from `gps-ai-public-site-builder` to pass to
Andrew: tell him before building if the session will not be recorded (the
recording form cannot be switched off yet), and the template's privacy page
does not yet mention Zoom or recording requests.

The registration link (the page on the site, not the Zoom registration URL)
goes in the first comment on every LinkedIn post, not the body. Brand standards exclude second person in thought leadership, so teaching
copy speaks about leaders rather than to the reader, switching to the
imperative for calls to action.

**Acceptance.** Every LinkedIn asset delivers standalone value if the reader
never registers. Every email states its consent basis and carries a functional
unsubscribe. Headline options supplied with the trade-off of each stated.

---

## F. Post-event segmented follow-up

**Define the segmentation precisely first** - source field, threshold, exact tag
names - then build three distinct sequences. Not one sequence with the greeting
changed; the three audiences are in materially different states and readers
notice immediately.

**Full attendance.** Assumes shared context. Toolkit within 24 hours; a
deepening resource at day three with a testimonial request; a conversion email
at day twelve.

**No-show.** The most common cause is a calendar clash, not disinterest. Any
hint of reproach converts a warm lead into an unsubscribe, and registrants who
miss one session attend the next at a materially higher rate than cold
contacts. Recording framed as "the whole thing in ten minutes" within 24 hours;
value at day five; re-invitation at day twelve.

**Partial.** Acknowledge that they came, without commenting on the leaving.
Referencing the departure reads as surveillance. Cue the recording forward to
the point they most likely missed. Two emails, not three.

On the site's own form route, plan two streams (attended, did not attend)
unless Andrew wants three (Correction 4). Recording requests
(`<prefix>-recording`) are not a stream: they get the recording Journey,
released at T+1, and anyone who also registered leaves it for their own stream.

**Acceptance.** Three genuinely different sequences (two on the site's own form
route). No participant can receive two, and nobody gets the recording twice.
Every automation has a defined exit. Every email specifies subject,
preview text, body, one primary CTA, delay, the tags checked before it sends
(If/Else rules; the Journey's entry filter stays empty), exit conditions, and
the tags applied.

---

## G. Repurposing engine

**Deliver.** The recording processing workflow. Five to seven **named** clip
moments, each with a location in the timing map, a transcript anchor phrase for
finding the exact frame, a length and hook text. A
four-week distribution calendar. At least three further asset types. The
evergreen play.

Export two cuts: full, and teaching-only. The teaching cut is the evergreen
lead magnet, because a sixty-minute asset with twenty-six minutes of other
people's questions converts far worse.

This workstream owns the plan (which moments, which cuts, when each goes
out). The editing and captions for the cuts and clips are done in Descript
through `descript-video-producer` (its Modes 4 and 6): hand it the named
moments, anchor phrases and the names, acronyms and framework terms most
likely to be mis-captioned.

**Never publish an auto-generated clip unreviewed.** Three checks each: starts
and ends on a complete sentence, captions render the mangle-prone terms
correctly, and no cut has changed the meaning of a claim about a named
organisation.

**Acceptance.** Named moments with anchors, not an instruction to find good
clips. Any coverage cap stated rather than implied.

---

## H. Systems integration

**Deliver.** The full tag taxonomy (`03-fixed-layer.md` section 4) and the
specification of the journeys built on it, for `mailchimp-journey-builder` to
build. The Zoom setup and the attendance data path, specified concretely. On a
GPS-AI site, the wiring brief for `gps-ai-website-integrations` (the route,
`zoom.registerUrl` or the joining link, the tag prefix) and the replay plan;
the replay pages themselves are built by the site skills (Skill
integrations in `SKILL.md`). The Calendly link and the booking tag
(`converted-discovery-booked`) that makes journey exits work. A text data-flow
diagram from registration to conversion. The run of show from T-21 to T+30.

**Acceptance.** The attendance path is concrete, including why the
automated-only route fails. A numbered sequence someone could follow without
prior context.

---

## I. Measurement

**Deliver.** The metric set, each with a named source system and a target. A
one-page post-session review template. The rule governing what changes the
FIXED layer.

Track one distribution that is **not** a performance measure: which framework
element attendees report seeing most. There is no good or bad result, and
across sessions it becomes proprietary research nobody else is collecting.

**Acceptance.** Every metric has a source and a target. Any deliberate omission
stated with the threshold for revisiting it.
