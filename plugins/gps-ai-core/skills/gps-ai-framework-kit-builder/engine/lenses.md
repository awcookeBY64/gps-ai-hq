# Lenses: separate but linked

A lens is another framework that deepens part of FFWA. Each lens is its own kit, built by gps-ai-framework-kit-builder, with its own project ID, and works on its own. The FFWA pages point to the right lens at the right moment.

## The four lenses, in build order

| Order | Lens | Where it plugs into FFWA | Layout | Credit (checked against sources, 21 Nov 2026) |
|---|---|---|---|---|
| 1 | Empathy map | The warm-up before FFWA. What they say and do feeds Frustrations; what they think and feel feeds Fears. Build on stakeholder-empathy-mapping | sequence (decided by Andrew, 21 Nov 2026): the five-part map from stakeholder-empathy-mapping (think and feel, what they notice, say and do, pains, gains), filled in starting with what you can see and hear. Built: P26-052 | Dave Gray, XPLANE; published in Gamestorming (2010, with Sunni Brown and James Macanufo); updated Empathy Map Canvas 2017. Credit line: "Adapted from the Empathy Map by Dave Gray, XPLANE." |
| 2 | SCARF | Inside Fears and Aspirations: which of the five domains is under threat or could be rewarded | sequence (five domains) | David Rock, "SCARF: a brain-based model for collaborating with and influencing others", NeuroLeadership Journal, issue one, 2008. Credit line: "SCARF model by David Rock (2008)." |
| 3 | Jobs to be done | Inside Wants, customer edition: the job the client is trying to get done | to decide | Origin is shared and contested: the term was popularised by Clayton Christensen (The Innovator's Solution, 2003; Competing Against Luck, 2016); Tony Ulwick (Outcome-Driven Innovation, Strategyn) and Bob Moesta also developed it. Credit line: "Based on jobs to be done theory (Christensen; Ulwick; Moesta)." Do not credit one person alone |
| 4 | ADKAR | The "what next" step after FFWA, for change work | sequence (five stages) | The Prosci ADKAR(R) Model, developed by Jeff Hiatt, founder of Prosci. Prosci and ADKAR are trademarks of Prosci, Inc. Use the five stage names (Awareness, Desire, Knowledge, Ability, Reinforcement) with this credit, and write GPS-AI's own questions. Credit line: "ADKAR(R) is a registered trademark of Prosci, Inc. GPS-AI is not affiliated with Prosci." |

Sources checked: xplane.com and Dave Gray's Medium post (empathy map); the 2008 NeuroLeadership Journal article (SCARF); Strategyn, Wharton Knowledge and Christensen's books (jobs to be done); prosci.com and Hiatt's 2006 book (ADKAR). Check the credit again with gps-ai-content-verifier when each lens kit is built, before publishing.

Record each confirmed credit in the lens kit's `background` field and here, with the source the verifier used.

## How the link works

- In the content file, each lens has `name`, `order`, `plugs_into`, `when`, `url` (empty until the lens kit is live) and `status`.
- `build_page.py --lens "Empathy map=empathy-map.html"` gives a lens a live link for that build. The "Go deeper with a related lens" panel only appears once at least one lens has a link.
- **Answers travel with the user** when the lens sits on the same website: the link carries the planner entries after `#from=`, grouped by element. The receiving lens page reads them and offers to start from them. The receiving side is built into the FFWA pages (engine v1.2): notes arrive in the planner (or the customer statement builder) with their marks, and a box above says where they came from.
- **On a different website**, answers travel by the Copy button.
- **Warm-up lens (v1.3):** the empathy map is marked `role: warmup` in FFWA's content file. When built with a link, FFWA shows "Start with the empathy map" under its heading instead of a lens card. On the empathy map, Carry sorts notes by quadrant (see its "How the notes are sorted" panel); without a link it copies them, sorted, for pasting.

## The "which approach when" guide page

One page that maps the whole set: FFWA and each lens, what question each answers, and when to use it. Build it with the first lens kit and update it whenever a lens or framework kit is added.
