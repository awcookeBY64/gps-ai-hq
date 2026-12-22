---
name: gps-ai-podcast-producer
description: "Prepares and produces GPS-AI podcast work in four modes: GUEST (show research, pitch, talking points, bio, tech checklist, thank-you and follow-up), SHOW (set up Andrew's own podcast, then episode packs with run sheet, intro, outro and guest brief), NOTES (show notes, timestamps, quotes and a repurposing plan from a transcript) and AUDIO (an article turned into an episode narrated by Andrew's AI voice clone in Descript, disclosed as AI). Use for podcast pitch, podcast guest prep, I'm on a podcast, episode plan, show notes, podcast to LinkedIn, turn this article into a podcast episode. For podcast interviews use this, not meeting-intelligence or marketing:draft-content. Not for video scripts or editing (descript-video-producer), article to narrated video (gps-ai-report-video-pipeline), NotebookLM audio overviews (notebooklm), articles or keynote abstracts (thought-leadership-writer) or webinars (gps-ai-webinar-production-line)."
---

# GPS-AI Podcast Producer

Scope: deliver what was asked, at the scope asked; if a better approach exists, say so in a line and carry on; stop and report when done.

Think of this skill as a radio producer. Before the show it books the slot and briefs the talent; during planning it writes the running order; afterwards it turns the recording into notes and spin-offs. It does the producing and hands the specialist jobs (editing, posts, articles, clips) to the skills that own them.

## Where the facts come from

Copy these from their owners; never retype them from memory or from this skill.

| Need | Owner |
|---|---|
| Andrew's bio (pick the form that fits the space), contact details, booking link, call to action | `gps-ai-contact-and-cta-standards` (Sections 2 and 5) |
| Anything written as Andrew: pitch, thank-you, invitation, intro and outro | `andrew-voice` (email register for messages; its traits for spoken lines) |
| House voice, banned words, signature phrases and confirmed framework names | `gps-ai-brand-qa` |
| Claims, statistics and dates that will be said or published | `gps-ai-content-verifier` (it sends dated claims to `citation-currency-checker`) |
| Project folder, file names and versions | `gps-ai-filing-system` |
| Which tools GPS-AI uses | `gps-ai-filing-system` tool list |

## Pick a mode

| Andrew says | Mode |
|---|---|
| "pitch me to this podcast", "I'm on [show] next week", "prep me for the interview", "what will they ask me" | 1 GUEST |
| "plan my podcast", "set up my show", "plan episode N", "invite [guest] onto the show" | 2 SHOW |
| "show notes for this", "here's the transcript", "repurpose the episode", "podcast to LinkedIn" | 3 NOTES |
| "turn this article into an episode", "make an audio version", "narrate this in my voice" | 4 AUDIO |

If two modes fit (for example, show notes for an episode of his own show), run them in order and say so. If none fits, ask one short question.

## Mode 1 - GUEST

The detailed template, question bank and checklists are in `references/guest-pack.md`; read it before writing the pack.

1. **Research the show and host** (web search): audience, format and length, recent episodes and themes, how the host interviews, any guest guidelines. Note anything that shapes the angles, such as an audience of accountants or a host who likes stories.
2. **Pitch** (only if Andrew is not yet booked): three topic angles fitted to the show, each with a one-line hook and why it suits that audience; the bio form the show asks for; a short pitch email in Andrew's voice. Save the email as a Gmail draft; never send it. If Gmail is not connected, give him the text to paste.
3. **Prepare** (once booked): ten to fifteen likely questions with talking points; three stories from practice; one memorable line per angle; the call to action for the end of the interview; the tech and environment checklist.
4. **Check the claims.** Every statistic, date or named study in the talking points goes through `gps-ai-content-verifier` before Andrew sees the pack. Spoken claims cannot be corrected later.
5. **Deliver** the guest pack as a Docs type document unless Andrew asks for a file, filed under the project per `gps-ai-filing-system`.
6. **After the show:** a thank-you note to the host (Gmail draft), a request for the episode link and any clip permissions, and the follow-up logged through `gps-ai-engagement-tracker` (Log mode). When the episode is out, offer Mode 3.

Talking points are prompts, not a script: short bullets Andrew can glance at. Use GPS-AI framework names only as `gps-ai-brand-qa` confirms them, and signature phrases exactly or not at all.

## Mode 2 - SHOW

The set-up stage and the episode pack template are in `references/show-and-episode.md`. If the show's project folder has no show profile yet, the show has not been set up: start with step 1.

1. **Set up the show (once).** Work through the set-up questions one at a time: purpose and listener, show concept, three name options, format and length, cadence, solo, interview or mixed, and where it will be hosted and published. Do not choose a hosting platform for Andrew; give the options and let him decide. Record the answers in a **show profile** file in the show's project folder; every later episode reads it.
2. **Episode pack (each episode):** episode plan and key message; run sheet with timings; intro and outro scripts; for an interview, the guest invitation (Gmail draft), the guest brief and the question list; the call to action from `gps-ai-contact-and-cta-standards`.
3. **Recording and editing:** the recording platform comes from the show profile (no GPS-AI tool covers live recording with remote guests yet; if none is chosen, write `[TOOL: TBC]` and ask Andrew). Editing and audio clean-up go to `descript-video-producer` (Mode 4 editing, Mode 6 audio). This skill supplies the run sheet and the script lines.
4. **After recording:** Mode 3 for show notes and repurposing.

