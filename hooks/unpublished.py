"""Links to chapters that aren't published yet become plain text.

The public site carries the tiers that are published; a page in it can still link to a chapter of
a later tier. Such a link would fail a --strict build, and a reader can't follow it anyway, so
the link's text stays and the link goes. Only links to pages that aren't in the build are
touched; every other link is left for MkDocs to check as usual.

Licence: GPL-3.0-or-later.
"""
import posixpath
import re

LINK = re.compile(r"(?<!!)\[([^\]\n]+)\]\(([^)\s]+?\.md)(#[^)\s]*)?\)")


def on_page_markdown(markdown, page, config, files):
    known = {f.src_uri for f in files}
    base = posixpath.dirname(page.file.src_uri)

    def replace(match):
        text, target = match.group(1), match.group(2)
        if "://" in target or target.startswith("/"):
            return match.group(0)
        path = posixpath.normpath(posixpath.join(base, target))
        return match.group(0) if path in known else text

    return LINK.sub(replace, markdown)
