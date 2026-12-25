"""Blender 5.2, background only. Pass an empty or previously interrupted proof folder after --."""
from hashlib import sha256
from pathlib import Path
import json
import sys
import time

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

s = bpy.context.scene
if not bpy.app.background or s.camera.name != "04-market-hall":
    raise SystemExit("Use the clean RHQ-109-hall.blend in background mode")
root = Path(bpy.data.filepath)
ifc = root.with_name("RHQ-federated-C01.ifc")
out = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
out.mkdir(parents=True, exist_ok=True)
digest = lambda p: sha256(p.read_bytes()).hexdigest()
inputs = [digest(root), digest(ifc)]
lights = [o for o in s.objects if o.type == "LIGHT" and not o.hide_render and o.data.type == "POINT"]
assert len(lights) == 4 and all(o.data.energy == 400 for o in lights)
assert abs(s.view_settings.exposure - .32) < .001 and s.view_settings.view_transform == "AgX"
s.render.engine = "CYCLES"
s.cycles.device = "CPU"
s.cycles.use_adaptive_sampling = False
s.render.resolution_percentage = 100
s.render.resolution_x, s.render.resolution_y = 640, 360
s.render.image_settings.file_format = "JPEG"
s.render.image_settings.quality = 92
s.render.use_overwrite = False
s.render.fps = 24
cam = s.camera
home = cam.location.copy()
sky = s.world.node_tree.nodes.get("Background").inputs['Strength']
base = sky.default_value
sun = s.objects['Sun']
for point in [(69, 7, 0), (69, 7, 3.65), (69, 7, 5.3)]:
    print("Column and rail", point, tuple(world_to_camera_view(s, cam, Vector(point))), flush=True)


def take(key, daylight=True, lamps=True, samples=8, seed=11, denoise=True, travel=0.0):
    target = out / (key + ".jpg")
    log = target.with_suffix(".json")
    recipe = [inputs, key, daylight, lamps, samples, seed, denoise, travel, bpy.app.version_string, "AgX", .32]
    if target.exists() or log.exists():
        if not (target.exists() and log.exists()):
            raise SystemExit(f"Incomplete pair {key}. Isolate both files for inspection before resuming.")
        prior = json.loads(log.read_text())
        if recipe != prior["recipe"] or digest(target) != prior["hash"]:
            raise SystemExit(f"Changed frame or inputs {key}. Use a fresh directory.")
        print("Retained", key, flush=True)
        return
    sun.hide_render = not daylight
    sky.default_value = base if daylight else 0
    for lamp in lights:
        lamp.hide_render = not lamps
    cam.location = home + Vector((-travel, 0, 0))
    s.cycles.use_denoising = denoise
    s.cycles.samples, s.cycles.seed = samples, seed
    s.render.filepath = str(target)
    start = time.perf_counter()
    bpy.ops.render.render(write_still=True)
    report = dict(recipe=recipe, seconds=round(time.perf_counter() - start, 2), hash=digest(target))
    with log.open("x") as f:
        json.dump(report, f, indent=2)
    print("Proof", key, report["seconds"], flush=True)


take("day", lamps=False)
take("lamps", daylight=False)
take("both")
take("raw", samples=1, denoise=False)
take("noisy-a", samples=1)
take("noisy-b", samples=1, seed=31)
# The same seed and a small real camera movement at 24 fps. Keep the first half on interruption.
for frame in range(1, 9):
    take(f"move-{frame:04}", samples=4, travel=(frame - 1) * .025)
    if "--stop-at-four" in sys.argv and frame == 4:
        break
assert inputs == [digest(root), digest(ifc)]
