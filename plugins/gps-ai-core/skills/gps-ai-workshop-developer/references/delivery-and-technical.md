# Technical setup and delivery

Load for Phase 4 (technical setup) and Phase 5 (event day). The short checklist is in `technical-checklist.md`.

**Zoom Professional Configuration**

**Pre-Event Setup (1 week before):**

```
REGISTRATION:
☐ Enable registration with custom questions:
  - Name, Email, Company, Role, Industry
  - "What's your #1 AI challenge?" (open text)
  - "How did you hear about this?" (dropdown)
☐ Set up confirmation and reminder emails
☐ Create waiting room message
☐ Enable registration report export

POLLS:
☐ Create 3-5 polls in advance
  - Opening poll: "What's your experience with AI?" (Multiple choice)
  - Mid-session polls: Knowledge checks or opinion gathering
  - Closing poll: "What's your #1 takeaway?" (Open text)
☐ Set to launch automatically at specific times

BREAKOUT ROOMS:
☐ Pre-assign rooms if known attendees (name-based)
☐ Set timer for auto-close
☐ Enable co-host to join any room
☐ Prepare assignment strategy (random, manual, or pre-assigned)

SETTINGS:
☐ Mute all on entry: ON
☐ Allow unmute: ON
☐ Participant screen sharing: OFF (presenter only)
☐ Chat: Everyone (but monitor for inappropriate content)
☐ Reactions: ON (thumbs up, clapping for engagement)
☐ Waiting room: ON (for control and late arrivals)
☐ Recording: Local + Cloud
☐ Auto-transcription: ON (accessibility)
```

**Day-of Setup (30 min before):**

```
☐ Test audio (speak and listen to recording)
☐ Test video (check lighting, framing, background)
☐ Load slide deck and test screen sharing
☐ Open polls and verify sequencing
☐ Test breakout room creation
☐ Start practice recording (verify it works)
☐ Set up co-host with clear role assignments:
  - Monitor chat and questions
  - Manage breakout rooms
  - Handle technical issues
  - Spotlight speakers or participants
☐ Open waiting room 15 min early
☐ Admit early arrivals and welcome informally
☐ Play welcome slide with light music (optional)
```

**Microsoft Teams Configuration**

**Pre-Event Setup:**

```
TEAM/CHANNEL:
☐ Create dedicated Team for event series (or Channel in existing Team)
☐ Set up Files section with:
  - Pre-reading materials
  - Workbook (downloadable)
  - Resources folder
☐ Create OneNote for collaborative notes

MEETING:
☐ Schedule meeting with registration
☐ Enable Q&A feature
☐ Set recording permissions (organizer + co-organizers)
☐ Configure lobby settings (who can bypass)
☐ Enable live captions

POST-EVENT:
☐ Recording auto-posts to Channel
☐ Transcript generated automatically
☐ Materials remain accessible to attendees
```

**OBS Studio for Professional Streaming**

**Why Use OBS:**
- Multi-camera switching (webcam + document camera + iPad)
- Professional overlays (lower thirds, branding, timers)
- Scene transitions (cut, fade, wipe)
- Source mixing (slides + webcam compositing)
- Higher video quality than native Zoom/Teams
- Direct streaming to YouTube/LinkedIn if desired

**Basic 5-Scene Setup:**

```
SCENE 1: SPEAKER FULL
└── Webcam (1920x1080, centred, slight zoom)
└── Lower third overlay (name, title, branding)
└── Background music (low volume, fade in/out)

SCENE 2: CONTENT FULL
└── Screen capture of presentation slides
└── Small webcam corner (picture-in-picture, 20% size)
└── Optional: Lower third with slide number

SCENE 3: PICTURE-IN-PICTURE
└── Slide deck (2/3 of frame)
└── Webcam (1/3 of frame, to side)
└── Lower third

SCENE 4: IPAD WHITEBOARD
└── iPad screen mirrored (via AirPlay or USB)
└── Small webcam corner
└── Annotation tools visible

SCENE 5: BREAK SCREEN
└── Branded holding slide ("Back at [time]")
└── Timer countdown (optional)
└── Background music (optional)
```

