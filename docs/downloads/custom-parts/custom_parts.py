"""Build three independent IFC4 teaching studies. No input model is edited.

Run with IfcOpenShell 0.9.0.post1 and NumPy. All dimensions are in metres.
The hall examples contain the perimeter walls to the eaves and their windows
only. The separate door study includes an optional canopy. These are teaching
objects, not fabrication data or a replacement for the issued project.
SPDX-License-Identifier: GPL-3.0-or-later
"""
import argparse
import json
from math import cos, pi, sin
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5

import ifcopenshell as ifc
import ifcopenshell.api.aggregate as aggregate
import ifcopenshell.api.context as context
import ifcopenshell.api.feature as feature
import ifcopenshell.api.geometry as geom
import ifcopenshell.api.material as material
import ifcopenshell.api.pset as pset
import ifcopenshell.api.root as root
import ifcopenshell.api.spatial as spatial
import ifcopenshell.api.style as style
import ifcopenshell.api.type as types
import ifcopenshell.api.unit as unit
import numpy as np


class Study:
    def __init__(self, name):
        m = self.model = ifc.file(schema="IFC4")
        self.name = name
        project = self.entity("IfcProject", name + " | teaching study")
        unit.assign_unit(m, units=[unit.add_si_unit(m, unit_type=k + "UNIT")
                                   for k in ("LENGTH", "AREA", "VOLUME")])
        model = context.add_context(m, context_type="Model")
        plan = context.add_context(m, context_type="Plan")
        self.body = context.add_context(m, context_type="Model", parent=model,
                                        context_identifier="Body", target_view="MODEL_VIEW")
        self.profile = context.add_context(m, context_type="Model", parent=model,
                                           context_identifier="Profile", target_view="ELEVATION_VIEW")
        self.plan = context.add_context(m, context_type="Plan", parent=plan,
                                        context_identifier="Body", target_view="PLAN_VIEW")
        site = self.entity("IfcSite", name + " site")
        self.building = self.entity("IfcBuilding", name)
        for parent, child in [(project, site), (site, self.building)]:
            aggregate.assign_object(m, relating_object=parent, products=[child])
            self.place(child)
        self.finishes = {}

    def entity(self, kind, name, predefined=None):
        product = root.create_entity(self.model, ifc_class=kind, name=name, predefined_type=predefined)
        # Fixture IDs only. A retained wall or opening keeps its key across both studies.
        key = f"bonsai-book/studies/{self.name}/{kind}/{name}"
        product.GlobalId = ifc.guid.compress(uuid5(NAMESPACE_URL, key).hex)
        return product

    def place(self, product, x=0., y=0., z=0., angle=0.):
        c, s = round(cos(angle), 12), round(sin(angle), 12)
        matrix = np.array([[c, -s, 0., x], [s, c, 0., y],
                           [0., 0., 1., z], [0., 0., 0., 1.]])
        geom.edit_object_placement(self.model, product=product, matrix=matrix)

    def storey(self, name, z):
        level = self.entity("IfcBuildingStorey", name)
        level.Elevation = z
        aggregate.assign_object(self.model, relating_object=self.building, products=[level])
        self.place(level, z=z)
        return level

    def properties(self, obj, name, **values):
        p = pset.add_pset(self.model, product=obj, name=name)
        pset.edit_pset(self.model, pset=p, properties=values)

    def finish(self, name, items):
        m = self.model
        if name not in self.finishes:
            red, green, blue = {"Brick": (.49, .16, .075), "Steel": (.06, .085, .11),
                                "Aluminium": (.26, .31, .32), "Glass": (.39, .68, .76)}[name]
            surface = style.add_style(m, name=name)
            style.add_surface_style(m, style=surface, ifc_class="IfcSurfaceStyleShading",
                                    attributes={"SurfaceColour": {"Name": None, "Red": red,
                                                "Green": green, "Blue": blue},
                                                "Transparency": .72 if name == "Glass" else 0.})
            self.finishes[name] = material.add_material(m, name=name), surface
        mat, surface = self.finishes[name]
        for item in items:
            style.assign_item_style(m, item=item, style=surface)
        return mat

    def parts(self, kind, body, pieces, parameters):
        m = self.model
        kind.Description = "Custom part. Regenerate with custom_parts.py. Keep the mapped shapes."
        geom.assign_representation(m, product=kind, representation=body)
        mapping = next(r for r in kind.RepresentationMaps if r.MappedRepresentation == body)
        constituents = m.createIfcMaterialConstituentSet()
        for name, (finish, items) in pieces.items():
            aspect = geom.add_shape_aspect(m, name=name, items=items, representation=body,
                                           part_of_product=mapping)
            aspect.ProductDefinitional = False
            material.add_constituent(m, constituent_set=constituents, name=name,
                                     material=self.finish(finish, items))
        material.assign_material(m, products=[kind], type="IfcMaterialConstituentSet",
                                 material=constituents)
        self.properties(kind, "KMU_CustomPart", Generator="custom_parts.py",
                        Parameters=json.dumps(parameters, sort_keys=True))

    def shape(self, ctx, rep_type, items):
        return self.model.createIfcShapeRepresentation(ctx, ctx.ContextIdentifier, rep_type, items)

    def wall(self, level, name, origin, length, depth, height, angle=0.):
        m = self.model
        wall = self.entity("IfcWall", name, "STANDARD")
        spatial.assign_container(m, products=[wall], relating_structure=level)
        body = geom.add_wall_representation(m, context=self.body, length=length,
                                            height=height, thickness=depth)
        geom.assign_representation(m, product=wall, representation=body)
        material.assign_material(m, products=[wall], material=self.finish("Brick", body.Items))
        self.place(wall, *origin, angle)
        self.properties(wall, "Pset_WallCommon", Status=["EXISTING"], IsExternal=True)
        return wall

    def outline(self, w, h, inset=0., arched=True):
        """Closed elevation curve. The crown is a real three-point circular arc."""
        m = self.model
        if not arched:
            return m.createIfcPolyline([m.createIfcCartesianPoint(p)
                                        for p in [(0., 0.), (w, 0.), (w, h), (0., h), (0., 0.)]])
        spring = h - w / 2
        if spring <= inset or w <= 2 * inset:
            raise ValueError("The jambs or radius leave no room for this frame")
        points = m.createIfcCartesianPointList2D([(inset, inset), (w-inset, inset),
                 (w-inset, spring), (w/2, h-inset), (inset, spring)])
        return m.createIfcIndexedPolyCurve(points, [m.createIfcLineIndex((1, 2, 3)),
                 m.createIfcArcIndex((3, 4, 5)), m.createIfcLineIndex((5, 1))], False)

    def sweep(self, outline, y, depth, hole=None, x=0., z=0.):
        # Draw in the X/Z elevation plane and extrude towards the street (-local Y).
        m = self.model
        profile = (m.createIfcArbitraryProfileDefWithVoids("AREA", None, outline, [hole])
                   if hole else m.createIfcArbitraryClosedProfileDef("AREA", None, outline))
        axis = m.createIfcAxis2Placement3D(m.createIfcCartesianPoint((x, y+depth, z)),
                    m.createIfcDirection((0., -1., 0.)), m.createIfcDirection((1., 0., 0.)))
        return m.createIfcExtrudedAreaSolid(profile, axis, m.createIfcDirection((0., 0., 1.)), depth)

    def box(self, x, y, z, width, depth, height):
        return self.sweep(self.outline(width, height, arched=False), y, depth, x=x, z=z)

    def opening(self, level, wall, key, xyz, angle, wall_depth, width, height,
                kind=None, arched=True, mark=None):
        m = self.model
        void = self.entity("IfcOpeningElement", key, "OPENING")
        cut = self.sweep(self.outline(width, height, arched=arched), -.05, wall_depth+.10)
        geom.assign_representation(m, product=void,
                                   representation=self.shape(self.body, "SweptSolid", [cut]))
        feature.add_feature(m, feature=void, element=wall)
        self.place(void, *xyz, angle)
        if kind is None:
            return
        door = kind.is_a("IfcDoorType")
        fill = self.entity("IfcDoor" if door else "IfcWindow", mark)
        fill.Tag, fill.OverallWidth, fill.OverallHeight = mark, width, height
        if door:
            fill.OperationType = kind.OperationType
        spatial.assign_container(m, products=[fill], relating_structure=level)
        types.assign_type(m, related_objects=[fill], relating_type=kind)
        feature.add_filling(m, opening=void, element=fill)
        self.place(fill, *xyz, angle)

    def arched_type(self, name, h, status, w=1.60):
        m = self.model
        kind = self.entity("IfcWindowType", name, "WINDOW")
        kind.PartitioningType = "SINGLE_PANEL"
        curve = self.outline(w, h)
        inner = self.outline(w, h, .065)
        ring = self.sweep(curve, .17, .08, hole=inner)
        pane = self.sweep(inner, .21, .008)
        spring = h - w/2
        bars = [self.box(.065, .184, spring-.02, w-.13, .026, .04),
                self.box(w/2-.018, .184, .065, .036, .026, spring-.085)]
        body = self.shape(self.body, "SweptSolid", [ring, *bars, pane])
        self.parts(kind, body, {"Framing": ("Steel", [ring, *bars]), "Glazing": ("Glass", [pane])},
                   dict(width=w, height=h, radius=w/2, spring=round(spring, 6), setback=.17, frame=.065))
        geom.assign_representation(m, product=kind,
                                   representation=self.shape(self.profile, "Curve2D", [curve]))
        plan = m.createIfcPolyline([m.createIfcCartesianPoint(p) for p in
                   [(0., .17), (w, .17), (w, .25), (0., .25), (0., .17)]])
        geom.assign_representation(m, product=kind,
                                   representation=self.shape(self.plan, "Curve2D", [plan]))
        self.properties(kind, "Pset_WindowCommon", Status=[status], IsExternal=True)
        return kind

    def glazed_door_type(self, w, h=2.50, setback=.17):
        """Use a double-panel window body, but draw and schedule a swinging door."""
        m = self.model
        name = f"D-{round(w*100)}-250-GL"
        kind = self.entity("IfcDoorType", name, "DOOR")
        kind.OperationType = "DOUBLE_DOOR_SINGLE_SWING"
        lining = dict(LiningDepth=.07, LiningThickness=.06, LiningOffset=setback)
        panel = dict(FrameDepth=.06, FrameThickness=.08)
        holder = m.createIfcProductDefinitionShape()
        body = geom.add_window_representation(m, context=self.body, overall_width=w,
                overall_height=h, partition_type="DOUBLE_PANEL_VERTICAL",
                lining_properties=dict(lining, FirstMullionOffset=w/2),
                panel_properties=[panel.copy(), panel.copy()], part_of_product=holder)
        pieces = {}
        for a in list(holder.HasShapeAspects):
            rep, = a.ShapeRepresentations
            pieces[a.Name] = ("Glass" if a.Name == "Glazing" else "Aluminium", list(rep.Items))
            m.remove(a)
            m.remove(rep)
        m.remove(holder)
        self.parts(kind, body, pieces, dict(width=w, height=h, leaves=2,
                   operation=kind.OperationType, lining=lining, panel=panel))
        profile = self.shape(self.profile, "Curve2D", [self.outline(w, h, arched=False)])
        plan = geom.add_door_representation(m, context=self.plan, overall_width=w, overall_height=h,
                operation_type=kind.OperationType, lining_properties=lining.copy(),
                panel_properties={"PanelDepth": .06, "PanelWidth": 1.})
        for rep in (profile, plan):
            geom.assign_representation(m, product=kind, representation=rep)
        pane_area = 0.
        for pane in pieces["Glazing"][1]:
            pts = pane.SweptArea.OuterCurve.Points.CoordList
            pane_area += abs(sum(a[0]*b[1] - a[1]*b[0] for a, b in zip(pts, pts[1:]+pts[:1])))/2
        self.properties(kind, "Pset_DoorCommon", GlazingAreaFraction=pane_area/(w*h))
        return kind

    def canopy(self, level):
        m = self.model
        kind = self.entity("IfcCoveringType", "CN-3000", "USERDEFINED")
        kind.ElementType = "AWNING"
        frame = [self.box(0., y, 0., 3., .06, .10) for y in (-1.2, -.06)]
        frame += [self.box(x, -1.14, 0., .06, 1.08, .10) for x in (0., .98, 1.96, 2.94)]
        glass = [self.box(x, -1.14, .075, .92, 1.08, .015) for x in (.06, 1.04, 2.02)]
        body = self.shape(self.body, "SweptSolid", frame + glass)
        self.parts(kind, body, {"Frame": ("Steel", frame), "Glass": ("Glass", glass)},
                   dict(width=3., depth=1.2, bays=3))
        canopy = self.entity("IfcCovering", "Entrance canopy")
        canopy.ObjectType = "AWNING"
        spatial.assign_container(m, products=[canopy], relating_structure=level)
        types.assign_type(m, related_objects=[canopy], relating_type=kind)
        self.place(canopy, 1.5, 0., 3.2)


