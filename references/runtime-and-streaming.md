# Runtime Scheduling and Streaming

## Entry and transitions

1. Classify real dependencies: current-visible/interactive essentials; nearby likely-next views; explicit-demand content; optional enhancements. Keep unrelated scenes and expensive features off the critical path.
2. Warm the actual entry viewpoint and representative nearby directions using cloned cameras and the union of visible assets. Dedupe materials/geometry/textures; prioritize by visual importance/distance and impose an extra-byte/time/memory budget measured on target devices. Do not prewarm the entire world.
3. Use runtime-supported shader compilation, texture and geometry initialization or a bounded representative render. Compilation does not prove texture/buffer uploads. Restore original camera, visibility, render target, and render state.
4. Reveal a usable destination only after required content and the first real frame are prepared; use nonblocking completion confirmation where supported (e.g. WebGL2 fence polling). Do not use fixed waiting timers, blocking readback, or force all work into the first moving frame. Handle failure, context loss, slow networks and superseded transitions.
5. If an asset is actually required on the first turn or short movement path, prepare its minimum relevant dependency before opening. Otherwise defer it. Constrain optional warming on data-saving/weak-network and memory-limited devices; preserve a valid fallback.

## Give interaction priority

- Unify input/movement, pointer gestures, inertia, animation transitions and explicit demand signals. Pause optional uploads, heavy parsing, scene generation and secondary prewarming during interaction; restore only after a short stable quiet interval.
- Recheck user state, document visibility, CPU idle time, GPU submission backlog, and valid context when scheduled callbacks actually execute, including after async downloads. An idle timeout is not permission to force work onto a busy frame.
- Bound preparation per slice (one heavy object or small batch), yielding between slices. Use a worker and transferable buffers when appropriate; async decode is not a guarantee that subsequent main-thread parsing/attachment/upload is cheap.
- Promote requested dependencies under an existing loading transition; cancel or demote stale requests. Do not keep unrelated asset preparation at high priority after a cancelled interaction.
- Reuse compatible decoded/uploaded resources across views. Track ownership and reference counts; avoid duplicate GPU allocation or disposing shared assets still in use.

## Network and memory

Use content-hashed assets, compatible caching, and appropriate binary/texture compression. Split by actual visibility and feature dependencies, not arbitrary file counts. Measure HTTP transfer and cache hits, not only archive size. Check peak decoded CPU/GPU memory, simultaneous high/low-detail assets, transient buffers, and render targets. Unload or evict only when no dependent view or action requires the resource.

Report whether a change reduces total bytes, moves bytes out of the critical path, improves cold interaction, or only redistributes work. Those are distinct outcomes.
