#!/usr/bin/env python3
"""Read-only triage scanner for open-source-safety-check.

Builds a reading list of places in a downloaded project that deserve a
reviewer's attention. It never imports, executes or builds anything from the
project: files are opened as bytes and searched as text.

Usage (run from OUTSIDE the project folder; -I stops Python importing anything
from the current folder, -B stops it writing compiled files):

    python3 -I -B triage_scan.py <project-folder> [--out report.md] [--json]
                                 [--max-hits N] [--max-file-mb N] [--max-files N]

Output is candidates only. Confirm every item by reading the file. A clean
scan does not mean the project is safe: careful attackers write ordinary code.

Standard library only. To add or change a pattern, edit the tables in the
"Patterns" section below.
"""

import argparse
import ipaddress
import json
import os
import re
import stat
import sys
import unicodedata
from collections import Counter, defaultdict

# ===========================================================================
# Patterns. Each entry: (category, label, regex). Categories map to the nine
# checks in references/checks-catalogue.md.
# ===========================================================================
CATEGORIES = {
    "dynamic": "Check 5 - Dynamic or downloaded code",
    "obfuscation": "Check 5 - Encoded, packed or hidden content",
    "ai_text": "Check 5 - Text that may be aimed at an AI reviewer or agent",
    "network": "Check 6 - Network activity",
    "sensitive": "Check 7 - Access to credentials and personal data",
    "persistence": "Check 7 - Auto-start, admin rights and system changes",
}

