#!/usr/bin/env python3
"""Statically audit glTF 2.0/GLB JSON metadata; never fetch external resources."""
import argparse
import json
import struct
import sys
from pathlib import Path

def read_metadata(path):
    with Path(path).open("rb") as f:
        magic = f.read(4)
        f.seek(0)
        if magic == b"glTF":
            header = f.read(12)
            if len(header) != 12:
                raise ValueError("Truncated GLB header")
            _, version, size = struct.unpack("<4sII", header)
            if version != 2 or size != Path(path).stat().st_size:
                raise ValueError("GLB version or declared length is invalid")
            chunk = f.read(8)
            if len(chunk) != 8:
                raise ValueError("Truncated GLB chunk header")
            length, kind = struct.unpack("<I4s", chunk)
            if kind != b"JSON" or length > size - 20:
                raise ValueError("Missing or invalid JSON chunk")
            return json.loads(f.read(length))
        return json.load(f)

def index(items, i, label):
    if not isinstance(i, int) or isinstance(i, bool) or not 0 <= i < len(items):
        raise ValueError(f"{label}: invalid index {i}")
    return items[i]

def positive_count(v, label):
    if not isinstance(v, int) or isinstance(v, bool) or v < 0:
        raise ValueError(f"{label}: invalid nonnegative count")
    return v

def audit(doc):
    if doc.get("asset", {}).get("version") != "2.0":
        raise ValueError("Expected glTF 2.0 metadata")
    access = doc.get("accessors", [])
    meshes = doc.get("meshes", [])
    nodes = doc.get("nodes", [])
    def count(i):
        return positive_count(index(access, i, "accessor").get("count"), "accessor.count")

    mesh_stats = []
    for mi, mesh in enumerate(meshes):
        tris = vertices = nontri = 0
        prims = mesh.get("primitives", [])
        mats = set()
        for p in prims:
            n = count(p.get("attributes", {}).get("POSITION"))
            vertices += n
            k = count(p["indices"]) if "indices" in p else n
            mode = p.get("mode", 4)
            if mode == 4:
                tris += k // 3
            elif mode in (5, 6):
                tris += max(0, k - 2)
            else:
                nontri += 1
            if "material" in p:
                mats.add(p["material"])
        mesh_stats.append({"mesh_index": mi, "name": mesh.get("name", f"mesh-{mi}"),
                           "primitives": len(prims), "position_accessors_vertex_sum": vertices,
                           "triangle_upper_bound": tris, "non_triangle_primitives": nontri,
                           "material_slots": len(mats)})

    scenes = []
    for si, scene in enumerate(doc.get("scenes", [])):
        order = [(i, frozenset()) for i in scene.get("nodes", [])]
        visits = 0
        meshes_seen = set()
        ref_nodes = primitives = instances = tris = 0
        while order:
            i, ancestors = order.pop()
            if i in ancestors:
                raise ValueError("Node cycle")
            visits += 1
            if visits > 1000000:
                raise ValueError("Abnormally large scene traversal")
            node = index(nodes, i, "node")
            order.extend((child, ancestors | {i}) for child in node.get("children", []))
            if "mesh" not in node:
                continue
            mid = node["mesh"]
            st = index(mesh_stats, mid, "mesh")
            inst = node.get("extensions", {}).get("EXT_mesh_gpu_instancing", {}).get("attributes", {})
            counts = {count(j) for j in inst.values()}
            if len(counts) > 1:
                raise ValueError("Instancing attribute counts disagree")
            n = next(iter(counts)) if counts else 1
            meshes_seen.add(mid)
            ref_nodes += 1
            primitives += st["primitives"]
            instances += n
            tris += st["triangle_upper_bound"] * n
        scenes.append({"scene_index": si, "name": scene.get("name", f"scene-{si}"),
                       "mesh_node_references": ref_nodes, "unique_meshes": len(meshes_seen),
                       "primitive_references_before_passes": primitives,
                       "mesh_instances": instances, "triangle_upper_bound_all_instances": tris})
    return {"static_metadata_only": True,
            "unique_mesh_definitions": len(meshes),
            "primitive_definitions": sum(m["primitives"] for m in mesh_stats),
            "mesh_definition_triangle_upper_bound": sum(m["triangle_upper_bound"] for m in mesh_stats),
            "materials": len(doc.get("materials", [])),
            "textures": len(doc.get("textures", [])),
            "images": len(doc.get("images", [])),
            "declared_buffer_bytes": sum(positive_count(b.get("byteLength"), "buffer.byteLength")
                                         for b in doc.get("buffers", [])),
            "default_scene": doc.get("scene"),
            "scenes": scenes,
            "meshes": sorted(mesh_stats, key=lambda m: m["triangle_upper_bound"], reverse=True),
            "limitations": [
                "Triangle counts are estimates from index or POSITION accessor counts; degenerate triangles are not excluded.",
                "Scene counts include all referenced meshes and recognized GPU instances regardless of visibility.",
                "Primitive references are not actual draw calls: batching, culling, materials and extra passes affect runtime cost.",
                "No texture pixels, compression decoding, animation state, GPU memory or performance are measured."
            ]}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("asset")
    args = p.parse_args()
    try:
        print(json.dumps(audit(read_metadata(args.asset)), ensure_ascii=False, indent=2))
    except (OSError, ValueError, TypeError, AttributeError, KeyError, struct.error) as exc:
        print(f"Audit failed: {exc}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