**OBS Output Settings:**

```
VIDEO:
- Resolution: 1920x1080 (1080p)
- FPS: 30 (sufficient for presentation)
- Bitrate: 3000-6000 kbps

AUDIO:
- Sample rate: 48kHz
- Bitrate: 160 kbps (stereo)

OUTPUT:
- Virtual camera to Zoom/Teams
- Or direct stream to YouTube/LinkedIn Live
- Local recording: MP4, H.264 codec
```

**iPad Mirroring for Whiteboarding**

**Method 1: AirPlay (Wireless)**

```
SETUP:
1. Mac: Open QuickTime Player
2. File → New Movie Recording
3. Click dropdown next to record button
4. Select iPad as camera source
5. iPad screen appears in QuickTime window
6. OBS: Add "Window Capture" source
7. Select QuickTime Player window

PROS: No cables, easy setup
CONS: 1-2 second latency, requires same WiFi network
```

**Method 2: USB Cable (Wired)**

```
SETUP:
1. Connect iPad to Mac via USB-C cable
2. Open QuickTime Player
3. File → New Movie Recording
4. Select iPad from dropdown
5. OBS: Add "Window Capture" source

PROS: Lower latency (under 0.5 sec), more reliable
CONS: Cable constraint
```

**Best Whiteboard Apps:**
- **Concepts:** Infinite canvas, professional tools, export options
- **Notability:** Simple, clean interface, good for quick diagrams
- **GoodNotes:** Paper-like feel, templates available
- **Miro:** Web-based, collaborative (can share link to participants)
- **Microsoft Whiteboard:** Native Teams integration

**Dual Monitor Setup**

**Optimal Configuration:**

```
MONITOR 1 (Primary): Presentation Content
├── Slides in presenter mode (speaker notes visible)
├── OBS preview (to see what's streaming)
└── Timer app (to track pacing)

MONITOR 2 (Secondary): Interaction Management
├── Zoom/Teams gallery view (see participants)
├── Chat window (monitor questions)
├── Notes or facilitator guide
└── Backup browser window (if needed)
```

---

### PHASE 5: DELIVERY (Event Day)

**30-Minute Pre-Flight Checklist**

```
TECHNICAL:
☐ Test audio (speak, listen to playback)
☐ Test video (lighting, framing, background)
☐ Test screen sharing (slides load correctly)
☐ Test OBS scenes (if using - switch between all 5)
☐ Test iPad mirroring (if using - write test note)
☐ Close unnecessary applications (reduce CPU load)
☐ Silence phone and notifications
☐ Set "Do Not Disturb" on computer
☐ Start recording test (verify it works, then stop)

CONTENT:
☐ Load slide deck in presentation mode
☐ Open facilitator guide on second monitor
☐ Open workbook PDF (in case participant asks)
☐ Have key resources bookmarked in browser
☐ Water bottle within reach (stay hydrated!)

COORDINATION:
☐ Brief co-host on roles and signals
☐ Establish backup communication (phone/text)
☐ Assign chat monitoring responsibility
☐ Review breakout room strategy
☐ Confirm poll sequencing

PARTICIPANTS:
☐ Open waiting room 15 min early
☐ Welcome early arrivals (informal chat)
☐ Start admitting 5 min before start time
☐ Play welcome slide with start time
```

**Session Flow Structure**

**Opening (First 5-10 minutes)**

