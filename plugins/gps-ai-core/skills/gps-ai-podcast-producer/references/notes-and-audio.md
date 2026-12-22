# Show notes, repurposing and article to audio (Modes 3 and 4)

## 1. Show notes template

```
[Episode title]
[Show name] - [date released]

[Summary: 100 to 150 words. What the episode covers and what the listener will take away.]

In this episode
00:00 [topic]
...  (five to eight timestamps, taken from the transcript)

Quotes
"[word for word from the transcript]" - [speaker]
(three to five)

Links mentioned
- [only links actually mentioned, checked to work]

About Andrew
[the bio form that fits the platform, copied from gps-ai-contact-and-cta-standards Section 2]

[Call to action, from gps-ai-contact-and-cta-standards Section 5]

[For Mode 4 episodes only: This episode is narrated by an AI version of Andrew Cooke's voice, from his own article / report.]
```

On someone else's show, give the host the notes as suggestions only; they own their page. Use the notes on GPS-AI's own channels.

## 2. Repurposing table

Name the first two assets (usually a LinkedIn post and the best 45 to 90 second clip), then list the rest.

| Asset | Owner |
|---|---|
| LinkedIn post (and variants) | `linkedin-content-optimizer` |
| Short clips and audiogram (cut and captioned) | `descript-video-producer` (Mode 4 editing, Mode 6 captions, Mode 7 repurpose) |
| Article or blog post from the episode | `thought-leadership-writer` |
| Carousel of key points | `branded-carousel-generator` |
| Newsletter mention | `thought-leadership-writer` (GPS-AI newsletters), or `ai-weekly-briefing` for The AI & Business Newsletter |
| Calendar placement | `marketing-content-engine` |

Clips, audio or video from another show need the host's permission first.

## 3. Article to audio: writing for the ear

- One idea per sentence; most sentences under 20 words.
- Say numbers as they are spoken ("about forty per cent", "two thousand and twenty-six").
- No web addresses read out except gps-ai.com.au; put other links in the show notes.
- No tables, bullet symbols or "see below"; turn lists into spoken sequences ("There are three things. First...").
- Signpost: tell the listener where they are ("That's the problem. Now the fix.").
- Pace: use the words-a-minute convention in `descript-video-producer` (its script reference) to estimate length.
- Keep Andrew's own phrases; drop visual-only lines (captions, figure references).
- Opening order: AI disclosure line, standard intro (if part of his show), the episode.

Disclosure line (spoken first and written in the show notes): "This episode is narrated by an AI version of Andrew Cooke's voice, from his own [article / report]."

## 4. Building the episode in Descript

With the Descript connection:
1. Create a project (`import_media` creates an empty project) named per `gps-ai-filing-system`.
2. Ask Agent Underlord (`prompt_project_agent`) to add the approved script as narration with Andrew's AI speaker, adding the standard intro and outro if the show has them. Ask first if it will use many credits.
3. Check the result with `get_project`; ask Andrew to listen through.
4. Fix any mispronounced line by editing the script text and regenerating that line.
5. With Andrew's yes, publish audio (`publish_project`) and show him the share and download links. This makes a Descript share link and a file; putting the episode on a podcast host is a separate step that depends on the show profile (SKILL.md Mode 4, step 7).

Without the connection, give Andrew these steps one at a time in plain words, saying what he should see after each. Descript's menus change, so check help.descript.com for the current wording before giving them:
1. Open Descript and create a new project, named as above.
2. Paste the approved script into the script area as text.
3. Assign the text to his AI speaker (his voice clone) so Descript generates the narration in his voice.
4. Play it through; edit any wrong line in the text and regenerate that line.
5. Export the audio (MP3) only when he is happy, and send it back for the show notes.

This whole-episode use of the AI voice is a deliberate, disclosed exception to the small-fixes-only rule in `descript-video-producer`.

If Andrew's AI speaker is not in the drive, stop: Andrew creates it in Descript himself (it needs his own recorded consent and training audio); `descript-video-producer` Mode 3 can write him an SOP for it.
