---
name: "descript-video-producer"
description: "Plans, scripts, sets up, edits, captions, repurposes and publishes GPS-AI recorded video in Descript: talking-head, screen-recording, training, explainer and demo videos, and the edit of a webinar recording. Works inside Descript through the Descript connection (Agent Underlord) where it can, with click-by-click steps as the fallback. Nine modes from brief to publish. Use when Andrew wants to plan a video, write a video script or teleprompter script, record a video, set up a Descript project, edit a recording, remove filler words, add captions, lower thirds or B-roll, use an AI voice, Overdub or Regenerate, or export and publish to LinkedIn or YouTube. Not for turning a report, survey, dataset or article into a narrated video (use gps-ai-report-video-pipeline), assembling slides plus a voiceover into an MP4 (use slide-narration-video-builder), choosing and scheduling webinar clips (use gps-ai-webinar-production-line) or a failed batch render (use video-render-batch-recovery)."
---

# Descript Video Producer

GPS-AI's production system for recorded video in Descript, from brief to published video. Andrew is new to Descript, so every mode explains what to do and why in plain words, and Claude does the Descript work itself through the Descript connection wherever it can.

**Core principle:** "AI is 20% technology, 80% psychology." Message clarity and trust outweigh production polish. A sharp 60-second video with a strong hook beats a polished 10-minute video with a weak one. Use this as active advice in BRIEF (what must the viewer believe?) and SCRIPT (does the hook earn attention?), not as a tagline.

## Which video skill?

| The job | Skill |
|---|---|
| Recorded video: talking head, screen recording, training, demo; editing a recording in Descript | this skill |
| A report, survey, dataset or article turned into a short narrated video | `gps-ai-report-video-pipeline` |
| Static slides plus an existing voiceover, or an approved script voiced whole with Andrew's AI voice, assembled into an MP4 | `slide-narration-video-builder` |
| A GPS-AI webinar recording: which clips, when they go out | `gps-ai-webinar-production-line` (Workstream G), then this skill edits and captions the cuts |
| A multi-video render that failed partway | `video-render-batch-recovery` |

If a request clearly belongs to another row, say so in one line and hand over.

## Working in Descript

Andrew has Descript connected to Claude. Use it for the hands-on work and report what changed:

| Job | Connector tool |
|---|---|
| Find a project or recording | `search_drive` first; `get_project` to inspect it |
| Start a project or bring in a recording | `import_media` |
| Edit (filler words, retakes, word gaps, Studio Sound, captions, clips, layouts) | `prompt_project_agent` (Agent Underlord), then `wait_for_job` |
| Pull the transcript | `export_transcript` |
| Publish a draft or final | `publish_project`, then show Andrew the share and download links |

Guard rails. Ask Andrew first, in one line, before anything that:
- publishes or creates a share link;
- spends AI credits on a large job (a whole long recording, many clips, AI-generated media);
- overwrites or replaces an existing composition or version.

Small edits on a draft go ahead without asking. Tell Agent Underlord exactly what to change and what to leave alone, and check its work as you go: it can vary between runs. If a job returns "Insufficient AI credits", show Andrew the upgrade link and stop; do not retry.

When the connector is unavailable, or Andrew wants to do it himself, give the same job as click-by-click steps, one step at a time, saying what to click and what he should see.

Descript changes often. Feature names here were checked against help.descript.com on 10 October 2026. If the app looks different, trust the app and tell Andrew what changed.

## How each run works

1. **Pick the mode** from the table below and say it in one sentence. If two fit, ask which.
2. **Ask what's missing, one question at a time.** Skip anything the conversation, an approved brief or an upstream skill already answers.
3. **Read the mode's reference file** before producing anything.
4. **Deliver** in the format below, then name the natural next mode in one line.

**Output format.** Briefs, checklists, guides, plans and the template library are Claude documents (the Docs type) by default. Make a branded Word file with `gps-ai-document-style-system` only when Andrew asks for Word. Scripts also come as plain text, ready to paste into Descript's teleprompter. A script built from slide speaker notes comes as one paste-in file per video: spoken words only, a `{SLIDE n OF n}` line where each take starts, and any legal or dated line marked ⚡ with a [Read word for word] direction, to re-check before recording. Build any caption word list from the spoken text, never from a plan. Anything client-facing goes through `gps-ai-brand-qa` before delivery.

**Brand.** Colours, fonts and logos come from `gps-ai-document-style-system` (and the logo files in `gps-ai-webinar-production-line`). Refer to colours by name (navy, teal, amber, white); never copy values into this skill. Voice: British English, direct, peer-level, no hedging.

**Files.** Anything saved to Andrew's workspace follows `gps-ai-filing-system` naming.

## Video types

