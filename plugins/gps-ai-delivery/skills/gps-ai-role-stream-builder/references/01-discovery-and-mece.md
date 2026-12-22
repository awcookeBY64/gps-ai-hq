# Discovery and MECE checking

Every role stream is built against an existing programme, even the first one
you personally touch - GPS-AI's programmes are designed as a whole (a core
spine plus role streams) before any individual stream is added. Skipping
discovery and going straight to content is how you end up building a module
that quietly repeats a sibling role's territory, or that misses the numbered
board-video mapping every other module in the programme carries.

## What to find, in order

1. **The programme's Complete Module Map** (or equivalent master document).
   For the Executive AI Implementation Programme (EAII) this was
   `GPSAI_ExecAI_CompleteProgrammeMap_v1_0.docx`, found under a
   `Course Structure & Planning` or `Exec Course Structure & Planning`
   folder near the top of the programme's directory tree, not inside any
   individual role's folder. It lists every existing role stream's modules
   and one-line descriptions - read every one of them, not just the roles
   adjacent to the one you're building. A new role can collide with a
   spine module just as easily as with another role stream.

2. **The programme's full Course Outline.** This carries the cluster-level
   detail the module map summarises: which C.L.A.R.I.T.Y. letter and stage
   each existing cluster or module anchors to, and (critically) which board
   video number(s) each maps to. This is where you learn the *pattern* for
   how mapping is expressed, so your new role's mapping reads as
   native to the programme rather than invented in a different voice.

3. **A sibling role's finished Stream Production Package**, if any role
   stream has already shipped. This is the single most valuable discovery
   document - it shows you the exact locked artefact structure, the review
   log format, and gives you real board-mapping and companion-tool examples
   to pattern-match against. Prefer the most recently built sibling package
   over an older one; conventions get refined over time (the CTO/CDO
   package, for example, added a stream-summary table the earlier COO
   package didn't have - newer is usually more representative of current
   house style, but check with Andrew if two siblings genuinely disagree on
   structure).

4. **The companion board-level course's numbered video master table**, if
   the executive/management programme you're extending has one. GPS-AI's
   Executive AI Implementation Programme is explicitly built as "the
   management counterpart to the GPS-AI Board AI Governance Development
   Programme" (BAIG), and every module maps to specific board video
   numbers (V1 through V26 in that case). This table usually lives as an .xlsx under
   the board course's own `Course Structure & Planning` folder, one level
   up from anything executive-specific - you may need to request folder
   access to a sibling top-level course directory to find it. Do not guess
   these numbers by counting folders; the numbering does not always follow
   simple sequential folder order (paired videos, intro modules, and
   re-ordering during production all break a naive count). Find the actual
   master table.

5. **All existing role folders**, even ones that look unrelated to the new
   role on the surface. List every companion tool name and every module
   title across every existing stream before you finalise your own three
   tool names and three module titles. A tool name collision or a near-
   duplicate module title is the fastest way to signal the new stream
   wasn't built with the rest of the programme in mind.

## Requesting access when working through the device bridge

If the relevant files live on the user's computer and aren't yet in a
connected folder, use `device_list_dir` on the folder you already have to
see sibling directory names (even unconnected siblings usually show as a
names-only skeleton), then `device_request_folder_access` for the specific
parent folder that contains the structure documents - not the whole drive.
Explain in the `reason` field exactly why (e.g. "to find the master module
map and check for role-name collisions before building a new stream").

## The MECE check itself

Once you've read the above, write down - even just for yourself, before the
Step 2 proposal to Andrew - a one-line answer to: **what does
each sibling stream already own, and what is left that only this new role
should own?**

The pattern that has worked: separate the *what already exists* (a
technical register, an inventory, a build-versus-buy decision) from the
*new accountability* (ownership, fairness, value, whatever the new role's
actual mandate is) rather than picking a different technology or process to
write about. Two role streams can legitimately talk about "AI models" or
"data" as long as one owns the technical/operational register and the other
owns a genuinely distinct accountability - ownership versus architecture,
fairness versus performance, value realised versus value promised. If you
can't articulate that distinction in one sentence per sibling stream, the
scope needs rework before you propose it to Andrew.

Bring this MECE note into the Step 2 proposal in SKILL.md (ask Andrew,
using AskUserQuestion where available) - one line per sibling stream the
new role sits near, not just a general assurance that it's "different."
