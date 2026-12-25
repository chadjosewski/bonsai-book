# Bonsai for Blender: In Practice

A practical, openly licensed book on native IFC authoring with [Bonsai](https://bonsaibim.org) for [Blender](https://www.blender.org), by Chad Josewski. It runs from your first opened model to drawings, coordination, costs, scripting, rendering and digital twins.

### [Read the book online →](https://bonsai-book.cjosewski.workers.dev)

[![The market hall of the Rheinhafen Quarter, one of the book's three projects, rendered from its IFC model](docs/part-17-detailing-for-visualisation/images/109-04-market-hall-final.jpg)](https://bonsai-book.cjosewski.workers.dev/v1-5-part-18/146/)

*The Rheinhafen Quarter's market hall, rendered in Blender from the book's IFC model. [Chapter 146](https://bonsai-book.cjosewski.workers.dev/v1-5-part-18/146/) shows how. The project is fictional.*

**Version 1.5.0**, December 2026, for Bonsai 0.9.0post1 on Blender 5.1 or 5.2. See [what changed](https://bonsai-book.cjosewski.workers.dev/about/changelog/) and [what has been tested](https://bonsai-book.cjosewski.workers.dev/about/edition/).

## The four volumes

| Volume | Chapters | What it covers |
| --- | --- | --- |
| **1 · Foundations** | 1–51 | The essentials, on the KMU office: a small mixed-use building, from its first IFC file to a checked issue |
| **2 · Intermediate** | 52–115 | The Rheinhafen Quarter: two buildings and a market hall in six models, with structure, services, drawings, costs and coordination |
| **3 · Advanced** | 116–165 | Survey and GIS, the Moorbrück gas plant, IfcOpenShell and add-ons, rendering, digital twins and running BIM in a practice |
| **4 · Drawing atlas** | by sheet | The Quarter's and the plant's drawing sets, with six teaching plates |

New here? Start with [how to read this book](https://bonsai-book.cjosewski.workers.dev/about/how-to-read/) or the [contents](https://bonsai-book.cjosewski.workers.dev/contents/). If you have an earlier printing, [look up its chapter numbers](https://bonsai-book.cjosewski.workers.dev/about/previous-numbers/).

## Example files

- **All three projects** are in [bonsai-book-development](https://github.com/chadjosewski/bonsai-book-development): models, drawings, schedules and scripts, with a manifest of checksums.
- **Chapter packages** are in that repository's [`v2-preview` release](https://github.com/chadjosewski/bonsai-book-development/releases/tag/v2-preview).
- **The rendering kit** for Chapters 146–151 is [`chapter-109-kit.zip`](https://github.com/chadjosewski/bonsai-book/releases/download/v1.5.0/chapter-109-kit.zip) (75 MB).

## What's in this repository

| Path | Contents |
| --- | --- |
| `docs/` | The book's pages. The current chapters are in `docs/v1-5-part-*`. The `docs/part-*` pages keep earlier addresses working and hold most of the images |
| `docs/v1/` | The first edition, built and frozen |
| `snippets/` | Text shared between pages |
| `project/` | The KMU office's models and reference files |
| [Release downloads](https://github.com/chadjosewski/bonsai-book/releases/tag/v1.5.0) | The rendering kit for Chapters 146–151 |
| `hooks/`, `overrides/`, `mkdocs.yml` | The site's build |

To preview the site locally with Python 3.14:

```sh
pip install -r requirements.txt
mkdocs serve
```

Then open <http://127.0.0.1:8000>. `mkdocs build --strict` must pass before a change is merged. Cloudflare publishes `main` on every push.

## Corrections and contributions

[Open an issue](https://github.com/chadjosewski/bonsai-book/issues/new) with the page, the step and your Bonsai and Blender versions. For small fixes, use the pencil icon on any page. [Contributing](https://bonsai-book.cjosewski.workers.dev/about/contributing/) and the [style guide](STYLE.md) have the details.

## First edition

*Bonsai BIM: The Living Book* stays online as it was published, at <https://bonsai-book.cjosewski.workers.dev/v1/>. Its sources are at the tag [`v1-final`](https://github.com/chadjosewski/bonsai-book/tree/v1-final).

## Licence

- **Text, images and reference models:** [CC BY-NC-SA 4.0](LICENSE.md). Printed copies and the PDF edition are sold by the author.
- **Code samples and scripts:** [GPL-3.0-or-later](LICENSE-CODE).
- **First edition**, under `/v1/`: CC BY-SA 4.0.

Not affiliated with the IfcOpenShell project, OSArch, buildingSMART or the Blender Foundation.
