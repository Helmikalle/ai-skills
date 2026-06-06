# Spring Boot Guidelines

## Layering

- Controllers should handle HTTP concerns: routes, request bodies, response status, and simple mapping.
- Services should hold business decisions and orchestration.
- Repositories should stay focused on persistence queries.
- Entities should model persistence; use DTOs when API shape should differ from database shape.

## REST APIs

- Keep endpoint names stable once a frontend depends on them.
- Document request and response examples before changing an API contract.
- Return explicit status codes for create, update, delete, and not-found behavior.
- Avoid hardcoded hostnames in service methods unless the value is configuration-driven.

## Persistence

- Use H2 for local/dev when fast onboarding matters.
- Keep production-like databases behind explicit profiles.
- Avoid coupling entity names to external providers when the provider may change.
- Prefer clear identifiers and constraints when joining records by business keys.

## Tests

- Start with integration tests that pin current API behavior.
- Add service or repository tests when logic becomes non-trivial.
- Use H2 for fast local persistence tests unless database-specific behavior is being tested.
- Run the full Maven test command after changing persistence, controllers, or configuration.
