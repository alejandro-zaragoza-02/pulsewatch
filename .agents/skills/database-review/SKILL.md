---
name: database-review
description: Review schema, queries, indexes, migration safety, transactions and data integrity for a project using a database.
---

# Database review

1. Inspect schema, migration history, query patterns, database version and consistency requirements.
2. Review constraints, cardinality, referential integrity, authorization filters, transactions and race conditions.
3. Check query plans and indexes on local/test data if available. Do not use production credentials or modify live data.
4. For migrations, identify lock/backfill/downtime risks, compatible rollout order and tested rollback or roll-forward strategy.
5. Provide prioritized evidence-backed findings, a proposed safe change and verification tests. Do not invent query performance metrics.
