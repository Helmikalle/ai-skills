# Refactoring Pull Request Breakdown

## Refactoring Goal

Move order creation business rules out of a large service method while preserving current API behavior and database structure.

## Pull Request Sequence

### PR 1: Add Order Creation Safety Tests

- Purpose: protect current behavior before changing structure.
- Files likely changed: `OrderServiceTest`, `OrderControllerTest`, test fixtures.
- Expected behavior change: none.
- Validation: `./mvnw test -Dtest=OrderServiceTest,OrderControllerTest`.
- Review focus: confirm the tests describe real current behavior rather than desired future behavior.

### PR 2: Extract Validation Rules

- Purpose: move order validation into a focused collaborator.
- Files likely changed: `OrderService`, `OrderValidator`, `OrderValidatorTest`.
- Expected behavior change: none.
- Validation: focused validator tests and existing order service tests.
- Review focus: ensure validation errors and messages remain compatible.

### PR 3: Extract Pricing Calculation

- Purpose: isolate discount and total calculation logic.
- Files likely changed: `OrderService`, `OrderPriceCalculator`, `OrderPriceCalculatorTest`.
- Expected behavior change: none.
- Validation: pricing tests and full order test suite.
- Review focus: confirm numeric rounding and discount rules match existing behavior.

### PR 4: Clean Up OrderService Orchestration

- Purpose: make `OrderService#createOrder` read as high-level orchestration.
- Files likely changed: `OrderService`.
- Expected behavior change: none.
- Validation: full test suite.
- Review focus: ensure no new abstraction is introduced without clear responsibility.

## Merge Guidance

- Merge order: PRs must be merged in sequence.
- Rollback considerations: each PR should remain behavior-preserving and independently reversible.
- Branching notes: branch PR 2 from PR 1, PR 3 from PR 2, and PR 4 from PR 3.
- Dependencies between PRs: later PRs rely on characterization tests from PR 1.

