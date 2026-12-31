# Preproduction and Asset Contract

## 1. Define a measurable budget

Record the target device tiers (including modest hardware), runtime, render size, visual policy, required interaction rate, scene coverage, and expected network. Do not use the developer's workstation as the sole reference.

Create a project-specific budget table. Fill values from the prototype, not fixed industry counts.

| Cost | Establish a target | Measure |
|---|---|---|
| Frame time & interaction | 1000 / target FPS milliseconds (60 FPS = 16.67 ms; 30 FPS = 33.33 ms); leave headroom for spikes | P95/P99, long-frame frequency, response time |
| CPU / GPU | Separate pipeline submission, logic, and GPU-pass budgets; overlapping CPU/GPU work is not simply additive | CPU tracing, valid asynchronous GPU timings, submitted-frame intervals |
| Visible geometry & draws | Worst representative view, instancing, number of materials/primitives and auxiliary passes | Actual renderer counters and target hardware |
| Texture & memory | Visible texel density, geometry, texture formats, render targets, mips and transient peak allocations | Memory observations and sustained sessions |
| Entry & streaming | Transfer budget from effective throughput and time, reserving overhead for requests, decode, shader compilation and upload | Cold/warm network traces, first completed frame, time to interactive |
| Visual error | Required silhouette, readability, material response, visible detail and acceptable error by viewing distance | Matched reference renders and interaction tests |

Estimate memory, not only disk size. An uncompressed RGBA8 image costs approximately W × H × 4 bytes before mip levels; a full 2D mip chain adds roughly one third. Actual allocation depends on format, compression blocks, alignment, reuse and render targets. MSAA and secondary passes can multiply costs.

## 2. Validate a representative vertical slice

- Greybox layout, scale, motion paths, viewing distances and occlusion first. Choose realistic worst-case visible density, not an empty scene.
- Build a few representative assets with intended geometry, material variants, lighting, transparency, dynamic objects and interaction. Measure a typical and worst case on target devices before producing the complete scene.
- If the slice misses its budget, revise structure, spatial partitioning, material/lighting design or asset contract before scaling production. If hardware is unavailable, mark the budget provisional and define the required acceptance test.

## 3. Establish the asset contract

For each asset class record: intended use, min/max view distance, visible triangle/primitive budget, material family, texel density, LOD error threshold, instancing key, static/dynamic status, collision/selection proxy, loading priority, high-precision source and validation views.

### Geometry
- Model visible silhouette, real depth, functional structure, parallax and animation with geometry. Evaluate normal/roughness/AO or other textures for microdetail and repeated small relief that does not need geometric depth.
- Retain an editable source. Produce error-constrained runtime meshes or LODs; validate normals, UVs, topology, material boundaries, skinning, morphs, pivots and animation.
- Separate render geometry from simplified collision, navigation and picking representations; link them explicitly. Do not make every render triangle a collision primitive.
- Prevent coincident surfaces, unintended intersections and degenerate geometry at source. Maintain valid normals, clean seams, units and bounds.
- Remove internal geometry only when all supported views, shadows, reflections and interactions prove it unnecessary.

### Materials and textures
- Plan reusable material families and shader variants. Establish texel density, UV strategy, color spaces, mip behavior, channel packing and suitable GPU-compatible compression for the target.
- Preserve sufficient padding for texture atlases and validate mip bleed, filtering and texture quality. File compression is not equivalent to GPU texture compression.
- Design transparency, lighting, shadows and secondary views with their pass/pixel cost in mind. Bake or cache static effects when appearance and functionality allow; keep required dynamic effects.

### Scene and delivery
- Share identical geometry/materials; prefer instancing for repeated objects. Partition spatially and by visibility/interaction so batching does not destroy culling.
- Design LOD, streaming, cache ownership and unload boundaries early. Separate immediate dependencies, likely-near-future resources, on-demand content, and optional enhancements.
- Test actual asset pipeline/export settings. Use the glTF audit utility when applicable; do not treat metadata as runtime cost.

## 4. Production gates

1. Representative asset: export → static audit → source/runtime visual comparison → target-device test → contract acceptance.
2. Scene chunk: measure representative and worst views, resource dependencies and interactions. Rework a failing class before mass replication.
3. New expensive effect: measure incremental cost. If over budget, simplify its implementation, cache, schedule or redesign the effect; do not sacrifice unrelated assets.
4. Release: test full interaction coverage, device tiers and network profiles using verification instructions. Feed proven improvements back into the next asset contract.
