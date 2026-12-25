---
shots:
- id: 88-01
  file: images/88-01-mcp-pieces.svg
  kind: diagram
  status: manual
  note: project/tools/scripts/mcp_diagram.py
- id: 88-02
  file: images/88-02-bridge-in-the-panel.png
  kind: ui
  status: recipe
  project: harbour
  checkpoint: ARC-28-sustainability
  crop: properties
  cut_top: 150
  trim: 16
  scale: 2
  wait: 3
  setup: |
    # The tool's panel, drawn in the Properties editor so crop: properties can frame it.
    import os, sys
    for name in ("CCW_PT_cap", "CCW_PT_shot"):   # left by an earlier, failed run
        stale = getattr(bpy.types, name, None)
        if stale:
            bpy.utils.unregister_class(stale)
    repo = os.path.dirname(os.path.dirname(C._project_dir()))
    sys.path.insert(0, os.path.join(repo, "project", "tools"))
    import corner_curtain_wall
    if not hasattr(bpy.types.Scene, "corner_curtain_wall"):
        corner_curtain_wall.register()
    from corner_curtain_wall import ui
    clone = type("CCW_PT_shot", (bpy.types.Panel,), {"bl_idname": "CCW_PT_shot", "bl_label": "Corner Curtain Wall",
        "bl_space_type": "PROPERTIES", "bl_region_type": "WINDOW", "bl_context": "scene", "draw": ui.VIEW3D_PT_corner_curtain_wall.draw})
    bpy.utils.register_class(clone)
    bpy.app.driver_namespace["ccw_cap"] = clone
    f = tool.Ifc.get()
    level4 = next(s for s in f.by_type("IfcBuildingStorey") if s.Name == "Level 4")
    from bonsai.core import spatial as spatial_core
    spatial_core.set_default_container(tool.Spatial, container=level4)
    props = bpy.context.scene.corner_curtain_wall
    props.mullion_type = str(next(t for t in f.by_type("IfcMemberType") if t.Name == "MU-60x200").id())
    props.glass_type = str(next(t for t in f.by_type("IfcPlateType") if t.Name == "GL-40").id())
    props.height = 3.0
    props.name = "Level 4 test curtain wall"
    # Step 2's guide: three connected vertices on Level 4, active.
    import bmesh
    z = tool.Root.get_default_container_elevation()
    mesh = bpy.data.meshes.new("Glass line")
    bm = bmesh.new()
    v = [bm.verts.new(p) for p in ((60, 10, z), (60, 0, z), (75, 0, z))]
    bm.edges.new(v[:2]); bm.edges.new(v[1:])
    bm.to_mesh(mesh); bm.free()
    guide = bpy.data.objects.new("Glass line", mesh)
    bpy.context.scene.collection.objects.link(guide)
    C.select(guide)
    C.restore_panels()
    win, screen = C._ws()
    max((a for a in screen.areas if a.type == "PROPERTIES"), key=lambda a: a.x).spaces[0].context = "SCENE"
    C.properties_width(800)
    C.solo(["CCW_PT_shot"])
  teardown: |
    C.unsolo()
    clone = bpy.app.driver_namespace.pop("ccw_cap", None)
    if clone:
        bpy.utils.unregister_class(clone)
    import corner_curtain_wall
    corner_curtain_wall.unregister()
    C.restore_panels()
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [138 · Making a Bonsai tool available to an AI assistant](../v1-5-part-17/138.md).

# 88. An MCP server for Bonsai: giving your tool to AI agents

--8<-- "tested-on.md"

An AI agent that can read a model and call tools is useful on a BIM project in a narrow, real way: "find every curtain wall on Level 4", "which types could I use for mullions?", "put a corner curtain wall along these points". The **Model Context Protocol** (MCP) is how agents are given tools: a small server tells the agent what tools exist and what each takes, and runs them when the agent asks. This chapter gives the corner curtain wall tool to agents through an MCP server of its own, with the guardrails a model that real people depend on needs. By the end, an agent session will have read the Rheinhafen Quarter's model, built a curtain wall on Level 4, and been refused twice: once by the office's information requirements and once by geometry, without leaving anything behind.

## Concepts

### How the pieces connect

![Diagram 88-01 · The agent reaches Bonsai's model through the MCP client, the office's server and a bridge in Blender, with a guardrail at each step](images/88-01-mcp-pieces.svg)

