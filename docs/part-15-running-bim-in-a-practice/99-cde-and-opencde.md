---
shots:
- id: 99-01
  file: images/99-01-cde-states.svg
  kind: diagram
  status: manual
  note: project/harbour/cde/cde_diagram.py
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [54 · Agreeing the project rules before modelling](../v1-5-part-07/054.md) · [163 · Common data environments and openCDE](../v1-5-part-20/163.md).

# 99. Common data environments and openCDE

--8<-- "tested-on.md"

Seven parties, eight models, weekly exchanges, two stages and a handover: the Rheinhafen Quarter's information needs one place to live, where everyone knows which version of a model is the one to use. That place is the **common data environment** (CDE). This chapter sets out what a CDE does, in ISO 19650's terms; what buildingSMART's **openCDE** APIs standardise about talking to one; and where Bonsai fits. It builds a small CDE on a shared folder, with the BEP's requirements of [Chapter 98](98-bim-execution-plan.md) as the gate a model must pass to be shared. By the end you'll have watched it accept the architecture model, refuse the structural one, and keep a record of both.

## Concepts

### What a CDE does

ISO 19650 describes a CDE as a workflow, not a product: information moves through four **states**, and only the right people move it.

| State | What's there | Who can see it | Moves on when |
| --- | --- | --- | --- |
| **Work in progress** | Each party's own working models | That party | It passes the checks for sharing |
| **Shared** | Models other parties can coordinate with | All parties | The lead appointed party approves it |
| **Published** | Authorised for use: for tender, construction, handover | All, and the client | It's superseded |
| **Archived** | Every superseded version, kept | All | Never |

Each **container**, a file with its own name, carries **metadata**: a **status** code saying what it's suitable for (in the UK's annex to ISO 19650, S1 for coordination up to A1 and above for authorised use), and a **revision**: P01, P02 … while it's preliminary, C01 … once it's contractual. Any CDE, from a shared folder with rules to a web platform, is judged by whether it keeps those states, statuses and revisions straight, and keeps a record of who moved what, when.

### Status codes and revisions

The status says what a container may be used for; the revision says which version it is. The UK National Annex to ISO 19650-2 gives a set of codes most European projects borrow; a BEP can define its own, but should define them:

| Code | Suitable for | State |
| --- | --- | --- |
| S0 | Initial status: work in progress | Work in progress |
| S1 | Coordination | Shared |
| S2 | Information | Shared |
| S3 | Review and comment | Shared |
| S4 | Stage approval | Shared |
| S6, S7 | Authorisation of the project, or the asset, information model | Shared |
| A1, A2 … | Authorised and accepted, numbered by stage | Published |
| B1, B2 … | Partially authorised, with comments to resolve | Published |
| CR | As-constructed record | Published |

Revisions are **P01, P02 …** while preliminary (shared) and **C01, C02 …** once contractual (published), sometimes with a version after a point (P01.1) for work in progress. The Rheinhafen Quarter's BEP uses S1, A1, P and C, and the small CDE below uses only those. A project that uses S3 for a formal review stage needs one more gate: shared as S3, commented, and either back to work in progress or on to S4.

### openCDE

Every CDE product has its own interface, and for years every tool needed its own connector for each. buildingSMART's **openCDE** APIs standardise the conversation:

| API | What it does | State |
| --- | --- | --- |
| **Foundation API** | What every openCDE server shares: discovery of the APIs and versions it supports (`GET /foundation/versions`), authentication with OAuth 2.0, and conventions | Version 1.1, released with the Documents API |
| **BCF API** | Issues: topics, comments and viewpoints, read and written by any BCF tool | Version 3.0, matching BCF 3.0 |
| **Documents API** | Files: a tool asks the CDE to let the user pick a document to open, or to upload a new version, with its metadata | Version 1.0, a final standard since December 2023 |

With these, a CDE that implements them and a tool that does can work together without a connector written for that pair. When choosing a CDE, ask which openCDE APIs and versions it implements, and test them: `GET /foundation/versions` on its server lists them.

### Where Bonsai fits

Bonsai 0.9 works with files. It has no openCDE client: BCF goes through `.bcf` files ([Chapter 69](../part-10-coordination-in-practice/69-bcf-and-bcf-servers.md)), and models through the CDE's own upload and download, or a synchronised folder. Git, with its history, branches and tags, is itself a capable CDE for a team that works in it ([Chapter 71](../part-10-coordination-in-practice/71-git-and-revisions.md)). Whichever it is, the rules are the same, and they're what the rest of this chapter makes concrete.

