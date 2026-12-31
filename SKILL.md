---
name: realtime-3d-performance
description: Plan performance before modeling or scene production, and diagnose and optimize existing real-time 3D projects for fast loading, responsive interaction, stable frame times, and visual fidelity. Use for interactive 3D assets, WebGL/Three.js/WebGPU experiences, real-time engines and asset pipelines; not offline final-frame rendering.
---

# Real-Time 3D Performance Engineering

Optimize the production architecture before reducing visual quality. Treat performance budgets as acceptance criteria, not as a late-stage cleanup task.

## Route the task

- **New or evolving project:** apply [preproduction](references/preproduction.md) before creating production assets.
- **Existing project with a performance problem:** apply [diagnosis and optimization](references/optimization.md).
- **Startup, streaming, scene transitions, or intermittent stalls:** apply [runtime scheduling](references/runtime-and-streaming.md).
- **Every change:** apply [verification](references/verification.md). If the project already meets the agreed budgets, stop; do not optimize for arbitrary counts.

## Required workflow

### A. Before modeling

1. Identify target devices, rendering resolution, quality constraints, worst-case visible complexity, network conditions, and the desired frame time. Derive a provisional performance budget; do not invent universal polygon or draw-call limits.
2. Build a representative greybox/vertical slice before full asset production. Include the expected worst view, typical movement, representative material complexity, lighting, transparency, dynamic objects, and interaction. Test on relevant target hardware; adjust architecture if the prototype fails the budget.
3. Establish an asset contract: source precision, runtime geometry and screen-space error, texture density and formats, material reuse, instancing, spatial chunks, visibility, collision/selection proxies, animation, and resource-loading priorities.
4. Validate each representative asset and scene chunk before scaling production. Feed observed costs back into the contract.

### B. Existing project

1. Preserve a working baseline and source assets. Reproduce the problem with matched device, runtime, quality, resolution policy, and interaction path.
2. Profile network/decode, CPU, GPU passes, resource uploads, and memory separately. Identify the dominant cost or frame-time spike. Distinguish measured evidence from static inference.
3. Choose the highest-benefit, least-visible-cost intervention. Remove redundant or invisible work first; then optimize the measured geometry, material, lighting, or pixel workload. Do not indiscriminately run every optimization.
4. Make one independently reversible change or coherent small batch. Repeat the same measurement and visual/functional checks. Keep proven improvements; revert regressions. Repeat while a defined budget is unmet and an evidence-backed intervention remains.
5. Stop at the agreed target, or when further changes require an unapproved quality/scope tradeoff. Report unresolved bottlenecks instead of hiding them.

## Non-negotiable invariants

- Preserve the user's visual intent, interactions, selected quality tiers, source geometry, and editable assets; do not replace the project's chosen implementation without reason.
- Assess visibility per pass. Main-view culling must not break shadows, reflections, selection, or secondary cameras.
- Prioritize stable frame intervals, actual first usable frame, and input response. Suspend optional work during interaction; prepare near-future resources without blindly loading everything.
- Use screen-space error and actual view coverage to choose detail. Preserve critical silhouette, material appearance, and identifying features. Safely restore the source if an optimized proxy is invalid.
- Distinguish draw submission, displayed-frame timing, CPU work, GPU work, and asset metadata. Never report static checks or simulated values as measured FPS.
- Do not make irreversible publication, deployment, or asset deletion part of an optimization workflow without corresponding authorization.

## Utilities and output

- `python scripts/audit_gltf.py asset.gltf` or `asset.glb`: static metadata audit for glTF production assets, not runtime draw counts.
- `python scripts/compare_frames.py baseline.json candidate.json`: summarize recorded frame intervals and reject mismatched capture contexts. See verification reference for the input schema.
- Use native profilers or format-appropriate tools when the project is not glTF or WebGL; the workflow is engine-agnostic.

Deliver a budget and asset-production contract for new work; for existing work, deliver the baseline, diagnosed bottlenecks, reversible implementation, A/B evidence, retained quality, and unverified conditions. If measurement is unavailable, report the limitation and do not guarantee performance.
