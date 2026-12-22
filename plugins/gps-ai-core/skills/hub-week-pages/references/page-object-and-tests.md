# Page object, file entries and tests (hub-week-pages)

Read before drafting (Stage 2) and before building (Stage 4).

Contents
1. The page object and how the hub shows it
2. A worked page (Week 2, Wednesday)
3. File entries
4. Tests to add
5. Proving the build changed only content

## 1. The page object and how the hub shows it

Each item in `weeks[n].items` gets a `page` object. The hub renders it top to bottom in this order:

| Key | Shown as | Notes |
|---|---|---|
| `lead` | Opening paragraph under the title | Open with a tension or a fact, not "This page…" |
| `outcome` | "Your outcome:" box | Lower-case start; what the person has when done |
| `action` | Button (optional) | `{label, href, note}`; `href: "healthCheck"` means the Health Check URL |
| `before` | "Before you begin", numbered | 3 items |
| `callout` | Navy box | `{title, text}`; title is one short line |
| `idea` | Main teaching card | `title`, then in this order: `intro`, `cards` [{title, text}], `table` + `tableHead`, `list` with optional `listTitle` and `listNote` |
| `exercise` | "Apply it to your work" | `title`, optional `intro`, `steps` (5) |
| `afterNote` | Callout under the steps | One paragraph |
| `missed` | "If you miss it:" | Live items only |
| `check` | "Ready to mark this complete?" boxes | 3 items |
| `files` | "Downloads for this page" | File ids from the top-level `files` list; usually the item's handout plus the week's At a Glance |

The item's own `minutes`, `day`, `date`, `kind` and `session` sit outside `page` and are already set; correct `minutes` if the handout says otherwise.

## 2. A worked page (Week 2, Wednesday)

```json
{
  "lead": "Not every AI idea deserves a pilot. Monday left you with two or three candidates that all feel worth trying. Today you rank them on impact and feasibility, then run a light data safety check, so you neither pilot the wrong task nor put the wrong information into the wrong tool.",
  "outcome": "a ranked shortlist of two or three candidates, each with a place on the matrix and a Green, Amber or Red flag, and your top candidate in one sentence for Friday.",
  "before": ["Have your top candidates from Monday in front of you.", "Download the Use Case Matrix and Data Safety Gut-Check below, or use your Running Workbook.", "Allow 20 minutes. You do not need an AI tool today, and please do not test anything with real data yet."],
  "callout": {"title": "The worst answer decides the flag.", "text": "Enough to make a pilot safe, not a compliance course. If your organisation already has an AI or data policy, it comes first."},
  "idea": {
    "title": "Two ratings, then three questions",
    "intro": "First rate each candidate Low, Medium or High for impact ... Low on both is Not Now.",
    "tableHead": ["Question", "What it asks"],
    "table": [["Personal or private?", "..."], ["Sensitive to the business?", "..."], ["Out of your control?", "..."]],
    "listTitle": "What the flag means",
    "listNote": "Answer each question Green (no), Amber (not sure) or Red (yes, a real concern).",
    "list": ["Green: ...", "Amber: ...", "Red: ..."]
  },
  "exercise": {"title": "Rank your shortlist", "steps": ["...", "...", "...", "...", "..."]},
  "afterNote": "If Data Readiness or Governance and Risk was your lowest Health Check dimension, be stricter ...",
  "check": ["I have placed my candidates on the matrix.", "I have set a safety flag for each.", "I have a ranked shortlist and my top candidate in one sentence."],
  "files": ["w2-matrix", "w2-glance"]
}
```

A four-part framework (for example a 2x2 matrix) goes in a sentence in `intro`, not in a list, so lists stay odd.

## 3. File entries

Append to the top-level `files` list; ids must be unique and file names must match `^[A-Za-z0-9._-]+\.pdf$`:

```json
{ "id": "w2-matrix", "group": "Week 2", "week": 2,
  "title": "Use Case Matrix and Data Safety Gut-Check",
  "detail": "PDF · worksheet to rank and safety-check your candidates",
  "file": "AI-Learning-Sprint-Week2-Wednesday-Use-Case-Matrix-Data-Safety.pdf",
  "download": "AI-Rollout-Sprint-Week-2-Use-Case-Matrix.pdf" }
```

