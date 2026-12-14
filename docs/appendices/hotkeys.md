# Hotkeys

--8<-- "tested-on.md"

Hotkeys depend on where the pointer is. Unless noted, these assume the pointer is over the 3D Viewport.

## Bonsai's IFC-aware replacements

Bonsai replaces these Blender hotkeys so the IFC data stays in step. Prefer them to the equivalent Blender menu items.

| Key | Action |
| --- | --- |
| ++ctrl+n++ | **New Project** menu: the New IFC Project choices, under shorter names, and Blender's own templates |
| ++ctrl+s++ | Save IFC Project (also saves the `.blend` if one was saved before) |
| ++g++ | IFC Move (also picks up every part of an assembly) |
| ++shift+d++ | IFC Duplicate |
| ++alt+d++ | IFC Duplicate Linked |
| ++ctrl+shift+d++ | IFC Duplicate and Move Linked Aggregate |
| ++ctrl+j++ | IFC Join |
| ++ctrl+v++ | IFC Paste |
| ++tab++ | Next IFC interaction mode: Object, Item, Edit. In Edit Mode, saves and returns to Object Mode |
| ++space++ | IFC Direct Profile Edit (enter or leave profile and axis editing) |
| ++esc++ | Leave Item or Edit Mode without saving, hide openings, cancel a parametric edit |
| ++x++ | IFC Delete. For an IFC element this removes it from the IFC model, not just from the view; it may still ask for confirmation when you delete several at once |
| ++shift+x++ | IFC Delete (global). For IFC elements, the same as ++x++; the *global* only makes a difference for plain Blender objects, which it removes from every scene |
| ++delete++ | IFC Delete without confirmation. Removes IFC elements from the model, as ++x++ does |
| ++shift+delete++ | IFC Delete without confirmation (global). For IFC elements, the same as ++delete++ |
| ++h++ | Hide. To take an element out of view for a while, hide it (++alt+h++ shows everything again); don't delete it |
| ++p++ | IFC Separate (in mesh edit mode) |
| ++x++ / ++delete++ over the Outliner | IFC Delete |
| ++ctrl+v++ over the Outliner | IFC Paste |
| ++ctrl+tab++ | Switch between the last two Properties tabs (pointer over Properties) |

Individual tools, such as the Wall tool and the Annotation tool, have more hotkeys. They're shown in the Status Bar while the tool is active.

## Blender keys used in this book

| Key | Action |
| --- | --- |
| ++middle-button++ drag | Orbit |
| ++shift++ + ++middle-button++ drag | Pan |
| Wheel | Zoom |
| ++numpad-7++ / ++numpad-1++ / ++numpad-3++ | Top / front / right view (++ctrl++ for the opposite) |
| ++numpad-5++ | Perspective ↔ orthographic |
| ++numpad-decimal++ | Frame selected |
| ++home++ | Frame all |
| ++numpad-slash++ | Local view on/off |
| ++shift+w++ | Walk mode (with the Explore tool) |
| ++a++ / ++alt+a++ | Select all / none |
| ++h++ / ++shift+h++ / ++alt+h++ | Hide selected / hide unselected / show all |
| ++alt+z++ | X-Ray |
| ++g++ / ++r++ / ++s++ | Move / rotate / scale, then ++x++ ++y++ ++z++ to constrain and type a value |
| ++shift+tab++ | Snapping on/off |
| ++t++ / ++n++ | Toolbar / sidebar on/off |

## Bonsai Viewer

The Viewer's keys ([Chapter 2.1](../part-1-foundations/02-installation/1-bonsai-viewer.md)). They're fixed in 0.9.0post1. Most work when the viewport has focus; the ++ctrl+shift++ measuring keys work anywhere in the window.

| Key | Does |
| --- | --- |
| ++f++ / ++home++ | Frame the selection / frame everything |
| ++p++ | Perspective / orthographic |
| ++z++ ++x++ ++y++ | Top, front and right views; with ++shift++, bottom, back and left |
| ++shift+f++ | Fly mode: ++w++ ++a++ ++s++ ++d++ to move, ++e++ / ++q++ up and down, hold ++shift++ for speed, scroll wheel to change speed, ++esc++ to leave |
| ++h++ / ++shift+h++ / ++alt+h++ | Hide selected / isolate selected / show all |
| ++alt+x++ | X-ray |
| ++k++ / ++shift+k++ | Section tool on/off / remove all section planes. In the tool, ++delete++ removes a plane |
| ++l++ or ++ctrl+shift+l++ | Distance, angle and area by points. ++backspace++ removes the last point |
| ++a++ or ++ctrl+shift+a++ | Surface area by faces. ++alt++-click adds one triangle |
| ++v++ or ++ctrl+shift+v++ | Volume of the selection |
| ++esc++ | Leave the active tool |
