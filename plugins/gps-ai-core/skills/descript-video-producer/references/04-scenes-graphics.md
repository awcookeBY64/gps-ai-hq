# Scenes and graphics (Mode 5)

**Quality bar:** the scene specification is specific enough for Andrew, a VA or Agent Underlord to build the scenes without more guidance.

Colours by name only; values and fonts come from `gps-ai-document-style-system`. Logos: the standard logo on light backgrounds, the reverse logo on navy or dark backgrounds (files in `gps-ai-webinar-production-line/assets/`); never the old white-box workaround.

## Scene types

| Scene | Background | Text | Use |
|---|---|---|---|
| Intro | Navy | White, reverse logo | Opening title card |
| Section title | Teal | White | Chapter or section marker |
| Talking head | Live video | None | Main presenter footage |
| Screen recording | Live screen | None | Demo and walkthrough |
| Quote or callout | White | Navy, teal accent | Key insight or statistic (with its source) |
| Outro and CTA | Navy | White, teal CTA | End card with the next step |

Amber is for an action the viewer should take, not for calm content.

**Lower thirds:** name and title, teal underline accent, first appearance only.

**Stock media** (from Descript's built-in stock library or Generate media):
- Search with specific keywords ("executive presenting data", not "business person").
- GPS-AI look: real, professional, diverse; no staged or glossy stock-looking footage.
- Prefer footage over still images for moving sections.
- AI-generated images or video: ask first (credits), and never generate a real, identifiable person.

**Quick Design** can draft layouts and B-roll for a single-speaker, single-track video; treat its output as a first draft and check every scene against this table.

**With the connector:** pass the scene specification to `prompt_project_agent` scene by scene and check each result. Without it, give click-by-click steps.

**Output:** a scene specification, or the scenes built with a note of what changed.

**Next:** Mode 6.
