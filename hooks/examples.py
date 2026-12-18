"""Point the chapters' checkpoint links at the example-files release.

v1's chapters link each checkpoint as a raw file in the old repository
(https://github.com/cjosewski/bonsai-book/raw/main/project/29-drawings.ifc). When
extra.examples.base_url is set, those links go to the same file in the release of
chadjosewski/bonsai-book-v2-examples instead, for every checkpoint listed in
project/examples/*.yml. With base_url empty, pages are left as they are.

Licence: GPL-3.0-or-later.
"""
import pathlib
import re

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = re.compile(r"https://github\.com/cjosewski/bonsai-book/raw/main/project/([0-9]{2}-[a-z0-9-]+\.ifc)")
_checkpoints = None


def _published():
    global _checkpoints
    if _checkpoints is None:
        _checkpoints = set()
        for manifest in sorted((ROOT / "project" / "examples").glob("*.yml")):
            for chapter in yaml.safe_load(manifest.read_text(encoding="utf-8"))["chapters"].values():
                if chapter.get("checkpoint"):
                    _checkpoints.add(f"{chapter['checkpoint']}.ifc")
    return _checkpoints


def on_page_markdown(markdown, page, config, files):
    base = (config.extra.get("examples") or {}).get("base_url", "").rstrip("/")
    if not base:
        return markdown
    published = _published()
    return RAW.sub(lambda m: f"{base}/{m.group(1)}" if m.group(1) in published else m.group(0), markdown)
