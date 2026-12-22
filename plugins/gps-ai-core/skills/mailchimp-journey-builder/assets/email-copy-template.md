# Email Copy Template - 3-Email Follow-Up Sequence

Starting skeleton for GPS-AI Mailchimp follow-up Journeys. Captures the
voice, structure, and FFWA arc that works for Australian mid-market
business leaders. Rewrite the specifics for each product; keep the
structural elements in place.

---

## Voice reference

- **Direct** - name things plainly, no softening for comfort
- **Specific** - concrete examples over abstractions
- **Warm but unflinching** - care about the reader, don't avoid hard truths
- **First-person from Andrew** - "I", "my", never corporate "we"
- **Plain or near-plain HTML** - heavy templates reduce authenticity
- **Australian without caricature** - "that's the work", "right across
  Australia"; not slang-heavy

See `references/06-gps-ai-defaults.md` §5 for the full voice standard.

---

## Sequence arc

- **Email 1 (immediate):** Reframe what they just did through a proprietary
  framework. Plant the discovery session seed without asking. Deliver
  value first.
- **Email 2 (+1 week):** Deliver one piece of genuinely useful insight,
  earning the right to ask. The most-read email in the sequence.
- **Email 3 (+1 week):** The clean, direct, final ask. Explicitly the
  last contact - no needy follow-up tail.

**Length descends:** ~350 words → ~400 words → ~300 words. Closer is
shortest; at the ask, stop selling.

---

## EMAIL 1 - Reframe + Plant

**Subject:** [Recipient's action] isn't the point (here's what is)
**Preview text:** What [authority figure] saw that most [field] misses.

---

[Recipient's action] just happened. Thanks for the trust.

Whatever [score/outcome/result] you got, here's the part [the tool]
can't tell you:

**[The score/number/label] isn't the point. The [pattern/underlying
thing] is.**

[Authority figure with credentials] - [two-sentence credibility
anchor] - found something that should have ended [relevant industry]:
[core insight the authority surfaced, stated in the user's everyday
language].

[One paragraph elaborating on the insight, grounding it in the
reader's actual experience. Not abstract theory - what they literally
see on a Monday morning.]

If [outcome A], your job is to [specific action].

If [outcome B], [one dimension] is doing the damage. Find it. Fix
that one first.

If [outcome C] - welcome to the most common [result] in [field].
You're not behind. You're in front of the people who haven't [taken
the action] yet.

Next week I'll send you [specific piece of value they'll receive -
a framework, a question, a diagnostic approach]. It's the [quality
description] thing in [field] and the most ignored.

Until then, one question worth asking your [relevant audience] this
week:

*"[The single most uncomfortable, specific, diagnostic question in
the domain]?"*

If the room goes quiet, you've found something useful.

Warm regards,
Andrew

{{ANDREW_SIGNOFF}}

