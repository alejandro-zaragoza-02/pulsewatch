# Architecture

The template is a development workflow, not an application runtime. All components can be removed or adapted for a real project.

```mermaid
flowchart TD
    Human[Developer] --> Codex[Codex]
    Codex --> Guidance[AGENTS.md and skills]
    Codex --> Config[Trusted config and reviewed hooks]
    Codex --> Code[Application code and tests]
    Code --> Checks[Local checks]
    Checks --> PR[Pull request]
    PR --> CI[GitHub Actions]
    CI --> Human
```

## Boundaries

- Agent guidance and skills prescribe engineering behavior; CI enforces objective checks.
- Workspace sandbox and approval settings limit routine agent writes; they are not replacements for authorization or secret management.
- Hooks are read-only/advisory. They require trust and may be skipped if unsupported; CI remains independent.
- Optional integrations are documented, not enabled by default. Review permissions and third-party packages before adding them.

## Adapting to an application

Describe the chosen runtime, dependencies, domain, trust boundaries, data flow and deployment. Replace this generic diagram with a project-specific one. Record significant trade-offs as ADRs. Keep a reproducible local development and testing workflow.

Relevant decision: [ADR 0001](adr/0001-stack-agnostic-template.md).
