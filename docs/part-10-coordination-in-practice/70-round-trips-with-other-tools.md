---
shots:
- id: 70-01
  file: images/70-01-exchange-checks.svg
  kind: diagram
  status: manual
  note: script project/harbour/exchange/exchange_figure.py, from project/
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [85 · Round trips with Revit, Archicad, Tekla and Vectorworks](../v1-5-part-10/085.md).

# 70. Round trips with Revit, Archicad, Tekla and Vectorworks

--8<-- "tested-on.md"

KMU models in Bonsai; its consultants don't. Statik Rhein uses Tekla, Haustechnik Süd a Revit-based services tool, Elektroplan KA its own, and the client's facilities team will open the handover model in whatever they buy. IFC is how all of them meet, but each program reads and writes it its own way. In this chapter you'll set the terms of the exchange in the project's coordination plan, test a round trip before relying on it, and learn what to expect from each of the common tools. There's no checkpoint: this is about how files move, not what's in them.

## Concepts

### Two kinds of exchange

| | Reference | Transfer |
| --- | --- | --- |
| Purpose | Look, check, coordinate against | Take over and keep editing |
| What the receiver does | Links it, read-only | Opens it and edits it |
| IFC4 view to export | **Reference View** | **Design Transfer View** |
| What matters | Correct geometry, place, classes, properties | Also parametric definitions: layer sets, profiles, openings, types |

Almost everything in Part 10 is reference: the consultants' models are linked, never edited, by KMU, and theirs link KMU's. A model that one program authors and another continues is a *transfer*, and much harder: IFC can carry a wall's layer set, but not every program rebuilds an editable wall from it.

So the first rule of round trips is to avoid them. Each firm authors its own model, in its own tool, and exchanges it for reference. When a model must change hands, at handover or when a firm leaves, plan it as a transfer and test it first.

### What the exchange agreement says

The BIM execution plan, or a page of the coordination plan, fixes the exchange for everyone:

| Item | Rheinhafen Quarter |
| --- | --- |
| Schema | IFC4 (Add2 TC1) |
| View | Reference View for coordination; Design Transfer View for KMU's own exchanges with the client ([brief § 9](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/BRIEF.md)) |
| Units | Metres |
| Georeferencing | The project's map conversion, EPSG:25832, A/1 at 451 560 / 5 429 027.5 / 107.50 |
| Storeys | The project's names and elevations, exactly |
| Classes | No `IfcBuildingElementProxy` except by agreement |
| Classification | Uniclass 2015 on types and elements; DIN 276 on structure and services |
| File names | `RHQ-<originator>-<volume>-<level>-M3-<discipline>-<number>.ifc` ([Chapter 50](../part-8-data-that-works/50-office-standard.md)) |
| Checks | The client's IDS ([Chapter 55](../part-8-data-that-works/55-ids-for-an-eir.md)) passes before every issue |

Every item is something an exporter has a setting for. Send it with a sample: the project's empty setup file, with its georeferencing, storeys and grid, `ARC-01-setup.ifc`, so each firm can start their model on it or check their export against it.

## Test a round trip

Before the first real issue, each firm sends a small test model, and KMU checks it the way it will check every issue. Run the test both ways: their file into Bonsai, and Bonsai's file into their tool.

### Their file into Bonsai

| Check | How | Expect |
| --- | --- | --- |
| It opens | Open it, or link it ([Chapter 40](../part-6-model-to-site/40-linking-and-coordinating/index.md)) | No errors in the system console |
| It's valid | *Debug › Validate IFC File* ([Chapter 67.1](67-patching-consultants-models/1-merging-extracting-optimising.md#check-your-own-model-first)) | No errors, or known ones |
| It's in the right place | The Viewer project ([Chapter 66](66-federating-in-the-viewer.md#check-every-models-position)) | Lines up with the architecture without correction |
| Its storeys match | Outliner | The project's names and elevations |
| Its classes are right | *Search* by class; IDS EIR-4.5 | No proxies |
| Its types aren't duplicated | Type manager | One type per product |
| Its data is there | IDS | Passes |
| GlobalIds are stable | Export the same model twice and compare with IfcDiff ([Chapter 72](72-comparing-issues-with-ifcdiff.md)) | Nothing added or deleted |