P.S. If you'd rather skip the slow build and talk it through directly,
[book a 30-minute discovery session](https://calendly.com/growth-and-profit/gps-ai-discovery-session?utm_content=email-1-reframe).
No deck, no pitch - we work on your actual situation.

---

## EMAIL 2 - Value Delivery

**Subject:** The [field] mistake I see in [X] out of 10 [situations]
**Preview text:** It's not what you think. And it's the cheapest thing
to fix.

---

Quick one this week.

Last email I promised [the specific piece of value]. Here it is:

**[One-phrase name for the insight - e.g. "Vague diagnosis", "Premature
action", "Unclear ownership"].**

I know - it sounds like the boring answer. Stay with me, because this
is the one that quietly destroys [X] out of 10 [situations], and it's
invisible from the inside.

Here's what it looks like in the wild:

> *"[A real-sounding quote from a real-sounding client plan - something
> generic enough to be recognisable, specific enough to feel observed]."*

Read that again. It describes [every business on earth / every plan
Andrew sees / the default failure mode].

[One paragraph explaining what a good version looks like - a medical
analogy often works. Then 2-3 specific real-world examples from history
or known case studies. Names and numbers where possible.]

Most [plans/approaches/strategies] I review - including ones from
[expensive source] - never get this sharp. The [element] stays at the
"[weak example]" level, and from there everything downstream is
incoherent. [Concrete description of the failure cascade.]

The fix is unglamorous: [one-sentence prescription]. That's it. No
framework. No 200-slide deck. Just the discipline to [specific
discipline].

If that sounds simple, it is. If it sounds easy, it isn't - which is
why most teams skip it and go straight to [the wrong thing]. And then
wonder why the same conversation comes up at next year's offsite.

Warm regards,
Andrew

{{ANDREW_SIGNOFF}}

P.S. The half-day [workshop type] I run with leadership teams is built
around exactly this. Most teams arrive thinking they know their
[answer]. Most leave with a different one.
[Book 30 minutes](https://calendly.com/growth-and-profit/gps-ai-discovery-session?utm_content=email-2-value)
and I'll show you what mine would look like applied to your situation.

---

## EMAIL 3 - Direct Ask

**Subject:** Last note from me - worth 30 minutes?
**Preview text:** Direct ask. No follow-up sequence after this one.

---

Last note in this short series. No pitch, no follow-up chain after this -
I respect inboxes.

Two weeks ago [the recipient's action happened]. You saw [the output].
You read about why [element] matters more than [common wrong focus].
You probably already know, in your gut, which [dimension/weakness] is
doing the most damage.

The question is whether anything changes.

In my experience - forty years of it, across companies that ran from
$5M to global enterprises - [clarity/change/progress] almost never
arrives by accident. It arrives because one person in the room decided
the cost of the current [state] was higher than the discomfort of
[naming it / doing the work / making the call].

If that person is you, here's what I offer:

**A 30-minute discovery session. Free. No deck.**

We work on your actual situation. I ask the questions your team is
too close to ask. By the end you'll have:

- [Specific outcome 1 - what they'll see/understand]
- [Specific outcome 2 - what they'll decide/know]
- [Specific outcome 3 - the honest assessment]

I'm not the right fit for everyone. If you need [thing Andrew won't
do] - [competitor type] do that beautifully. I'm not your guy.

If you want someone who'll sit across from you, push hard on the
[key variable], and tell you what I'd actually do in your seat -
that's the work. I'm based in Bunbury, working with leadership teams
right across Australia.

[Book the 30 minutes →](https://calendly.com/growth-and-profit/gps-ai-discovery-session?utm_content=email-3-direct-ask)

If now isn't the right time, no problem. [The tool/result] is yours
to keep, and the [framework] will still be true in six months when
it is.

Either way - thanks for engaging with the work.

Warm regards,
Andrew

{{ANDREW_SIGNOFF}}

---

## Design notes for whoever uses this template

**Merge tag fallback** - every greeting uses:
```
Hi *|IF:FNAME|**|FNAME|**|ELSE:|*there*|END:IF|*,
```

**UTM content values** are hardcoded into the Calendly link in each
email body (Mailchimp's Journey tracking panel doesn't reliably expose
the field). See `references/02-build-sequence.md` §3.7.

**FFWA hooks are embedded, not stated.** Never say "are you frustrated
that…" - describe the frustrating situation and let the reader
recognise themselves.

**The sign-off is filled, never typed.** `{{ANDREW_SIGNOFF}}` marks
where Andrew's three-line sign-off goes (`references/06-gps-ai-defaults.md`
Section 4). Copy this template to a draft, write the emails, then run
`python3 scripts/fill_signoff.py DRAFT.md`: it reads the sign-off from
`gps-ai-contact-and-cta-standards` at that moment, so a draft never
carries an old credential line. The closing above it follows
andrew-voice ("Warm regards," then "Andrew").

**Differentiation is shown not told.** Credentials appear once per
email, in the sign-off - present, not paraded. Never repeat the
credential list in the body (a passing mention of his experience in his
own words, like Email 3's "forty years of it", is voice, not a list).
The real differentiation is in the stance: refusing to soften the diagnosis,
declining to be a fit for everyone, naming the industry's bad habits.

**P.S. always earns its place.** Often the most-read line in the email.
Use for a specific second CTA, not a generic nudge.
