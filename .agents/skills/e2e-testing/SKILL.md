---
name: e2e-testing
description: Create or diagnose end-to-end tests for real user flows, including Playwright where appropriate; run against authorized local/test environments.
---

# E2E testing

1. Identify acceptance criteria, supported client/environment and existing E2E runner. Prefer the installed test framework; use Playwright only when appropriate.
2. Define critical paths and failure cases with deterministic fixtures. Do not use production accounts, payments, real emails or destructive external actions.
3. Prefer accessible roles/labels and assertions of observable state; avoid fixed sleeps and brittle DOM selectors.
4. Run tests against a local or explicitly authorized test service; collect concise failure details. Do not install dependencies or browsers without applicable approval.
5. Report results, coverage of stated scenarios, skipped cases and reproducible commands. Update the project's CI integration if requested.