The last check matters more than it looks: if a tool writes new GlobalIds every export, every BCF viewpoint and every comparison breaks at each issue.

### Most of those checks in one script

Six of the checks above are questions a script, [`harbour/exchange/check_model.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/exchange/check_model.py), can ask of every file, against `ARC-01-setup.ifc` as the reference: the schema, the unit, the map conversion, the storeys, proxies, duplicate types, property sets shared between elements, and elements without a type. Run it from the job folder on a firm's test model, and on every issue after:

```python
import sys
from collections import Counter
import ifcopenshell
import ifcopenshell.util.placement as P
import ifcopenshell.util.unit as U

def report(path, project):
    m, ref = ifcopenshell.open(path), ifcopenshell.open(project)
    out = []
    if m.schema != ref.schema:
        out.append(f"schema {m.schema}, agreed {ref.schema}")
    unit = U.get_project_unit(m, "LENGTHUNIT")
    if (unit.Prefix, unit.Name) != (None, "METRE"):
        out.append(f"length unit {unit.Prefix or ''}{unit.Name}")
    conv = lambda f: [(c.Eastings, c.Northings, c.OrthogonalHeight) for c in f.by_type("IfcMapConversion")]
    if conv(m) != conv(ref):
        out.append(f"map conversion {conv(m) or 'missing'}")
    levels = {s.Name: round(float(P.get_local_placement(s.ObjectPlacement)[2, 3]), 3) for s in ref.by_type("IfcBuildingStorey")}
    for s in m.by_type("IfcBuildingStorey"):
        z = round(float(P.get_local_placement(s.ObjectPlacement)[2, 3]), 3)
        if levels.get(s.Name) != z:
            out.append(f"storey {s.Name} at {z}")
    proxies = len(m.by_type("IfcBuildingElementProxy"))
    if proxies:
        out.append(f"{proxies} proxies")
    types = Counter((t.is_a(), t.Name) for t in m.by_type("IfcTypeObject"))
    duplicated = {k: n for k, n in types.items() if n > 1}
    if duplicated:
        out.append(f"{sum(duplicated.values()) - len(duplicated)} duplicate types, e.g. {next(iter(duplicated))[1]}")
    shared = [r for r in m.by_type("IfcRelDefinesByProperties") if len(r.RelatedObjects) > 1]
    if shared:
        out.append(f"{len(shared)} property sets shared by several elements")
    untyped = [e for e in m.by_type("IfcElement")
               if not e.IsTypedBy and not e.IsDecomposedBy and not e.is_a("IfcOpeningElement")]
    if untyped:
        out.append(f"{len(untyped)} elements without a type")
    return out

project = "harbour/ARC-01-setup.ifc"
for path in sys.argv[1:]:
    problems = report(path, project)
    print(path.split("/")[-1] + ":", "; ".join(problems) if problems else "passes")
```

```bash
python check_model.py harbour-str/STR-01-structure.ifc harbour-mec/MEC-01-mechanical.ifc harbour-plu/PLU-01-plumbing.ifc harbour-plu/PLU-02-plumbing.ifc harbour-ele/ELE-01-electrical.ifc harbour-ele/ELE-01-patched.ifc
```

```text
STR-01-structure.ifc: 23 elements without a type
MEC-01-mechanical.ifc: passes
PLU-01-plumbing.ifc: storey B1 at -2.9; storey Ground floor at 0.5; storey Level 1 at 5.0; …
PLU-02-plumbing.ifc: passes
ELE-01-electrical.ifc: 13 proxies; 4 duplicate types, e.g. LED panel 600; 5 property sets shared by several elements; 13 elements without a type
ELE-01-patched.ifc: 13 elements without a type
```

Every problem Chapters 66 and 67 found by eye is in that list. Not everything it lists is wrong: the structure's 23 untyped elements are its stair flights and ramps, cast in place and unique, which the agreement can allow; the patched electrical model's 13 are the distribution boards Chapter 67 turned from proxies into boards, which still need a type from the consultant. Read the list, and agree with each firm which findings are acceptable, so the next issue's report is about what changed.

Run on every issue since, the report becomes a record. [`exchange/exchange_figure.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/exchange/exchange_figure.py) draws it:

