# Contributing

See [`docs/about/contributing.md`](docs/about/contributing.md) for how to report problems and propose changes, and [`STYLE.md`](STYLE.md) for the writing and testing rules.

## Adding material

Chapter numbers are fixed for the life of an edition. They appear in URLs, cross-links, checkpoint names (`25-psets.ifc`), screenshot names (`22-03-….png`) and readers' notes, so renumbering breaks all of them. (The second edition was renumbered twice while still in preview, on 2026-12-06 and 2026-12-09, each time with a redirect for every old URL. Once an edition is published, its numbers don't change.) Add material without renumbering:

### Expanding a chapter: decimal sub-pages

Turn the chapter into a folder and add sub-pages numbered 22.1, 22.2 and so on. Use decimals, not letters: they sort correctly and are the usual convention in technical books.

1. Move `docs/part-4-data/22-property-sets.md` to `docs/part-4-data/22-property-sets/index.md`. Its URL, `/part-4-data/22-property-sets/`, doesn't change, so existing links keep working.
2. Move its images into `22-property-sets/images/`, or fix the image paths to `../images/`.
3. Add sub-pages named `1-<slug>.md`, `2-<slug>.md`, … with titles `# 22.1 <Title>`, `# 22.2 <Title>`.
4. Keep the chapter's `index.md` as the core workflow, and link each sub-page from it.
5. Update `nav` in `mkdocs.yml`:

    ```yaml
    - 22. Property sets and templates:
        - part-4-data/22-property-sets/index.md
        - part-4-data/22-property-sets/1-templates-in-depth.md
    ```

Name screenshots for sub-page 22.1 as `22-1-01-….png`, with a dash in place of the decimal point. Name checkpoints the same way, `22-1-<slug>.ifc`, and only add one if the sub-page changes the reference project.

### A new topic

Put it under the nearest existing chapter as a sub-page. If it really fits no chapter, add an **In depth** section at the end of the part, after its last chapter, with unnumbered pages. Never insert a new chapter number between existing ones.

### Material that doesn't fit v1

Add it to [`V2-CANDIDATES.md`](V2-CANDIDATES.md) under its chapter, and keep v1 tight.

### Renumbering (new editions only)

A new edition is the only time to renumber, as a deliberate restructure. Then:

- Add the [`mkdocs-redirects`](https://github.com/mkdocs/mkdocs-redirects) plugin and map every old page path to its new one, so bookmarks from the previous edition still work.
- Rename checkpoints, screenshots and their references in a single commit, and run `mkdocs build --strict` to catch broken links.
- Record the mapping in `docs/about/edition.md`.
