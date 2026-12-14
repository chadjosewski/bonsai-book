"""Build-time checks and fixes for links to the repository's files, the version banners and the
errata count.

1. Links to the reference files. Chapters link to files in the repository as
   https://github.com/cjosewski/bonsai-book/(raw|blob|tree)/main/project/... Each link is checked
   against the repository: a file or folder that doesn't exist is a warning, which fails a
   --strict build. Then, when the commit being built is known, links into project/ are pinned to
   it, so a page always fetches the files of the same commit, never newer ones. Other links to
   main (the README, scripts, the issue tracker) are editorial and stay on main.
   The commit comes from WORKERS_CI_COMMIT_SHA (Cloudflare Workers Builds), or from
   `git rev-parse HEAD`; set BOOK_PIN_ASSETS=0 to leave every link on main, or extra.asset_links: false
   in mkdocs.yml to skip both the check and the pinning.
2. Version banners. Every literal "**Tested on** Bonsai X · Blender Y" line must name the versions
   in extra.edition. Each page keeps its own "checked" date: bumping the release doesn't claim
   a new test.
3. {{ errata_count }} in a page becomes the number of entries in the upstream errata appendix.

Licence: GPL-3.0-or-later.
"""
import logging
import os
import pathlib
import re
import subprocess
import urllib.parse

log = logging.getLogger("mkdocs.hooks.assets")

ROOT = pathlib.Path(__file__).resolve().parents[1]
LINK = re.compile(r"https://github\.com/cjosewski/bonsai-book/(raw|blob|tree)/main/([^)\s\"'#?]+)")
BANNER = re.compile(r"\*\*Tested on\*\* Bonsai (\S+) · Blender (\S+) ·")
_commit = None


def _pinned_commit():
    global _commit
    if _commit is None:
        _commit = ""
        if os.environ.get("BOOK_PIN_ASSETS", "1") != "0":
            sha = os.environ.get("WORKERS_CI_COMMIT_SHA", "")
            if not sha:
                try:
                    sha = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True,
                                         text=True, check=True).stdout.strip()
                except (OSError, subprocess.CalledProcessError):
                    sha = ""
            if re.fullmatch(r"[0-9a-f]{40}", sha):
                _commit = sha
    return _commit


def _errata_count():
    text = (ROOT / "docs" / "appendices" / "upstream-errata.md").read_text(encoding="utf-8")
    return len(set(re.findall(r"^\| (E-\d+) \|", text, flags=re.M)))


def on_config(config):
    # The shared banner snippet is inserted after on_page_markdown, so check it here.
    edition = config.extra.get("edition", {})
    snippet = (ROOT / "snippets" / "tested-on.md").read_text(encoding="utf-8")
    for bonsai, blender in BANNER.findall(snippet):
        if (bonsai, blender) != (edition.get("bonsai"), edition.get("blender")):
            log.warning("snippets/tested-on.md: banner says Bonsai %s · Blender %s, extra.edition says Bonsai %s · Blender %s",
                        bonsai, blender, edition.get("bonsai"), edition.get("blender"))
    return config


def on_page_markdown(markdown, page, config, files):
    edition = config.extra.get("edition", {})
    for bonsai, blender in BANNER.findall(markdown):
        if (bonsai, blender) != (edition.get("bonsai"), edition.get("blender")):
            log.warning("%s: banner says Bonsai %s · Blender %s, extra.edition says Bonsai %s · Blender %s",
                        page.file.src_uri, bonsai, blender, edition.get("bonsai"), edition.get("blender"))

    if "{{ errata_count }}" in markdown:
        markdown = markdown.replace("{{ errata_count }}", str(_errata_count()))

    if not config.extra.get("asset_links", True):   # extra.asset_links: false turns 1. off
        return markdown
    commit = _pinned_commit()

    def replace(match):
        kind, path = match.groups()
        if path.startswith("project/") and not (ROOT / urllib.parse.unquote(path)).exists():
            log.warning("%s: links to %s, which isn't in the repository", page.file.src_uri, path)
        if commit and path.startswith("project/"):
            return f"https://github.com/cjosewski/bonsai-book/{kind}/{commit}/{path}"
        return match.group(0)

    return LINK.sub(replace, markdown)
