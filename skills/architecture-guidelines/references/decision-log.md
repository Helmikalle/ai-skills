# Architecture Decision Log

Use this file for project-independent architecture lessons and durable preferences. Keep project-specific facts in that project's `PROJECT_CONTEXT.md`.

## Decisions

1. Prefer H2 for local/dev revival of old Spring Boot practice projects when the original database setup is uncertain. This makes build/run/test verification faster.
2. Store image metadata and external image URLs generically instead of coupling backend models to a specific image host. This keeps Google Photos, static assets, or object storage interchangeable later.
3. After a baseline app run and baseline tests pass, improve tests before deeper feature or model changes. This gives future architecture work a safety net.
4. Use additive API migration when a frontend already depends on an old field or response shape. Add the better field, keep the old field as a temporary compatibility bridge, test both paths, document the transition, and track the frontend cleanup as a separate task.
5. Make local/dev seed data idempotent per expected record instead of all-or-nothing. Partial data can exist in tests or local development, so each required seed record should be created only when that specific record is missing.
6. Keep separate frontend/backend repositories when the split already exists, the project benefits from practicing API contracts, and the current pain is contract/config cleanup rather than repo coordination. Reconsider a monorepo when shared deployment, shared generated contracts, or repeated cross-repo workflow friction becomes the main problem.
7. For API-driven UI, define visible loading, empty, error, and success behavior before or alongside tests. Tests should protect what users see and often reveal missing product states, not just missing assertions.
8. In REST controllers, translate domain/service outcomes into explicit HTTP semantics. Missing resource lookups should return `404 Not Found`, successful deletes should return `204 No Content`, and service-layer exceptions or `Optional` wrappers should not accidentally define the public API contract.
9. Never commit secrets, passwords, tokens, API keys, or private connection strings to project files. Use environment variables, local ignored files, or a secret manager, and treat accidental git commits as history-rewrite/remediation events before pushing.

## Open Architecture Questions

- When should a practice project move from entity-as-API responses to DTOs?
- What is the preferred Java/Spring Boot upgrade path for old Java 8 Spring Boot 2.x projects?
- How long should temporary compatibility fields stay before they become technical debt?
