# Java Code Smells Checklist

Use this checklist to identify practical refactoring opportunities.

## Class And Method Design

- [ ] Class has more than one clear responsibility.
- [ ] Public methods expose implementation details.
- [ ] Method mixes validation, orchestration, business rules, mapping, and persistence.
- [ ] Method has deeply nested conditionals.
- [ ] Method has multiple unrelated reasons to change.
- [ ] Class name no longer matches actual behavior.
- [ ] Utility class hides domain behavior that belongs elsewhere.

## Dependencies

- [ ] Service depends directly on too many repositories or clients.
- [ ] Controller contains service logic.
- [ ] Domain logic depends on web framework types.
- [ ] Persistence code leaks into business rules.
- [ ] Static helpers make testing difficult.
- [ ] Constructor has too many dependencies.

## Data And Mapping

- [ ] DTO/entity mapping is duplicated.
- [ ] Validation is duplicated across controllers or services.
- [ ] Business rules are embedded in mapping code.
- [ ] Null handling is inconsistent.
- [ ] Collection transformations are repeated in multiple places.

## Tests

- [ ] Existing tests assert implementation details instead of behavior.
- [ ] No tests cover important branches.
- [ ] Tests require Spring context when unit tests would be enough.
- [ ] Tests use excessive mocks.
- [ ] Bug-prone behavior lacks regression coverage.

## Refactor Caution Signals

- [ ] Requirements are unclear.
- [ ] Production bug is mixed with cleanup request.
- [ ] Public API contract is not documented.
- [ ] Database transaction behavior is not understood.
- [ ] Refactor would touch many unrelated packages.

