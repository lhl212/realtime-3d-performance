#!/usr/bin/env python3
"""Summarize paired frame interval captures without claiming GPU/display causality."""
import argparse
import json
import math
import statistics
import sys
from pathlib import Path

FIELDS = ("scenario", "device", "runtime", "viewport", "quality",
          "resolution_policy", "sample_kind")

def load(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    context = data.get("context")
    if not isinstance(context, dict) or any(not isinstance(context.get(k), str) or
                                           not context[k].strip() for k in FIELDS):
        raise ValueError(f"{path}: context must contain non-empty strings: {', '.join(FIELDS)}")
    frames = data.get("frames_ms")
    if not isinstance(frames, list) or not frames:
        raise ValueError(f"{path}: frames_ms must be a non-empty list")
    if any(isinstance(x, bool) or not isinstance(x, (int, float)) or
           not math.isfinite(x) or x <= 0 for x in frames):
        raise ValueError(f"{path}: every interval must be finite and > 0 ms")
    return context, sorted(frames)

def percentile(xs, q):
    i = (len(xs) - 1) * q
    low = math.floor(i)
    return xs[low] + (xs[math.ceil(i)] - xs[low]) * (i - low)

def summarize(xs):
    mean = statistics.fmean(xs)
    return {"samples": len(xs), "duration_ms": round(sum(xs), 3),
            "interval_fps_equivalent": round(1000 / mean, 3),
            "p50_ms": round(percentile(xs, .5), 3),
            "p95_ms": round(percentile(xs, .95), 3),
            "p99_ms": round(percentile(xs, .99), 3),
            "max_ms": round(xs[-1], 3),
            "over_33_3ms_pct": round(100 * sum(x > 33.3 for x in xs) / len(xs), 3),
            "over_50ms_pct": round(100 * sum(x > 50 for x in xs) / len(xs), 3)}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("baseline")
    p.add_argument("candidate")
    args = p.parse_args()
    try:
        before_c, before = load(args.baseline)
        after_c, after = load(args.candidate)
        differences = [k for k in FIELDS if before_c[k] != after_c[k]]
        if differences:
            raise ValueError(f"Non-comparable context: {', '.join(differences)}; capture matched runs.")
        a, b = summarize(before), summarize(after)
        delta = {k: round(b[k] - a[k], 3) for k in
                 ("interval_fps_equivalent", "p50_ms", "p95_ms", "p99_ms", "max_ms",
                  "over_33_3ms_pct", "over_50ms_pct")}
        cautions = ["Statistics describe supplied intervals, not displayed FPS or isolated GPU speed.",
                    "Dynamic resolution, thermal conditions, and route length can confound a comparison.",
                    "A single run does not establish repeatability."]
        if min(len(before), len(after)) < 60:
            cautions.append("Fewer than 60 samples in at least one run; tail statistics are fragile.")
        if abs(sum(before)-sum(after)) / max(sum(before), sum(after)) > .15:
            cautions.append("Capture durations differ by more than 15%; check same route coverage.")
        print(json.dumps({"context": {k: before_c[k] for k in FIELDS},
                          "baseline": a, "candidate": b, "delta_candidate_minus_baseline": delta,
                          "cautions": cautions}, ensure_ascii=False, indent=2))
    except (ValueError, OSError, TypeError, AttributeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