| Type | Platform | Length | Format |
|---|---|---|---|
| Thought leadership | LinkedIn | 60-90 sec | Talking head, 9:16 |
| Client training module | Client delivery | 5-10 min | Screen plus talking head, 16:9 |
| Product demo or explainer | LinkedIn, YouTube | 2-3 min | Screen recording plus voiceover, 16:9 |
| Webinar edit | YouTube, client | 10-20 min | Recording clean-up plus chapters, 16:9 |

## The nine modes

| Mode | Use when Andrew says | Reference | Output |
|---|---|---|---|
| 1 BRIEF | "plan my video", "video brief", "what should this cover" | `references/01-brief-and-script.md` | One-page brief |
| 2 SCRIPT | "write the script", "teleprompter", "script this" | `references/01-brief-and-script.md` | Teleprompter-ready script |
| 3 SETUP | "set up Descript", "new project", "import my recording" | `references/02-setup.md` | Recording and project checklist, or the project set up for him |
| 4 EDITING | "edit this", "clean up my video", "remove filler words", "Underlord" | `references/03-editing.md` | Clean cut, with a note of what changed |
| 5 SCENES | "scenes", "lower thirds", "titles", "B-roll", "stock footage" | `references/04-scenes-graphics.md` | Scene specification, or scenes built |
| 6 CAPTIONS | "captions", "music", "audio levels", "AI voice", "Regenerate" | `references/05-captions-audio.md` | Captions and audio done, with a checklist |
| 7 REPURPOSE | "repurpose", "clip this", "what else can I do with this" | `references/06-repurpose.md` | Repurposing plan, with the first two assets |
| 8 PUBLISH | "export", "publish", "upload", "share with the client" | `references/07-publish.md` | Right file per platform, or a share link |
| 9 TEMPLATES | "template library", "which template should I use" | `references/08-template-library.md` | One-page production blueprints |

The usual order is 1 to 8. Each mode ends by offering the next.

## Hand-offs

| Skill | What passes | Mode |
|---|---|---|
| `thought-leadership-writer` | An article draft becomes a video script | In: 1, 2 |
| `marketing-content-engine` | The calendar names the next video; finished assets go back for placement | In: 1; out: 8 |
| `presentation-architect` | A deck becomes a scene sequence for a recorded talk | In: 1, 5 |
| `gps-ai-webinar-production-line` | Chosen clip moments and the full and teaching-only cuts to edit and caption | In: 4, 6 |
| `linkedin-content-optimizer` | Transcript to LinkedIn post copy | Out: 7, 8 |
| `branded-carousel-generator` | Transcript or slide export to carousel brief | Out: 7 |
| `thought-leadership-writer` | Transcript to long-form article | Out: 7 |
| `sms-course-designer` | Transcript segments to refine SMS lesson text (text only; SMS courses have no video) | Out: 7 |
| `gps-ai-podcast-producer` | Podcast recordings to edit and clean up, and episode clips to cut; it runs its own disclosed whole-episode narration with Andrew's AI speaker | In: 4, 6, 7 |
| `sop-generator` | Any mode's steps as a VA-ready SOP | Any |
| `gps-ai-brand-qa` | Pre-delivery check of client-facing output | Before delivery |

`gps-ai-report-video-pipeline` and `slide-narration-video-builder` use this skill's script pacing (word counts) and AI voice conventions.

**AI voice exceptions.** `references/05-captions-audio.md` keeps Andrew's AI voice to small fixes; a whole narration is an exception, run by its own skill. There are two: an article or report narrated through `gps-ai-podcast-producer`, with a spoken and written disclosure, and a framework kit's narrated video through `slide-narration-video-builder`, which carries no disclosure inside the video because the AI & Business Growth Hub members' area carries a short note that some videos may be narrated with an AI version of Andrew's voice (Andrew, 27 Nov 2026).

## Not covered yet

Descript Rooms (live recording with guests), batch publishing and advanced automated highlight reels are not covered. If Andrew asks, say so, give what help you can from help.descript.com, and log it as a gap for the next review.

## Skill record
- Version: 2.4 (27 November 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for a full brief-to-publish run
- Reviewed with: skill-optimiser v1.1 (Batch 12); v1.5 for 2.1 (Batch 21) and 2.3 (kit narrated videos)
- Full history: Notion > Skills Register > descript-video-producer
- Recent changes (last 3):
  - 2.4 (27 Nov 2026): `references/05-captions-audio.md` names both AI voice exceptions, matching the AI voice exceptions paragraph
  - 2.3 (27 Nov 2026): second AI voice exception, a framework kit's narrated video voiced whole by slide-narration-video-builder, with the disclosure in the members' area, not the video (Andrew, 27 Nov 2026); "Which video skill?" row covers a script voiced with the AI voice
  - 2.2 (25 Nov 2026): scripts built from slide speaker notes come as one paste-in file per video (spoken words, a slide line per take, legal and dated lines marked); caption word lists come from the spoken text (P26-044 weekly videos, decision 122)