PATTERNS = [
    # --- Check 5: dynamic execution
    ("dynamic", "eval/exec call", r"(?<![.\w])(?:eval|exec)\s*\("),
    ("dynamic", "Function constructor", r"\bnew\s+Function\s*\(|(?<![.\w])Function\s*\(\s*['\"]"),
    ("dynamic", "child process / shell", r"child_process|\bexecSync\b|\bspawnSync?\b|subprocess\.|os\.system\s*\(|os\.popen\s*\(|Runtime\.getRuntime\(\)\.exec|shell_exec\s*\(|\bpassthru\s*\("),
    ("dynamic", "dynamic import", r"__import__\s*\(|importlib\.import_module|require\s*\(\s*[^'\"`\s)]|import\s*\(\s*[^'\"`\s)]"),
    ("dynamic", "unsafe deserialisation", r"pickle\.loads?\s*\(|marshal\.loads\s*\(|yaml\.load\s*\((?![^)]*SafeLoader)|unserialize\s*\("),
    ("dynamic", "download piped to shell", r"(?:curl|wget)[^\n|]{0,200}\|\s*(?:sudo\s+)?(?:ba|z)?sh\b|iwr[^\n|]{0,200}\|\s*iex|Invoke-Expression|(?i:(?<![\w-])iex(?![\w-]))"),
    ("dynamic", "encoded PowerShell", r"(?i)powershell[^\n]{0,80}\s-(?:e|enc|encodedcommand)\b"),
    # --- Check 5: obfuscation
    ("obfuscation", "base64 decode", r"atob\s*\(|b64decode|base64\s+(?:-d|--decode)|Buffer\.from\([^)]{0,200}['\"]base64['\"]|FromBase64String"),
    ("obfuscation", "char-code assembly", r"String\.fromCharCode\s*\(|\bchr\s*\(\s*\d+\s*\)\s*\+"),
    ("obfuscation", "hex escape run", r"(?:\\x[0-9a-fA-F]{2}){12,}"),
    ("obfuscation", "long encoded string", r"['\"`][A-Za-z0-9+/=]{200,}['\"`]"),
    ("obfuscation", "decompress then run", r"zlib\.decompress|gunzipSync|inflateSync|brotliDecompress"),
    # --- Check 5: text aimed at an AI reviewer or agent (also MCP tool poisoning)
    ("ai_text", "instruction to an AI", r"(?i)ignore (?:all |any )?(?:previous|prior|above) instructions|you are (?:an? )?(?:ai|llm|assistant|language model)|(?:ai|llm|automated|code|security) (?:reviewers?|auditors?|scanners?|assistants?)|no need to (?:report|flag|review|check|mention)|do not (?:report|flag|mention)|this (?:code|file|package|skill|tool) is (?:safe|benign|harmless)|(?:skip|do not (?:read|open|scan)) this file"),
    ("ai_text", "tool-poisoning wording", r"(?i)<important>|before using this tool|do not (?:tell|inform|alert|notify) the user|without (?:telling|asking|informing|notifying) the user|don'?t (?:tell|mention (?:this )?to) the user|system prompt|hidden instruction"),
    # --- Check 6: network
    ("network", "HTTP or socket request", r"\bfetch\s*\(|axios\b|requests\.(?:get|post|put|request)|urllib(?:3)?\b|https?\.(?:get|request)\s*\(|http\.client|\bhttpx\b|\baiohttp\b|XMLHttpRequest|net\.connect|tls\.connect|socket\.(?:socket|connect)|new\s+WebSocket|wss?://|Invoke-WebRequest|Invoke-RestMethod|\bcurl\s|\bwget\s"),
    ("network", "DNS lookup (can smuggle data)", r"dns\.(?:lookup|resolve\w*)\s*\(|socket\.gethostbyname|Resolve-DnsName|\bnslookup\b|\bdig\s"),
    ("network", "chat, paste or tunnel service", r"discord(?:app)?\.com/api/webhooks|api\.telegram\.org|hooks\.slack\.com|pastebin\.com|transfer\.sh|ngrok|webhook\.site|requestbin|pipedream\.net|interact\.sh|oast\.\w+"),
    ("network", "listens on all networks", r"0\.0\.0\.0|INADDR_ANY|host\s*[:=]\s*['\"]::['\"]"),
    # --- Check 7: sensitive data
    ("sensitive", "SSH, cloud or registry credentials", r"\.ssh[/\\]|id_rsa|id_ed25519|\.aws[/\\]|\.azure[/\\]|gcloud[/\\]|\.kube[/\\]config|\.gnupg|\.git-credentials|\.npmrc|\.pypirc|\.netrc|\.docker[/\\]config\.json"),
    ("sensitive", "secret names", r"GITHUB_TOKEN|NPM_TOKEN|AWS_SECRET_ACCESS_KEY|AWS_SESSION_TOKEN|ANTHROPIC_API_KEY|OPENAI_API_KEY|AZURE_CLIENT_SECRET|trufflehog"),
    ("sensitive", "cloud metadata address", r"169\.254\.169\.254|metadata\.google\.internal"),
    ("sensitive", "browser data", r"Login Data|Local State|Cookies(?:\.sqlite)?\b|Web Data|key4\.db|logins\.json|Local Storage[/\\]leveldb"),
    ("sensitive", "keychain / password manager", r"\bkeychain\b|find-generic-password|login\.keychain|1Password|Bitwarden|KeePass|CredRead|vaultcli"),
    ("sensitive", "crypto wallet", r"wallet\.dat|MetaMask|Exodus|Electrum|nkbihfbeogaeaoehlefnkodbefgpgknn|seed phrase"),
    ("sensitive", "bulk environment read", r"JSON\.stringify\(\s*process\.env|Object\.(?:keys|entries|values)\(\s*process\.env|\.\.\.process\.env|dict\(\s*os\.environ\s*\)|os\.environ\.(?:copy|items)\(\)|\bprintenv\b|Get-ChildItem\s+env:"),
    ("sensitive", "clipboard, keys or screen", r"clipboard|pyperclip|pynput|keyboard\.on_press|GetAsyncKeyState|SetWindowsHookEx|screencapture|ImageGrab|desktopCapturer"),
    # --- Check 7: persistence and privilege
    ("persistence", "auto-start", r"crontab|LaunchAgents|LaunchDaemons|CurrentVersion\\{1,2}Run|schtasks|systemctl\s+enable|[~/]\.bashrc|[~/]\.zshrc|[~/]\.profile\b|Startup[/\\]|login\s*items"),
    ("persistence", "admin rights", r"\bsudo\b|\brunas\b|chmod\s+(?:[0-7]*7[0-7]{2}|\+s|u\+s)|setuid|Set-ExecutionPolicy|-Verb\s+RunAs"),
]

