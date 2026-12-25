---
name: architect
description: Design or revise software architecture, system boundaries, APIs and ADRs; use before significant cross-component changes.
---

# Architecture review and design

1. Read AGENTS.md, architecture docs and relevant code; identify requirements, constraints, existing integrations and trust boundaries.
2. State assumptions and non-goals. Identify a minimal viable design and one meaningful alternative.
3. Define components, responsibilities, data flow, interfaces, failure modes, tenancy/authorization, observability and deployment implications.
4. Justify choices with explicit trade-offs; avoid adding services or patterns without a demonstrated requirement.
5. For significant decisions, draft an ADR using docs/adr/template.md; for multi-step changes, draft an execution plan using PLANS.md.
6. Return acceptance criteria, test strategy, risks and the first vertical slice. Don't implement until the user asked for implementation.
