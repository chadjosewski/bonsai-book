"""Read a projected boundary exchange with Shapely, independently of the authoring application."""
import sys
import json
from pathlib import Path
from shapely.geometry import shape

row=json.loads(Path(sys.argv[1]).read_text())
field,wall,glass=[shape(row[key]) for key in ("field","opaque","window")]
lost=field.symmetric_difference(wall.union(glass)).area
overlap=wall.intersection(glass).area
print(row["fill"],"missing or excess",round(lost,4),"overlap",round(overlap,4),"m2")
if lost>1e-6 or overlap>1e-6:
    sys.exit(1)
