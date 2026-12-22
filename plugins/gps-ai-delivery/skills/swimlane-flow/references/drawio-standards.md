# draw.io XML Standards

This file is the technical reference for generating valid `.drawio` files. Read it in full before generating any diagram — partial application of these rules (e.g. getting node styling right but skipping the placement algorithm) is the single biggest cause of the messy, crossing-arrow diagrams this skill exists to avoid.

## Contents

1. File skeleton
2. Pool and lane construction
3. Lane selection logic
4. Node construction and sizing
5. The 5-step Swimlane Placement Algorithm
6. Arrow / connector rules
7. Cross-lane edge parenting
8. Color system and hex values
9. The legend
10. Common mistakes that break rendering

---

## 1. File skeleton

Every output is a complete `.drawio` file — an `<mxfile>` wrapping one `<diagram>` wrapping one `<mxGraphModel>`. Cell `id="0"` and `id="1"` are the two required system cells (the model root and the default layer); every cell you create is a descendant of `id="1"`, directly or through a container.

```xml
<mxfile host="app.diagrams.net">
  <diagram name="Sales Process" id="sales-process-1">
    <mxGraphModel dx="1400" dy="900" grid="1" gridSize="10" guides="1" tooltips="1"
        connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1650"
        pageHeight="1275" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

Everything else — the pool, lanes, nodes, and edges — goes inside that `<root>` element, as children of `id="1"` or of a container, built up through sections 2-9 below. Note that this skeleton (and every other XML snippet in this file) is shown without comments deliberately — see the last item in Section 10 for why real output should never contain `<!-- -->` comments even though this reference file's own prose uses them freely to explain the XML around it.

Use landscape page dimensions (`pageWidth="1650" pageHeight="1275"`, roughly A4/Letter landscape at 150dpi-equivalent) as the default — swimlane diagrams are wide, and a landscape page avoids draw.io auto-tiling the export across multiple pages for a modest 6-8 step process. Widen it further for longer processes rather than shrinking node spacing.

## 2. Pool and lane construction

Use a real Pool container, not a set of independent same-style boxes that merely look aligned. The pool owns the lanes; the lanes own the step nodes. This nesting is what makes the diagram behave correctly when resized, collapsed, or edited by hand afterward.

**Pool** (one per diagram, or one per process if you're placing multiple processes on one canvas):

```xml
<mxCell id="pool-1" value="Sales Process" 
    style="swimlane;horizontal=0;childLayout=stackLayout;startSize=30;fillColor=none;strokeColor=#666666;fontSize=14;fontStyle=1;html=1;"
    vertex="1" parent="1">
  <mxGeometry x="40" y="40" width="1400" height="600" as="geometry" />
</mxCell>
```

`horizontal=0` makes this a horizontal pool (lanes stack top to bottom, steps flow left to right within each lane) — this is the correct orientation for swimlanes read the way people naturally read a process: left-to-right through time, top-to-bottom through actors. `childLayout=stackLayout` keeps lanes automatically stacked and resized as a set; you still give each lane an explicit height, but you don't have to hand-compute cumulative y-offsets — draw.io does that when the file is opened, and your generated geometry only needs to be internally consistent (each lane's `y` is relative to the pool, starting at `startSize` and stacking downward by each lane's own height).

**Lane** (one per actor lane, in fixed top-to-bottom order — see Section 3):

```xml
<mxCell id="lane-owner" value="Owner" 
    style="swimlane;startSize=30;fillColor=#F5F5F5;strokeColor=#666666;fontColor=#333333;fontSize=12;fontStyle=1;html=1;"
    vertex="1" parent="pool-1">
  <mxGeometry y="30" width="1400" height="160" as="geometry" />
