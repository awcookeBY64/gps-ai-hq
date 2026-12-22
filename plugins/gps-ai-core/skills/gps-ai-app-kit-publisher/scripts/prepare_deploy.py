#!/usr/bin/env python3
"""Build and check a drag-and-drop deploy zip for the GPS-AI Apps hub.

gps-ai-app-kit-publisher, reference 03, step 4.4. A Netlify drag-and-drop deploy
replaces the whole site, so this script starts from a snapshot of the live site,
adds the change, and refuses to build if anything live would be dropped or broken.

Usage:
  python3 prepare_deploy.py --snapshot GPS-AI-Apps-live-2026-12-15.zip \
      --add ./sharing-check-page:sharing-check \
      --replace ./index.html:index.html \
      --netlify-toml ./netlify.toml \
      --out GPS-AI-Apps-site-2026-12-15-sharing-check.zip

  --snapshot  zip or folder of the live site (from scripts/site-snapshot.js)
  --add       FOLDER:PREFIX - copy a folder's files in under PREFIX/ (repeatable)
  --replace   FILE:PATH - put one file at PATH, replacing the snapshot's copy (repeatable)
  --remove    PATH - take a live file out on purpose (repeatable; reported)
  --netlify-toml  the current netlify.toml (text from claude/APPS-HUB-SITE.md)
  --out       the zip to write (only written when there are no failures)
  --check-only    check without writing

Exit code 0 = built (warnings may remain), 1 = failures, nothing written.
"""
import argparse
import posixpath
import re
import sys
import zipfile
from pathlib import Path
from urllib.parse import urlsplit, unquote

SITE_HOST = "apps.gps-ai.com.au"
LINK_RE = re.compile(r"""\b(?:href|src)\s*=\s*["']([^"']+)["']""", re.I)
SRCSET_RE = re.compile(r"""\bsrcset\s*=\s*["']([^"']+)["']""", re.I)
OG_IMAGE_RE = re.compile(r"""<meta[^>]+property\s*=\s*["']og:image["'][^>]*content\s*=\s*["']([^"']+)["']""", re.I)
CSS_URL_RE = re.compile(r"""url\(\s*["']?([^"')]+)["']?\s*\)""", re.I)


def load_tree(src):
    files = {}
    p = Path(src)
    if p.is_dir():
        for f in sorted(p.rglob("*")):
            if f.is_file():
                files[f.relative_to(p).as_posix()] = f.read_bytes()
    else:
        with zipfile.ZipFile(p) as z:
            for info in z.infolist():
                if not info.is_dir():
                    files[info.filename.lstrip("/")] = z.read(info)
    return files


def path_for(url_path):
    p = unquote(url_path.split("#")[0].split("?")[0])
    if p.endswith("/") or p == "":
        p += "index.html"
    return p.lstrip("/")


def internal_targets(html, page_path):
    page_url_dir = "/" + posixpath.dirname(page_path)
    if not page_url_dir.endswith("/"):
        page_url_dir += "/"
    raw = LINK_RE.findall(html) + OG_IMAGE_RE.findall(html) + CSS_URL_RE.findall(html)
    for s in SRCSET_RE.findall(html):
        raw += [part.strip().split()[0] for part in s.split(",") if part.strip()]
    out = set()
    for link in raw:
        if re.match(r"^(mailto:|tel:|javascript:|data:|#)", link, re.I):
            continue
        parts = urlsplit(link)
        if parts.scheme in ("http", "https"):
            if parts.netloc != SITE_HOST:
                continue
            target = parts.path or "/"
        elif parts.scheme or parts.netloc:
            continue
        else:
            target = posixpath.normpath(posixpath.join(page_url_dir, parts.path)) if not parts.path.startswith("/") else parts.path
            if parts.path.endswith("/") and not target.endswith("/"):
                target += "/"
            if not parts.path:
                continue
        out.add(path_for(target))
    return out


