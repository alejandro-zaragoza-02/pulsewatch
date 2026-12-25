# Codex Dev Template

A stack-agnostic, open-source starter for building maintainable software with OpenAI Codex. Version-controlled agent guidance, focused engineering skills, safe project defaults, and automated template checks — without imposing a framework.

[Quickstart in Spanish](docs/quickstart.es.md) · [Architecture decisions](docs/adr/0001-stack-agnostic-template.md) · [Security policy](SECURITY.md)

## What is included?

| Layer | Purpose |
| --- | --- |
| `AGENTS.md` | Persistent repository conventions and verification requirements |
| `PLANS.md` | Execution-plan template for larger changes |
| `.codex/config.toml` | Project-scoped reasoning and approval defaults |
| `.codex/hooks.json` | Read-only lifecycle checks, reviewed before activation |
| `.agents/skills/` | Nine reusable engineering workflows |
| `docs/` | Architecture, decisions and project onboarding |
| `.github/` | CI, issue templates, PR review checklist |
| `scripts/` and `tests/` | Dependency-free template validation and unit tests |

## Quickstart

Prerequisites: Git, Python 3.11+, and Codex. Make is optional.

1. Click **Use this template** on GitHub (if template creation is enabled), or clone/download the repository into a new project.
2. Open the project in Codex and trust it only after reviewing the configuration and hook scripts.
3. Run the initial checks:

   ```bash
   python3 scripts/validate_template.py
   python3 -m unittest discover -s tests -v
   ```

4. Customize the project name, documented commands, architecture, and CI for your chosen stack.
5. In Codex, invoke `$architect` to design the first vertical slice; invoke `$implement-feature` for implementation.
6. Review changes in a branch and open a pull request. Add stack-specific tests to CI as soon as the application exists.

On Windows, use `py -3` or `python` if `python3` is unavailable. The included hook commands target POSIX shells (Linux, macOS, WSL); adapt or disable them on native Windows.

## Recommended workflow

```mermaid
flowchart LR
    A[Issue and acceptance criteria] --> B[Design and plan]
    B --> C[Implement and add tests]
    C --> D[Run checks]
    D --> E[Independent code review]
    E --> F[Pull request and CI]
    F --> G[Human approval and merge]
```

### Skills

Use `$` in Codex CLI or IDE to select a skill. They are stored in the repository so the workflow is portable and reviewable.

| Skill | When to use it |
| --- | --- |
| `$architect` | Architecture, boundaries, trade-offs, ADRs |
| `$implement-feature` | Implement a scoped issue with tests |
| `$code-review` | Review a diff for actionable defects |
| `$security-audit` | Defensive security review of owned code |
| `$e2e-testing` | Playwright or stack-specific end-to-end testing |
| `$database-review` | Schema, migrations, queries, indices |
| `$performance-audit` | Baselines and measured improvements |
| `$release-manager` | Release readiness and changelog |
| `$portfolio-review` | Repository quality and evidence-backed README |

### Optional integrations

See [MCP and plugins](docs/integrations.md) for Context7, Playwright, GitHub, and other optional integrations. Nothing in this template installs third-party MCP servers or plugins automatically.

### Checks

```bash
make check
```

The standard-library validator checks required files, skill metadata, TOML/JSON configuration, hook references, and common secret-file names. Unit tests cover the validator and the included hook logic. CI executes both on Python 3.11 and 3.12. This is **template CI**, not a substitute for application-specific security scanning, linting, or tests.

## Adopt this template

Keep the agent files you find useful. Replace the template README, extend `make check` and the CI workflow, document real project commands in `AGENTS.md`, and record decisions in `docs/adr/`. Retain the validator and its tests only if you keep its template contract.

Read [the architecture guide](docs/architecture.md) and [contributing guidelines](CONTRIBUTING.md) to understand the boundaries. Never commit secrets, local config overrides, or generated artifacts. The template does not deploy automatically or require access to production.

## License

MIT. See [LICENSE](LICENSE).
