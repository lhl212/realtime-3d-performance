# Diagnose and Optimize an Existing Project

## Find the dominant problem

Use the real reproducing path. Sample each relevant pass and phase; never infer the bottleneck only from asset size or triangle count.

| Observation | Investigate | First interventions |
|---|---|---|
| Startup download slow | Request waterfall, duplicate resources, cache, critical bytes | Content-hashed caching, compression, dependency splitting |
| First turn/transition stalls | Decode, shader linking, geometry/texture upload | Bounded prewarming, async work, staged upload |
| CPU busy, GPU has headroom | Logic, physics, picking, transforms, traversal, synchronous waits, allocations | Cache unchanged results, spatial queries, workers, reuse, remove blocking work |
| CPU draw submission expensive | Draw calls, material variants, object counts | Spatial batching, instancing, conservative culling |
| Geometry-bound GPU work | Actually visible vertices/triangles, secondary passes, vertex workload | Screen-error LOD, occlusion and chunking |
| Pixel-bound GPU work | Actual pixels, overdraw, expensive materials/shadows/reflections/post-processing | Reduce redundant passes, cache, filter, selective quality policy |
| Periodic spikes / decay over time | Uploads, allocation/GC, memory pressure, synchronization, thermal limits | Bounded schedules, resource lifetime and reuse |
| Motion flicker / noisy edges | Depth conflict, shadow acne, texture aliasing, transparency or LOD churn | Isolate each candidate; repair the confirmed cause |

GPU timestamp queries must be supported and valid (check disjoint results where applicable). When GPU queries are unavailable, use explicit observations and distinguish them from definitive GPU measurements.

## Choose interventions in priority order

1. **Eliminate work without visual benefit.** Dedupe assets and shader variants; stop redundant matrix, visibility, texture, physics and static update work. Cache stable lighting/shadows/reflections and invalidate when dependencies change. Keep synchronous readback and blocking driver calls off the movement path.
2. **Reduce submission and invisible geometry.** Use engine frustum culling, spatial chunks, accurate padded bounds and conservative occlusion. Validate moving transforms and per-pass visibility. Batch compatible stationary geometry, reuse identical resources and instance repeated shapes; preserve selection IDs, materials and animation.
3. **Use screen-space detail.** Estimate projected error as world-space error × H/(2 tan(vertical FOV/2)) divided by nearest camera-space depth. Include scale, bounds, actual render pixels and viewing coverage. Protect important silhouettes, identifiers and material response. Build proxies without destructive source edits; maintain vertex attributes, material groups, skin/morph, pivots and collision. Check source compatibility or fingerprints where appropriate; fall back to originals. Use hysteresis and stable residency to prevent LOD oscillation.
4. **Budget auxiliary passes and pixels.** Measure shadows, reflections, secondary views, transparency, particle effects and post-processing independently. Cache unchanged results, stagger refresh, decouple buffer resolution from the main canvas, avoid unnecessary passes. Validate appearance and secondary views.
5. **Adapt quality only where justified.** If measured GPU pixel pressure remains, use a bounded resolution or effect policy with actual submitted-frame and GPU-pressure feedback, discrete scales, hysteresis, cooldown and safe resize timing. Recover quality when pressure subsides. Do not reduce resolution purely because the CPU is slow or a display runs at a lower refresh rate. Respect the already selected quality policy.

For changes requiring temporary visibility, mesh/material or render-target overrides, restore state in a finally/defer equivalent, including on failure. Keep collision, animation, picking, lighting semantics, interactions, and other views consistent.

## Motion flicker decision procedure

- Compare static and moving views, distances, light modes and resolution. Toggle individual suspected causes only for diagnosis; do not leave a diagnostic reduction as the final fix.
- For Z-fighting, inspect actual triangles, plane separation, normals, overlap, and intended material ordering. Remove or clip only confirmed fully covered regions, or restore valid physical spacing; preserve silhouettes, dual-sided visibility, attributes and collision.
- Check near/far plane and depth precision; choose appropriate depth strategy for scene scale and supported hardware. Log-depth or fragment-depth writes can affect compatibility and early-depth efficiency; measure before adopting globally.
- If a pre-existing depth-order shader interpolates nonlinear priority across differently tessellated coincident faces, test evaluating the same priority at the actual fragment position rather than at vertices. Preserve intended layer ordering and fallback paths; verify compile and GPU cost.
- Treat shadow acne, texture aliasing, transparency ordering and LOD churn separately. Avoid global offsets or forced ordering that conceal one conflict while causing others.

Retest the original dynamic path. Static scans and successful shader compilation do not establish that the reported visual defect is gone.
