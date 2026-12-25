---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [137 · Packaging a Blender extension that uses Bonsai](../v1-5-part-17/137.md).

# 87. Packaging a Blender extension that depends on Bonsai

--8<-- "tested-on.md"

The corner curtain wall tool works, but only for someone who can put its folder on Blender's Python path and run `register()` from the Text Editor ([Chapter 86](86-operators-panels-properties.md)). Everyone else in the office needs it the way they got Bonsai: a file they install from Blender's preferences, which turns itself on when Blender starts and can be updated or removed. In Blender that's an **extension**. This chapter packages the tool as one, pins it to the Bonsai release it was tested with, and publishes it so the office can install and update it from inside Blender. By the end you'll have `corner_curtain_wall-1.0.0.zip`, installed and working in a Blender that's never seen its source.

## Concepts

### Extensions

Since Blender 4.2, add-ons are distributed as **extensions**: a zip file with a `blender_manifest.toml` at its root saying what the extension is, which Blender it needs and under what licence. Blender installs it into a **repository**, a folder in the user's profile, and imports it as `bl_ext.<repository>.<id>`. Bonsai itself is installed this way, which is how its `bonsai` module is there for the tool to import.

| What | Where |
| --- | --- |
| The source | `project/tools/corner_curtain_wall/` |
| The package | `corner_curtain_wall-1.0.0.zip`, built from it |
| Installed, from disk | `<profile>/extensions/user_default/corner_curtain_wall/` |
| Its module name in Blender | `bl_ext.user_default.corner_curtain_wall` |

### Depending on another extension

A manifest can say which Blender an extension needs, and which Python wheels it bundles. It can't say "needs Bonsai 0.9". Extensions that depend on each other have to check for themselves, when they're turned on. That matters more for a Bonsai tool than for most add-ons. Bonsai's internal tools, such as `tool.Ifc`, `tool.Root` and the importer this tool uses to load objects, aren't a public API with promises about the next release. A tool tested on 0.9 may break on 0.10 in ways that only show when someone presses the button. Better to refuse to turn on, with a clear message, than to fail half-way through building 93 parts.

## The manifest

```toml
schema_version = "1.0.0"

id = "corner_curtain_wall"
version = "1.0.0"
name = "Corner Curtain Wall"
tagline = "Curtain walls that turn their corners in glass, for Bonsai"
maintainer = "KMU Architekten <coordination@kmu-architekten.example>"
type = "add-on"
website = "https://github.com/chadjosewski/bonsai-book-development/tree/main/project/tools/corner_curtain_wall"
tags = ["Object", "Modeling"]

blender_version_min = "5.2.0"
license = ["SPDX:GPL-3.0-or-later"]

[build]
paths_exclude_pattern = ["__pycache__/", "/tests/", ".*", "*.zip"]
```

- **`id`** is the module name and must be a valid Python identifier. It's what `bl_ext.user_default.corner_curtain_wall` ends with.
- **`version`** follows semantic versioning: the third number for fixes, the second for new features, the first for changes that break something.
- **`blender_version_min`** is the oldest Blender the extension is tested on, 5.2: that's this book's test. Bonsai 0.9.0post1 itself runs on Blender 5.1 or 5.2 ([Chapter 2](../part-1-foundations/02-installation.md)), so an office still on 5.1 would need the extension tested there, and its minimum lowered, before it could install it.
- **`license`** has to be GPL-compatible: the tool imports Bonsai and IfcOpenShell's API, both GPL or LGPL, and Blender's own extensions platform asks for GPL-compatible add-ons.
- **`paths_exclude_pattern`** keeps the tests, caches and hidden files out of the package. The tests are for the people who change the tool, not those who use it.

The extension asks for no **permissions**. It doesn't use the network, run other programs or read files outside Blender, so there's nothing to declare. If it did, it would have to say so here, and Blender shows the user what it asks for before they install.

## Pinning to Bonsai

The check goes at the top of `register`:

*Blender Python · extension initializer · check the loaded version before registering*

```python
BONSAI = (0, 9)         # the major and minor release this was tested with
_classes = []


def bonsai_version():
    """Bonsai's (major, minor), or None if it isn't installed and enabled."""
    try:
        import bonsai
        return int(bonsai.bbim_semver["major"]), int(bonsai.bbim_semver["minor"])
    except (ImportError, AttributeError, KeyError, TypeError):
        return None


def register():
    import bpy

    found = bonsai_version()
    if found is None:
        raise RuntimeError("Corner Curtain Wall needs Bonsai: install and enable it first")
    if found != BONSAI:
        raise RuntimeError(f"Corner Curtain Wall is tested with Bonsai {BONSAI[0]}.{BONSAI[1]}.x, "
                           f"not {found[0]}.{found[1]}: install a matching release of this extension")
    from . import operator, prop, ui
    ...
```

