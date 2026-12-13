# Bonsai BIM: The Living Book

A comprehensive, versioned, openly licensed book on native IFC authoring with [Bonsai](https://bonsaibim.org/) for [Blender](https://www.blender.org/).

- **Edition:** first, in progress. Written for Bonsai 0.9.0post1 on Blender 5.2.
- **Status:** all eight parts written and tested, first draft. See [`docs/about/edition.md`](docs/about/edition.md).
- **Licence:** text CC BY-SA 4.0 ([`LICENSE.md`](LICENSE.md)); code samples and scripts GPL-3.0-or-later ([`LICENSE-CODE`](LICENSE-CODE)). The Reference's generated lists (`snippets/reference/`, shown folded on the Reference pages) and its operator index (`docs/reference/operator-index.md`) quote Bonsai's labels and tooltips, so they're GPL-3.0-or-later; the Reference pages' own text and screenshots are CC BY-SA 4.0.

## Layout

| Path | Contents |
| --- | --- |
| `docs/` | The book, one Markdown file per chapter |
| `snippets/` | Shared fragments included in chapters (the "Tested on" banner, the "Planned" notice) |
| `project/` | Reference-project checkpoint IFC files, one per chapter that changes the model |
| `scripts/` | The book's tools: checkpoint tests, screenshot placeholders and capture helpers (see Chapter 47) |
| `STYLE.md` | Writing and testing rules for every chapter |
| `mkdocs.yml` | Site configuration and table of contents |
| `wrangler.jsonc` | Cloudflare Worker that serves the built site |

## Preview locally

Requires Python 3.14.

```sh
pip install -r requirements.txt
mkdocs serve
```

Open <http://127.0.0.1:8000>. `mkdocs build --strict` must pass before merging. It fails on broken links and missing snippets.

## Deployment

The site is a static-assets Cloudflare Worker, set up the same way as the author's portfolio. Workers Builds is connected to this repository and deploys `main` on every push:

| Setting | Value |
| --- | --- |
| Worker name | `bonsai-book` |
| Build command | `pip install -r requirements.txt && mkdocs build --strict` |
| Deploy command | `npx wrangler deploy` |
| Asset directory | `./site` |
| Python | 3.14.8, from `.python-version`. Pin the exact version preinstalled in the Workers Builds image; any other version is compiled from source and adds about 3 minutes |

## Contributing

See [`docs/about/contributing.md`](docs/about/contributing.md) and [`STYLE.md`](STYLE.md).

Not affiliated with the IfcOpenShell project, OSArch, buildingSMART or the Blender Foundation.
