"""Inspect a glTF asset via Blender; no third-party Python packages needed."""
import argparse
import json
import math
from pathlib import Path
import sys

import bpy


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("asset", type=Path)
    parser.add_argument("--require-node", action="append", default=[])
    parser.add_argument("--wheelbase", nargs=2, metavar=("FRONT", "REAR"))
    parser.add_argument("--forward-axis", choices="XYZ", default="Y")
    parser.add_argument("--expect-wheelbase", type=float)
    parser.add_argument("--tolerance", type=float, default=0.02)
    parser.add_argument("--max-triangles", type=int)
    parser.add_argument("--max-bytes", type=int, help="Main file only; use GLB for an embedded bundle")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    if not args.asset.is_file() or args.asset.suffix.lower() not in (".glb", ".gltf"):
        parser.error("asset must be an existing .glb or .gltf file")
    if args.report and args.report.resolve() == args.asset.resolve():
        parser.error("report cannot overwrite the asset")
    if not math.isfinite(args.tolerance) or args.tolerance < 0:
        parser.error("tolerance must be finite and nonnegative")
    if args.expect_wheelbase is not None and (
        args.wheelbase is None or not math.isfinite(args.expect_wheelbase) or args.expect_wheelbase <= 0
    ):
        parser.error("expected wheelbase must be positive and requires --wheelbase")
    if any(x is not None and x < 0 for x in (args.max_triangles, args.max_bytes)):
        parser.error("budgets must be nonnegative")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if "FINISHED" not in bpy.ops.import_scene.gltf(filepath=str(args.asset.resolve())):
        raise RuntimeError("glTF import did not finish")
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    objects = {obj.name: obj for obj in bpy.context.scene.objects}
    missing = sorted((set(args.require_node) | set(args.wheelbase or [])) - objects.keys())
    problems = [f"Missing node: {name}" for name in missing]
    lo, hi = [math.inf] * 3, [-math.inf] * 3
    triangles = mesh_objects = vertex_count = 0
    for obj in objects.values():
        if obj.type != "MESH":
            continue
        mesh_objects += 1
        evaluated = obj.evaluated_get(graph)
        mesh = evaluated.to_mesh()
        try:
            mesh.calc_loop_triangles()
            triangles += len(mesh.loop_triangles)
            vertex_count += len(mesh.vertices)
            for vert in mesh.vertices:
                p = evaluated.matrix_world @ vert.co
                if not all(math.isfinite(v) for v in p):
                    problems.append(f"Non-finite vertex: {obj.name}")
                    break
                for k in range(3):
                    lo[k], hi[k] = min(lo[k], p[k]), max(hi[k], p[k])
        finally:
            evaluated.to_mesh_clear()
    if not triangles:
        problems.append("No surface triangles imported")
    distance = None
    if args.wheelbase and all(name in objects for name in args.wheelbase):
        axis = "XYZ".index(args.forward_axis)
        front, rear = [objects[n].matrix_world.translation[axis] for n in args.wheelbase]
        distance = abs(front - rear)
        if not math.isfinite(distance):
            problems.append("Non-finite wheelbase")
            distance = None
        elif args.expect_wheelbase is not None and abs(distance - args.expect_wheelbase) > args.tolerance:
            problems.append("Wheelbase outside tolerance")
    size = args.asset.stat().st_size
    if args.max_triangles is not None and triangles > args.max_triangles:
        problems.append("Triangle budget exceeded")
    if args.max_bytes is not None and size > args.max_bytes:
        problems.append("Main file byte budget exceeded")
    report = {
        "asset": args.asset.name,
        "axis_basis": "Blender post-import XYZ; distances in glTF meter scale",
        "main_file_bytes": size,
        "mesh_objects": mesh_objects,
        "vertices": vertex_count,
        "triangles": triangles,
        "bounds_xyz": {
            "min": lo, "max": hi, "size": [b - a for a, b in zip(lo, hi)]
        } if all(map(math.isfinite, lo + hi)) else None,
        "node_names": sorted(objects),
        "wheelbase_axis": args.forward_axis if args.wheelbase else None,
        "wheelbase_m": distance,
        "errors": problems,
    }
    output = json.dumps(report, indent=2, allow_nan=False) + "\n"
    print(output, end="")
    if args.report:
        args.report.write_text(output, encoding="utf-8")
    if problems:
        raise RuntimeError("; ".join(problems))


if __name__ == "__main__":
    main()