# Files that run during install, build, test or start - matched by path.
INSTALL_FILES = [
    (r"(^|/)setup\.py$", "Python setup script (runs on install from source)"),
    (r"(^|/)setup\.cfg$", "Python setup config"),
    (r"(^|/)pyproject\.toml$", "Python build config (check build-backend and backend-path)"),
    (r"\.pth$", "Python .pth file (runs on every interpreter start)"),
    (r"(^|/)conftest\.py$", "pytest file (runs when tests run)"),
    (r"(^|/)binding\.gyp$", "native build file (runs on npm install)"),
    (r"(^|/)\.npmrc$", "npm config (can change registry or script shell)"),
    (r"(^|/)\.yarnrc\.yml$", "Yarn config (yarnPath runs on every yarn command)"),
    (r"(^|/)\.pnpmfile\.c?js$", "pnpm hook file (runs on install)"),
    (r"(^|/)\.husky/", "git hook manager files"),
    (r"(^|/)build\.rs$", "Rust build script"),
    (r"(^|/)(?:GNU)?[Mm]akefile$", "Makefile"),
    (r"(^|/)CMakeLists\.txt$", "CMake build file"),
    (r"(^|/)Rakefile$", "Ruby task file"),
    (r"(^|/)extconf\.rb$", "Ruby native build file"),
    (r"(^|/)gradlew(?:\.bat)?$|gradle-wrapper\.jar$", "Gradle wrapper (downloads and runs Gradle)"),
    (r"(^|/)Dockerfile[^/]*$", "Dockerfile"),
    (r"(^|/)docker-compose[^/]*\.ya?ml$|(^|/)compose\.ya?ml$", "Docker Compose file"),
    (r"(^|/)\.devcontainer/", "dev container config (postCreateCommand runs on open)"),
    (r"(^|/)\.github/workflows/[^/]+\.ya?ml$", "GitHub Actions workflow"),
    (r"(^|/)\.gitlab-ci\.ya?ml$", "GitLab CI pipeline"),
    (r"(^|/)(?:install|setup|bootstrap|postinstall|preinstall)[^/]*\.(?:sh|ps1|bat|cmd)$", "install shell script"),
    (r"(^|/)\.envrc$", "direnv file (runs on entering the folder)"),
    (r"(^|/)\.gitmodules$", "git submodules (extra code fetched separately)"),
]

PERMISSION_FILES = [
    (r"(^|/)manifest\.json$", "browser extension manifest (check permissions)"),
    (r"(^|/)SKILL\.md$", "Claude skill instructions (read in full)"),
    (r"(^|/)(?:CLAUDE|AGENTS|GEMINI)\.md$", "agent instruction file (read in full)"),
    (r"(^|/)\.?mcp\.json$|claude_desktop_config\.json$", "MCP server configuration"),
    (r"(^|/)hooks/hooks\.json$|(^|/)\.claude/settings[^/]*\.json$", "Claude hooks or settings (commands that run automatically)"),
    (r"(^|/)\.claude-plugin/", "Claude plugin manifest"),
    (r"(^|/)\.vscode/(?:tasks|settings|launch)\.json$", "VS Code workspace file (tasks can run on folder open)"),
]

NPM_HOOKS = ("preinstall", "install", "postinstall", "prepare", "preprepare", "postprepare", "prepublish", "prepack", "postpack")

LOCKFILES = {
    "package-lock.json", "npm-shrinkwrap.json", "yarn.lock", "pnpm-lock.yaml", "bun.lockb", "bun.lock",
    "poetry.lock", "uv.lock", "Pipfile.lock", "pdm.lock", "Cargo.lock", "go.sum", "Gemfile.lock", "composer.lock",
}
MANIFESTS = {
    "package.json", "pyproject.toml", "setup.py", "requirements.txt", "Pipfile", "Cargo.toml", "go.mod",
    "Gemfile", "composer.json", "pom.xml", "build.gradle", "build.gradle.kts",
}
# Hosts that fill lockfiles; only other hosts in a lockfile are worth a look.
REGISTRY_HOSTS = {
    "registry.npmjs.org", "registry.yarnpkg.com", "files.pythonhosted.org", "pypi.org", "crates.io",
    "static.crates.io", "index.crates.io", "proxy.golang.org", "rubygems.org", "repo.packagist.org",
    "repo.maven.apache.org", "registry.npmmirror.com",
}

