# Reference: Platform pack

The platform pack is the target delivery and tooling environment for a course. It keeps the engine
platform-neutral, so stage 5 packaging is not locked to any one stack. Captured per course, since the
target platform can differ (the operator's own LMS, a client's LMS, an RTO's system, a messaging
platform).

Contents:
- A. When captured
- B. Schema
- C. Intake questions
- D. Application rules
- E. Example platform profiles

---

## A. When captured

Captured during intake (engine step 2.5), after the domain pack. It drives stage 5 (platform and LMS
packaging) and the output formats produced throughout.

Store as part of the course Dossier reference, or as `<operator>_<platformslug>_platformpack.md` for
reuse, referenced from the Dossier `course.platform_pack` field.

---

## B. Schema

```yaml
platform:
  target: ""               # LMS or delivery environment
  output_formats:          # what the platform needs
    video: ""              # resolution, aspect, codec
    quiz: ""               # native quiz, SCORM, xAPI, embedded
    documents: ""          # PDF, DOCX, both
    package: ""            # SCORM, xAPI, native upload
  automation:
    email_platform: ""     # for example Mailchimp; or none
    tagging_convention: "" # tag naming convention
  sequencing:
    prerequisites: ""      # how the platform enforces order
    completion_logic: ""   # what marks a module or course complete
  certificate_mechanism: "" # how certificates and CPD tracking are issued
```

---

## C. Intake questions

Ask one at a time.

1. What platform or environment will deliver this course?
2. What output formats does it need (video specs, quiz format, document formats, package type)?
3. Is there an email or automation platform to connect, and what tagging convention applies?
4. How does the platform enforce sequencing and prerequisites, and what marks completion?
5. How are certificates issued and CPD or completion tracked?

---

## D. Application rules

- Output formats: every artefact is produced or exported to the formats the platform needs.
- Automation and tagging: capture pages, diagnostics and completion events connect to the email
  platform using the tagging convention; tags follow the operator's naming style.
- Sequencing and completion: the engine configures prerequisites (for example Module 0 before
  content) and completion triggers per the platform's capabilities.
- Certificate mechanism: stage 5 wires the certificate and CPD tracking to the platform's trigger.
- If the platform cannot support a planned element (for example scenario quizzes or prerequisites),
  the engine flags this at stage 2, before content is built, not after.

---

## E. Example platform profiles

Illustrative starting profiles. Confirm and adjust per course.

```yaml
# Hosted course LMS (proven GPS-AI stack)
platform:
  target: "Thinkific"
  output_formats:
    video: "1080p MP4"
    quiz: "Native quiz engine"
    documents: "PDF and DOCX"
    package: "Native upload"
  automation:
    email_platform: "Mailchimp"
    tagging_convention: "lowercase-hyphenated, for example board-ai-risk-classifier"
  sequencing:
    prerequisites: "Module 0 before clusters; cluster order enforced"
    completion_logic: "All modules and the completion assessment passed"
  certificate_mechanism: "Issued on completion event; CPD tracked in-platform"
```

```yaml
# Standalone interactive tool plus email capture
platform:
  target: "Netlify build plus Mailchimp"
  output_formats:
    video: "n/a"
    quiz: "Embedded in the build"
    documents: "PDF download"
    package: "ZIP, files at root (index.html, netlify.toml, functions)"
  automation:
    email_platform: "Mailchimp"
    tagging_convention: "lowercase-hyphenated"
  sequencing:
    prerequisites: "n/a"
    completion_logic: "Form submission and journey trigger"
  certificate_mechanism: "n/a"
```
