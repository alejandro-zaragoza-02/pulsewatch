---
name: performance-audit
description: Diagnose frontend or backend performance with repeatable baselines, profiling and measured comparisons.
---

# Performance audit

1. Define the metric, user scenario, workload, dataset, runtime and target. Record environmental constraints.
2. Establish a repeatable baseline using available profiling, tracing or benchmarks; if unavailable, label hypotheses as such.
3. Locate the bottleneck before changing code. Choose the smallest intervention and note trade-offs.
4. Re-run the same experiment, compare units and distribution (e.g. latency percentiles), and check correctness/regressions.
5. Report baseline, result, method, sample constraints and remaining uncertainty. Never fabricate metrics or present a single unstable run as definitive.