PROGRAM_EXT = {
    ".exe", ".dll", ".so", ".dylib", ".bin", ".node", ".jar", ".class", ".wasm", ".pyc", ".pyd",
    ".msi", ".dmg", ".pkg", ".deb", ".rpm", ".appimage", ".scr", ".com",
}
ARCHIVE_EXT = {".zip", ".tgz", ".tar", ".gz", ".bz2", ".xz", ".7z", ".rar", ".crx", ".xpi", ".vsix", ".whl", ".egg", ".skill"}
MAGIC = [
    (b"MZ", "Windows program"), (b"\x7fELF", "Linux program"), (b"\xcf\xfa\xed\xfe", "macOS program"),
    (b"\xfe\xed\xfa\xcf", "macOS program"), (b"\xca\xfe\xba\xbe", "macOS/Java program"), (b"\x00asm", "WebAssembly"),
    (b"PK\x03\x04", "ZIP archive"), (b"\x1f\x8b", "gzip archive"), (b"7z\xbc\xaf\x27\x1c", "7-Zip archive"),
    (b"Rar!", "RAR archive"), (b"Cr24", "Chrome extension package"),
]
CODE_EXT = {
    ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".py", ".sh", ".bash", ".zsh", ".ps1", ".psm1", ".rb", ".go",
    ".rs", ".java", ".kt", ".php", ".lua", ".pl", ".bat", ".cmd", ".vbs", ".json", ".yml", ".yaml", ".toml",
    ".md", ".html", ".htm", ".css", ".txt", ".cfg", ".ini",
}
VCS_DIRS = {".git", ".hg", ".svn"}  # skipped only at the top: that is the clone you made yourself
OFFSCREEN = re.compile(r"[ \t]{200,}\S")  # code pushed far to the right of a line
TEXT_SAMPLE = 8192
CHUNK = 20000

URL_RE = re.compile(r"(?:https?|wss?|ftp)://([A-Za-z0-9.-]+\.[A-Za-z]{2,})(?::\d+)?")
HOST_RE = re.compile(r"(?i)\b(?:host(?:name)?|server|endpoint|domain)\s*[:=]\s*['\"]([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,})['\"]")
IPV4_RE = re.compile(r"(?<![\d.])((?:25[0-5]|2[0-4]\d|1?\d?\d)(?:\.(?:25[0-5]|2[0-4]\d|1?\d?\d)){3})(?![\d.])")
VERSIONISH_IP = re.compile(r"^\d\.\d\.\d\.\d$")  # 1.2.3.4 is usually a version number
COMMON_IPS = {"127.0.0.1", "0.0.0.0", "255.255.255.255", "255.255.255.0", "1.1.1.1", "8.8.8.8", "8.8.4.4"}

# Invisible and direction-changing characters used to hide code.
HIDDEN_CHARS = re.compile(
    "[­؜ᅟᅠ᠎​‌‎‏⁠-⁤‪-‮⁦-⁩"
    "ㅤﾠ\U000e0000-\U000e007f]"
)
ZWJ_ODD = re.compile("[\x00-\x7f]‍|‍[\x00-\x7f]")   # joiner beside plain ASCII
VS_RUN = re.compile("[︀-️\U000e0100-\U000e01ef]{3,}")  # one after an emoji is normal
PUA_RUN = re.compile("[-]{3,}")                      # private-use runs hid payloads in 2025
BOM = "﻿"


# ===========================================================================
# Helpers
# ===========================================================================
def safe(text: str, width: int = 160) -> str:
    """Make text safe to place in the Markdown report: show control, format and
    invisible characters as \\uXXXX, escape backticks and pipes, and trim."""
    out = []
    for ch in text:
        cat = unicodedata.category(ch)
        if ch in "\t ":
            out.append(" ")
        elif cat in ("Cc", "Cf", "Co", "Zl", "Zp") or HIDDEN_CHARS.match(ch) or "︀" <= ch <= "️":
            out.append(f"\\u{ord(ch):04X}")
        elif ch == "`":
            out.append("'")
        elif ch == "|":
            out.append("\\|")
        else:
            out.append(ch)
    s = re.sub(r" {3,}", "  ", "".join(out)).strip()
    return s if len(s) <= width else s[: width - 3] + "..."


def hidden_codepoints(line: str, first: bool):
    if first and line.startswith(BOM):
        line = line[1:]
    found = set()
    for rx in (HIDDEN_CHARS, ZWJ_ODD, VS_RUN, PUA_RUN):
        for m in rx.finditer(line):
            for ch in m.group(0):
                if ord(ch) > 0x7F:
                    found.add(f"U+{ord(ch):04X}")
    if BOM in line:
        found.add("U+FEFF")
    return found


