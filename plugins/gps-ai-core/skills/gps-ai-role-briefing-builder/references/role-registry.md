# Role registry - Reference 02
## gps-ai-role-briefing-builder · template v3.4 (October 2026)

Contents: status key · build status (16 roles) · legacy Mailchimp tags · conflicts to resolve · accent palette · adding a new role

The single record of every role's parameters and build status. Update it whenever a role is built, upgraded or re-hued. The role list is open-ended: add a row before building any new role.

**Template standard is v3.4** (October 2026): GPS-AI look (Barlow, design-system tokens), GA4 and Clarity, approved Long bio, British English, hyphens and straight quotes, no hidden capture or re-tag call. The canonical is the IT Manager file. Live pages stay on their build standard until they are next edited; upgrade them then, not all at once.

Accent trio rule: `a` (`--role`) is the role's signature colour, `am` (`--role-mid`) a lighter mid-tone, `al` (`--role-lt`) a pale tint used for panels and the GPS-AI response boxes. When in doubt, copy the trio pattern from the IT Manager row and re-hue it.

**Status key:** ✅ built to v3.4 · ⬆ built on an older template, upgrade on next edit · 🔧 built, a parameter needs reconciling · ⚠️ built on v1, needs a rebuild · ⬜ not built.

## Build status - all 16 roles

| # | Role | Slug (`<slug>-ai-briefing.html`) | `a` | `am` | `al` | Emoji | UTM slug (`<...>-briefing`) | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | IT Manager / Head of Technology | `it-manager` | `#006064` | `#00838f` | `#e0f2f1` | 💻 | `it-manager` | ✅ v3.4 canonical; live page is v3.3, upgrade on next edit |
| 2 | CEO | `ceo` | `#007C8A` (confirm) | confirm | confirm | 🎯 | `ceo` | 🔧 confirm trio, then upgrade |
| 3 | COO | `coo` | `#1A7A4A` | confirm | confirm | ⚙️ | `coo` | ⬆ v2 |
| 4 | Sales Director | `sales-director` | `#9B1C1C` | confirm | confirm | 📈 | `sales-director` | 🔧 confirm trio, then upgrade |
| 5 | Finance Director | `finance-director` | `#1b5e20` | `#2e7d32` | `#e8f5e9` | 💰 | `finance-director` | ⬆ v2.2 |
| 6 | People / HR Director | `people-director` | `#e65100` (clash) | `#ef6c00` | `#fbe9e7` | 👥 | `people-director` | ⬆ v2.2; re-hue (note 2) |
| 7 | WHS Manager | `whs-manager` | `#bf360c` | `#a3280a` | `#fbe9e7` | 🦺 | `whs-manager` | ⬆ v2.2 |
| 8 | Marketing Director | `marketing-director` | `#6B21A8` | confirm | confirm | 📣 | `marketing-director` | 🔧 confirm trio, then upgrade |
| 9 | Admin Director | `admin-director` | `#01579b` | `#0277bd` | `#e1f5fe` | 🗂️ | `admin-director` | ⬆ v2.2 |
| 10 | Legal Counsel / Risk and Compliance | `legal-counsel` | `#e65100` (clash) | confirm | confirm | ⚖️ | `legal-counsel` (alt `risk-compliance`) | ⚠️ v1; re-hue (note 2) |
| 11 | Operations Manager | `operations-manager` | conflict (note 1) | | | ⚙️ | `operations-manager` | 🔧 reconcile accent, then upgrade |
| 12 | Customer Service Manager | `customer-service-manager` | `#880e4f` | `#ad1457` | `#fce4ec` | 🎧 | `customer-service` | ⚠️ v1 |
| 13 | Project Manager | `project-manager` | `#3730a3` | `#4f46e5` | `#e0e7ff` | 📋 | `project-manager` | ⬆ v2.2 |
| 14 | Business Development Manager | `business-development-manager` | `#047857` | `#10b981` | `#d1fae5` | 🤝 | `business-development-manager` | ⬆ v2.2 |
| 15 | L&D Manager | `ld-manager` (alt `learning-development-manager`) | `#6d28d9` | `#8b5cf6` | `#ede9fe` | 🎓 | `ld-manager` | ⬆ v2.2 |
| 16 | Board Chair / Non-Executive Director | `board-chair` | `#4a0e0e` | `#6d1515` | `#f9eaea` | 🏛️ | `board-chair` | ⬆ v2.2 |

