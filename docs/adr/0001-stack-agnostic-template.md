# ADR 0001: Keep the template stack-agnostic

- Status: Accepted

## Context

The template should support projects in different languages and environments without imposing unnecessary dependencies.

## Options considered

- Provide a full starter web application: runnable quickly, but tightly coupled to one framework.
- Provide only an instruction file: easy to copy, but weak repeatability and no verification.
- Provide agent guidance, reusable skills, documented integrations and lightweight check scripts: reusable across stacks.

## Decision

Adopt the third option. Use Python's standard library for validating the template itself. Avoid automatic deployments, external MCP installs, and application-specific dependencies.

## Consequences

A new project must establish its own stack, application tests and build commands. Template checks do not imply application test coverage or security.

## Verification

Run the template validator and unit tests with Python 3.11 and 3.12 in CI; verify actual application commands when adopting the template.