</mxCell>
```

Lane `width` should match the pool's inner width and gets extended later if the process needs more horizontal room than initially estimated (see Section 5, Step 3). Lane `y` is relative to the pool and equals the running sum of every lane above it, plus the pool's own `startSize`: the first lane's `y` equals the pool's `startSize` (`30` in the examples here, since that's the pool header height it sits below), and each subsequent lane's `y` is the previous lane's `y` plus the previous lane's `height`.

Standard lane heights: `160` for a lane with a single row of nodes, `220`-`280` for a lane that genuinely needs two or three vertically-offset rows. Stacking rows within a lane isn't rare or a sign of a problem — it's the normal way to fit multiple decision-branch outcomes that land in the same lane at different points along the process without repeatedly widening the whole diagram. Reserve "split into two processes" for when the *process itself* is doing two genuinely different jobs (see `workflows/expand-process.md`'s guidance on splitting an overloaded node), not just when one lane happens to need more vertical room.

## 3. Lane selection logic

Lane order is always Owner → AI → Team → Output, top to bottom, when present — this fixed order matters because readers learn to scan diagrams the same way every time, and an inconsistent order across diagrams from this skill undermines that.

A lane is included only if it has real content:

- **Owner** — almost always present; omit only if the interview confirms the owner has zero touchpoints in this specific process (rare, but happens with fully delegated processes).
- **AI** — present if any step is already AI-handled, *or* if the annotation pass proposes converting a step to AI (in which case the node appears in the AI lane styled as a proposed/future state — see Section 8 for the dashed-border convention).
- **Team** — present only if the interview confirmed team or contractor involvement in this specific process. A solo operator's fulfillment process does not get an empty Team lane "for symmetry."
- **Output** — always present. This lane never contains actor work; it contains the artifacts and deliverables produced at the points in the process where something concrete gets created (a booked call, a sent contract, a shipped file, an invoice). Not every step produces a distinct output — only place a node here where one genuinely exists, connected upward from the step that produced it.

## 4. Node construction and sizing

Standard step node:

```xml
<mxCell id="n1" value="Run discovery call" 
    style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontColor=#333333;fontSize=11;align=center;verticalAlign=middle;arcSize=8;"
    vertex="1" parent="lane-owner">
  <mxGeometry x="180" y="45" width="160" height="70" as="geometry" />
