# Getting the code safely

The goal is to have the exact files Andrew would install sitting on disk as plain data, without any of them running. Installers, build tools, editors and agent sessions can all run code from a project, so they are the wrong tools here.

Contents
1. Workspace rules
2. Source repository
3. Published packages and other install files
4. Unpacking archives safely
5. Copies from a person or an attachment
6. Level B: reading single files

---

## 1. Workspace rules

1. Make a new, empty folder for each download, for example `audit/<tool>-<version>/src` and `audit/<tool>-<version>/pkg`. Keep your own scripts and notes in a different folder.
2. Run Python against a download with `python3 -I -B` and pass the download path as an argument. Never run an interpreter or build tool from inside the download folder: interpreters load code from the current folder, so a planted `json.py` would run the moment anything imports `json`.
3. Inside a download, use only read-only commands (`ls`, `find`, `grep`, `head`, `wc`, `file`, `sha256sum`) and only by path.
4. Never open a download in an editor, Claude Code or another agent session: they load project files such as `CLAUDE.md`, `.claude/settings.json` hooks, `.mcp.json`, `.vscode/tasks.json` and `.devcontainer`.
5. Run git only in clones you made yourself, at the clone's top folder. A folder from a ZIP or tarball can carry a `.git/config` that runs commands on any git call.

## 2. Source repository

```bash
git clone --depth 1 --no-recurse-submodules --branch <tag> <url> audit/<tool>-<version>/src
git -C audit/<tool>-<version>/src log -1 --format='%H %ad'   # record the exact commit
```

- Cloning does not run project code. Do not initialise submodules; list `.gitmodules` and treat each one as a dependency to assess.
- For history (check 1): `git clone --filter=blob:none --no-checkout <url> audit/<tool>/history`, then `git -C audit/<tool>/history log` for recent authors and dates.
- No tag given: use the latest release tag, not the default branch.
- Git unavailable: download `https://codeload.github.com/<owner>/<repo>/tar.gz/<tag>` and unpack as in section 4.

## 3. Published packages and other install files

This is what actually installs, so checks 2 and 7 must be done here. Download the file, then unpack it as in section 4.

| Type | Get the file | Avoid |
|---|---|---|
| npm | Read `https://registry.npmjs.org/<pkg>/<ver>` for `dist.tarball` and `dist.integrity`; `curl -sSLo pkg.tgz <tarball>`; check integrity with `openssl dgst -sha512 -binary pkg.tgz \| base64` against the part after `sha512-` | `npm install`, `npx`, `npm pack` |
| PyPI | Read `https://pypi.org/pypi/<pkg>/<ver>/json`, pick the wheel (`.whl`) or source (`.tar.gz`) URL, download with `curl`, compare its SHA-256 with the `digests` value | `pip install`, `pip download` of a source package (runs `setup.py`) |
| Docker image | Read the Dockerfile and registry page; `skopeo inspect docker://<image>:<tag>`; for layers, `skopeo copy` or `crane export` into the audit folder | `docker run`; pulling then running |
| Chrome extension | `https://clients2.google.com/service/update2/crx?response=redirect&prodversion=130.0&acceptformat=crx2,crx3&x=id%3D<extension-id>%26uc` downloads the `.crx` (a ZIP with a header) | Installing to "see what it does" |
| Firefox extension | The `.xpi` link on the add-on's page (a ZIP) | Installing it |
| VS Code extension | Open VSX: `https://open-vsx.org/api/<publisher>/<name>/<version>/file/<publisher>.<name>-<version>.vsix`; Marketplace: `https://marketplace.visualstudio.com/_apis/public/gallery/publishers/<publisher>/vsextensions/<name>/<version>/vspackage` (a ZIP) | Installing it |
| Claude skill or plugin | The folder, `.skill` or `.zip` file; read every file, not just `SKILL.md` | Adding it to Claude first |
| Desktop installer (`.exe`, `.dmg`, `.pkg`, `.msi`) | Record its SHA-256 and compare with the published checksum; its contents cannot be meaningfully reviewed as code | Running it |

## 4. Unpacking archives safely

The session may run with full rights, so a booby-trapped archive could write anywhere.

- **Tarballs:** list first with `tar -tzvf file.tgz` and stop if any entry has `..`, starts with `/`, or is a link pointing outside. Then `tar -xzf file.tgz -C <folder> --no-same-owner --no-same-permissions`.
- **ZIP-style files** (`.zip`, `.whl`, `.vsix`, `.xpi`, `.crx`, `.skill`): use Python's `zipfile`, which strips `..` and does not create links. Check the total unpacked size first (`sum(i.file_size for i in z.infolist())`) and stop if it is far larger than the download (a zip bomb). A `.crx` has a header before the ZIP data; `zipfile` usually reads it anyway.
- **Nested archives** the scanner reports: unpack each into its own new folder the same way and scan it.

## 5. Copies from a person or an attachment

- Copy the attachment into a new empty folder and unpack it as in section 4.
- Check whether the same name and version exist on the official registry or releases page, and compare files where they do. If the name is missing, the version is missing, or the files differ, the origin is unknown (at least Medium under check 1).
- With no published counterpart, the attachment itself is what would install, so checks 2 and 7 are done on it. Any dependencies it would pull at install time are unreviewed; say so under check 4.

## 6. Level B: reading single files

Read verbatim file text, not a page summary. A web-reading tool that summarises pages can be steered by injected text, so use raw URLs that return the file itself.

- Source: `https://raw.githubusercontent.com/<owner>/<repo>/<tag>/<path>`
- Published npm files: `https://unpkg.com/<pkg>@<ver>/<path>` or `https://cdn.jsdelivr.net/npm/<pkg>@<ver>/<path>` (add `/` after the version to list files)
- Published PyPI files: `https://inspector.pypi.io/project/<pkg>/<ver>/`

Start with the files that decide checks 1, 2 and 7: the package manifest, install scripts, the main entry file, any MCP, extension or skill manifest, and every file in a skill folder. List exactly which files you read.