def warehouse(proposed):
    study = Study("Building B")
    for floor, z, depth, sill, h in [(0, 0., .51, .90, 2.40), (1, 4.20, .38, .80, 2.)]:
        level = study.storey("Gallery" if floor else "Market hall", z)
        code = "ST" if proposed else "EX"
        kind = study.arched_type(f"W-{code}-160-{round(h*100)}-ARCH", h,
                                 "NEW" if proposed else "EXISTING")
        ends = [7.] if floor else [3.5, 10.5]
        bays = [2.+4*i for i in range(8)]
        # Local +Y runs into the wall. End walls fit between the long walls.
        for face, x, y, angle, length, centres in [
            ("S", 57., 0., 0., 32., bays), ("N", 89., 14., pi, 32., bays),
            ("E", 89., depth, pi/2, 14.-2*depth, [v-depth for v in ends]),
            ("W", 57., 14.-depth, -pi/2, 14.-2*depth, [v-depth for v in ends]),
        ]:
            wall = study.wall(level, f"Brick {face}{floor}", (x,y,z), length, depth, 4.20, angle)
            for i, centre in enumerate(centres, 1):
                site = f"{face}{floor}-{i:02}"
                portal = proposed and face == "W" and floor == 1
                w = 3. if portal else 1.60
                distance = centre - w/2
                xyz = (x + distance*cos(angle), y + distance*sin(angle), z if portal else z+sill)
                if portal:
                    # Existing 2.60 m bridge opening envelope, for comparison only.
                    # No claim about how the former arch above the head is made good.
                    study.opening(level, wall, "Bridge study", xyz, angle, depth, w, 2.60,
                                  arched=False)
                else:
                    study.opening(level, wall, site, xyz, angle, depth, w, h, kind, mark=code+"-"+site)
    return study.model


def door_study(width):
    study = Study("Glazed door exercise")
    level = study.storey("Ground", 0.)
    wall = study.wall(level, "Practice wall", (0., 0., 0.), 6., .38, 4.)
    kind = study.glazed_door_type(width)
    for i, centre in enumerate((2., 4.), 1):
        study.opening(level, wall, f"Door opening {i}", (centre-width/2, 0., 0.), 0.,
                      .38, width, 2.50, kind, arched=False, mark=f"DEMO-D00{i}")
    study.canopy(level)
    return study.model


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="New output directory")
    parser.add_argument("--door-width", type=float, choices=[1.35, 1.50], default=1.35)
    args = parser.parse_args()
    if args.directory.exists():
        parser.error("Choose a new directory so no previous study is overwritten.")
    studies = {"warehouse-1928": warehouse(False), "warehouse-reuse": warehouse(True),
               "glazed-doors": door_study(args.door_width)}
    args.directory.mkdir(parents=True)
    for name, model in studies.items():
        target = args.directory / (name + ".ifc")
        model.write(str(target))
        print(target)


if __name__ == "__main__":
    main()