</mxCell>
```

Geometry is relative to the node's lane, not the pool or the page. Standard size `160x70` for a normal step; widen to `180x70` if the label genuinely needs more room, but prefer a shorter label over a wider box — swimlane diagrams read better narrow. Keep node text to a single short verb phrase (per `workflows/expand-process.md`, Level 1 nodes are one-sentence-describable actions, not paragraphs). As a concrete threshold at `fontSize=11` in a `160`-wide box: a label under ~22 characters fits one line comfortably; between ~22 and ~32, expect it to wrap to two lines (still fine — `whiteSpace=wrap` handles this) or widen the box to `180`-`200`; past ~32 characters, shorten the label instead of keep widening the box, since a box that's had to grow past ~200 wide starts throwing off the fixed-interval spacing the placement algorithm depends on (Section 5).

Decision/branch nodes use a diamond: `style="rhombus;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=11;"` with a roughly square geometry (`120x80` rather than the wider rectangle) since diamond shapes need more height-to-width balance to keep label text readable.

Output-lane nodes use a slightly different shape to visually distinguish "artifact" from "action" — a document/note shape: `style="shape=note;whiteSpace=wrap;html=1;fillColor=#EDF2F7;strokeColor=#666666;fontSize=11;size=14;"`. Output-lane nodes can still carry the red bottleneck tag (an artifact that reliably piles up unprocessed — e.g. "signed contracts" sitting for days before anyone acts on them — is a real bottleneck signal), but they don't take the orange or green tags, since automate/protect are judgments about *actions*, not about the artifacts those actions produce.

**Undefined or dead-end outcomes.** When the interview surfaces a branch the business genuinely has no defined path for (see `workflows/progressive-interview.md`, step 9 — "it just kind of sits there"), don't quietly invent a plausible-sounding next step to keep the diagram tidy. Draw it honestly: a small dashed-outline node with no fill, styled `style="rounded=1;whiteSpace=wrap;html=1;fillColor=none;strokeColor=#B85450;dashed=1;fontColor=#B85450;fontSize=10;fontStyle=2;"`, labeled with what's missing rather than a fake action — e.g. "No defined follow-up" or "Gap: nobody owns this." This is itself a finding, and it should also generate a roadmap item (`references/opportunity-categories.md` — usually Bottleneck, sometimes Eliminate if the honest answer is that nothing should happen here at all).

## 5. The 5-Step Swimlane Placement Algorithm

Do these in order, as five distinct passes, not interleaved. This is what keeps a 10-node diagram from turning into a tangle — separating "what connects to what" (a graph problem) from "where does it sit on the page" (a layout problem) means you solve each one cleanly instead of both badly at once.

**Step 1 — Build the connection map.** Before writing any XML, list every node with its assigned lane, and list every connection as a `from → to` pair, including every branch outcome (`decision → yes-path`, `decision → no-path`) and every loop-back. Do this as plain text or a table, not XML. This is also the natural point to catch problems — an orphan node nothing connects to, a branch with no defined "no" path — while they're cheap to fix.

**Step 2 — Identify the main flow path.** From the connection map, trace the single most common, linear route from the process's trigger to its natural end point — the "happy path" most instances of this process actually follow. This becomes the visual spine everything else is placed relative to. If the process is genuinely just one straight line with no branches, the main path is the whole diagram and you can skip to Step 5.

**Step 3 — Place the main path.** Lay the main-path nodes left to right, one per lane-appropriate row, at a fixed horizontal interval (`x` increasing by `220` per step is a good default — `160` node width plus `60` gap). Every main-path node's `y` is simply its lane's node row (roughly `lane height / 2` minus half the node height, centering it vertically in the lane). This single pass should already look like a clean diagram on its own, before anything else is added.

**Step 4 — Place the branches.** Now position everything the connection map listed that isn't on the main path: decision outcomes, exceptions, secondary routes, loop-backs. Place a branch's nodes at the same `x` position as the point where they diverge from the main path or slightly after, offset vertically only as needed to reach the correct lane — don't offset horizontally just to "make room," since that's what causes the staggering that makes diagrams hard to follow. If two branches would land in the same lane at the same `x`, stagger their `y` slightly (e.g. `+20`/`-20` from lane-center) rather than shifting either one's `x`.

**Step 5 — Arrow audit.** Walk the full connection map one final time against the XML you've generated. For every edge, confirm: the `source` and `target` IDs both exist as node cells; the edge uses orthogonal routing (Section 6); the edge is parented correctly (Section 7); and the edge's path doesn't pass directly through an unrelated node's bounding box. Check this in both directions — a horizontal edge crossing through a node earlier or later in the *same* lane is the obvious case, but a vertical or diagonal-reading edge connecting a node in the Owner or AI lane down to the Output lane (or up from it) is just as likely to cut straight through a node sitting in whatever lane is physically between them at that `x` position, and it's easy to miss because you're not scanning that lane's row for conflicts the way you would for the main path. If an edge would cross a node, that's a sign either the crossing node needs to shift a little along `x`, or the edge needs an explicit `exitX`/`exitY`/`entryX`/`entryY` routing it around rather than through — not a sign to add a manual waypoint. Fix anything that fails this check before delivering the file.

## 6. Arrow / connector rules

```xml
<mxCell id="e1" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;jettySize=auto;orthogonalLoop=1;strokeColor=#666666;strokeWidth=1.5;" 
    edge="1" parent="pool-1" source="n1" target="n2">
  <mxGeometry relative="1" as="geometry" />