## A small CDE

[`cde/cde.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/cde/cde.py) keeps the shared, published and archived states on a folder, which can be any folder the parties share, and records every move in `cde.json`. Work in progress stays with each party, where it belongs.

![Diagram 99-01 · The small CDE: work in progress stays with each party; sharing and publishing each pass a gate; every superseded copy is archived](images/99-01-cde-states.svg)

### The gate to *shared*

```python
def share(root, container, file, by):
    row = register_row(container)
    if row is None:
        return [f"{container} isn't in the register for the {STAGE} stage"]
    if row["Originator"] != by:
        return [f"{container} is {row['Originator']}'s to share, not {by}'s"]
    row = {**row, "File": str(pathlib.Path(file).resolve())}
    problems, results = check_register.check(row, STAGE)
    problems += [f"{name}: {failures} failed" for name, status, failures in results if status == "FAIL"]
    if problems:
        return problems
    data = load(root)
    entry = data["containers"].setdefault(container, {})
    revision = f"P{len([e for e in data['log'] if e['container'] == container and e['action'] == 'share']) + 1:02d}"
    archive(root, data, container, "shared")
    (root / "shared").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(file, root / "shared" / container)
    digest = hashlib.sha256((root / "shared" / container).read_bytes()).hexdigest()
    entry["shared"] = {"revision": revision, "status": "S1", "sha256": digest}
    record(data, "share", container, revision, "S1", by, digest)
    save(root, data)
    return []
```

A container can be shared only by the party that the BEP's register says produces it, and only if it meets the register's requirements for the current stage. Those are the same requirements, and the same code, as [Chapter 98](98-bim-execution-plan.md)'s `check_register.py`. The gate is the BEP, enforced. A shared container gets the next P revision and status S1. The previous shared revision moves to the archive.

### The gate to *published*

```python
def publish(root, container, by):
    if by != LEAD:
        return [f"only the lead appointed party, {LEAD}, publishes"]
    data = load(root)
    shared = data["containers"].get(container, {}).get("shared")
    if not shared:
        return [f"{container} hasn't been shared"]
    revision = f"C{len([e for e in data['log'] if e['container'] == container and e['action'] == 'publish']) + 1:02d}"
    archive(root, data, container, "published")
    (root / "published").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(root / "shared" / container, root / "published" / container)
    data["containers"][container]["published"] = {"revision": revision, "status": "A1", "sha256": shared["sha256"],
                                                   "from": shared["revision"]}
    record(data, "publish", container, revision, "A1", by, shared["sha256"])
    save(root, data)
    return []
```

Only the lead appointed party publishes, and what it publishes is exactly what was shared: the SHA-256 recorded at sharing is carried over, so the published file can be shown to be the one that passed the checks.

### Checking the record

A folder is easy to change behind the CDE's back: someone drags a newer file into *published*, or edits one in place. The record holds every file's SHA-256, so the CDE can check itself:

```python
def verify(root):
    """Every file in shared/, published/ and archived/ must be the one the log recorded."""
```

`verify` hashes every file in the three states and compares each with the record: the current entry for *shared* and *published*, the logged revision for *archived*. A file nobody recorded, a file whose bytes changed, and a recorded file that's gone are all reported. After the week below, with the published model edited in place and an unrecorded model dropped into *shared*:

```text
$ python cde.py /srv/rhq-cde verify
changed:
  shared/extra.ifc: not in the record
  published/RHQ-KMU-A-ZZ-M3-ARC-0001.ifc: changed since it was recorded as C01 published
```

Run it on a schedule, before every publish, and before handover. It doesn't stop anyone changing a file, which needs the server's permissions; it makes sure nobody can do it unnoticed.

## A week on the project

```text
$ python cde.py /srv/rhq-cde share RHQ-KMU-A-ZZ-M3-ARC-0001.ifc ARC-27-programme.ifc --by KMU
done
$ python cde.py /srv/rhq-cde share RHQ-SRG-A-ZZ-M3-STR-0001.ifc STR-02-analysis.ifc --by SRG
refused:
  Building elements are classified in Uniclass: 288 failed
  Building elements have a DIN 276 cost group: 288 failed
$ python cde.py /srv/rhq-cde share RHQ-SRG-A-ZZ-M3-STR-0001.ifc STR-02-analysis.ifc --by KMU
refused:
  RHQ-SRG-A-ZZ-M3-STR-0001.ifc is SRG's to share, not KMU's
$ python cde.py /srv/rhq-cde publish RHQ-KMU-A-ZZ-M3-ARC-0001.ifc --by SRG
refused:
  only the lead appointed party, KMU, publishes
$ python cde.py /srv/rhq-cde publish RHQ-KMU-A-ZZ-M3-ARC-0001.ifc --by KMU
done
$ python cde.py /srv/rhq-cde share RHQ-KMU-A-ZZ-M3-ARC-0001.ifc ARC-28-sustainability.ifc --by KMU
done
$ python cde.py /srv/rhq-cde status
RHQ-KMU-A-ZZ-M3-ARC-0001.ifc {'shared': 'P02 S1', 'published': 'C01 A1'}
```

Read it as the CDE's record of the week:

- KMU shares the architecture model, which passes the design stage's requirements: P01, S1.
- SRG's structural model is refused at the gate, with the reasons, the same 288 unclassified elements Chapter 98 found. It stays in SRG's work in progress until they're fixed. Nobody else coordinates against a model that doesn't meet the plan.
- KMU can't share SRG's model for them, and SRG can't publish.
- KMU publishes the architecture model for the design issue: C01, A1, from P01.
- The next week's architecture model, with the energy review, is shared as P02. P01 moves to the archive; C01 stays published until KMU publishes again.

The folder afterwards:

```text
/srv/rhq-cde/archived/P01-RHQ-KMU-A-ZZ-M3-ARC-0001.ifc
/srv/rhq-cde/cde.json
/srv/rhq-cde/published/RHQ-KMU-A-ZZ-M3-ARC-0001.ifc
/srv/rhq-cde/shared/RHQ-KMU-A-ZZ-M3-ARC-0001.ifc
```

and the last entry of its log:

```json
{"when": "2026-12-16T04:06:18+00:00", "action": "share", "container": "RHQ-KMU-A-ZZ-M3-ARC-0001.ifc",
 "revision": "P02", "status": "S1", "by": "KMU", "sha256": "29ebe07d…"}
```

## Sending it to the client: transmittals

*Published* means the client may use it, but the client usually doesn't work in the design team's CDE. They receive an issue, by download or by their own portal, and an issue needs a record of its own: what was sent, at which revision, to whom, when. That record is a **transmittal**, and a client's lawyer will ask for it before any model.

[`cde/transmittal.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/harbour/cde/transmittal.py) makes one from the CDE. It copies every published container into a folder for the recipient, with the transmittal beside them twice: as JSON, for a machine to check, and as Markdown, for a person to read. Each line says what changed since the last transmittal to the same recipient. The CDE's log records it too. Continuing the week above, with a second publication between two issues to the client:

