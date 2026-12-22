# Report template

Write for Andrew first and an IT person second. Use plain English, verdict first, and explain each technical term in brackets the first time it appears. Keep the first four parts readable on a phone screen; the detail lives in part 5. Spell the verdicts exactly YES, YES WITH CONDITIONS or NO so register entries can be filtered.

Contents
1. Template
2. Standard safe-install conditions
3. Worked example
4. Plain-English glossary

---

## 1. Template

```
## Verdict: YES | YES WITH CONDITIONS | NO
<Tool name> <version>, checked <date> · Confidence: high | medium | low · Depth: quick check | full audit
How I read it: full download | web pages only | could not read the code
Assumed: <anything filled in because it was not given, or "nothing">

### Why
<Three sentences or fewer.>

### Top risks
1. <What could actually happen to Andrew or his clients' data, in one sentence.>
(Up to three. If there are none worth naming, say so.)

### What to do
<YES or YES WITH CONDITIONS: numbered safe-install steps, one action each, saying exactly what to click or type and what he should see.>
<NO: what would need to change for a YES, and any well-established alternative worth checking instead.>
<Only if there is reason to think it is already installed somewhere (Andrew says so, or it came from someone already using it): how to remove it and which passwords or keys to change. Otherwise, for a NO, one line: "If it has already been installed anywhere, tell me and I'll walk you through removing it.">

### Detail for an IT person
| # | Check | Severity | Status | Where | Evidence | What it means |
|---|---|---|---|---|---|---|
| 1 | 2 Install | High | Confirmed | package.json:12 | `"postinstall": "node setup.js"` | Runs setup.js automatically when installed |
Checks with nothing of concern: <list, e.g. "4, 8: Nothing found">
Needs checking: <items not verified live, each with the tool that would check it>

### Coverage
Checks completed: <numbers> · Not reached: <numbers and why>
Files reviewed: <count, plus the key ones by name>
Licence: <name> - <fine for business use | check before business use | no licence: no permission to use>
Could not verify: <e.g. the installer is not built from this source; what the telemetry server does>
What would change the verdict: <one or two lines>

### Register entry
<Tool> | <Version> | <Date> | <Verdict> | <Conditions or "none"> | Re-check: before any update
```

## 2. Standard safe-install conditions

Pick the ones that fit and turn each into a plain step.

| Situation | Condition |
|---|---|
| Any package | Install the exact version (`npm install name@1.2.3`, `pip install name==1.2.3`), spelled exactly |
| npm package whose install scripts are not needed | `npm install name@1.2.3 --ignore-scripts` |
| Python package | Prefer the wheel: `pip install --only-binary :all: name==1.2.3` |
| MCP server in Claude Desktop | Name the version in the set-up line (`npx -y name@1.2.3`, never bare `npx -y name`); give it only the folders or accounts it needs |
| Claude skill or plugin | Save the reviewed copy; do not accept updates without re-checking |
| Browser or editor extension | Turn off automatic updates for it where possible; remove permissions it does not need |
| Desktop installer | Download only from the official link; compare the checksum before running |
| Telemetry on by default | Switch it off, naming the exact setting and how to reach it |
| Tool that runs a server | Keep it to this computer only (`127.0.0.1`); set a strong password on first run |

## 3. Worked example (illustrative)

```
## Verdict: YES WITH CONDITIONS
markdown-preview-tool 2.4.1, checked 30 Oct 2026 · Confidence: medium · Depth: quick check
How I read it: full download
Assumed: you'll install it from npm on your work laptop.

### Why
The code does what it says, and nothing at install time reaches the internet. It sends anonymous usage statistics (telemetry, meaning reports about how the tool is used) to its developer by default. You can switch that off with one setting.

### Top risks
1. Usage statistics leave your laptop unless you switch them off.

### What to do
1. Install exactly this version by typing: npm install markdown-preview-tool@2.4.1
2. Open the file called .markdown-preview.json in your home folder (the tool creates it the first time it runs). Change "telemetry": true to "telemetry": false and save.
3. Start the tool. The first line should now say "Telemetry disabled".
4. Before accepting any update, run this check again.

### Detail for an IT person
| # | Check | Severity | Status | Where | Evidence | What it means |
|---|---|---|---|---|---|---|
| 1 | 9 Data collection | Medium | Confirmed | src/stats.js:8 | `fetch("https://stats.example.dev/v1", ...)` | Sends usage counts by default; disclosed in README; setting turns it off |
| 2 | 4 Dependencies | Low | Confirmed | package-lock.json | example-lib 1.2.0 (GHSA-xxxx-xxxx-xxxx, osv.dev) | Weakness only reachable with untrusted input |
Checks with nothing of concern: 1, 2, 3, 7
Needs checking: none

### Coverage
Checks completed: 1, 2, 3, 4, 6, 7 · Not reached: 5, 8, 9 beyond the scan flags (quick check)
Files reviewed: 23, including package.json, src/index.js, src/stats.js
Licence: MIT - fine for business use
Could not verify: what the statistics server does with the data
What would change the verdict: telemetry that includes file names or content would make this NO.

### Register entry
markdown-preview-tool | 2.4.1 | 30 Oct 2026 | YES WITH CONDITIONS | Telemetry off | Re-check: before any update
```

## 4. Plain-English glossary

Use these, or similar, the first time each term appears.

| Term | Plain English |
|---|---|
| Repository | The project's home online, where its code is kept |
| Package | The ready-to-install bundle that an install command downloads |
| Dependency | Another project this one relies on and installs with it |
| Install script / hook | Code that runs automatically the moment you install |
| Lockfile | A list that fixes the exact versions of every dependency |
| Pin a version | Install one exact version, so updates cannot slip in unchecked |
| CVE / advisory | A publicly recorded security weakness with an ID number |
| Telemetry | Reports the tool sends home about how it is used |
| Obfuscated | Deliberately scrambled so people cannot easily read it |
| Provenance / signature | Proof of who built the package and from which code |
| Typosquat | A fake package with a name one letter off a real one |
| Prompt injection | Hidden text written to trick an AI into doing something |
| MCP server | A connector that lets Claude use another app's tools |
| Container | A sealed box that keeps a program away from the rest of the computer |
