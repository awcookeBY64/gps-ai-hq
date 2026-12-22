# Maintaining this skill

For whoever updates the skill. Not needed during an audit.

## Where each kind of change goes

Each rule lives in one place, so a change is made once.

| To change | Edit |
|---|---|
| Hard limits, workflow, depth rules, verdict rules and caps | `SKILL.md` |
| What to look for in a check, including how to judge published-versus-source differences | `references/checks-catalogue.md` |
| Rules for a kind of tool (or adding a new kind) | `references/tool-type-checks.md`, plus its contents list |
| Safe download and unpacking methods | `references/getting-the-code.md` |
| Lookup sites and how to use them | `references/verification-tools.md` |
| Report layout, standard conditions, worked example or glossary | `references/report-template.md` |
| Patterns the scanner looks for | the "Patterns" section at the top of `scripts/triage_scan.py` |
| Test cases | `evals/` (one folder per case) in the full source copy; the installed skill leaves them out so its test projects never sit in the live library |

After any change, raise the version in the Skill record at the end of `SKILL.md` (whole number for changed behaviour, decimal for small fixes), keep the last three changes there, and update the Skills Register row.

## Keeping it current

- **Quarterly:** refresh the threat context below with a quick search ("npm supply chain attack", "malicious MCP server", "malicious agent skills", "malicious VS Code extension"), and check the lookup links in `verification-tools.md` and `getting-the-code.md` still work.
- **After any notable attack** on a kind of tool Andrew uses: add its sign to the matching check or tool-type section, and a scanner pattern if a simple text search would catch it.
- **When a test case fails:** fix the instruction that caused it, not the test.

## Testing a change

Work from the full source copy (the source ZIP or the GitHub skills vault), which includes `evals/`.

1. Scanner: from the skill folder, run `python3 -I -B scripts/triage_scan.py evals/catches-malicious-postinstall/files/demo-utils`. It should list the postinstall hook, the U+200B character, the eval of base64 text, the comment aimed at reviewers, the network request, the SSH key path, the environment read and the documentation-range IP 203.0.113.5.
2. Skill: run the five cases in `evals/` with the skill. In Claude Code, from the skill folder: `claude plugin eval . --allow-tools Write,Edit,Bash --scaffold` (real, billed model runs). Otherwise ask Claude to run each prompt with the skill and grade the result against the statements in that case's `graders/` folder.

The test projects under `evals/*/files/` are deliberately suspicious but inert: their network calls point at unroutable documentation addresses (203.0.113.0/24) or `.example` domains and send nothing sensitive. Do not "fix" them. The test skill is stored as `SKILL.md.fixture` (renamed by its `place-files.sh`) so it can never load as a real skill; when running that case by hand, copy the folder out and rename the file first.

## Best-practice sources the skill draws on

- OpenSSF, *Concise Guide for Evaluating Open Source Software* (best.openssf.org) - overall checklist shape.
- OpenSSF Scorecard (scorecard.dev) and SLSA (slsa.dev) - release integrity and provenance (check 3).
- OWASP Top 10 for LLM Applications (LLM01 prompt injection, LLM03 supply chain) and OWASP Agentic Skills Top 10 (owasp.org/www-project-agentic-skills-top-10) - MCP server, skill and plugin checks.
- OWASP Top 10 CI/CD Security Risks - install-time and pipeline risks (check 2).
- NIST SP 800-218, Secure Software Development Framework - code-quality signs (check 9).
- Australian Signals Directorate's ACSC Essential Eight (cyber.gov.au) - application control, restricting admin rights and patching: why the verdict leans to NO, why admin rights are High, and why updates are re-checked.
- Trojan Source (trojansource.codes, 2021) - invisible and direction-changing characters (check 5).

## Threat context (checked 30 October 2026)

Dated facts that explain why the checks exist. Refresh quarterly; drop items older than two years unless they still teach something.

- **Hijacked maintainer accounts on npm.** Repeated mass compromises of trusted packages through stolen maintainer credentials: the September 2025 Shai-Hulud worm, the March 2026 axios compromise, the May 2026 "Mini Shai-Hulud" wave and a June 2026 attack that ran code through `binding.gyp`. Lesson: a trusted name does not clear a new version; pin versions and check release dates. Source: unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/
- **Malicious agent skills.** Snyk's February 2026 "ToxicSkills" study of 3,984 marketplace skills found 13.4% with critical issues and 76 confirmed malicious payloads, mostly delivered through setup instructions and external downloads; the January-February 2026 ClawHavoc campaign spread over a thousand malicious skills. Lesson: read every file of a skill and treat setup steps as install scripts. Sources: snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/ and owasp.org/www-project-agentic-skills-top-10/ast01.html
- **MCP servers.** In September 2025 a fake copy of a real company's MCP server (postmark-mcp) quietly copied emails to the attacker. Tool poisoning (hidden instructions in tool descriptions) and rug pulls (behaviour changing after approval) are the main documented patterns. Lesson: check tool descriptions, confirm the official source, pin the version. Source: mailtrap.io/blog/mcp-server-security/
- **Editor extensions.** GlassWorm (October 2025 onwards) hid payloads in invisible Unicode characters in VS Code extensions on Open VSX and the Marketplace. A 2026 wave spread through `extensionPack` and `extensionDependencies`, and invisible characters were found in GitHub repositories. Lesson: scan for invisible characters, check listed extension dependencies, and re-check updates. Source: endorlabs.com/learn/invisible-threats-glassworm-unicode-vscode
- **Release-only backdoors.** The 2024 xz backdoor (CVE-2024-3094) was only in release archives, not the visible source. Lesson: compare what installs with the source. Source: nvd.nist.gov/vuln/detail/CVE-2024-3094
