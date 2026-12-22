# Content file: field by field

One JSON file per framework. Every output reads it; no script holds wording. The worked example is `examples/ffwa.content.json`.

Write it in plain characters: straight quotes, no long dashes, three full stops rather than an ellipsis character. British English. Mark any wording Andrew has not approved `TO CONFIRM`.

## Top level

| Field | What it holds |
|---|---|
| `kit` | About the framework: `code` (three letters, as in the project), `name`, `full_name`, `project` (ID), `layout` (`quadrant` or `sequence`), `elements` (the element keys in order), `wording_source` (where the approved wording comes from), `odd_numbers_exception` (only if Andrew has named one), `schema_version` |
| `settings` | `ai` (`enabled`, always false until ai-switch.md is complete; `button_label`), `lenses` (see lenses.md), `next_step` (`heading`, `body`, `status`), `cta` (`source`, `utm_campaign`) |
| `industries` | The industry picker: a list of `[key, label]`, for example `["ps", "Professional services"]` |
| `common` | Shared by every edition: `names`, `letters`, `depth` (FFWA's iceberg; leave out if the framework has no depth idea), `cols` and `rows` (the two axes, each `[label, sub-label]`), `arrows` (the logic between elements), `slides` (on-slide lines such as `depth_line`), `video` (on-screen lines such as `footer`) |
| `editions` | One entry per edition (use case), below |

## Each edition

| Field | What it holds | Used by |
|---|---|---|
| `key`, `slug`, `label` | `E1`, the folder word (`AI-Change`), the plain name | All |
| `title`, `page_title`, `lede`, `grid_title` | Headings and the opening line | Page, slides, video |
| `desc` | One line per element for this edition | Page, slides, video |
| `q` | Per element: the question ladder (`open`, `deeper`, `check`), what to listen for (`listen`), what to say if they deflect (`ifsay`), and the hear, see, ask, fit and miss prompts | Page |
| `ind` or `statement` | Examples by industry. People-focused editions use `ind` and `people` (a named role, the change, and examples by `stages`); customer editions use `statement` (a segment and three points per element) | Page |
| `stages` | The stages of a change: `[key, label, when]` | Page |
| `why`, `when`, `moves` or `steps`, `mistakes`, `guide` | Card lists of `[heading, text]`. Keep them to 3, 5 or 7 items | Page |
| `sort` | The practice task: one comment and the items to sort | Page |
| `steps_walk` | The "walk in order" narration, one line per element | Page |
| `background` | Credits and the ideas the framework rests on | Page |
| `notes` | Speaker notes, one per slide (`iceberg`, `grid`, `statement`) | Slides, narrated video, facilitator notes |
| `slide_statement` | Customer editions: the statement slide's title, rule lines and steps | Slides, video |
| `cta` | Optional: this edition's own booking box `heading` and `body` (contact standards Section 5); buttons and links stay the standard ones. Without it the general wording is used (added to FFWA at v1.8) | Page (take-home, lead magnet) |
| `next_step` | Optional: this edition's own `heading`, `body` and `status`, used in place of `settings.next_step` (FFWA's customers edition has its own from v1.10) | Page (take-home, lead magnet, hub) |

## Quadrant layout: the seven-slide deck (v1.11)

When an edition's `notes` include `title`, build_slides.py builds seven slides (slides_quadrant.py) and render_video.py adds an opening and closing card. It needs:
- `common.slides`: `why_title`, `example_title`, `example_stage` (which stage of `people` to show), `questions_title`, `questions_more`, `turn_title`, `brand_line` (the GPS-AI first mention on slide 1), `status`.
- `common.video`: `open_title`, `open_sub`. `common.fit_heading`, `fit_status` (labels for `here`, `before`, `coming`), `fit_inside`.
- Each edition: `hook` (slide 1 headline), `fit` (`path` of tools with `status`, `inside`, `credit`), and notes `title`, `why`, `example` (people editions), `questions`, `fit`, one line per [click]. Customer editions may add `slide_questions_more`. Your turn shows the edition's `next_step` (or the shared one).
- Questions come from `q[part].open`, or `q[part].ask` in customer editions. The worked example comes from `people` for the first industry.

## Sequence layout: what changes

For `kit.layout: sequence` (the empathy map, P26-052):
- `kit.elements` is the display order and `kit.fill_order` the order people fill it in (they can differ).
- `common`: `names` and `lines` per part; `feeds` (the FFWA keys each part feeds: `fr`, `fe`, `wa`, `as`, or `ev` for evidence) and `feeds_label`; `ffwa_names`; `tags` and `tag_help`; `two_tools`, `privacy`, `carry_label`, `skip_label`, `next_q_label`; `slides` (`map_hint`, `ffwa_title`) and `video` (`footer`, `ffwa_title`).
- Each edition: `desc` and `q` per part (`open`, `deeper`, `check`); `examples` per industry (`who`, `context`, `entries` per part as `[text, tag]`); `why` (3), `when` (5), `how` (5), `mistakes` (5); `background`; `notes` (`map`, `ffwa`); its own `next_step`; customer editions add `rule`.
- `settings.lenses` holds an entry named `FFWA`: given a URL with `--lens "FFWA=<page>"`, the "Carry this into FFWA" button opens that page with the notes placed.

