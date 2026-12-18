"""Fill the Contents page with every chapter in order, linked, from the nav.

docs/contents.md holds the marker <!-- contents --> where the table goes. The table is built
at build time from mkdocs.yml's nav and each chapter's own H1, so it can't drift from the book:
one collapsible section per part, headed with its tier and chapter numbers, holding a row per
chapter in reading order. The print PDF has its own
contents page and leaves this one out.

Licence: GPL-3.0-or-later.
"""
import pathlib
import posixpath
import re

from tiers import TIERS, tier_by_number

MARKER = "<!-- contents -->"
H1 = re.compile(r"^# (.+)$", re.M)
CHAPTER = re.compile(r"^([0-9]+)\. (.+)$")


def _title(docs_dir, path):
    text = (pathlib.Path(docs_dir) / path).read_text(encoding="utf-8")
    match = H1.search(text)
    return match.group(1).strip() if match else path


def _part_sections(nav):
    """Yield (name, items) for every nav section, however deeply nested: the Parts sit under
    their tier's tab (Foundations, Intermediate, Advanced), the Appendices at the top level."""
    for section in nav:
        if not isinstance(section, dict):
            continue
        (name, items), = section.items()
        if not isinstance(items, list):
            continue
        yield name, items
        yield from _part_sections(items)


def _rows(nav, docs_dir):
    rows, appendices, reference = [], [], []
    for name, items in _part_sections(nav):
        pages = [i if isinstance(i, str) else next(iter(i.values())) for i in items]
        pages = [p for p in pages if isinstance(p, str)]
        if name == "Appendices":
            appendices = [(p, _title(docs_dir, p)) for p in pages if not p.endswith("index.md")]
            continue
        if name == "Reference":
            reference = [(p, _title(docs_dir, p)) for p in pages]
            continue
        part_page = next((p for p in pages if p.endswith("index.md") and p.startswith("part-")), None)
        if not part_page:
            continue
        part = _title(docs_dir, part_page).replace("Part ", "", 1)
        for page in pages:
            match = CHAPTER.match(_title(docs_dir, page))
            if match:
                rows.append((int(match.group(1)), match.group(2), page, part, part_page))
    return rows, appendices, reference


def on_page_markdown(markdown, page, config, files):
    if MARKER not in markdown:
        return markdown
    here = posixpath.dirname(page.file.src_uri)
    rel = lambda target: posixpath.relpath(target, here or ".")
    rows, appendices, reference = _rows(config["nav"], config["docs_dir"])

    # One collapsible section per part (pymdownx.details), in reading order, each with its
    # chapters as a table. The heading carries the tier and the chapter range.
    parts = {}
    for number, title, path, part, part_page in sorted(rows):
        parts.setdefault((part, part_page), []).append((number, title, path))
    sections = []
    for (part, part_page), chapters in parts.items():
        tier = TIERS[tier_by_number(chapters[0][0])][0]
        numbers = [number for number, _, _ in chapters]
        if len(numbers) == 1:
            span = f"chapter {numbers[0]}"
        elif numbers == list(range(numbers[0], numbers[-1] + 1)):
            span = f"chapters {numbers[0]}–{numbers[-1]}"
        else:   # a part still being written: list the chapters it has so far
            span = "chapters " + ", ".join(map(str, numbers))
        lines = [f'??? abstract "{part} · {tier} · {span}"',
                 f"    [About this part]({rel(part_page)})",
                 "",
                 "    | Chapter | Title |",
                 "    | ---: | --- |"]
        lines += [f"    | {number} | [{title}]({rel(path)}) |" for number, title, path in chapters]
        sections.append("\n".join(lines))
    if reference:
        sections.append('??? abstract "Reference"\n' + "\n".join(f"    - [{t}]({rel(p)})" for p, t in reference))
    if appendices:
        sections.append('??? abstract "Appendices"\n' + "\n".join(f"    - [{t}]({rel(p)})" for p, t in appendices))
    return markdown.replace(MARKER, "\n\n".join(sections))