```text
$ python cde/transmittal.py /srv/rhq-cde issue --to Client /srv/outbox/T-0001
T-0001 RHQ-KMU-A-ZZ-M3-ARC-0001.ifc C01 A1 new
$ python cde/cde.py /srv/rhq-cde publish RHQ-KMU-A-ZZ-M3-ARC-0001.ifc --by KMU
done
$ python cde/transmittal.py /srv/rhq-cde issue --to Client /srv/outbox/T-0002
T-0002 RHQ-KMU-A-ZZ-M3-ARC-0001.ifc C02 A1 replaces C01
```

and `T-0002.md`, as the client reads it:

| Container | Revision | Status | Change | SHA-256 |
| --- | --- | --- | --- | --- |
| RHQ-KMU-A-ZZ-M3-ARC-0001.ifc | C02 | A1 | replaces C01 | `477dc6a0549f` |

Transmittals are numbered across the project, not per recipient, so T-0002 is the second issue by KMU to anyone; the *Change* column compares with the last one to this recipient, because that's what the recipient has. The SHA-256 is the file's fingerprint, shortened in the table and given in full in the JSON.

### The client's side

The recipient checks the issue against its own record, with the same script:

```text
$ python cde/transmittal.py /srv/inbox/T-0002 check
T-0002: 1 container, all as sent
```

To see what a failed check looks like, one character of the received model was changed, a space added to a storey's name, as an editor that "tidies" a file on opening might do:

```text
$ python cde/transmittal.py /srv/inbox/T-0002 check
T-0002: 1 container, 1 problem(s)
  RHQ-KMU-A-ZZ-M3-ARC-0001.ifc: not the file sent as C02
```