`file` is the name in `sprint/files` (the handout's own file name, no version suffix); `download` is the name participants save, starting `AI-Rollout-Sprint-Week-N-`.

## 4. Tests to add

Page completeness: change the loop in "sprint file: Week 1 … pages are complete" to include week N (`sprint.weeks[N-1].items`), rename the test title to list the weeks covered, and keep `it.page.idea?.table` in the odd-list check. The test requires `lead`, `outcome`, `before`, `exercise` (with `steps`) and `check`; without them the page does not show.

Every PDF present (add once; it catches a PDF that was committed on GitHub but not pulled before the build, which would make downloads fail live):

```js
test('sprint file: every listed PDF is in sprint/files', () => {
  for (const f of sprint.files) assert.ok(existsSync(new URL('../sprint/files/' + f.file, import.meta.url)), `${f.file} is in sprint/files`);
});
```

Add `existsSync` to the test file's `node:fs` import if it is not there.

Lock test (replace N, the ids and the dates; Monday 12:00 am Perth is Sunday 16:00 UTC):

```js
test('Week N: pages and downloads stay locked for participants until Monday (Perth), then open', async () => {
  const at = (iso) => () => new Date(iso);
  const ids = ['wN-a', 'wN-b', 'wN-c', 'wN-glance'];            // the week's file ids
  let d = makeDeps(participant, { now: at('<Friday before>T09:00:00Z') });
  let me = await (await handleMe(get('/api/me'), d)).json();
  for (const it of me.sprint.weeks[N - 1].items) assert.equal(it.page, null, `${it.id} withheld`);
  for (const id of ids) assert.equal((await handleFile(get('/api/file?id=' + id), d)).status, 403, `${id} refused`);
  d = makeDeps(participant, { now: at('<Sunday>T15:59:00Z') });    // 11:59 pm Perth
  me = await (await handleMe(get('/api/me'), d)).json();
  assert.equal(me.sprint.weeks[N - 1].items[0].page, null, 'still withheld one minute before midnight');
  d = makeDeps(participant, { now: at('<Sunday>T16:01:00Z') });    // 12:01 am Monday Perth
  me = await (await handleMe(get('/api/me'), d)).json();
  for (const it of me.sprint.weeks[N - 1].items) assert.ok(it.page && it.page.lead, `${it.id} served`);
  for (const id of ids) assert.equal((await handleFile(get('/api/file?id=' + id), d)).status, 200, `${id} served`);
  me = await (await handleMe(get('/api/me'), makeDeps(facilitator, { now: at('<Friday before>T09:00:00Z') }))).json();
  assert.ok(me.sprint.weeks[N - 1].items[0].page, 'admin preview sees the week early');
});
```

## 5. Proving the build changed only content

Run before copying the new build over the main checkout. Save as `compare.cjs` in the folder that holds both `hub-source` and `ai-rollout-sprint-hub` (the hub package is an ES module, so `.cjs` keeps `require` working) and run `node compare.cjs`. It compares the new build with the live files on GitHub, so it cannot pass by comparing the build with itself:

```js
const fs = require('fs');
const { execSync } = require('child_process');
const strip = (s) => s.replace(/\/\/ sprint\/sprint\.json\n[\s\S]*?\n(?=\/\/ )/, '<SPRINT>\n')
                      .replace(/\/\/ \.build-files-inline\.mjs\n[\s\S]*?\n(?=\/\/ )/, '<PDFS>\n');
execSync('git -C ai-rollout-sprint-hub fetch -q origin main');
for (const f of ['api-admin', 'api-file', 'api-me', 'api-progress']) {
  const a = fs.readFileSync('hub-source/deploy/functions/' + f + '.mjs', 'utf8');
  const b = execSync(`git -C ai-rollout-sprint-hub show origin/main:functions/${f}.mjs`, { maxBuffer: 64 * 1024 * 1024 }).toString();
  console.log(f, strip(a) === strip(b));   // must print true for all four
}
```

`public/assets/app.js` may differ from the live copy only in the minifier's short names when it was hand-patched earlier; once rebuilt from source it matches exactly.
