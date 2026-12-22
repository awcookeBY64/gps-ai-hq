# Brand assets

Four files in `assets/`. Read this before placing any of them, or before
writing any line of Andrew's bio.

## Contents
1. The files
2. Why both logos are cropped
3. The reverse logo closes a known defect
4. Sizing
5. The photograph
6. Bio wording
7. Colour

---

## 1. The files

| File | Dimensions | Format | Use on | Never on |
|---|---|---|---|---|
| `gpsai-logo-tight.png` | 816 x 310 | PNG, white background | White and light grey | Navy, amber or any dark background |
| `gpsai-logo-reverse-tight.png` | 820 x 314 | PNG, transparent, white lockup with navy lettering | Navy, amber and other dark backgrounds | White and light backgrounds |
| `andrew-cooke-square.jpg` | 640 x 640 | JPEG | HTML credential blocks (hero card, results card, About card) | Word documents and print |
| `andrew-cooke-circle.png` | 440 x 440 | PNG, transparent outside the circle | The slide deck's credential slide (`build_pptx.js`) | Anywhere else |

The build scripts look for these files in `assets/` beside them first, then in
this skill's own `assets/` folder, so they work when run straight from the
skill. The two logo files are also in `gps-ai-document-style-system/assets/`,
whose Word cover uses the reverse logo the same way (Andrew, 13 Nov 2026).

---

## 2. Why both logos are cropped

Both are trimmed to the mark's bounding box. The untrimmed originals carry
roughly 25% transparent or white padding, which renders the mark illegibly
small inside a 30px header box: the visible glyphs end up around 20px tall.

Never re-introduce a padded version. If a new logo file arrives, crop it to
its alpha bounding box before use.

---

## 3. The reverse logo closes a known defect

Before this file existed, every GPS-AI dark slide and dark page header used a
workaround: the navy logo placed inside a small white rounded rectangle. It
was carried as an open item across the "Choosing the Right AI Tools" and
"When AI Goes Wrong" builds.

**That workaround is retired.** The reverse logo is a white lockup with navy
lettering on a transparent background, so it reads cleanly on navy `#1F3864`
without any container. Do not reproduce the badge.

---

## 4. Sizing

| Context | Size |
|---|---|
| HTML page header | 30px height desktop, 26px tablet, 24px mobile |
| Word cover page | 5.6cm width |
| Every slide | 1.55in wide (about 12% of slide width), top-right, consistent margin |
| Participant workbook cover | 5.4cm width |

Always constrain by height in HTML and by width in Word. Never set both.

---

## 5. The photograph

The master rules are in `gps-ai-contact-and-cta-standards` (Section 4 and
Reference 04). This section only says where they apply in a webinar package.

**In HTML** (registration, replay and results pages): use the contact skill's
Reference 04 blocks as they are. The photo shows by default, with the "AC"
initials underneath as the fallback if the image fails to load. Reference 04
sets the avatar sizes, the border and the fallback script: do not set sizes or
styles here. Base64-embed the photo so the page stays self-contained; a 224px JPEG at
quality 86 costs about 11KB encoded.

**In Word** (the document set and the participant workbook): no photo. Word and
print use text only (the contact skill's Block D rule, confirmed by Andrew on
12 Nov 2026).

**On slides:** the deck's credential slide places `andrew-cooke-circle.png`
directly; the HTML fallback pattern is not needed there. The circle is cut
from `andrew-cooke-square.jpg` (made 12 Nov 2026): if the photo changes,
remake both.

---

## 6. Bio wording

All wording comes from `gps-ai-contact-and-cta-standards` Section 2. Use one
form whole: never shorten it, paraphrase it or splice lines from different
forms. If Andrew has not said which form, offer the choices in plain words.

| Where in the webinar package | Form | Notes |
|---|---|---|
| Registration or landing page, hero area | Short, in Reference 04 Block A | |
| Results page, before the call to action | Medium, in Reference 04 Block B | |
| Replay page or long page "About Andrew" section | Extended, in the Reference 04 About card | |
| Word cover page | Long, in the cover paragraph (Block D) | Optional; the cover's name and title line is enough |
| Word document closing "About Andrew Cooke" section | Summary "About Andrew Cooke", with its contact line | Copy exactly, without tidying (the form's own rule) |
| Participant workbook closing bio | Short | Text only |
| Slide deck credential slide | Presentation bio | Slide 2, straight after the title (Andrew, 13 Nov 2026) |

The build scripts keep no copy of any form. They read the Summary, Short and
Presentation forms from the contact skill each time they build (`bio_forms.py`
for Word, `bio.js` for the deck), so a change there reaches the next build with
nothing to update here. If the forms cannot be read, the build stops.

Where a registration or landing page carries an "About the presenter" heading
above the credential block, the heading must not repeat the name. Use a
substantive line instead.

---

## 7. Colour

`gps-ai-html-design-system` Section 4 is the only GPS-AI contrast table, and
brand QA checks against it. In short: amber text on navy only; teal text on
white or `--light` only; solid white text on teal. In Word, the pale-blue bio
panel (`#EAF0F8`) takes navy or body text, never teal under 24px (4.3:1). A
new colour pair is worked out and added to Section 4 before a script uses it.

The Word scripts also use four older pale blues as text on navy: `#C8D8F0`
(8.0:1), `#D9E2F0` (8.9:1), `#8FB4D8` (5.4:1) and `#AABBCC` (5.9:1). All pass
AA; they are not in Section 4 yet and are logged for its next round. Do not
add others. `#7A9DC0` (4.1:1) fails and is retired.