The model still opens, and nothing in Bonsai would show the difference. That's why the check compares bytes, not contents: what the transmittal promises is that this is the file that was approved, and one changed byte breaks that promise as surely as a changed wall. The fix is never to correct the received file. Ask for it again, or download it again, and check it again.

A transmittal answers questions that come later, often years later: which revision did the contractor price, and was the file they priced the one that was approved? With the JSON, the CDE's log and the archived files, the answer is a hash comparison, not an argument.

## Git as the CDE

A team that keeps its models in Git ([Chapter 71](../part-10-coordination-in-practice/71-git-and-revisions.md)) already has most of a CDE: every version kept, who changed what and when, and a hash for every file. What it needs is the states, and it can have them with tags and one rule about who makes them:

| CDE | In Git |
| --- | --- |
| Work in progress | A party's branch |
| Shared, P01 | Merged into `main`, after CI has run the BEP's checks ([Chapter 90](../part-13-programming-bonsai/90-validation-in-ci.md)), and tagged `ARC-0001/P01` |
| Published, C01 | An annotated tag `ARC-0001/C01`, made only by the lead appointed party |
| Archived | Every earlier commit and tag: Git never forgets |

```text
$ git tag -a ARC-0001/P01 -m "S1, shared by KMU"
$ git tag -a ARC-0001/C01 -m "A1, published by KMU"
$ git commit -am "ARC: energy review"
$ git tag -a ARC-0001/P02 -m "S1, shared by KMU"
$ git log --oneline --decorate
b340ed5 (HEAD -> main, tag: ARC-0001/P02) ARC: energy review
5e33bac (tag: ARC-0001/P01, tag: ARC-0001/C01) ARC: programme
```

The published file is `git show ARC-0001/C01:RHQ-KMU-A-ZZ-M3-ARC-0001.ifc`, byte for byte the one tagged; Git's own hashes play the part of `cde.json`'s. What Git doesn't give you on its own: a place the client can open without Git, and a rule that only KMU makes C tags. A hosting service's protected tags and branches enforce the second; a release page or an export to the client's portal does the first. And the models' history in Git is only readable if the files are written in a stable order, which the book's build scripts do and an optimised file doesn't ([Chapter 95](../part-14-specialist-domains/95-large-models.md#make-the-file-smaller)).

## Bonsai on a CDE

Whatever the CDE, Bonsai works on files, and three habits keep it honest:

- **Open shared models from *shared*, never from someone's work in progress.** Link them ([Chapter 66](../part-10-coordination-in-practice/66-federating-in-the-viewer.md)) from a synchronised copy of the shared state, so a link always points to the current shared revision.
- **Keep link paths relative**, as [Chapter 65](../part-9-documentation-at-scale/65-drawing-linked-models.md) does, so the same model opens on every party's computer and from the CDE's folder.
- **Record the revision you worked against.** An issue raised against P02 ([Chapter 69](../part-10-coordination-in-practice/69-bcf-and-bcf-servers.md)) should say P02 in its description; a BCF viewpoint is only meaningful against the model it was taken on.

## From the small CDE to a real one

A shared folder with a script is enough to learn the workflow and, for a small team, to run it. A CDE product adds what a folder can't do well: permissions enforced by the server rather than by convention, web access for the client, notifications, review workflows with comments, and the openCDE APIs. What it shouldn't change is the rules:

- **The gate is the BEP.** Whatever the product, sharing should run the same requirements, the register and its IDS files, ideally automatically on upload, or at least before anyone approves.
- **Containers are named in the BEP's pattern**, and the product's metadata fields hold status and revision, not the file name.
- **Published means approved**, by a named role, with a record.
- **Nothing is deleted.** Superseded versions are archived.

## Common problems

**Two versions of the same model are both "the latest".**
: One in a party's folder, one in *shared*. Only the shared or published version is the one to coordinate with; work in progress is nobody else's concern.

**A model was changed after it was published.**
: Its hash no longer matches the record. Publishing is of a specific file; a change is a new revision, shared and published again.

**The CDE accepts files the BEP doesn't allow.**
: Its gate isn't the BEP's. Run the register's checks on upload, or before approval.

**A tool can't talk to the CDE.**
: Check which openCDE APIs and versions each supports. Where there's no common API, fall back to files, with the CDE's own upload and download.

## Checkpoint

No model changes. New: `project/harbour/cde/cde.py`, with `share`, `publish`, `status` and `verify`, and `cde/transmittal.py`.

## Next

[Chapter 100](100-training-a-team.md) is about the people: training a team on Bonsai.
