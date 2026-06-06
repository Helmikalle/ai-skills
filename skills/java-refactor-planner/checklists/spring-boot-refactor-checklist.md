# Spring Boot Refactor Checklist

Use this when the target code is part of a Spring Boot application.

## Controllers

- [ ] Controllers delegate business logic to services.
- [ ] Request validation is explicit with annotations or dedicated validators.
- [ ] Error handling is consistent with existing application conventions.
- [ ] Controller tests use appropriate slice or integration tests.
- [ ] DTOs do not expose internal persistence entities unless intentionally allowed.

## Services

- [ ] Services own business orchestration.
- [ ] Transaction boundaries are deliberate and documented by annotations or convention.
- [ ] Service methods avoid mixing persistence, mapping, validation, and external calls without structure.
- [ ] Dependencies are injected through constructors.
- [ ] Domain rules are named and testable.

## Repositories And Persistence

- [ ] Repository methods match actual query intent.
- [ ] Lazy-loading assumptions are safe.
- [ ] Entity changes are not mixed into unrelated refactors.
- [ ] Database migration needs are explicitly excluded or planned.
- [ ] Read and write paths are understood before moving transaction boundaries.

## Configuration

- [ ] Configuration properties are typed where appropriate.
- [ ] Environment-specific behavior is not hidden in business code.
- [ ] Refactor does not silently change defaults.
- [ ] External clients are configured through existing project patterns.

## Testing

- [ ] Unit tests cover extracted business logic.
- [ ] Slice tests cover web/persistence boundaries where useful.
- [ ] Integration tests cover transaction or serialization behavior when relevant.
- [ ] Test fixtures remain readable after extraction.

