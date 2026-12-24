---
shots:
- id: 07-1-01
  file: ../images/07-1-01-clip-box-ground-floor.png
  kind: ui
  status: recipe
  checkpoint: 21-spaces
  crop:
  - 1200
  - 580
  - 2780
  - 1720
  wait: 10
  setup: |
    import os, urllib.request, mathutils
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def storey(name):
        return next(s for s in tool.Ifc.get().by_type("IfcBuildingStorey") if s.Name == name)


    def after():
        C.restore_panels()
        C.properties_width(610)
        for o in bpy.context.view_layer.objects:
            o.select_set(False)
        bpy.context.view_layer.objects.active = None
        bpy.ops.bim.add_clip_box_for_source(source_kind="SPATIAL", source_id=str(storey("Erdgeschoss").id()))
        for o in bpy.context.view_layer.objects:
            o.select_set(False)
        C.view((6, 5, 1.5), azimuth=-35, elevation=35, distance=24, overlays=True)
        return None


    bpy.app.timers.register(after, first_interval=1.5)
  teardown: |
    win, area, region = C.v3()
    r3d = area.spaces[0].region_3d
    r3d.use_clip_planes = False
    area.spaces[0].shading.type = "SOLID"
    C.unsolo()
    C.restore_panels()
- id: 07-1-02
  file: ../images/07-1-02-clip-box-panel.png
  kind: ui
  status: recipe
  checkpoint: 21-spaces
  crop: properties
  wait: 10
  cut_top: 150
  trim: 16
  scale: 2
  setup: |
    import os, urllib.request, mathutils
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def storey(name):
        return next(s for s in tool.Ifc.get().by_type("IfcBuildingStorey") if s.Name == name)


    def after():
        C.restore_panels()
        C.properties_width(610)
        for o in bpy.context.view_layer.objects:
            o.select_set(False)
        bpy.context.view_layer.objects.active = None
        bpy.ops.bim.add_clip_box_for_source(source_kind="SPATIAL", source_id=str(storey("Erdgeschoss").id()))
        C.open_panels(["BIM_PT_tab_sandbox"], ["BIM_PT_tab_sandbox", "BIM_PT_clip_box"])
        C.tab("QUALITY")
        import bonsai.bim.handler as H
        H.refresh_ui_data()
        C.solo(["BIM_PT_clip_box"])
        C.pscroll(-3000)
        return None


    bpy.app.timers.register(after, first_interval=1.5)
  teardown: |
    win, area, region = C.v3()
    r3d = area.spaces[0].region_3d
    r3d.use_clip_planes = False
    area.spaces[0].shading.type = "SOLID"
    C.unsolo()
    C.restore_panels()
- id: 07-1-03
  file: ../images/07-1-03-clipping-plane.png
  kind: ui
  status: recipe
  checkpoint: 21-spaces
  crop:
  - 1400
  - 540
  - 2650
  - 1420
  wait: 10
  setup: |
    import os, urllib.request, mathutils
    url = "https://www.ifcwiki.org/images/e/e3/AC20-FZK-Haus.ifc"
    root = C._project_dir()
    root = os.path.dirname(root) if os.path.basename(root) == "samples" else root
    sample = os.path.join(root, "samples", "AC20-FZK-Haus.ifc")
    if not os.path.exists(sample):
        os.makedirs(os.path.dirname(sample), exist_ok=True)
        urllib.request.urlretrieve(url, sample)
    bpy.ops.bim.load_project(filepath=sample)


    def storey(name):
        return next(s for s in tool.Ifc.get().by_type("IfcBuildingStorey") if s.Name == name)


    def after():
        C.restore_panels()
        C.properties_width(610)
        for o in bpy.context.view_layer.objects:
            o.select_set(False)
        bpy.context.view_layer.objects.active = None
        p = tool.Project.get_project_props()
        mesh = bpy.data.meshes.new(name="ClippingPlane")
        mesh.from_pydata([(-0.5, -0.5, 0), (0.5, -0.5, 0), (0.5, 0.5, 0), (-0.5, 0.5, 0)], [], [(0, 1, 2, 3)])
        plane = bpy.data.objects.new("ClippingPlane", mesh)
        plane.show_in_front = True
        bpy.context.collection.objects.link(plane)
        plane.matrix_world = mathutils.Matrix.Translation((6, 5, 2.5)) @ mathutils.Euler((0, 1.5708, 0)).to_matrix().to_4x4()
        p.clipping_planes.add().obj = plane
        from bonsai.bim.module.project.decorator import ClippingPlaneDecorator
        ClippingPlaneDecorator.install(bpy.context)
        win, area, region = C.v3()
        with bpy.context.temp_override(window=win, area=area, region=region):
            bpy.ops.bim.refresh_clipping_planes("INVOKE_DEFAULT")
        plane.scale = (7, 12, 1)
        from bonsai.bim.module.project.operator import RefreshClippingPlanes
        RefreshClippingPlanes.refresh_clipping_planes(None, bpy.context)   # what its modal does when a plane moves
        plane.hide_set(True)   # H, to see into the cut; it still clips while hidden
        C.view((6, 5, 1.8), azimuth=115, elevation=18, distance=20, overlays=True)
        return None


    bpy.app.timers.register(after, first_interval=1.5)
  teardown: |
    win, area, region = C.v3()
    r3d = area.spaces[0].region_3d
    r3d.use_clip_planes = False
    area.spaces[0].shading.type = "SOLID"
    C.unsolo()
    C.restore_panels()
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [4 · Inspecting a building in plan, section and 3D](../../v1-5-part-01/004.md).