### Added in v1.3
- `kit.elements` now equals `kit.fill_order`: one order everywhere.
- `common`: `map_heading`, `order_hint`, `tag_key` (tag and meaning), `feeds_matrix` (part to quadrant: `now`, `later` or `ev`), `feeds_marks`, `feeds_heading`, `feeds_intro`, `feeds_legend`, `prompts` (hint per part), `prompt_more`, `ask_label`, `more_q_label`, `next_q_placeholder`, `useeg_label`, `useeg_confirm`, `start_label`, `copy_label`, `egnote_tail`, `ex_note`, `walk`, `fit_heading`, `fit_status`, `fit_inside`, `carry` (`heading`, `what`, `when`, `how_link`, `how_copy`, `how_none`, `why`, `sort_h`, `sort`, `check`, `done_copy`, `done_none`, `need`), `after_heading`, `tags_heading`; `video.open_title`, `video.open_sub`.
- Each edition may add: `ffwa_line` (FFWA in one line), `fit` (`path` of tools with `status` here, live or coming; `inside`; `credit`), `after` (three next steps), `practice`, and overrides of `lines`, `prompts`, `carry`, `feeds` (for example the customer edition sends Say and do's second line to evidence), `ask_label`, `ex_note`, `egnote_tail`; customer editions their own `why`, `how`, `mistakes`.
- Examples may carry `role` (the role label put into the planner, never a name) and, for customer editions, `short` (the short name used in FFWA's statement).
- `notes` now: `title`, `why`, `map`, `example`, `questions`, `ffwa`, `fit`, with one line per [click].
- FFWA content file: a lens with `role: warmup` and `status: live` plus `common.warmup` shows the empathy map pointer, only when the lens has a link.

## Adding an edition

Copy the closest edition, give it the next key (`E4`) and a new slug, rewrite every field for the new audience, and keep the element keys the same. Then follow gps-ai-filing-system, procedure 7.8 (Add an edition).

## Printable worksheet (v1.12)

`build_worksheet.js` builds the printable worksheet (Word, then PDF through LibreOffice) for one edition, in the GPS-AI Word style (gps-ai-document-style-system: A4, Calibri, standard header and footer with the copyright line, no cover page, date-free). Every word comes from the content file: the page's own wording where it exists, and a `worksheet` block for the paper versions of the page's planner wording (fill it in by hand, circle A, H or O, keep it with your notes). Anything new is marked `status: TO CONFIRM` until Andrew approves it.

Where the block lives:
- Engine kits: `common.worksheet`, with an edition's own `worksheet` block on top (key by key).
- The Tasks change kit (timeline, P26-053, own schema): a top-level `worksheet` block.

What it holds, by layout:
- All: `header_left` (header, left; the right side is the edition `label`, or `header_right`), `label` (the eyebrow over the title), `brand_line` (GPS-AI written out in full; quadrant kits fall back to `common.slides.brand_line`), headings (`what_heading`, `why_heading`, `when_heading`, `how_heading`), `credit_heading`.
- Quadrant (FFWA), people editions: `how_title`, `how_intro` (the page's "How to use it" heading and line), `questions_heading`, `questions_intro`, `q_labels` (`open`, `deeper`, `check`, `respond`, `fit`, `miss`), `map_heading`, `map_intro`, `map_steps` (3), `key` and `key_label`, `who_label`, `change_label`, `stage_label`, `future_label`, `future_options` (3), `why_label`, `next_label`, `count_label`, `count_help`.
- Quadrant, customer edition (E3), its own block: `q_labels` (`ask`, `see`, `fit`, `miss`), `niche_label`, `short_label`, `hints` per quadrant, `lines_per_quadrant`, `say_heading`, `say_intro`, `frame` (the statement's five lines with blanks), `fear_label`, `fear_check_heading`, `fear_check_row`, `fear_check_options`, `fear_check_help`.
- Sequence (empathy map): `parts_intro_tail`, `q_labels` (`open`, `deeper`, `check`, `feeds`), `map_heading`, `map_intro`, `key_label`, `who_label`, `change_label` (customer edition: "Their situation"), `letters` (A, H, O). It also reads `common` keys the page uses: `map_heading`, `order_hint`, `tag_key`, `prompts`, `feeds`, `dest_label`, `dest_ev`, `ffwa_names`, `next_q_label`, `after_heading`, `feeds_heading`, `feeds_intro`, `feeds_matrix`, `feeds_marks`, `feeds_legend`.
- Timeline (Tasks change): `how` (3), `layers_heading`, `clock_heading`, `clock_intro`, `layer_actions_heading`, `work_word` (replaces `{work}` in `layerActions`), `map_heading`, `map_intro`, `work_label`, `layer_label`, `stage_label`, `who_label`, `actions` (3), `fits_heading`, `fits_state` (paper wording for a `fits` state, for example "Free on this site"). It also reads `pdf` (intro, columns, stage messages, actions, questions, check-in, sources), `layers`, `stages`, `layerActions`, `fits`, `note` and `sources`.