def check_page(path, html, warnings, failures):
    if re.search(r"claude\.ai/(artifact|public/artifacts)|claude\.site", html, re.I):
        failures.append(f"{path}: contains a claude.ai artifact link (never on a public page)")
    is_home = path == "index.html"
    needs = {
        "canonical tag": r"""<link[^>]+rel\s*=\s*["']canonical["']""",
        "og:image tag": r"""property\s*=\s*["']og:image["']""",
        "GA4 tag": r"G-[A-Z0-9]{6,}",
        "Clarity tag": r"clarity",
        "booking link with utm_campaign": r"calendly\.com/[^\"']*utm_campaign=",
        "privacy link": r"gps-ai\.com\.au/privacy",
        "newsletter line": r"newsletter",
    }
    if not is_home:
        needs["title ending '| GPS-AI Apps'"] = r"<title>[^<]*\|\s*GPS-AI Apps\s*</title>"
        needs["prompt version beside the prompt"] = r"[Pp]rompt version"
    for label, pattern in needs.items():
        if not re.search(pattern, html, re.I):
            warnings.append(f"{path}: no {label}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--snapshot", required=True)
    ap.add_argument("--add", action="append", default=[])
    ap.add_argument("--replace", action="append", default=[])
    ap.add_argument("--remove", action="append", default=[])
    ap.add_argument("--netlify-toml")
    ap.add_argument("--out")
    ap.add_argument("--check-only", action="store_true")
    a = ap.parse_args()

    failures, warnings, notes = [], [], []
    live = load_tree(a.snapshot)
    site = dict(live)
    site.pop("netlify.toml", None)

    for spec in a.add:
        folder, _, prefix = spec.rpartition(":")
        if not folder:
            failures.append(f"--add {spec}: use FOLDER:PREFIX")
            continue
        added = load_tree(folder)
        for rel, data in added.items():
            dest = f"{prefix.strip('/')}/{rel}" if prefix.strip("/") else rel
            if dest in live:
                notes.append(f"changed: {dest}")
            else:
                notes.append(f"new: {dest}")
            site[dest] = data
    for spec in a.replace:
        src, _, dest = spec.rpartition(":")
        if not src:
            failures.append(f"--replace {spec}: use FILE:PATH")
            continue
        site[dest.lstrip("/")] = Path(src).read_bytes()
        notes.append(("changed: " if dest.lstrip("/") in live else "new: ") + dest.lstrip("/"))
    for rm in a.remove:
        if site.pop(rm.lstrip("/"), None) is not None:
            notes.append(f"REMOVED on purpose: {rm}")
        else:
            warnings.append(f"--remove {rm}: not in the site")

    if a.netlify_toml:
        toml = Path(a.netlify_toml).read_text()
        if "[[headers]]" not in toml:
            failures.append("netlify.toml has no [[headers]] rules: is it the right file?")
        site["netlify.toml"] = toml.encode()
    else:
        failures.append("no --netlify-toml: a deploy without it drops the site's security headers")

    removed_on_purpose = {r.lstrip("/") for r in a.remove}
    for f in live:
        if f != "netlify.toml" and f not in site and f not in removed_on_purpose:
            failures.append(f"live file would be dropped: {f}")

    if "index.html" not in site:
        failures.append("no home page index.html")
    for path, data in sorted(site.items()):
        if not path.endswith((".html", ".htm")):
            continue
        html = data.decode("utf-8", "replace")
        check_page(path, html, warnings, failures)
        for target in sorted(internal_targets(html, path)):
            if target not in site:
                failures.append(f"{path}: links to a missing file: {target}")

    print(f"Files in deploy: {len(site)} (live snapshot had {len(live)})")
    for path in sorted(site):
        print(f"  {path}")
    for n in notes:
        print(f"NOTE  {n}")
    for w in warnings:
        print(f"WARN  {w}")
    for f in failures:
        print(f"FAIL  {f}")

    if failures:
        print(f"\n{len(failures)} failure(s): nothing written.")
        return 1
    if a.check_only or not a.out:
        print("\nChecks passed (no zip written).")
        return 0
    with zipfile.ZipFile(a.out, "w", zipfile.ZIP_DEFLATED) as z:
        for path in sorted(site):
            z.writestr(path, site[path])
    print(f"\nWrote {a.out} ({len(site)} files, {len(warnings)} warning(s)).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
