"""Blender 5.2. Open a fresh copy of the hall as for hall_proof.py and use a fresh output folder."""
from pathlib import Path
import sys
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

s = bpy.context.scene
assert bpy.app.background and s.camera.name == "04-market-hall"
out = Path(sys.argv[sys.argv.index("--")+1]).resolve()
out.mkdir(parents=True, exist_ok=True)
r = s.render
r.engine = "CYCLES"
r.resolution_x, r.resolution_y, r.resolution_percentage = 640, 360, 100
r.image_settings.file_format = "JPEG"
r.image_settings.quality = 92
s.cycles.samples, s.cycles.seed = 8, 11
s.cycles.use_adaptive_sampling = False
s.cycles.use_denoising = True
cam = s.camera


def view(key):
    bpy.context.view_layer.update()
    print("Camera", tuple(cam.location), cam.data.lens, cam.data.shift_y)
    for pt in [(69,7,0), (69,7,3.65), (69,7,5.3), (80,3.6,.9), (78,2.7,.9)]:
        x,y,d = world_to_camera_view(s, cam, Vector(pt))
        print(key, pt, round(x*640), round(360*(1-y)), round(d,3))
    target = out / (key + ".jpg")
    if target.exists():
        raise FileExistsError(target)
    r.filepath = str(target)
    bpy.ops.render.render(write_still=True)


r.use_border = r.use_crop_to_border = True
r.resolution_percentage = 400
r.border_min_x, r.border_max_x = .59, .75
r.border_min_y, r.border_max_y = .14, .55
view("support")
r.use_border = r.use_crop_to_border = False
r.resolution_percentage = 100
study = bpy.data.collections.new("Trial only")
s.collection.children.link(study)


def block(name, xyz, dims, color):
    x,y,z = (d/2 for d in dims)
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),
                      (-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)], [],
                     [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
    ob = bpy.data.objects.new(name, mesh)
    ob.location = xyz
    study.objects.link(ob)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.node_tree.nodes.get("Principled BSDF").inputs["Base Color"].default_value = (*color,1)
    ob.data.materials.append(mat)


block("Counter", (79,3.15,.45), (2,.90,.90), (.32,.15,.048))
for x in (78.4,79,79.6):
    block("Tray", (x,3.23,.93), (.53,.65,.06), (.65,.36,.12))
    for y in (2.93,3.53):
        block("Lip", (x,y,1.0), (.53,.05,.08), (.43,.19,.065))
view("trial04")
cam.location = (83,6,1.60)
cam.data.lens = 28
cam.rotation_euler = Vector((-1,0,0)).to_track_quat('-Z','Y').to_euler()
view("trial15")
# Re-aim horizontally to show the full front. Preserve height and the level horizon.
cam.rotation_euler = Vector((-4,-2.85,0)).to_track_quat('-Z','Y').to_euler()
cam.data.shift_y = -.08
view("check15")


cam.rotation_euler = Vector((-4,-1.18,0)).to_track_quat('-Z','Y').to_euler()
cam.data.shift_y = 0
view("revised15")
