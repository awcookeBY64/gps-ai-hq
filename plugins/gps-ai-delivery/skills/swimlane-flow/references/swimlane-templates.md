# Swimlane Templates

Five structural starting points for the processes that come up most often. These are shortcuts for the "propose a guess" half of the inference-first interview (`workflows/progressive-interview.md`, step 7) — read the matching template as soon as you know which process you're mapping, adapt it to what the archetype file and the owner's own corrections tell you, and don't present it as fixed. A template is a first draft, not an answer key.

Each entry gives the typical node sequence, the lanes it usually touches, and a compact XML fragment showing the pattern — node and edge cells only, meant to be dropped into the pool/lane skeleton from `references/drawio-standards.md` rather than used as a standalone file. Node `id`s in these fragments are placeholders (`c1`, `c2`...) — renumber per the placement algorithm when generating a real diagram, and always run the full 5-step algorithm rather than pasting these coordinates in verbatim, since real x-positions depend on how many steps the actual process turns out to have.

## Contents

1. Content Creation
2. Sales
3. Onboarding
4. Fulfillment
5. Admin / Ops

---

## 1. Content Creation

**Typical shape:** idea → draft → review/edit → publish → distribute → measure. Usually the archetype with the widest range of AI involvement, since drafting and first-pass editing are now commonly AI-assisted even in otherwise low-tech businesses.

**Common lanes:** Owner (topic selection, final approval, voice/judgment calls), AI (drafting, first-pass editing, repurposing into formats), Team (scheduling/publishing, design, if present), Output (published piece, distribution log).

```xml
<mxCell id="c1" value="Pick topic / idea" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=11;" vertex="1" parent="lane-owner"><mxGeometry x="40" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="c2" value="Draft first pass" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=11;" vertex="1" parent="lane-ai"><mxGeometry x="260" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="c3" value="Review &amp; edit for voice" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#D5E8D4;strokeColor=#82B366;fontSize=11;" vertex="1" parent="lane-owner"><mxGeometry x="480" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="c4" value="Publish" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=11;" vertex="1" parent="lane-team"><mxGeometry x="700" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="c5" value="Published piece" style="shape=note;whiteSpace=wrap;html=1;fillColor=#EDF2F7;strokeColor=#666666;fontSize=11;size=14;" vertex="1" parent="lane-output"><mxGeometry x="700" y="45" width="140" height="60" as="geometry"/></mxCell>
<mxCell id="e1" edge="1" parent="pool-1" source="c1" target="c2" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#666666;"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e2" edge="1" parent="pool-1" source="c2" target="c3" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#666666;"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e3" edge="1" parent="pool-1" source="c3" target="c4" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#666666;"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e4" edge="1" parent="pool-1" source="c4" target="c5" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#666666;"><mxGeometry relative="1" as="geometry"/></mxCell>
```

**Watch for:** "review & edit for voice" is a near-universal green (high-value/protect) tag — it's the step where the owner's actual voice survives or doesn't, and it's the step most owners try to skip or hand off too early. Flag it explicitly rather than letting it slide by as just another box.

---

## 2. Sales

**Typical shape:** lead arrives → discovery call booked → call happens → proposal sent → decision (signed / not signed) → if signed, handoff to fulfillment; if not, nurture or close-lost.

**Common lanes:** Owner (the call itself, proposal judgment calls), AI (scheduling confirmations, proposal drafting from a template, follow-up drafting), Team (CRM admin, contract paperwork, if present), Output (booked call, sent proposal, signed contract).

```xml
<mxCell id="s1" value="Lead books discovery call" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=11;" vertex="1" parent="lane-ai"><mxGeometry x="40" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="s2" value="Run discovery call" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#D5E8D4;strokeColor=#82B366;fontSize=11;" vertex="1" parent="lane-owner"><mxGeometry x="260" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="s3" value="Send proposal" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F8CECC;strokeColor=#B85450;fontSize=11;" vertex="1" parent="lane-owner"><mxGeometry x="480" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="s4" value="Signed?" style="rhombus;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=11;" vertex="1" parent="lane-owner"><mxGeometry x="700" y="35" width="120" height="80" as="geometry"/></mxCell>
<mxCell id="s5" value="Signed contract" style="shape=note;whiteSpace=wrap;html=1;fillColor=#EDF2F7;strokeColor=#666666;fontSize=11;size=14;" vertex="1" parent="lane-output"><mxGeometry x="880" y="45" width="140" height="60" as="geometry"/></mxCell>
<mxCell id="s6" value="Add to nurture sequence" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFE6CC;strokeColor=#D79B00;fontSize=11;" vertex="1" parent="lane-ai"><mxGeometry x="880" y="140" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="e5" edge="1" parent="pool-1" source="s1" target="s2" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#666666;"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e6" edge="1" parent="pool-1" source="s2" target="s3" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#666666;"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e7" edge="1" parent="pool-1" source="s3" target="s4" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#666666;"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e8" value="Yes" edge="1" parent="pool-1" source="s4" target="s5" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#82B366;"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e9" value="No" edge="1" parent="pool-1" source="s4" target="s6" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#666666;"><mxGeometry relative="1" as="geometry"/></mxCell>
```