If Andrew asks for an episode before the show is set up, offer the set-up first; if he wants to go ahead anyway, build the episode and list the set-up decisions still open at the top.

## Mode 3 - NOTES

The show notes template and repurposing table are in `references/notes-and-audio.md`.

1. **Get the transcript with timestamps:** from Descript (`export_transcript` as SRT, which carries times), Otter if connected, or a file Andrew supplies. If there is only audio, transcribe it in Descript first. Read it in full before writing.
2. **Write the show notes:** title, a summary of 100 to 150 words, five to eight timestamps, three to five quotes taken word for word from the transcript, the links mentioned, the bio form that fits and the call to action. Never invent a quote, timestamp or link; mark anything missing.
3. **Check** claims with `gps-ai-content-verifier` and voice with `gps-ai-brand-qa` before anything is published.
4. **Repurposing plan:** name the two assets to make first (usually a LinkedIn post and the best short clip), then the full list, each routed to its owner (see the reference file). `marketing-content-engine` places them on the calendar.
5. **Someone else's show:** Andrew's own words can be reused as text. Clips, audio or video from another show need the host's permission first; ask for it in the thank-you note (Mode 1, step 6).

## Mode 4 - AUDIO

Article-to-audio rules and the Descript steps are in `references/notes-and-audio.md`.

1. **Start from a final source:** an approved article or report whose claims have been checked. If it has not been checked, run `gps-ai-content-verifier` first.
2. **Rewrite for the ear:** shorter sentences, numbers as they are said, no web addresses read out except gps-ai.com.au, signposts between sections, paced to `descript-video-producer`'s words-a-minute convention. Add the intro, the outro and the AI disclosure line.
3. **AI disclosure (Andrew, November 2026).** Every episode narrated by his voice clone says so, spoken at the start and written in the show notes, using the line in `references/notes-and-audio.md`. Do not drop it to save time.
4. **Andrew approves the script** before any audio is generated.
5. **Build in Descript.** This skill runs the narration build itself (steps in the reference file), with Andrew's AI speaker (his voice clone), through the Descript connection where it can and click-by-click steps otherwise. Whole-episode narration is a deliberate, disclosed exception to the small-fixes-only rule for the AI voice in `descript-video-producer`. If his AI speaker is not in the drive, stop: Andrew creates it in Descript himself (it needs his recorded consent and training audio); `descript-video-producer` Mode 3 can write him an SOP for it. Ask before a large credit spend.
6. **Listen-through:** Andrew listens to the whole episode before it goes anywhere, with special care on names and GPS-AI framework names (spell them out in the script if the voice mispronounces them). Fix mispronunciations by editing the script line and regenerating it.
7. **Deliver or publish.** If the show profile names a host, publish only with Andrew's yes, after checking the host's current rules on AI-generated audio. If there is no host yet, deliver the audio file and show notes and stop, offering Mode 2 set-up. Then Mode 3 for the show notes.

For a narrated video instead of audio, use `gps-ai-report-video-pipeline`. For a two-voice AI conversation from a notebook, use `notebooklm` (its hosts are AI voices, not Andrew).

## Rules

- Messages are Gmail drafts, never sent. Publishing, posting and spending credits need Andrew's yes in this conversation.
- Never invent a host's name, an episode detail, a quote, a statistic or a listener number. Say what is missing.
- British English. Dates in Australian form (6 Oct 2026), Perth time for recording slots, with the host's time zone alongside when it differs.
- Anything client-facing or public goes through `gps-ai-brand-qa` before it leaves.
- Written outputs cover the substance without filler sections or repeated summaries.

## Hand-offs

| Need | Skill |
|---|---|
| Editing, audio clean-up, clips, audiograms; an SOP for setting up the voice clone | `descript-video-producer` |
| An article from the episode | `thought-leadership-writer` |
| LinkedIn posts | `linkedin-content-optimizer` |
| Carousel from the episode | `branded-carousel-generator` |
| Calendar and multi-channel plan | `marketing-content-engine` |
| Narrated video from a document | `gps-ai-report-video-pipeline` |
| NotebookLM audio overview | `notebooklm` |
| Logging follow-ups with a host or guest | `gps-ai-engagement-tracker` |
| Bio, contact details, call to action | `gps-ai-contact-and-cta-standards` |
| Fact-check | `gps-ai-content-verifier` |
| Brand and voice check | `gps-ai-brand-qa` |

## Skill record
- Version: 1.0 (22 November 2026)
- Optimised for: Sonnet 5.5 (default); Opus 5.5 for show set-up
- Reviewed with: skill-optimiser v1.5 and one independent review
- Full history: Notion > Skills Register > gps-ai-podcast-producer
- Recent changes (last 3):
  - 1.0 (22 Nov 2026): created; four modes (guest, own show, show notes, article to audio); podcast pitches moved here from thought-leadership-writer; AI voice episodes disclosed, spoken and written