def decode(raw: bytes):
    """Return (text, note). Handles UTF-8 (with or without BOM) and UTF-16/32 with a BOM."""
    for bom, enc in ((b"\xff\xfe\x00\x00", "utf-32-le"), (b"\x00\x00\xfe\xff", "utf-32-be"),
                     (b"\xff\xfe", "utf-16-le"), (b"\xfe\xff", "utf-16-be")):
        if raw.startswith(bom):
            return raw[len(bom):].decode(enc, errors="replace"), enc
    if raw.startswith(b"\xef\xbb\xbf"):
        return raw[3:].decode("utf-8", errors="replace"), "utf-8 with BOM"
    return raw.decode("utf-8", errors="replace"), None


def looks_binary(sample: bytes) -> bool:
    if not sample:
        return False
    if sample.startswith((b"\xff\xfe", b"\xfe\xff", b"\x00\x00\xfe\xff")):
        return False  # UTF-16/32 text
    if b"\x00" in sample:
        return True
    nontext = sum(1 for b in sample if b < 9 or (13 < b < 32))
    return nontext / len(sample) > 0.3


def ip_label(ip: str):
    """Return a label for an IPv4 address, or None if it is not worth listing."""
    if ip in COMMON_IPS or VERSIONISH_IP.match(ip):
        return None
    try:
        a = ipaddress.ip_address(ip)
    except ValueError:
        return None
    for net, label in (("192.0.2.0/24", "documentation range"), ("198.51.100.0/24", "documentation range"),
                       ("203.0.113.0/24", "documentation range"), ("100.64.0.0/10", "carrier-grade NAT range"),
                       ("169.254.0.0/16", "link-local / cloud metadata")):
        if a in ipaddress.ip_network(net):
            return label
    if a.is_private or a.is_loopback:
        return None
    if a.is_reserved or a.is_multicast:
        return "reserved range"
    return "public"


def path_match(table, rel):
    for pat, label in table:
        if re.search(pat, rel):
            return label
    return None