**Watch for:** "send proposal" is the single most common bottleneck across every archetype in this template — nearly always worth checking whether it's templated or written fresh each time (see `references/opportunity-categories.md`, Automate vs. Digital Asset). "Run discovery call" is almost always green — protect it even when everything around it gets automated. Don't let the "no" branch dead-end; if the owner doesn't have a defined nurture path, that's a finding, not a diagram gap to quietly fill in.

---

## 3. Onboarding

**Typical shape:** contract signed → welcome sent → intake/kickoff info collected → kickoff call or asset delivery → access/systems set up → first deliverable or milestone.

**Common lanes:** Owner (kickoff call, judgment on client-specific setup), AI (welcome sequence, intake form processing), Team (systems/access setup, if present), Output (completed intake, granted access, delivered kickoff asset).

```xml
<mxCell id="o1" value="Send welcome sequence" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=11;" vertex="1" parent="lane-ai"><mxGeometry x="40" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="o2" value="Collect intake info" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=11;" vertex="1" parent="lane-ai"><mxGeometry x="260" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="o3" value="Run kickoff call" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#D5E8D4;strokeColor=#82B366;fontSize=11;" vertex="1" parent="lane-owner"><mxGeometry x="480" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="o4" value="Set up access/systems" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=11;" vertex="1" parent="lane-team"><mxGeometry x="700" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="o5" value="Client fully onboarded" style="shape=note;whiteSpace=wrap;html=1;fillColor=#EDF2F7;strokeColor=#666666;fontSize=11;size=14;" vertex="1" parent="lane-output"><mxGeometry x="920" y="45" width="140" height="60" as="geometry"/></mxCell>
```

**Watch for:** onboarding is the archetype most prone to being entirely undocumented and living only in the owner's head — treat "how does this actually start" as a real question rather than assuming it mirrors the sales handoff cleanly. It's also a common Delegate candidate (`references/opportunity-categories.md`) since it's usually procedural once the kickoff call is done.

---

## 4. Fulfillment

**Typical shape:** varies more than any other template by archetype — a coach's fulfillment is a recurring session, a course creator's is content access, an agency's or service provider's is project delivery, a SaaS's is usage/support. Don't force a single default shape; use the matching archetype in `references/business-archetypes.md` to pick the right variant before proposing a guess.

**Common lanes:** all four are frequently in play here — this is usually where Team involvement is heaviest if a team exists at all, and where the largest number of high-value (green) owner-only steps cluster for expertise-driven businesses.

```xml
<mxCell id="f1" value="Deliver session / milestone" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#D5E8D4;strokeColor=#82B366;fontSize=11;" vertex="1" parent="lane-owner"><mxGeometry x="40" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="f2" value="Log progress / notes" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFE6CC;strokeColor=#D79B00;fontSize=11;" vertex="1" parent="lane-team"><mxGeometry x="260" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="f3" value="Send recap / next steps" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFE6CC;strokeColor=#D79B00;fontSize=11;" vertex="1" parent="lane-ai"><mxGeometry x="480" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="f4" value="Milestone delivered" style="shape=note;whiteSpace=wrap;html=1;fillColor=#EDF2F7;strokeColor=#666666;fontSize=11;size=14;" vertex="1" parent="lane-output"><mxGeometry x="480" y="45" width="140" height="60" as="geometry"/></mxCell>
```

**Watch for:** fulfillment is where "bottleneck because it's genuinely irreplaceable expertise" and "bottleneck because nobody ever built a system around it" get confused most often — the annotation review (interview step 11) needs to distinguish these carefully, since the fix for the first is protect/delegate-the-surrounding-admin, and the fix for the second is closer to eliminate/automate. Getting this wrong (recommending automation of something only the owner can actually do) is the fastest way to lose the owner's trust in the roadmap.

---

## 5. Admin / Ops

**Typical shape:** the least customer-facing template and usually the richest source of Automate and Eliminate opportunities, because admin work is disproportionately repetitive and rules-based compared to sales or fulfillment. Typical nodes: invoicing, expense tracking, reporting/reconciliation, scheduling/calendar admin, basic customer support triage.

**Common lanes:** Owner (approvals, judgment calls on exceptions), AI (data entry, first-pass categorization, drafting), Team (execution, if present), Output (invoice sent, books reconciled, report generated).

```xml
<mxCell id="a1" value="Generate invoice" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFE6CC;strokeColor=#D79B00;fontSize=11;" vertex="1" parent="lane-ai"><mxGeometry x="40" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="a2" value="Owner reviews/approves" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=11;" vertex="1" parent="lane-owner"><mxGeometry x="260" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="a3" value="Send &amp; log invoice" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFE6CC;strokeColor=#D79B00;fontSize=11;" vertex="1" parent="lane-ai"><mxGeometry x="480" y="45" width="160" height="70" as="geometry"/></mxCell>
<mxCell id="a4" value="Invoice sent" style="shape=note;whiteSpace=wrap;html=1;fillColor=#EDF2F7;strokeColor=#666666;fontSize=11;size=14;" vertex="1" parent="lane-output"><mxGeometry x="480" y="45" width="140" height="60" as="geometry"/></mxCell>
```

**Watch for:** admin/ops is the template most likely to surface an Eliminate candidate rather than just an Automate one — a step that exists because it always has, not because it still serves a purpose (a report nobody reads, a manual reconciliation a bank feed already handles). Ask directly whether the output of each admin step actually gets used by anyone before assuming it's worth automating rather than dropping (`references/opportunity-categories.md`, Eliminate).
