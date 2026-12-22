# GPS-AI AI Headquarters

The private home of GPS-AI (Growth & Profit Solutions AI)'s Claude skills, laid out as a Claude plugin marketplace.

## What lives where

1. `plugins/gps-ai-core/` (private): brand, operations, apps, content and skills management.
2. `plugins/gps-ai-delivery/` (private): consulting, governance, courses, VET and strategy methodology.
3. `plugins/gps-ai-client-kit/` (shareable): cleaned, generic copies released to clients as a zip per release.

Each skill sits at `plugins/<plugin>/skills/<skill-name>/SKILL.md`, with any `references/` or `scripts/` beside it.

## How it is used

1. **claude.ai (Ultra plan):** skills are still saved in claude.ai, which feeds Cowork and Claude Code. This repository is the organised master copy, history and release point.
2. **Claude Code:** `/plugin marketplace add awcookeBY64/gps-ai-hq`, then `/plugin install gps-ai-core@gps-ai-hq`.
3. **Clients:** receive a zip of a named client-kit release, never access to this repository.

## Related records

1. Notion Skills Register: one row per skill, with its HQ plugin.
2. Notion Skills Changelog: every HQ release is logged.
3. `awcookeBY64/gps-ai-skills-backup`: the weekly flat backup, which carries on unchanged.

See `SECURITY.md` before adding anything.
