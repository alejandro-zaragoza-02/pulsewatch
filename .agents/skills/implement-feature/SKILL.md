---
name: implement-feature
description: Implement a bounded feature or bug fix from acceptance criteria; add tests, verify behavior and summarize the result.
---

# Feature implementation

1. Inspect git status and relevant code/tests. Resolve ambiguities that would materially change behavior.
2. Define acceptance criteria and reproduce the current behavior or bug where possible.
3. Write or update focused tests; verify a meaningful failure before fixing when feasible and appropriate.
4. Implement the smallest cohesive change. Cover invalid inputs, authorization, error paths and compatibility as relevant.
5. Run project test/lint/build commands from AGENTS.md, then inspect the diff.
6. Report files changed, actual verification outcomes, remaining risks and any skipped checks. Do not commit or merge unless requested.
