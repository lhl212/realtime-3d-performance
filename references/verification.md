# Verification and Delivery

## Establish comparable evidence

- Record exact baseline and candidate versions; same device tier, engine/browser version, viewport, quality, resolution policy, frame cap, camera path, interactions and appropriate network state.
- Test cold and warm entry, time to interactive, immediate movement, repeated transitions, representative/worst visible sections, near/far views, secondary views and full interaction paths.
- Include ordinary/low-end target devices, constrained mobile/weak-network configurations where relevant, and sustained sessions. If unavailable, explicitly list untested conditions.
- Measure actual submitted-frame or presented-frame intervals (do not conflate them), P50/P95/P99, maximum interval, long-frame frequency, CPU long tasks, valid GPU-pass timing, geometry/draw counts, transfer and peak memory. RAF cadence alone is not actual render cadence.
- Repeat captures on matched paths. For adaptive resolution, also report actual rendered scale over time. If scales differ, report aggregate experience rather than attributing the entire gain to an isolated geometry change.

## Guard quality and functionality

Compare matched camera, lighting, output size and material settings. Check silhouette, readable detail, surface integrity, material appearance and changes during motion. Validate animation, collision, picking, lighting, auxiliary views, and source state restoration during normal operation and cancellation/errors.

Check optimized geometry indices, attribute lengths, finite values, material slots, proxy compatibility, shader compilation and asset hashes. Static audits, CPU simulations and shader tests are evidence only of those checks, not proof of real GPU frame rate or dynamic visual quality.

If an optimization misses its measurable target, causes unapproved degradation, or breaks interactions, revert or revise it. Do not claim absolute guarantees without testing.

## Frame interval utility

Use `python scripts/compare_frames.py baseline.json candidate.json` after real capture. It computes summary statistics and rejects obvious mismatched contexts; it does not capture data. Example schema (illustrative only, not measured data):

```json
{
  "context": {
    "scenario": "same interaction path",
    "device": "same test device",
    "runtime": "same runtime version",
    "viewport": "1920x1080",
    "quality": "high",
    "resolution_policy": "fixed-1.0",
    "sample_kind": "submitted-frame-interval"
  },
  "frames_ms": [16.6, 17.0, 15.9, 33.2]
}
```

## Deliverable contract

New project: measured/provisional budget table, representative slice results, asset contract, production gates. Existing project: baseline, diagnosed cause, changes, visual and functional verification, measured comparison, residual limitations, rollback. Preserve versioned source files and deployments; check asset manifests, hashes, resource paths, compressed entry, invalid/missing-resource fallback, lost context and visibility restoration. Do not deploy or publish beyond authorization. Stop when the agreed quality and performance budget is met.