- The **MCP client** is whatever hosts the agent: a coding assistant in a terminal, a desktop chat app, an IDE. It starts the MCP server as a program and talks to it over its standard input and output, one JSON message per line.
- The **MCP server**, `mcp_server.py`, is a plain Python program outside Blender. It lists the tools with a schema for each, checks every call's arguments against that schema, and passes valid calls on.
- The **bridge** runs inside Blender, started from the tool's panel. It listens on the local machine only, checks a secret token, and does each job on Blender's main thread, the only place Bonsai's model may be touched.

Splitting it this way keeps Blender's side tiny and lets the server be tested without Blender at all.

### Existing servers, and why this one

Two Bonsai MCP servers were tested on Bonsai 0.9 for this chapter, on 5 December 2026, against a curtain wall model:

| Server | Tested at | Result |
| --- | --- | --- |
| [Bonsai-mcp](https://github.com/JotaDeRodriguez/Bonsai_mcp) | commit `1d8478f` | 10 of 10 commands worked: project info, entities, structure, properties, quantities, selection, georeferencing, code execution |
| [IFC-Bonsai-MCP](https://github.com/Show2Instruct/ifc-bonsai-mcp) | commit `6215493` | 9 of 9 calls returned success, but one result was wrong |

The findings are the case for writing a small server of your own:

- **A tool reported the wrong result.** IFC-Bonsai-MCP's `create_wall` made a correct 4.0 m wall, but `get_wall_properties` read its length back as 1.0 m, the tool's default. An agent that trusts the read-back would "fix" a correct wall.
- **One call uses an API Bonsai 0.9 doesn't have** (`tool.Selection`).
- **Its installer writes into Blender's own Python**, including a separate IfcOpenShell that can shadow the one Bonsai ships.
- **They can't run side by side**: both, and the standard Blender MCP add-on, register the same operator and port.
- **Both expose arbitrary Python execution**, which makes every other guardrail optional for the agent.

None of them knows the office's tools or its information requirements. That's the gap: not a general "drive Blender" server, but a few typed, checked tools for the jobs the office has decided agents may do.

Agents can also run *inside* Blender, in a terminal in a Blender area. Such set-ups weren't tested for this book; whatever hosts the agent, it reaches Bonsai through an MCP server like this one.

### The guardrails

| Guardrail | Where | What it stops |
| --- | --- | --- |
| **No code execution** | The tool list | The agent can only do what a tool does |
| **Typed inputs**, checked before anything reaches Blender | `mcp_server.py` | Malformed or out-of-range calls: 300 m walls, 1-point glass lines, unknown arguments |
| **Read-only by default** | The bridge | Edits, unless the user started the bridge with **Start, With Edits** |
| **A token** | The bridge | Other programs on the machine driving Blender |
| **IDS after every edit** | The edit operator | Results that break the office's requirements: removed before they're loaded |
| **Bonsai's undo** | The edit operator | Anything else the user doesn't like: ++ctrl+z++ |

## The bridge

![Screenshot 88-02 · The tool's panel at version 1.1.0: below Add Corner Curtain Wall, the bridge's box, off, with its two buttons, Start, Read-Only and Start, With Edits](images/88-02-bridge-in-the-panel.png){ width="800" }

[`bridge.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/corner_curtain_wall/bridge.py) uses only Python's standard library:

*Blender Python · Studio extension process · stop the bridge after the trial*

```python
--8<-- "project/tools/corner_curtain_wall/bridge.py"
```

A thread accepts connections and waits for requests; it never touches Blender. Each request goes onto a queue, and `process` handles the queue on the main thread. In Blender a timer calls it ten times a second. Read and edit commands are kept apart, and an edit is refused unless the bridge was started with edits allowed. `secrets.compare_digest` compares the token in constant time, so it can't be guessed one character at a time.

**Every request gets an answer.** The first version of the bridge had a gap: a client's request waited for the main thread, and if the bridge was stopped (the extension turned off, Blender closing) before the next timer tick, nothing ever answered it. Now each request has an ID and a deadline, 30 s unless it asks for another. One that's still waiting at its deadline is answered *expired* and never runs, however late the timer comes. `stop` answers everything still waiting *shutdown* and runs none of it; a request already running finishes first, because both hold the same lock. Each answer says whether the edit was **applied**: `true` it was, `false` it wasn't, `null` it raised partway and may have changed part of the model. That last case, and a dropped connection with no answer at all, are why a client must never simply send an edit again: it checks the model first. [`tests/test_bridge.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/corner_curtain_wall/tests/test_bridge.py) queues a read and an edit, stops the bridge before the timer runs, and checks both clients get *shutdown* within seconds and neither command ran; and that an expired edit doesn't run on a late tick.

The token and port go in a small JSON file in the system's temporary folder, created so that only the user who started Blender can read it. The MCP server reads it there.

The commands, in [`commands.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/corner_curtain_wall/commands.py), are ordinary functions that take and return JSON values: `model_summary`, `list_types`, `find_elements` (a selector query, [Chapter 83](83-ifcopenshell-python.md#selector-queries), at most 200 results), `get_element`, and the one edit, `add_corner_curtain_wall`.

## The edit, with its guard

The edit runs a second operator, the same tool driven by values instead of a guide mesh. Because it's a `tool.Ifc.Operator` ([Chapter 86](86-operators-panels-properties.md)), the user can undo it like anything they did themselves:

*External Python or extension core · evaluate the guard against the proposed elements*

```python
def guard_failures(model, elements, ids_path=GUARD):
    """The new elements that fail the guard IDS, as (specification, element name) pairs."""
    from ifctester import ids

    specification = ids.open(str(ids_path))
    specification.validate(model)
    new = set(elements)
    return [(spec.name, element.Name) for spec in specification.specifications
            for element in spec.failed_entities if element in new]


class AddCornerCurtainWallFromPoints(bpy.types.Operator, tool.Ifc.Operator):
    """The same tool, driven by values instead of a guide: for scripts and the bridge. After
    building, the new elements are checked against the guard IDS; if any fail, they're removed
    again and nothing is loaded."""
    bl_idname = "corner_curtain_wall.add_points"
    bl_label = "Add Corner Curtain Wall from Points"
    bl_options = {"REGISTER", "UNDO", "INTERNAL"}

    arguments: bpy.props.StringProperty(description="JSON: storey, points, height, mullion_type, glass_type, "
                                                    "module, name; the storey and types by GlobalId")

    def _execute(self, context):
        import json
        import ifcopenshell.api.root

        last_result.clear()
        model = tool.Ifc.get()
        args = json.loads(self.arguments)
        try:
            wall = add_corner_curtain_wall(
                model, model.by_guid(args["storey"]), args["points"], float(args["height"]),
                model.by_guid(args["mullion_type"]), model.by_guid(args["glass_type"]),
                module=float(args.get("module", 1.35)), name=args.get("name", "Curtain wall"))
        except (CornerError, RuntimeError, KeyError) as error:
            last_result.update(ok=False, error=str(error))
            self.report({"ERROR"}, str(error))
            return {"CANCELLED"}
        parts = list(ifcopenshell.util.element.get_decomposition(wall))
        failures = guard_failures(model, [wall] + parts)
        if failures:
            for element in parts + [wall]:
                ifcopenshell.api.root.remove_product(model, product=element)
            last_result.update(ok=False, error="the new curtain wall failed the guard IDS and was removed",
                               failures=failures[:10])
            self.report({"ERROR"}, last_result["error"])
            return {"CANCELLED"}
        load([wall] + parts)
        last_result.update(ok=True, global_id=wall.GlobalId, name=wall.Name, parts=len(parts))
```

After building, it checks the new elements against [`guard.ids`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/corner_curtain_wall/guard.ids), the office's requirements for curtain walls, written with IfcTester as in [Chapter 80](../part-12-construction-and-operation/80-handover-brick-digital-twins.md#say-whats-required-the-handover-ids):

- every curtain wall is external;
- every member that's part of a curtain wall is aluminium;
- every plate that's part of a curtain wall is glass.

The existing model passes all three: 4 curtain walls, 208 members and 176 plates. If the new elements fail, they're removed again before any Blender object is made, and the agent is told which rule failed and on what. The IDS is a file, so the office can tighten it without touching the code.

## The MCP server

[`mcp_server.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/corner_curtain_wall/mcp_server.py) is about 170 lines and needs nothing beyond Python's standard library. Each tool is described by name, a title, a description written for the agent, a JSON Schema for its input and **annotations**, which tell the client whether a tool only reads:

*Server tool description · data only*

```python
    {"name": "add_corner_curtain_wall", "title": "Add corner curtain wall",
     "description": "Build a curtain wall along a glass line (plan points in metres, every corner a right angle), "
                    "glazed at its corners, in a storey, with a mullion type and a glass type, all given by "
                    "GlobalId. The result is checked against the office's IDS and removed if it fails. The user "
                    "can undo it in Bonsai. Refused unless the user started the bridge with edits allowed.",
     "inputSchema": {"type": "object", "properties": {
         "storey": {"type": "string", "description": "GlobalId of the storey"},
         "points": {"type": "array", "items": POINT, "minItems": 2, "maxItems": 50},
         "height": {"type": "number", "minimum": 0.5, "maximum": 20},
         "mullion_type": {"type": "string"}, "glass_type": {"type": "string"},
         "module": {"type": "number", "minimum": 0.3, "maximum": 6, "default": 1.35},
         "name": {"type": "string", "maxLength": 100}},
         "required": ["storey", "points", "height", "mullion_type", "glass_type"], "additionalProperties": False},
     "annotations": {"readOnlyHint": False, "destructiveHint": False, "idempotentHint": False}}
```

The description is part of the interface. It tells the agent what the tool needs ("all given by GlobalId"), what happens ("checked against the office's IDS"), and what the user controls ("Refused unless the user started the bridge with edits allowed"). An agent reads that, and an agent that's told the rules asks for permission instead of trying the call and failing.

The protocol itself is small. The server answers `initialize` with the protocol version and its capabilities, `tools/list` with the tools, and `tools/call` by checking the arguments and calling the bridge:

*External Python · server process · test with a private request folder*

```python
def respond(message):
    """The reply to one JSON-RPC message, or None for a notification."""
    method, message_id, params = message.get("method"), message.get("id"), message.get("params") or {}
    if message_id is None:
        return None                                              # notifications need no reply
    if method == "initialize":
        asked = params.get("protocolVersion")
        return result(message_id, {
            "protocolVersion": asked if asked in PROTOCOLS else PROTOCOLS[0],
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": NAME, "version": VERSION},
            "instructions": "Tools for the IFC model open in Bonsai. Read before you edit: find the storey and "
                            "the types first. Edits need the user's permission in Blender, are checked "
                            "against the office's IDS, and can be undone by the user."})
    if method == "ping":
        return result(message_id, {})
    if method == "tools/list":
        return result(message_id, {"tools": TOOLS})
    if method == "tools/call":
        tool, args = BY_NAME.get(params.get("name")), params.get("arguments") or {}
        if tool is None:
            return error(message_id, -32602, f"unknown tool {params.get('name')!r}")
        if problem := check(tool["inputSchema"], args):
            return result(message_id, {"content": [{"type": "text", "text": problem}], "isError": True})
        try:
            value = call_bridge(tool["name"], args)
        except Exception as failure:                             # reported to the agent, which can try again
            return result(message_id, {"content": [{"type": "text", "text": str(failure)}], "isError": True})
        return result(message_id, {"content": [{"type": "text", "text": json.dumps(value)}],
                                   "structuredContent": value, "isError": False})
    return error(message_id, -32601, f"no method {method!r}")
```

A failing tool call isn't a protocol error: it's a result with `isError` set and the reason as text, so the agent sees it and can correct itself. Only a malformed message or an unknown method gets a JSON-RPC error.

## Tests without Blender

[`tests/test_mcp.py`](https://github.com/chadjosewski/bonsai-book-development/blob/main/project/tools/corner_curtain_wall/tests/test_mcp.py) runs the real bridge with stand-in commands, and the real server as its own process, and talks to it as a client would. It checks the handshake and the tool list; a read-only call; that edits are refused when the bridge is read-only and work when it isn't; that four kinds of bad arguments never reach the bridge; a wrong token; and an unknown method. With the earlier tests and the bridge's own three, 28 pass in about 16 s.

## A session

The extension, now version 1.1.0 with the bridge and server added, was built, installed and run in Blender with `ARC-28-sustainability.ifc` open and the bridge started **With Edits**. A small client program played the agent's part, starting the server and making the calls an agent makes, in order:

```text
< initialize {"name": "corner-curtain-wall", "version": "1.1.0"} 2025-06-18
< tools ['model_summary', 'list_types', 'find_elements', 'get_element', 'add_corner_curtain_wall']
> model_summary {}
< {"schema": "IFC4", "elements": 1369, "most_common": {"IfcMember": 243, …}, "storeys": [{"name": "B1", …}, …]}
> list_types {}
< {"mullion_types": [{"name": "MU-60x200", …}, {"name": "TM-100x250", …}], "glass_types": [{"name": "GL-40", …}]}
> add_corner_curtain_wall {"storey": "36vrnb_fPL3wz6$c4a5w2e", "points": [[60, 10], [60, 0], [75, 0]], "height": 3.0, …}
< {"ok": true, "global_id": "0tylwlioD71P_VHdrqxjbV", "name": "Level 4 agent curtain wall", "parts": 40}
> add_corner_curtain_wall {"storey": "36vrnb_fPL3wz6$c4a5w2e", "points": [[80, 10], [80, 0], [95, 0]], "mullion_type": "0FjAJDDVLVm9N$NgGjuY5y", …}
< ERROR RuntimeError: the new curtain wall failed the guard IDS and was removed: [('Mullions and transoms of a curtain wall are aluminium', 'Level 4 timber attempt run 2 mullion 3'), …]
> add_corner_curtain_wall {… "points": [[80, 10], [80, 0], [95, 3]] …}
< ERROR RuntimeError: every corner must be a right angle
> get_element {"global_id": "0tylwlioD71P_VHdrqxjbV"}
< {"class": "IfcCurtainWall", "name": "Level 4 agent curtain wall", "storey": "Level 4", "property_sets": {"Pset_CurtainWallCommon": {"IsExternal": true}}, "parts": 40}
> find_elements {"query": "IfcCurtainWall, location=\"Level 4\""}
< {"count": 1, "elements": [{"name": "Level 4 agent curtain wall", …}], "truncated": false}
```

(trimmed). The whole session took a second. The second attempt asked for the timber roof truss type as mullions, a plausible mistake for an agent picking from a list. It was built, failed the guard and was removed. The third had a corner that wasn't square and was refused before anything was built. Afterwards Level 4 has exactly one new curtain wall, and the agent confirmed it by reading the model rather than trusting its own report. That last step is the lesson of IFC-Bonsai-MCP's wrong read-back: **verify edits against the model**.

## Connecting a real agent

Install the extension ([Chapter 87](87-packaging-an-extension.md)). Its folder, `<profile>/extensions/user_default/corner_curtain_wall`, contains `mcp_server.py`. Register that with your MCP client as a stdio server that runs it with any Python 3.10 or newer. Most clients take a configuration like:

```json
{
  "mcpServers": {
    "corner-curtain-wall": {
      "command": "python",
      "args": ["/path/to/extensions/user_default/corner_curtain_wall/mcp_server.py"]
    }
  }
}
```

Then, in Blender, open the sidebar's **Curtain Wall** tab and start the bridge, **Read-Only** until you want the agent to build something. The panel shows the bridge's port and whether edits are allowed, and **Stop Agent Bridge** ends it. Nothing reaches Blender while it's stopped: the server tells the agent to ask you to start it.

## Common problems

**"Bonsai's agent bridge isn't running".**
: Start it in the Curtain Wall tab. If it is running, the server and Blender are looking at different temporary folders: set `CCW_BRIDGE_FILE` to the same path for both.

**Every call waits, then times out.**
: Blender is busy, or its timers aren't running: a modal operator is open, or Blender is in the background without anything calling `process`. Finish what Blender is doing.

**"edits are turned off in the bridge".**
: As intended. Stop the bridge and start it **With Edits** when you want the agent to build.

**The agent says it built something, and it isn't there.**
: Read the model. A refused or removed edit is reported as an error; if the agent's client hid that, ask it to show tool results.

**Two MCP add-ons fight over a port.**
: This bridge picks a free port each time and writes it to its file, so it doesn't clash with servers that use 9876. Other add-ons may still clash with each other.

## Checkpoint

No model changes: the Level 4 wall was a test. `project/tools/corner_curtain_wall/` now has `bridge.py`, `commands.py`, `mcp_server.py`, `guard.ids` and their tests, and its manifest says 1.1.0.

## Next

[Chapter 89](89-ifcpatch-recipes.md) turns to IfcPatch recipes, the other way a practice packages its scripts.
