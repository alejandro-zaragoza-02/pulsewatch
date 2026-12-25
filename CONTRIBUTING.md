# Contributing

1. Open a focused issue with motivation and acceptance criteria.
2. Create a branch, read AGENTS.md, and document significant decisions.
3. Make the smallest maintainable change with relevant tests.
4. Run `make check` (or the two Python commands in README), and `git diff --check`.
5. Open a PR using the provided template. Include actual results and disclose any skipped checks.
6. Review before merging. Do not commit secrets, generated files, or unrelated changes.

When adding a skill, use a unique kebab-case name matching its directory, a short description of the trigger, specific steps, and clear boundaries.