![Figure 70-01 · Ten issues from four firms against eight checks of the exchange agreement. Red: PLU-01's ten storeys; ELE-01's proxies, duplicate types, shared property sets and untyped elements; the structure's untyped elements, 23 in STR-01 and 115 in STR-02. Every later issue of the services models passes](images/70-01-exchange-checks.svg)

Two things stand out. The services models got better issue by issue, which is what the report is for. And the structure got worse: `STR-02` adds the reinforcement and connections of [Chapter 74](../part-11-building-disciplines/74-structural.md), 87 bars, 4 bolts and a cap plate, none of them typed. That's the work you did in Chapter 74, standing in for the engineer, so the finding is yours to answer: bars and bolts are usually typed (`IfcReinforcingBarType` by diameter, `IfcMechanicalFastenerType` by size), and the agreement should either ask for it or list them with the stairs as allowed. Either is fine, as long as it's written down.

### Are GlobalIds stable?

The last check in the table, compared by script: the elements and types in two exports, matched by GlobalId.

```python
import sys
import ifcopenshell

def products(path):
    """Elements and types: what BCF topics and comparisons point at."""
    model = ifcopenshell.open(path)
    return {e.GlobalId: e for e in model.by_type("IfcProduct") + model.by_type("IfcTypeObject")}

old, new = products(sys.argv[1]), products(sys.argv[2])
kept = old.keys() & new.keys()
print(f"{len(kept)} kept, {len(old.keys() - new.keys())} gone, {len(new.keys() - old.keys())} new")
for guid in sorted(old.keys() - new.keys())[:5]:
    print("  gone:", old[guid].is_a(), old[guid].Name)
```

On the two plumbing issues, which moved every element 0.5 m but kept their identities, it prints `157 kept, 0 gone, 0 new`: every BCF topic about `PLU-01` still finds its elements in `PLU-02`. On the electrical model before and after Chapter 67's patch, `120 kept, 4 gone, 0 new`: the four duplicate *LED panel 600* types merged into one, as they should be. A firm's test that prints *0 kept* has an exporter writing new GlobalIds every time: ask for the setting that keeps them, before the first real issue.

### Bonsai's file into their tool

Send a copy of KMU's model, as issued, and ask the firm to load it and report: does it open, is it in the right place, are walls walls and doors doors, are the property sets there, can they see the spaces?

### What Bonsai writes

A Bonsai model isn't exported: the IFC is the model, saved as it is. That helps a round trip, because there are no export settings to agree, but the receiving firm still needs to know what they're getting. The file's header says it: `ARC-25-linked.ifc` declares `ViewDefinition [DesignTransferView]`, and IfcOpenShell as its preprocessor. Tell firms that a Bonsai file is a full design model, with layer sets, opening elements, types and property sets as authored, not a model simplified for reference, so their tool may find more in it than in other firms' exports.

Two things are worth doing before each issue, though: the [issue check of Chapter 57](../part-8-data-that-works/57-model-quality.md) and, for a firm that reads only IFC2X3, a converted copy made with IfcPatch's **Migrate**, sent alongside the IFC4 original, never instead of it.

## What to expect from each tool

What follows is what to look for, not a guide to each program's menus: every vendor changes their exporter with each release, and the firm knows its own settings. Ask them for the setting by name when something's wrong.

### Revit

- **Types and families.** Revit's exporter can write a type per family *type*, or duplicate types for mirrored or otherwise varied instances. Duplicates carry the same **Tag**, Revit's element ID: IfcPatch's **MergeDuplicateTypes** merges them by Tag ([Chapter 67](67-patching-consultants-models/index.md)).
- **Geometry.** Some versions export triangulated geometry that other tools draw with holes or gaps: **FixRevitTINs** and **FixRevit2025TINs** repair it.
- **Classification.** Uniformat codes and classification references in forms others misread: **RemoveRevitUniformatClassification**, **FixRevitClassificationCodeTypes**.
- **Bonsai into Revit.** Revit links IFC for reference, and can open IFC, converting it into Revit elements: that's a transfer, test it carefully.

### Archicad

- **Spaces and doors for Revit.** Archicad exports meant for Revit users have known issues with spaces and door swings: **FixArchiCADToRevitSpaces** and **FixArchiCADToRevitDoorSwings** exist for that route.
- **Translators.** Archicad exports through named *translators*, each a set of export settings. Agree which one a firm uses, and ask for it by name.

### Tekla Structures

- **Shared property sets.** Tekla can export one property set shared by many elements: **UnsharePsets** gives each its own ([Chapter 67](67-patching-consultants-models/index.md)).
- **Assemblies.** Steel and precast assemblies arrive as `IfcElementAssembly` with their parts aggregated. Clash rules and schedules may want the parts, the assemblies, or both.

### Vectorworks

- **Classes and layers.** Vectorworks maps its own classes and design layers to IFC entities and storeys. Check that every object comes out as the right IFC class, not as a proxy, and that design layers match the project's storeys.

### FreeCAD

FreeCAD's BIM workbench uses IfcOpenShell, as Bonsai does, which makes it the open tool most likely to be at the other end of a Bonsai model: a structural engineer's detailer, a fabricator, a client's estates team. Since version 1.0 it has two ways in:

- **Native IFC.** FreeCAD opens the IFC file itself, and its objects stand for the file's entities. Editing one changes the entity; saving writes the file. Nothing is converted, so nothing is lost on the way through. This is the newer way, and the one to use.
- **The legacy importer.** FreeCAD converts the file into its own Arch objects, walls, windows and so on, to be edited with its own tools and exported as a new IFC. This is a transfer, with everything a transfer loses.

[`exchange/freecad_roundtrip.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/exchange/freecad_roundtrip.py) tries both on `ARC-28-sustainability.ifc`, run with FreeCAD's command-line program, which has no window:

```text
> "C:\Program Files\FreeCAD 1.1\bin\freecadcmd.exe" freecad_roundtrip.py
  File "C:\Program Files\FreeCAD 1.1\Mod\BIM\importers\importIFC.py", line 242, in insert
    settings.set(settings.USE_BREP_DATA, True)
AttributeError: 'Settings' object has no attribute 'USE_BREP_DATA'
legacy import: 0.3 s, 0 document objects, 0 with an IfcType
native open: 13.0 s, 1453 document objects
native edit: West core door Ground floor: Tag A00-D008 -> A00-D008-FC, object West core door Ground floor
native save: done
```

**The legacy importer doesn't work** in FreeCAD 1.1.4, the version tested: it asks IfcOpenShell for a setting by an old name that the IfcOpenShell FreeCAD bundles, 0.8.4, no longer has. The failure is FreeCAD's, not the model's: it's in the importer's own set-up, before a single element is converted. A firm that says FreeCAD "can't open" your model may be using the legacy importer: ask them to open it as native IFC.

**The native round trip is lossless.** The script opened the model, made all 1,453 document objects, changed one door's mark and saved. [`exchange/compare_roundtrip.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/exchange/compare_roundtrip.py) compares the saved file with the original:

```text
$ python compare_roundtrip.py ARC-28-sustainability.ifc native-save.ifc
entities: 49987 before, 49987 after
6019 lines differ only in how numbers are written, by at most 4.5e-13
1 lines say something different:
  - #23170=IFCDOOR('1MioZhkuLSLAg5FoWmos_b',$,'West core door Ground floor',…,'A00-D008',2.1,1.,…
  + #23170=IFCDOOR('1MioZhkuLSLAg5FoWmos_b',$,'West core door Ground floor',…,'A00-D008-FC',2.1,1.…
```

Every entity is still there, with its number, its GlobalId, its properties, types, classifications and map conversion. The one change that means anything is the edit. The other 6,019 changed lines are the same numbers written with fifteen significant digits instead of sixteen, by FreeCAD's older IfcOpenShell: `42.41666666666667` becomes `42.4166666666667`, a difference of less than a millionth of a millimetre. And the file came back with Windows line endings.

Neither matters to the model, and both matter to Git: a plain `git diff` shows six thousand changed lines for a one-word edit. Diff IFC files from different programs with a script like this one, or with IfcDiff ([Chapter 72](72-comparing-issues-with-ifcdiff.md)), not line by line, and let Git normalise line endings with a line in the repository's `.gitattributes`, `*.ifc text eol=lf`, so a file saved on Windows doesn't show every line as changed ([Chapter 71](71-git-and-revisions.md) keeps the models in Git).

What to ask a FreeCAD user, then: open it natively, edit what's agreed, and save; don't convert it. A model edited that way comes back as the same model, as long as both programs' IfcOpenShell can read and write the schema: FreeCAD 1.1.4's 0.8.4 reads Bonsai's IFC4 without trouble.

### Any tool

- **Units.** A model in millimetres works in Bonsai, which converts as it reads, but a firm that must deliver metres can convert with **ConvertLengthUnit**.
- **IFC2X3.** Older exporters write only IFC2X3. Bonsai reads it; **Migrate** converts it to IFC4 if the agreement asks for IFC4. Some information doesn't survive the step.
- **Coordinates.** A model in map coordinates, without a map conversion, is hundreds of kilometres from its origin. **ResetAbsoluteCoordinates** and **SetFalseOrigin** move it back; but ask the firm to export with the project's georeferencing instead ([Chapter 66](66-federating-in-the-viewer.md)).

## When a model must change hands

At handover, the facilities team's tool takes KMU's model and keeps it up to date: a transfer, not a reference. Test it as one, on a copy, months before handover, with the receiving firm at the screen:

| Check in their tool | Why it matters |
| --- | --- |
| A wall can be lengthened, and its layers follow | The layer set arrived as a wall type, not as a solid |
| A door can be moved along its wall, and the opening follows | The opening is hosted, not a separate hole |
| A door's type can be changed | Types arrived as types, with their occurrences linked |
| A space's area changes when a wall moves | Spaces are bounded by elements, or at least editable |
| Property sets and classifications are on the elements, by name | The data the client paid for is there to maintain |
| The GlobalIds are the same after their first save | Later comparisons and the handover data still match |

Whatever fails is either fixed in KMU's model, which is the cheap case, or written into the handover agreement as a known limit, with what the receiving firm will rebuild by hand. For model exchange, repeat the [file checks](../part-6-model-to-site/41-interoperability/index.md) in Chapter 41. For asset handover, follow [the facilities team’s requirements](../v1-5-part-19/152.md) in Part **19**.

## Check your exchange

| Check | Expected |
| --- | --- |
| Exchange agreement | Written down, with the items above, and sent to every firm with `ARC-01-setup.ifc` |
| Test models | One from each firm, passing every check in *Their file into Bonsai* |
| KMU's model | Loaded by each firm, with their report |

## Common problems

**A firm's model opens empty.**
: Its geometry is in a representation type Bonsai doesn't draw, or it's far from the origin. Validate it, and look at its georeferencing.

**Everything is a proxy.**
: The exporter has no mapping for the firm's categories. Ask them to map each category to its IFC class.

**A firm says KMU's walls arrive as generic objects.**
: Their tool imported the file as reference geometry. That's normal for reference exchange; for a transfer, ask about their IFC import settings and test again.

**The test model passes, but the first real issue doesn't.**
: The test was too small to use the features that fail, such as curtain walls, stairs or MEP systems. Ask for a test with one of everything the firm will model.

**Every element's GlobalId changes between two issues.**
: The exporter creates new IDs each time, or the firm rebuilt the model. Ask for the setting that keeps them, and re-raise the open topics against the new IDs in the meantime.

## Next

[Chapter 71](71-git-and-revisions.md) keeps every version of every model under version control.