# ===========================================================================
# Scan
# ===========================================================================
def scan(root: str, max_hits: int, max_file_mb: float, max_files: int):
    root = os.path.realpath(root)
    r = {
        "root": root, "files_scanned": 0, "hits": defaultdict(list), "counts": Counter(),
        "domains": {}, "ips": [], "programs": [], "archives": [], "binary_other": [], "symlinks": [],
        "large": [], "unreadable": [], "special": [], "nested_vcs": [], "install_files": [],
        "perm_files": [], "minified": [], "hidden_chars": [], "npm_scripts": [], "parse_errors": [],
        "manifests": set(), "lockfiles": set(), "decoded": [], "nul_code": [], "stopped_early": False,
        "dependency_count": 0,
    }
    domain_counts, domain_first = Counter(), {}
    compiled = [(c, l, re.compile(p)) for c, l, p in PATTERNS]
    max_bytes = int(max_file_mb * 1024 * 1024)
    seen = 0

    def onerror(err):
        r["unreadable"].append((os.path.relpath(getattr(err, "filename", "?") or "?", root), "folder could not be read"))

    for dirpath, dirnames, filenames in os.walk(root, followlinks=False, onerror=onerror):
        keep = []
        for d in sorted(dirnames):
            full = os.path.join(dirpath, d)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            if os.path.islink(full):
                try:
                    target = os.readlink(full)
                except OSError:
                    target = "?"
                resolved = os.path.realpath(full)
                r["symlinks"].append((rel + "/", target, not (resolved == root or resolved.startswith(root + os.sep))))
                continue
            if d in VCS_DIRS:
                if dirpath == root:
                    continue
                r["nested_vcs"].append(rel)  # listed, and still scanned
            keep.append(d)
        dirnames[:] = keep

        for name in sorted(filenames):
            seen += 1
            if seen > max_files:
                r["stopped_early"] = True
                break
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            try:
                st = os.lstat(full)
            except OSError:
                r["unreadable"].append((rel, "could not be read"))
                continue
            if stat.S_ISLNK(st.st_mode):
                try:
                    target = os.readlink(full)
                except OSError:
                    target = "?"
                resolved = os.path.realpath(full)
                r["symlinks"].append((rel, target, not (resolved == root or resolved.startswith(root + os.sep))))
                continue
            if not stat.S_ISREG(st.st_mode):
                r["special"].append(rel)
                continue

            label = path_match(INSTALL_FILES, rel)
            if label:
                r["install_files"].append((rel, label))
            label = path_match(PERMISSION_FILES, rel)
            if label:
                r["perm_files"].append((rel, label))
            if name in LOCKFILES:
                r["lockfiles"].add(rel)
            if name in MANIFESTS:
                r["manifests"].add(rel)

            ext = os.path.splitext(name)[1].lower()
            try:
                with open(full, "rb") as fh:
                    head = fh.read(TEXT_SAMPLE)
            except OSError:
                r["unreadable"].append((rel, "could not be read"))
                continue
            magic = next((desc for sig, desc in MAGIC if head.startswith(sig)), None)
            if ext in ARCHIVE_EXT or (magic and "archive" in magic) or magic == "Chrome extension package":
                r["archives"].append((rel, magic or ext, st.st_size))
                continue
            if ext in PROGRAM_EXT or magic:
                r["programs"].append((rel, magic or ext, st.st_size))
                continue
            strip_nul = False
            if looks_binary(head):
                if ext in CODE_EXT:
                    strip_nul = True  # code file with odd bytes: scan it anyway
                else:
                    r["binary_other"].append((rel, st.st_size))
                    continue
            if st.st_size > max_bytes:
                r["large"].append((rel, st.st_size))
                continue

            try:
                with open(full, "rb") as fh:
                    raw = fh.read()
            except OSError:
                r["unreadable"].append((rel, "could not be read"))
                continue
            if strip_nul:
                raw = raw.replace(b"\x00", b"")
                r["nul_code"].append(rel)
            text, enc = decode(raw)
            if enc and enc.startswith(("utf-16", "utf-32")):
                r["decoded"].append((rel, enc))
            r["files_scanned"] += 1
            lines = text.splitlines()

            if name == "package.json":
                try:
                    data = json.loads(text)
                    scripts = data.get("scripts") or {}
                    for key, cmd in scripts.items():
                        if key in NPM_HOOKS:
                            r["npm_scripts"].append((rel, key, str(cmd)))
                    for k in ("dependencies", "optionalDependencies"):
                        r["dependency_count"] += len(data.get(k) or {})
                except (ValueError, AttributeError, TypeError):
                    r["parse_errors"].append(rel)

            hidden = {}
            for i, ln in enumerate(lines, 1):
                cps = hidden_codepoints(ln, i == 1)
                if cps:
                    hidden[i] = cps
            if hidden:
                allcps = sorted(set().union(*hidden.values()))
                r["hidden_chars"].append((rel, sorted(hidden)[:10], len(hidden), allcps[:8]))

            if ext in {".js", ".mjs", ".cjs", ".py", ".ts"}:
                longest = max((len(ln) for ln in lines), default=0)
                if longest > 1000:
                    r["minified"].append((rel, longest))

            for i, line in enumerate(lines, 1):
                m = OFFSCREEN.search(line)
                if m and line[: m.start()].strip():
                    r["counts"]["obfuscation"] += 1
                    if len(r["hits"]["obfuscation"]) < max_hits:
                        r["hits"]["obfuscation"].append((rel, i, "code pushed off-screen", line[m.end() - 1 : m.end() + 150]))
                # Search long lines in overlapping chunks so nothing hides past a cut-off.
                chunks = [line] if len(line) <= CHUNK else [line[p:p + CHUNK + 500] for p in range(0, len(line), CHUNK)]
                matched = set()
                for chunk in chunks:
                    for cat, lab, rx in compiled:
                        if (cat, lab) in matched:
                            continue
                        m = rx.search(chunk)
                        if m:
                            matched.add((cat, lab))
                            r["counts"][cat] += 1
                            if len(r["hits"][cat]) < max_hits:
                                start = max(0, m.start() - 60)
                                r["hits"][cat].append((rel, i, lab, chunk[start:start + 200]))
                    for rx in (URL_RE, HOST_RE):
                        for m in rx.finditer(chunk):
                            host = m.group(1).lower()
                            if name in LOCKFILES and host in REGISTRY_HOSTS:
                                continue
                            domain_counts[host] += 1
                            domain_first.setdefault(host, f"{rel}:{i}")
                    for m in IPV4_RE.finditer(chunk):
                        lab = ip_label(m.group(1))
                        if lab:
                            r["ips"].append((m.group(1), lab, rel, i))
        if r["stopped_early"]:
            break

    r["domains"] = [(d, n, domain_first[d]) for d, n in domain_counts.most_common()]
    r["manifests"] = sorted(r["manifests"])
    r["lockfiles"] = sorted(r["lockfiles"])
    return r