```
MINUTE 0-2: HOUSEKEEPING
"Welcome everyone! Before we dive in, a few quick logistics:
- We're recording, and you'll receive the link within 24 hours
- Please use the chat for questions - [Co-host Name] is monitoring
- We'll have [X] breaks at [times]
- Slide deck and workbook will be shared after
- Please keep yourself muted unless speaking
- Feel free to use reactions - thumbs up, clapping, etc."

MINUTE 2-3: TECH CHECK
"Quick sound check - in the chat, type where you're joining from..."
[Monitor responses, acknowledge a few: "Great to see Toronto, Sydney, London..."]

MINUTE 3-5: OPENING HOOK
[Start with provocative question, statistic, or story]
"How many of you have started an AI initiative that didn't deliver what you hoped?"
[Launch poll, show results]
"You're not alone. [Add a sourced, dated statistic here, or leave it out.] Today we're going to change that."

MINUTE 5-10: CONTEXT & OUTCOMES
[Use PIIA structure: Problem → Insight → Implication → Action]
"Here's what we're covering today: [3-5 outcomes]
By the end of this session, you'll have [tangible deliverable].
Ready? Let's dive in."
```

**Core Content (70-75% of time)**

```
PACING RHYTHM:
├── Present concept (10 min)
├── Interactive activity (5 min)
├── Debrief learning (3 min)
├── Bridge to next concept (2 min)
└── REPEAT

ENGAGEMENT TECHNIQUES:
Every 15 minutes: Change modality
- Lecture → Chat discussion → Poll → Breakout → Lecture

Every 30 minutes: Energy check
- "Everyone stretch for 10 seconds..."
- "In chat, share one word for how you're feeling..."
- "Quick poll: Are we moving too fast, too slow, or just right?"

Every 45-60 minutes: Break
- "Let's take a 10-minute break. Back at [specific time on the hour]"
- Display break slide with timer
- Leave music on (optional)
```

**Application Section (15-20% of time)**

```
STRUCTURE:
1. Introduce application framework/template (3 min)
2. Individual work time (10 min)
   "Take the next 10 minutes to apply this to your situation.
   Use the template on page [X] of your workbook.
   We'll share examples after."
3. Share examples (5 min)
   "Who'd like to share what they came up with?"
   [Call on 2-3 people, acknowledge, synthesise learnings]
4. Action commitment (2 min)
   "What's one thing you'll do in the next 48 hours?"
   [Chat waterfall - everyone types, send on countdown]
```

**Closing (Last 5-10 minutes)**

```
MINUTE -10: SUMMARY
"Let's recap the key takeaways: [3-5 points]"
[Show summary slide with bullet points]

MINUTE -7: Q&A
"Time for questions - what's on your mind?"
[Take 2-3 questions, keep answers tight]

MINUTE -3: NEXT STEPS
"Here's what happens next:
- Recording and slides will arrive in your inbox within 24 hours
- You'll receive a brief feedback survey - please share your thoughts
- [Optional CTA: Book a consultation, join Champions Programme]
- I'll be available for 10 minutes after if anyone wants to chat"

MINUTE -1: THANK YOU
"Thank you for your time and engagement today.
This was [Workshop Name] - I'm Andrew from GPS-AI.
For more: [email and website from gps-ai-contact-and-cta-standards]
Have a great rest of your day!"
[Leave Zoom open for 10 min for stragglers]
```

**Facilitation Best Practices**

**Voice & Pacing:**
- Speak 10-15% slower than natural pace (virtual audiences process slower)
- Pause 2 seconds after questions (allow thinking time)
- Vary tone and energy (monotone kills engagement)
- Use participant names when possible (builds connection)

**Managing Chat:**
- Acknowledge questions: "Great question from Sarah..."
- Address immediately if on-topic, defer if off-topic: "Let's tackle that in the Q&A..."
- Call out good comments: "Mark, excellent point in the chat about..."

**Handling Difficult Moments:**
- **Silent poll response:** "I'll give you 10 more seconds to submit..."
- **No volunteers:** "Let me call on someone... How about [name]?"
- **Technical issues:** Acknowledge once, move on, don't dwell
- **Challenging questions:** "That's a nuanced question - let me give you the short answer now, and we can go deeper after if needed..."
- **Time running over:** "We're running close on time - let me give you the key points and we'll skip ahead..."

---