# 7.1 Clip boxes and section cutaways

<!-- The tested-on snippet, with its link one folder deeper: this chapter is a folder (CONTRIBUTING.md). -->
<div class="tested-on" markdown>
**Tested on** Bonsai 0.9.0post1 · Blender 5.2 · steps in Bonsai run on Windows, command-line scripts on Windows and Linux, macOS untested · checked 2026-12-10.
Using a newer release? Steps may differ; see [This edition](../../about/edition.md).
</div>

A building is a box with everything interesting inside it. Hiding storeys in the Outliner (Chapter 7) works, but often you want to cut the model open: look down into one floor with the walls cut at a set height, or slice the house in half to see how the floors and roof meet. Bonsai has three ways to do it, all of which change only the view, never the IFC file:

| Tool | Cuts | Use it for |
| --- | --- | --- |
| **Clip box** | Everything outside a box, with the cut faces filled | One storey, one room, one part of a large model |
| **Clipping planes** (++shift+c++ in the Explore tool) | Everything on one side of up to six planes | A quick section through the building |
| **Temporary section cutaway** | Everything on one side of a plane, through the materials | Presentation views in Material Preview or rendered |

This sub-chapter uses the same sample house as Chapter 7, [AC20-FZK-Haus](../../downloads/AC20-FZK-Haus.ifc). Open it, and close it without saving when you're done.

## Clip boxes

The clip box tools are in *Properties › Quality and Coordination › Sandbox › Clip Box*. The Sandbox panel says it's *more experimental than usual*: the tools work, but their layout may change in a later release.

### Show one storey

1. In *Properties › Quality and Coordination*, open **Sandbox**, then **Clip Box**.
2. Click the arrow at the right end of **Add Clip Box**. It lists what a box can be fitted to.
3. Choose **Clip Spatial Element**. A dialog asks which one: choose **Erdgeschoss**, the ground floor, and click **OK**.

Bonsai adds a box around everything in the ground floor and turns clipping on. Everything outside the box disappears, and where the box cuts through a wall or slab, the cut is filled in black:

![Screenshot 07-1-01 · The ground floor of AC20-FZK-Haus in a clip box, with the cut walls capped](../images/07-1-01-clip-box-ground-floor.png){ width="790" }

The box itself is an empty, drawn as dotted edges, and the panel lists it, named after its source:

![Screenshot 07-1-02 · The clip box in the panel](../images/07-1-02-clip-box-panel.png){ width="610" }

| Control | What it does |
| --- | --- |
| **Enable Clipping** | Turns the clipping on and off. Your box stays |
| **Show Caps** | Fills the cut faces. On by default. Turn it off if the Viewport gets slow in a large model. The colour is in Bonsai's preferences, under *Colors › Clip Box* |
| Gear | **Only IFC Products**: cap only IFC elements, not other Blender objects (on). **Include Linked IFC**: clip linked models too (off). **Show Face Handles**: the arrows for dragging the box's faces (on) |
| **i** | A reminder of how the face handles work |
| **Add Clip Box** | A 20 m box centred on the 3D cursor. The arrow beside it fits a box to a source instead |
| List | Your boxes. The highlighted one is the one that clips. The two buttons on each row duplicate it and remove it |
| **Location**, **Euler Rotation**, **Scale** | The active box's centre, rotation and size. The scale is half the box's size, so the ground floor box, scale Z 1.88, is 3.76 m tall |