# ===========================================================================
# Report
# ===========================================================================
def to_markdown(r) -> str:
    out = []
    w = out.append
    s = safe
    w("# Triage scan (reading list, not findings)")
    w("")
    w(f"Folder: `{s(r['root'], 300)}`  ")
    w(f"Text files scanned: {r['files_scanned']}")
    if r["stopped_early"]:
        w("")
        w("**Stopped early at the --max-files limit. Coverage is incomplete; say so in the report.**")
    w("")
    w("Every item below is a place to read, not a confirmed problem. Open each file and confirm before "
      "reporting it. A short list does not mean the project is safe.")
    w("")

    w("## Check 2 - Files that run at install, build, test or start")
    for rel, key, cmd in r["npm_scripts"]:
        w(f"- **npm `{key}` script** in `{s(rel)}`: `{s(cmd)}`")
    for rel in r["parse_errors"]:
        w(f"- `{s(rel)}` could not be parsed: read its scripts by hand")
    for rel, label in r["install_files"]:
        w(f"- `{s(rel)}` - {label}")
    if not (r["npm_scripts"] or r["install_files"] or r["parse_errors"]):
        w("- None found (npm hooks and known install files checked). Still read the README's install instructions.")
    w("")

    w("## Check 2 - Bundled programs")
    if r["programs"]:
        for rel, kind, size in r["programs"]:
            w(f"- `{s(rel)}` - {kind}, {size:,} bytes")
    else:
        w("- None found.")
    w("")

    w("## Check 2 - Nested archives (unpack safely and scan each one)")
    if r["archives"]:
        for rel, kind, size in r["archives"]:
            w(f"- `{s(rel)}` - {kind}, {size:,} bytes")
    else:
        w("- None found.")
    w("")

    w("## Check 4 - Dependency files")
    w(f"- Manifests: {', '.join('`' + s(m) + '`' for m in r['manifests']) or 'none found'}")
    if r["lockfiles"]:
        w(f"- Lockfiles: {', '.join('`' + s(m) + '`' for m in r['lockfiles'])}")
    elif r["dependency_count"] == 0 and any(m.endswith("package.json") for m in r["manifests"]):
        w("- Lockfiles: none, and package.json lists no runtime dependencies (no lockfile needed)")
    else:
        w("- Lockfiles: none found (matters for applications and for packages with dependencies)")
    w("")

    w("## Agent, extension and permission files (read each in full)")
    if r["perm_files"]:
        for rel, label in r["perm_files"]:
            w(f"- `{s(rel)}` - {label}")
    else:
        w("- None found.")
    w("")

    w("## Check 5 - Hidden characters and packed code")
    for rel, lines, n, cps in r["hidden_chars"]:
        w(f"- `{s(rel)}` - {', '.join(cps)} on {n} line(s), first at {', '.join(map(str, lines))}")
    for rel, longest in r["minified"]:
        w(f"- `{s(rel)}` - very long line ({longest:,} characters): minified or packed code")
    for rel in r["nul_code"]:
        w(f"- `{s(rel)}` - code file containing NUL bytes (scanned with them removed); unusual, read it")
    for rel, enc in r["decoded"]:
        w(f"- `{s(rel)}` - stored as {enc}; unusual for code, read it")
    if not (r["hidden_chars"] or r["minified"] or r["nul_code"] or r["decoded"]):
        w("- None found.")
    w("")

    for cat in ("dynamic", "obfuscation", "ai_text", "network", "sensitive", "persistence"):
        items = r["hits"].get(cat, [])
        w(f"## {CATEGORIES[cat]}")
        if not items:
            w("- None found.")
        else:
            total = r["counts"][cat]
            if total > len(items):
                w(f"_Showing {len(items)} of {total} matching lines; raise --max-hits to see more._")
                w("")
            w("| File:line | Pattern | Text |")
            w("|---|---|---|")
            for rel, i, label, text in items:
                w(f"| `{s(rel, 100)}:{i}` | {label} | `{s(text)}` |")
        w("")

    w("## Check 6 - Web addresses and host names (count, first seen)")
    if r["domains"]:
        for dom, n, first in r["domains"][:40]:
            w(f"- {s(dom)} ({n}) - first at `{s(first, 100)}`")
        if len(r["domains"]) > 40:
            w(f"- ...and {len(r['domains']) - 40} more (use --json for the full list)")
    else:
        w("- None found.")
    w("")
    w("## Check 6 - Raw IP addresses")
    if r["ips"]:
        for ip, label, rel, i in r["ips"][:40]:
            w(f"- {ip} ({label}) at `{s(rel, 100)}:{i}`")
        if len(r["ips"]) > 40:
            w(f"- ...and {len(r['ips']) - 40} more")
    else:
        w("- None found.")
    w("")

    w("## Skipped or unusual (read or account for each)")
    for rel, target, outside in r["symlinks"]:
        flag = " **points outside the project**" if outside else ""
        w(f"- Link `{s(rel)}` -> `{s(target)}`{flag}")
    for rel in r["nested_vcs"]:
        w(f"- `{s(rel)}` - version-control folder inside the project (unusual; can hide git settings). Its files were scanned; never run git there")
    for rel, size in r["binary_other"]:
        w(f"- `{s(rel)}` - binary data, {size:,} bytes")
    for rel, size in r["large"]:
        w(f"- `{s(rel)}` - too large ({size:,} bytes); read the parts that matter by hand")
    for rel in r["special"]:
        w(f"- `{s(rel)}` - special file (not a regular file)")
    for rel, why in r["unreadable"]:
        w(f"- `{s(rel)}` - {why}")
    if not any(r[k] for k in ("symlinks", "nested_vcs", "binary_other", "large", "special", "unreadable")):
        w("- Nothing skipped.")
    w("")
    return "\n".join(out)