Blender turns extensions on in its own order, not in dependency order. `import bonsai` works anyway, because importing a module doesn't need it registered, and `bonsai.bbim_semver` is filled in as Bonsai's module is imported: it's what Bonsai's own debug information reports. Comparing only the major and minor numbers accepts 0.9.1 and refuses 0.10.0. If a new Bonsai release comes out, run the tests against it, and if they pass, release a new version of the extension with the new pin.

The refusal is tested like everything else, outside Blender, with stand-ins for `bpy` and `bonsai` ([`tests/test_register.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/corner_curtain_wall/tests/test_register.py)):

*External Python · pytest · stand-in version checks only*

```python
def test_refuses_another_minor_release(fake_blender):
    fake_blender(0, 8)
    with pytest.raises(RuntimeError, match="tested with Bonsai 0.9.x, not 0.8"):
        corner_curtain_wall.register()
```

## Validate, build and install

Blender's own command line does all three. Run it with the Blender you test on, from the folder above the source:

*Terminal · project/tools · Blender extension CLI, isolated profile and dist folder*

```text
blender --command extension validate corner_curtain_wall
blender --command extension build --source-dir corner_curtain_wall --output-dir dist
blender --command extension install-file -r user_default -e dist/corner_curtain_wall-1.0.0.zip
```

On Windows, `blender` is the full path to `blender.exe`. On the tested Blender:

```text
Success parsing TOML in "corner_curtain_wall"
building: corner_curtain_wall-1.0.0.zip
complete
created: "dist\corner_curtain_wall-1.0.0.zip", 8236
STATUS Installed "corner_curtain_wall"
```

The zip holds six files: the manifest, `__init__.py`, `core.py`, `operators.py`, `prop.py` and `ui.py`; no tests and no caches. `-e` turns it on as it's installed.

To install it from the interface instead: *Edit › Preferences › Get Extensions*, the drop-down at the top right, **Install from Disk…**, and choose the zip. Turn it off or remove it from the same list.

### Check the installed copy

The test from Chapter 86 was run again against the installed extension, in a background Blender with nothing on its Python path but what Blender put there:

| Check | Result |
| --- | --- |
| `addon_utils.check("bl_ext.user_default.corner_curtain_wall")` | Turned on and loaded |
| `bpy.ops.corner_curtain_wall.add` | Exists |
| Bonsai version found | 0.9 |
| Build Level 4's test wall | One `IfcCurtainWall`, 40 parts, 40 objects, in 0.37 s |
| A guide with a skewed corner | Refused, nothing added |
| Bonsai's undo | Both steps rolled back, no wall left |

That's the difference between "works on my machine" and a package: it was installed from the zip alone.

## Publishing it to the office

A zip on a shared drive works, but nobody's told when there's a new one. Blender can follow a **remote repository** instead: a folder on a web server with the zips and an `index.json` listing them. Blender generates the index:

*Terminal · Blender extension CLI · build a local index for the trial folder*

```text
blender --command extension server-generate --repo-dir office-extensions
```

```json
{
  "version": "v1",
  "blocklist": [],
  "data": [
    {
      "schema_version": "1.0.0",
      "id": "corner_curtain_wall",
      "name": "Corner Curtain Wall",
      "version": "1.0.0",
      "blender_version_min": "5.2.0",
      "archive_url": "./corner_curtain_wall-1.0.0.zip",
      "archive_size": 8236,
      "archive_hash": "sha256:cf9634b2…"
    }
  ]
}
```

(trimmed). Put the folder on any web server the office can reach, an intranet site or a static host, and in each Blender add it under *Get Extensions › Repositories*, **+**, **Add Remote Repository**, with the URL of `index.json`. From then on Blender checks it for updates like any other repository, and checks each download against its `archive_hash`. Each new release is a new zip in the folder and a new `server-generate`.

### Online access, even for a folder

Blender treats every repository with a URL as remote, even a `file:///` one pointing at a shared drive, and it won't check a remote repository until **Online Access** is allowed (*Edit › Preferences › System › Network*). Without it, the first sync stops with "Online access required to check for updates". Allowing it also lets Blender check `extensions.blender.org`. An office that wants only its own repository can remove that one under *Get Extensions › Repositories*, or with `blender --command extension repo-remove blender_org`. On the command line, `--online-mode` allows it for that run only.

Tested with a folder repository and a fresh Blender profile, the office's side of it is three commands:

*Terminal · Blender extension CLI · trial profile only, remove the trial repository afterwards*

```text
blender --command extension repo-add --name "Office" --url file:///S:/office-extensions/index.json office
blender --online-mode --command extension install -s -e corner_curtain_wall
blender --command extension list
```

```text
STATUS Extensions list for "Office" updated
STATUS Installed "corner_curtain_wall"
Repository: "Office" (id=office)
  corner_curtain_wall [installed]: "Corner Curtain Wall", Curtain walls that turn their corners in glass, for Bonsai
```

Installed this way, its module is `bl_ext.office.corner_curtain_wall`: the repository's id is part of the name.

### Releasing an update

A new release is a new version number in the manifest, a new zip, and a new index. The tool was taken from release 1.1.0 to 1.1.1 (the fix for the parts' kind, found by the test in [Chapter 90](90-validation-in-ci.md)) this way. 1.1.2, the unit fix in [Chapter 85](85-geometry-from-code.md), went out the same way later; the session below is the earlier release:

1. Change `version` in `blender_manifest.toml` to `1.1.1`, run the tests, and build `corner_curtain_wall-1.1.1.zip`.
2. Copy the new zip into the repository folder and **move the old one out**, into an archive folder beside it.
3. Run `server-generate` again.

The next time each Blender checks the repository, it lists the tool as out of date, and **Update** in *Get Extensions*, or `extension update` on the command line, installs the new one:

```text
corner_curtain_wall [outdated: 1.1.0 -> 1.1.1]: "Corner Curtain Wall", ...
STATUS Reinstalled "corner_curtain_wall"
```

Step 2 matters. With both zips left in the folder, `server-generate` warns that it found duplicates for `corner_curtain_wall` with the same Blender range, and lists both. Blender still says 1.1.1 is available, but in the test its update reinstalled 1.1.0. An index should list one release of each extension for each range of Blender versions. Keep the old zips, but outside the folder Blender reads.

If a release needs a newer Blender than some of the office has, that's the exception: give the new release a higher `blender_version_min`, keep the previous one in the index with a `blender_version_max` below it, and each Blender gets the newest release it can run.

### When Bonsai is missing

The version check was tested the way a user would meet it, in a Blender with Bonsai installed but turned off. Installing the tool still succeeds, but turning it on fails, and Blender reports the tool's own message:

```text
STATUS Installed "corner_curtain_wall"
Exception in module register(): ...\corner_curtain_wall\__init__.py
Error: Corner Curtain Wall needs Bonsai: install and enable it first
```

The tool stays installed but turned off, and nothing it would have registered is left behind. Turn Bonsai on, then the tool. `extension remove office.corner_curtain_wall` takes it out entirely: the repository's id, a dot, then the extension's id.

[Chapter 90](90-validation-in-ci.md) automates all of it: on every push, run the tests; on every tagged release, build the zip, run the tests against the built package in Blender, and publish the repository.

## Common problems

**"Corner Curtain Wall needs Bonsai" when it's turned on.**
: Bonsai isn't installed in the same Blender profile, or isn't turned on. Extensions can't see other profiles' extensions.

**"tested with Bonsai 0.9.x, not 0.10".**
: Bonsai has been updated. Install the extension release that matches it, or, if you maintain the tool, run its tests on the new Bonsai and release a new version.

**`extension build` includes `__pycache__` or the tests.**
: The `[build]` table's patterns are matched from the source folder: `/tests/` with its leading slash means the top-level folder only.

**`Error creating archive "[Errno 2] No such file or directory"` from `extension build`.**
: The output folder doesn't exist. `build` doesn't make it: create `dist` first.

**"Online access required to check for updates".**
: Allow Online Access in *Preferences › System*, even for a repository on a shared drive, or pass `--online-mode` on the command line.

**An update reinstalls the same version.**
: The repository folder still has the old zip as well as the new one, and `server-generate` warned about duplicates. Move the old zip out and generate the index again.

**`ModuleNotFoundError: No module named 'corner_curtain_wall'` in a script.**
: An installed extension is `bl_ext.<repository>.corner_curtain_wall`, such as `bl_ext.user_default.corner_curtain_wall` or `bl_ext.office.corner_curtain_wall`, not `corner_curtain_wall`. Import it by its full name, or better, call its operator.

**Two versions behave differently.**
: A copy from Chapter 86 is still on the Python path alongside the installed one. Remove the `sys.path` line from your startup scripts.

## Checkpoint

`project/tools/corner_curtain_wall/` now has a `blender_manifest.toml`, a version check in `register` and its test. The built zip isn't committed: it's made from the source, as [Chapter 90](90-validation-in-ci.md) does.

## Next

[Chapter 88](88-mcp-server.md) gives the tool to AI agents, through an MCP server with guardrails.
