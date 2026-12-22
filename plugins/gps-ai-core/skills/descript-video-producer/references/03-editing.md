# Editing (Mode 4)

**Quality bar:** a clean cut made by editing the transcript, not by scrubbing the timeline.

Feature names checked against help.descript.com on 10 October 2026. If the app shows something different, trust the app and tell Andrew.

## Descript's editing tools

| Tool (Descript's name) | What it does |
|---|---|
| Edit for Clarity | Removes wordiness, retakes, filler and off-topic segments; an intensity slider sets how hard it cuts |
| Remove Filler Words | Removes "um", "uh", "you know" and similar from transcript and audio |
| Remove Retakes | Finds re-recorded phrases and marks the earlier takes for removal (restorable) |
| Shorten Word Gaps | Shortens long pauses, one at a time or all at once |
| Studio Sound | Cleans the voice, removes background noise and room echo |
| Add Chapters | Adds chapter markers and titles |
| Eye Contact | Adjusts the eyes to look at the camera when reading off-screen |
| Green Screen | Removes or replaces the background without a physical green screen |
| Center Active Speaker | Reframes to keep whoever is speaking centred |

These use AI credits on current plans. Agent Underlord (Descript's chat co-editor) can run them from a plain request, and charges for its own reasoning plus each tool it runs.

## Settings by video type

| Tool | Thought leadership | Client training | Demo or explainer | Webinar edit |
|---|---|---|---|---|
| Remove Filler Words | Yes | Yes | Yes | Yes |
| Remove Retakes | Yes | Yes | Yes | Yes |
| Shorten Word Gaps | Gaps over 0.5 s | Gaps over 1 s | Gaps over 0.5 s | Gaps over 1 s |
| Studio Sound | Yes | Yes | Yes | Yes |
| Eye Contact | Yes | Yes | Only on camera segments | No |
| Add Chapters | No | Over 3 min | Over 3 min | Yes |
| Green Screen | Only if wanted | Only if wanted | No | No |

## Order of work

Run the AI tools before any manual transcript edits. Editing by hand first and then running them is the most common beginner mistake, because the tools re-process cuts you have already made.

1. **Content first:** remove retakes and filler (or run Edit for Clarity) so the words are right.
2. **Then pacing:** Shorten Word Gaps once the cuts are in, so the gaps it shortens are the real ones.
3. **Then polish:** Studio Sound, Eye Contact, chapters.
4. **Read the transcript through** and delete anything still unwanted; Descript removes the matching video.
5. **Watch back at 1.5 times speed**, check every cut is clean, and confirm the CTA is clear and audible.

## With the connector

Send one clear request per step to `prompt_project_agent`, naming the project and composition, for example: "In the 'Thought leadership - AI myths' composition, remove filler words and retakes, then shorten word gaps. Do not touch the intro title scene." Wait for the job, then summarise what changed in two or three lines. Ask first before a large job on a long recording (credits) or anything that replaces an existing version. Without the connector, give the same steps click by click.

**Output:** the edited cut plus a short note of what changed, or a step-by-step guide.

**Next:** Mode 5 (scenes) or Mode 6 (captions and audio).
