---
name: security-audit
description: Perform a defensive security review of the current owned/authorized repository or diff; prioritize exploitable risks and practical remediations.
---

# Defensive security audit

1. Establish authorized scope: local repository only unless the user specifically authorizes an environment. Do not contact external targets or retrieve live secrets.
2. Map relevant entry points, assets, data flows and trust boundaries.
3. Review authentication/authorization, tenant isolation, input validation, serialization, injection, file handling, sensitive logging, dependency and CI permissions.
4. Use safe local static checks or isolated tests. Never print secret values; report file locations and rotate exposure if appropriate.
5. Prioritize findings by impact and practical preconditions. Include evidence, remediation, regression tests and limitations. Do not promise exhaustive coverage.
