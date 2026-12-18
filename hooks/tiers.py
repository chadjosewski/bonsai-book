"""Show each chapter's tier (Foundations, Intermediate or Advanced) as a badge under its title.

The tier comes from the page's own `tier:` front matter if it has one, otherwise from the
chapter number in its file name (V2-PLAN.md § 3: chapters 1-42 are Core, 43-77 Intermediate,
78-108 Advanced). Pages without a chapter number (part openers, About, appendices) get no
badge. The badge carries its tier as text, so it reads in print too.

Licence: GPL-3.0-or-later.
"""
import re

TIERS = {
    "core": ("Foundations", "Foundations tier: the essentials, on the KMU project"),
    "intermediate": ("Intermediate", "Intermediate tier: real projects and each building discipline, on the Rheinhafen Quarter"),
    "advanced": ("Advanced", "Advanced tier: practice-wide, automation, specialist domains and process piping"),
}
# A chapter is a file (14-walls.md) or a folder (14-walls/index.md); its sub-chapters
# (14-walls/1-wall-connections.md) take the chapter's tier.
CHAPTER = re.compile(r"^part-[0-9]+-[^/]+/([0-9]{2,3})-[^/]+(?:\.md|/index\.md|/[0-9]+-[^/]+\.md)$")


def tier_by_number(number):
    return "core" if number <= 42 else "intermediate" if number <= 77 else "advanced"


def tier_of(page):
    match = CHAPTER.match(page.file.src_uri)
    tier = page.meta.get("tier") or (tier_by_number(int(match.group(1))) if match else None)
    if tier and tier not in TIERS:
        raise ValueError(f"{page.file.src_uri}: unknown tier {tier!r}; use one of {', '.join(TIERS)}")
    return tier


def on_page_markdown(markdown, page, config, files):
    tier = tier_of(page)
    if not tier:
        return markdown
    label, title = TIERS[tier]
    badge = f'<p class="tier-badge tier-{tier}" title="{title}"><span>{label}</span></p>'
    # Directly under the page's H1.
    return re.sub(r"^(# .+)$", lambda m: f"{m.group(1)}\n\n{badge}\n", markdown, count=1, flags=re.M)
