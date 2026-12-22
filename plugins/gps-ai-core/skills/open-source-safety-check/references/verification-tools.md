# Verification tools

Free, public sources for the facts an audit cannot get from the code alone. Use them when web access is available. If it is not, mark the item "needs checking" and name the tool from this list so Andrew, or a technical helper, can check it.

| Question | Tool | How to use it |
|---|---|---|
| Known vulnerabilities in this version or its dependencies? | **OSV.dev** (Open Source Vulnerabilities database) | Search page: `https://osv.dev/list?q=<package>&ecosystem=npm` (or `PyPI`); one record: `https://api.osv.dev/v1/vulns/<ID>`; from a shell with access, `POST https://api.osv.dev/v1/query` with `{"package":{"name":"<pkg>","ecosystem":"npm"},"version":"<ver>"}` |
| Same, plus security advisories for GitHub projects | **GitHub Advisory Database** | `https://github.com/advisories?query=<package>` |
| How well run is the project (reviews, maintenance, signed releases)? | **OpenSSF Scorecard** | `https://scorecard.dev/viewer/?uri=github.com/<owner>/<repo>`; 7 or more is good, under 4 is a warning sign |
| Dependency tree, licences, Scorecard and advisories in one view | **deps.dev** (Open Source Insights) | `https://deps.dev/` then search the package |
| Is this package flagged as malicious or risky? | **Socket.dev** package pages; **OSV.dev** (includes the OpenSSF malicious-packages feed, IDs starting `MAL-`) | `https://socket.dev/<ecosystem>/package/<pkg>`; OSV search as above |
| Has the package got npm provenance? | npm registry page or `https://registry.npmjs.org/<pkg>/<ver>` | Look for a provenance or attestations entry |
| Is a domain, IP or file known to be malicious? | **VirusTotal** | Search the domain, IP address or the file's SHA-256 at `https://www.virustotal.com`; do not upload client files |
| Is the domain newly registered? | Any WHOIS lookup | Registration date within the last few months is a warning sign |

## When lookups are blocked

Sandboxed shells often block these sites while allowing package registries. Use the web-reading tool on the search pages instead (it can read pages but usually cannot send POST requests to APIs). A summarised search page only points you to IDs; before citing one, read its record verbatim (for OSV, `https://api.osv.dev/v1/vulns/<ID>` returns the record as text). If you cannot read the record itself, list the item under "needs checking" with the tool that would confirm it, and do not hold up the report.

## Rules for using results

- Cite each result as Hard limit 3 in `SKILL.md` requires (for example `GHSA-xxxx-xxxx-xxxx`, `CVE-2026-12345`, `MAL-2026-1234`, with the site).
- Look addresses found in the code up on these sites; never visit them directly.
- A clean result means "nothing known yet", not "safe". Many malicious releases are only flagged hours or days after publication.
- If sources disagree, report both and treat the item as Suspicious.
- OSV-Scanner can check a lockfile copied out of the download (`osv-scanner scan source -L <file>`; older versions: `osv-scanner -L <file>`). Do not run `pip-audit`, `npm install` or anything else that creates or resolves an environment: resolving can run dependencies' setup code.