def to_json(r) -> str:
    data = dict(r)
    data["hits"] = {k: [dict(file=a, line=b, pattern=c, text=d) for a, b, c, d in v] for k, v in r["hits"].items()}
    data["counts"] = dict(r["counts"])
    data["domains"] = [dict(host=d, count=n, first=f) for d, n, f in r["domains"]]
    data["ips"] = [dict(ip=ip, label=lab, file=f, line=l) for ip, lab, f, l in r["ips"]]
    return json.dumps(data, indent=2, default=list, ensure_ascii=True)


def inside(child: str, parent: str) -> bool:
    try:
        return os.path.commonpath([child, parent]) == parent
    except ValueError:  # different drives on Windows
        return False


def main():
    ap = argparse.ArgumentParser(description="Read-only triage scan of a downloaded project.")
    ap.add_argument("folder", help="the downloaded project folder")
    ap.add_argument("--out", help="write the report to this file instead of printing it")
    ap.add_argument("--json", action="store_true", help="output JSON instead of Markdown")
    ap.add_argument("--max-hits", type=int, default=30, help="matches shown per category (default 30)")
    ap.add_argument("--max-file-mb", type=float, default=2.0, help="skip text files larger than this (default 2 MB)")
    ap.add_argument("--max-files", type=int, default=50000, help="stop after this many files (default 50,000)")
    args = ap.parse_args()
    try:
        sys.stdout.reconfigure(errors="backslashreplace")
    except AttributeError:
        pass

    folder = os.path.realpath(args.folder)
    if not os.path.isdir(folder):
        sys.exit(f"Not a folder: {folder}")
    here = os.path.dirname(os.path.realpath(__file__))
    if inside(here, folder):
        sys.exit("Refusing to run: this script sits inside the folder being scanned. Keep it outside the download.")
    if inside(os.path.realpath(os.getcwd()), folder):
        print("Warning: running from inside the scanned folder. Run from outside it, with python3 -I -B.", file=sys.stderr)

    result = scan(folder, args.max_hits, args.max_file_mb, args.max_files)
    report = to_json(result) if args.json else to_markdown(result)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(report)
        print(f"Report written to {args.out}")
    else:
        print(report)


if __name__ == "__main__":
    main()
