---
name: release-manager
description: Prepare a release plan, version suggestion and changelog from actual changes; do not tag, publish, merge or deploy without explicit instruction.
---

# Release readiness

1. Inspect the project's version scheme, changelog, commits/PRs since the last release and CI state.
2. Categorize actual user-visible fixes, changes, breaking changes and migrations; do not invent entries.
3. Propose a version consistent with the existing policy, document compatibility and upgrade/rollback steps.
4. Run documented release checks where safe; identify missing approvals or unresolved issues.
5. Draft release notes and a checklist. Do not publish, push tags or deploy without an explicit user request.