</mxCell>
```

- Always `edgeStyle=orthogonalEdgeStyle` (clean right-angle routing) — never a straight diagonal line and never a hand-plotted set of waypoints. Let draw.io's router resolve the path from the source/target geometry; if Step 5 of the algorithm found a routing problem, fix it by repositioning nodes, not by injecting `<Array as="points">` waypoints.
- Every edge cell must include `<mxGeometry relative="1" as="geometry" />`, even though it carries no explicit coordinates — omitting it causes malformed rendering in some draw.io versions.
- Forward flow (the normal case) needs no explicit `exitX`/`exitY`/`entryX`/`entryY` — default orthogonal routing handles left-to-right and top-to-bottom connections correctly on its own.
- **Loop-back edges** (a branch returning to an earlier step) should set explicit exit/entry points so they route visibly below or above the main flow rather than doubling back through it: `exitX=0.5;exitY=1;entryX=0.5;entryY=1;` (exit and enter from the bottom of both nodes) routes the loop underneath the diagram, which is almost always the more readable choice for a horizontal pool.
- **Decision branches** get a short label on the edge itself, not a separate text node: `<mxCell id="e2" value="Yes" style="edgeStyle=orthogonalEdgeStyle;html=1;..." edge="1" parent="pool-1" source="dec1" target="n5">`.
- Edge color rule, in order of precedence: **(1)** a decision branch edge is colored for the outcome it represents, not the (neutral) decision node it leaves — the "Yes"/positive-continuation branch gets `strokeColor=#82B366` (the same green as a Protect tag) and the "No"/negative or exception branch stays neutral `#666666`, so the reader can see at a glance which path is the happy path without re-reading every label; **(2)** absent a decision branch, an edge leaving a flagged bottleneck node may be tinted `strokeColor=#B85450` to show congestion propagating downstream, used sparingly, on the one or two edges right after the actual bottleneck rather than the whole rest of the diagram; **(3)** every other edge is neutral `#666666`. Decision-branch coloring (1) always wins if it applies — don't also apply bottleneck-tint to a branch edge.
- **Proposed/future-state edges.** When a node is a proposed future step (dashed border, "Proposed: " prefix per Section 8), the edges connecting it to the rest of the flow are dashed too (`dashed=1;` added to the edge style) — a solid edge running into a dashed box reads as inconsistent and makes it unclear whether the proposal is "live" in the diagram or not. If the proposed node is meant to *replace* an existing step rather than sit alongside it, still draw the current-state edge as solid (don't delete the as-is path) and add the proposed node with dashed edges branching from the same point, so the diagram shows both what happens today and what's being suggested — the roadmap text is where you state that one is meant to replace the other, not the diagram alone.

## 7. Cross-lane edge parenting

Parent every edge to the **pool**, not to the root layer (`id="1"`) and not to either lane it connects — including edges that stay within a single lane, for consistency:

```xml
<mxCell id="e1" edge="1" parent="pool-1" source="n1" target="n2" style="...">
```

The reason this matters: lane and node coordinates in this file format are relative to their container (a node's `x`/`y` is relative to its lane, a lane's is relative to its pool). The pool is the nearest common ancestor of every node in the diagram, in every lane. Parenting edges there — rather than to root — keeps the edge in the same coordinate space as everything it connects, which matters the moment the pool itself gets moved, resized, or the diagram gets embedded inside a larger canvas (e.g. placing two process diagrams on one page, or a Level 2 inset next to its Level 1 parent). It also means expand/collapse behavior on the pool correctly includes its connectors, and z-ordering keeps edges visually grouped with the diagram they belong to rather than jumping in front of or behind unrelated content on the same layer. Root-parented edges still render correctly in the simple single-pool case, but they stop being safe the moment a diagram gets more complex than that — parent to the pool every time so you never have to remember which case you're in.

## 8. Color system and hex values

Base (neutral, unannotated) styling:

| Element | Fill | Stroke | Font |
|---|---|---|---|
| Pool border | none | `#666666` | `#333333`, bold |
| Owner / Team / AI lane header | `#F5F5F5` | `#666666` | `#333333`, bold |
| Output lane header | `#EDF2F7` | `#666666` | `#333333`, bold |
| Standard step node | `#FFFFFF` | `#666666` | `#333333` |
| Decision node | `#FFFFFF` | `#666666` | `#333333` |
| Output artifact node | `#EDF2F7` | `#666666` | `#333333` |

Annotation overlay colors — applied to a node's `fillColor`/`strokeColor` in place of the neutral defaults above, layered onto the same node shape (a bottleneck is still a rectangle, just recolored, not a different shape):

| Tag | Fill | Stroke | Use |
|---|---|---|---|
| 🔴 Bottleneck | `#F8CECC` | `#B85450` | Delay, backlog, single point of failure — see `references/opportunity-categories.md` |
| 🟠 Automate | `#FFE6CC` | `#D79B00` | Repetitive, rules-based, low-judgment work currently done manually |
| 🟢 High-value / protect | `#D5E8D4` | `#82B366` | Owner or specialist judgment/relationship work — flag to protect, not to change |

A node needing more than one tag (common: bottleneck *and* automate) gets the fill of whichever is primary, plus a small colored corner marker for the secondary tag — a filled circle in the second color, sized `16x16` (not smaller; anything under about `12x12` disappears at normal zoom and defeats the point of tagging it), positioned overlapping the node's top-right corner as a separate small child cell in the same parent lane:

```xml
<mxCell id="n3-tag2" value="" style="ellipse;fillColor=#D79B00;strokeColor=#FFFFFF;strokeWidth=1.5;" vertex="1" parent="lane-owner">
  <mxGeometry x="184" y="39" width="16" height="16" as="geometry" />
</mxCell>
```

(shown here for a primary node at `x=180,y=45,width=160,height=70` in `lane-owner` — the marker sits at roughly `primary.x + primary.width - 16` and `primary.y - 6`, so it overlaps the top-right corner rather than floating separately.) If a node needs a third tag, which should be rare, add a second marker offset `20` further left along `x` rather than stacking markers directly on top of each other.

Proposed/future-state nodes (a step recommended for AI handling that doesn't exist yet) use a dashed border regardless of fill color: add `dashed=1;` to the style string, and prefix the label with "Proposed: " so it's unambiguous in the raw diagram that this isn't current-state.

## 9. The legend

Every diagram includes a small legend block, placed below or beside the pool (never inside a lane), built from the same shape/color pairs as the nodes so it's visually self-explanatory:

```xml
<mxCell id="legend" value="Legend" style="text;fontStyle=1;fontSize=12;align=left;" vertex="1" parent="1">
  <mxGeometry x="40" y="660" width="100" height="20" as="geometry" />
</mxCell>
<mxCell id="legend-bottleneck" value="Bottleneck" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F8CECC;strokeColor=#B85450;fontSize=10;" vertex="1" parent="1">
  <mxGeometry x="40" y="685" width="110" height="30" as="geometry" />
</mxCell>
```

Repeat the same pattern for Automate (`fillColor=#FFE6CC;strokeColor=#D79B00`) and High-value (`fillColor=#D5E8D4;strokeColor=#82B366`) as two more legend cells at `x="160"` and `x="280"`, same `y`. Skip the legend only for Level 2/3 zoom-in sub-diagrams that share a page with their already-legended Level 1 parent.

## 10. Common mistakes that break rendering

- Reusing an `id` across cells — every `mxCell` needs a unique `id` in the file, including edges. Prefix consistently (`n` for nodes, `e` for edges, `lane-` for lanes) and number sequentially to avoid collisions.
- Forgetting `html=1` in a style string that includes multi-line or formatted text — plain node labels don't strictly need it, but include it by default since it costs nothing and prevents a class of rendering glitches.
- Setting a lane or node `width` that's narrower than its label at the specified `fontSize` — draw.io won't auto-grow the box, so short labels or slightly larger boxes are both safer than a tight fit.
- Mixing `vertical` pool orientation into a diagram meant to read left-to-right — always `horizontal=0` for this skill's diagrams (see Section 2); this is *not* the same as the `horizontal` attribute inherited by individual node styles, which should stay unset/default.
- Leaving a dangling edge (a `source` or `target` referencing an `id` that doesn't exist because a node was renamed or removed during revision) — always re-run the Step 5 arrow audit after any edit to the node set, not just on first generation.
- Producing XML with unescaped `&`, `<`, or `>` inside a `value` attribute — escape as `&amp;`, `&lt;`, `&gt;` the same as any XML content.
- Adding XML comments (`<!-- ... -->`) inside the generated `.drawio` file itself. They're unnecessary in the delivered file and a real risk: an XML comment can never contain a literal `--` anywhere in its text, and it's easy to violate that by accident (an em-dash-adjacent double-hyphen, a code-style comment habit) in a way that silently produces invalid, unopenable XML. Keep any notes-to-self out of the file entirely — put them in the conversation, not in a comment node.

A complete, validated worked example combining every rule in this file — pool, three lanes, a decision node with colored Yes/No branches, all three annotation colors, cross-lane pool-parented edges, and a legend — lives at `examples/sample-sales-diagram.drawio`. When a specific rule above is ambiguous in practice, check how the worked example resolved it before improvising.