### Change the box

The box is an ordinary empty, so you can change it like any object, or by its handles:

- **Drag a face.** With **Show Face Handles** on, each face of the box has an arrow. Drag it to move that face only; the opposite face stays where it is. To look into the house from above, drag the top face down to about 1.5 m: the walls are now cut at window height, like a plan.
- **Move, rotate or resize it.** Select the box (click its edge, or its name in the Outliner) and use ++g++, ++r++ and ++s++, or type values into the panel.
- **Look straight at a face.** ++ctrl++-click a face handle, and the view turns to face it square on.

### Fit a box to something else

The arrow beside **Add Clip Box** fits a box around any of these:

| Source | The box fits around |
| --- | --- |
| **Clip Spatial Element** | Everything in a site, building or storey |
| **Clip by Class** | Every element of one class, such as all `IfcStair` |
| **Clip Type** | Every occurrence of one type |
| **Clip Material** | Every element with one material |
| **Clip Profile** | Every element using one profile |
| **Clip Drawing Extents** | What a drawing shows: its camera's width, height and depth ([Chapter 29](../../part-5-documentation/29-drawings-and-views/index.md)) |
| **Clip by Status** | Every element with one status, such as *New* or *Existing* |
| **Clip by System**, **Clip by Group**, **Clip by Zone** | Every element in one system, group or zone |

You can keep several boxes, one per storey say, and click one in the list to switch to it.

## Clipping planes

For a quick section, the Explore tool can drop a plane onto any face.

1. Choose the **Explore** tool in the toolbar.
2. Point at the face you want to cut through and press ++shift+c++.

Bonsai places a plane on that face, facing the same way, and cuts away everything on the side it faces. On the face itself that cuts nothing yet: move the plane into the building with ++g++, turn it with ++r++, and press ++shift+f++ to flip it, so it cuts away the other side.

To slice the house in half, point at the outside of the east wall, press ++shift+c++, then press ++g++ ++x++ `-6` ++enter++ to move the plane 6 m west, to the middle of the house. Everything east of it is cut away, and from the east you look into a section through both floors and the roof:

![Screenshot 07-1-03 · A clipping plane across the middle of the house, seen from the east. Bonsai draws the plane in blue](../images/07-1-03-clipping-plane.png){ width="625" }

| Key | What it does |
| --- | --- |
| ++shift+c++ | Adds a plane on the face under the pointer. Up to six planes at once |
| ++shift+f++ | Flips the selected plane |
| ++g++, ++r++ | Moves and turns the selected plane; the cut follows |
| ++x++ | Deletes the selected plane; the cut goes with it |

The planes are listed in *Sandbox › Section Cutaways With Cappings*. There, **Save Clipping Planes** and **Load Clipping Planes** keep a set of planes in a file to reuse, and **Cut** cuts the selected objects' meshes along the planes with the cut faces closed, for a rendered section. **Revert Cut** puts the original meshes back. Use **Revert Cut** before you go on modelling.

## Temporary section cutaways

*Sandbox › Temporary Section Cutaways* cuts the view through the materials, so you see the cut only in **Material Preview** or **Rendered** shading, not in Solid. **Add Temporary Section Cutaway** adds an arrow at the 3D cursor, and everything on the side the arrow points to is hidden. Bonsai adds it pointing down; to cut away the top of a building at the cursor's height, select it and press ++r++ ++x++ `180` ++enter++. The panel also sets the colour of the cut faces and the width of the line along the cut. **Remove Temporary Section Cutaway** takes the selected one away.

For everyday modelling, use a clip box or a clipping plane: they work in any shading mode.

## Common problems

**Everything has disappeared.** A clip box is active and the model is outside it. Turn off **Enable Clipping**, or click the box you want in the list.

**The cut faces aren't filled.** **Show Caps** is off, or the element isn't an IFC element and **Only IFC Products** is on.

**A clipping plane doesn't cut where I put it.** The cut follows the plane when it moves, but it's worked out when the view redraws. Move the mouse over the Viewport.

**The face handles are missing.** Turn on **Show Face Handles** under the gear, and make sure overlays are on.

Next: [Your first native IFC project](../08-first-project.md).