The v2.2 content files for rows 13 to 16 are in `examples/legacy-v2.2/`. They do not build on v3.4 (the script names the missing fields); use them as source text when upgrading.

## Legacy Mailchimp tags (live pages only)

Pages built before v3.4 carry a hidden call that re-tags a reader who arrives from an emailed link, with the tag `gps-ai-<UTM slug>` (for example `gps-ai-it-manager-briefing`). v3.4 removes that call: it did nothing without a function, and a forwarded link could re-tag the wrong person. Leave the live pages and their tags as they are until each is next edited; the rebuilt page simply has no call. Tag naming is owned by `mailchimp-journey-builder`. If a role page ever needs a capture form, it goes to `netlify-diagnostic-app-builder` with a capture brief (as in `gps-ai-sector-briefing-builder`), and the new tag follows the `source-` convention.

## Conflicts to resolve

**Note 1 - Operations Manager accent recorded two ways.** The original spec assigned Industrial Charcoal `#37474f`; a later rebuild assigned cyan-teal `#0E7490 / #06B6D4 / #CFFAFE`. Pick whichever is live on Netlify, record it here as verified, and match the deployed file.

**Note 2 - `#e65100` used by two roles.** Legal Counsel and People Director share it, and it carries white text at only 3.8:1 (`gps-ai-html-design-system` Section 4). Re-hue both, each to its own colour that reaches 4.5:1 with white (not `#ef6c00`, 3.1:1; Legal could take a deeper governance tone), before either page is next built, then update the deployed files.

**Note 3 - colour clusters (watch, not blocking).** Greens: Finance `#1b5e20`, COO `#1A7A4A`, Business Development `#047857`; if separation matters, re-hue Business Development (for example bronze `#92600c`). Purples: Marketing `#6B21A8`, L&D `#6d28d9`; consider shifting L&D bluer (`#5b21b6`).

**Note 4 - unconfirmed trios.** CEO, Sales Director and Marketing Director have a recorded `a` but no `am` or `al`. Confirm from the deployed pages before rebuilding, or derive the trio.

**Note 5 - slug ambiguities.** L&D is `ld-manager` (alt `learning-development-manager`); Legal is `legal-counsel` (alt `risk-compliance`); Customer Service's file slug is `customer-service-manager` but its UTM is `customer-service`. Keep whichever matches the live Netlify URLs.

## Accent palette (assigned)

teal `#006064` · CEO `#007C8A` · green COO `#1A7A4A` · red `#9B1C1C` · forest `#1b5e20` · orange `#e65100` / `#ef6c00` (both fail with white text; re-hue, note 2) · safety `#bf360c` · purple `#6B21A8` · steel blue `#01579b` · magenta `#880e4f` · indigo `#3730a3` · emerald `#047857` · violet `#6d28d9` · burgundy `#4a0e0e` · Operations pending (note 1).

Role colours sit alongside the GPS-AI navy, teal and amber, so avoid a hue that reads as GPS-AI teal or amber. White text sits on `a` (the step numbers, and the end of the hero and CTA box gradients, where it is solid white), so `a` must reach 4.5:1 with white: check `gps-ai-html-design-system` Section 4's role and sector table, and add a new colour there first.

## Adding a new role

1. Add a row with slug, accent trio, emoji, UTM slug and status ⬜.
2. Copy `scripts/role-content-template.json`, fill every field and paste the trio.
3. Run `python3 scripts/build_briefing.py build <role>.json --out <folder>`. Fix any gate failures.
4. Do the manual review in `qa-checklist.md`, then `gps-ai-brand-qa` Mode 1.
5. Set the row to ✅ v3.4.
