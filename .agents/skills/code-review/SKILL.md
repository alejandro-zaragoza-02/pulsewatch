---
name: code-review
description: Review a diff, pull request or uncommitted changes for introduced defects, risks and regressions without editing unless requested.
---

# Code review

1. Identify the base revision and scope. Inspect the diff and relevant call sites.
2. Prioritize correctness, security, data loss, contract compatibility, concurrency, error handling and test gaps with real impact.
3. Verify claims with source evidence or a safe reproducible test. Ignore cosmetic preferences unless they violate an explicit convention.
4. Return findings in severity order (critical, high, medium, low). Each finding includes file/line, consequence, triggering conditions and suggested minimum fix.
5. Distinguish verified findings from questions. If no actionable findings, say so and list important checks not run. Do not assume passing tests prove correctness.
