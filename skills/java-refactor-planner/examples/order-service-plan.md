# Java Refactoring Plan

## Executive Summary

The target area should be refactored in stages, starting with safety tests around order creation behavior. `OrderService` currently appears to combine validation, discount calculation, inventory coordination, payment authorization, persistence, and response mapping. The recommended direction is to keep the REST API and database model stable while extracting business rules into focused collaborators. The first implementation work should protect current behavior before moving logic.

## Scope

Target:

- Repository: `shop-api`
- Module/package: `com.example.shop.order`
- Files/classes: `OrderService`, `OrderController`, `OrderRepository`
- Requested outcome: make order creation easier to test and prepare for a future promotion engine.

Constraints:

- Public API changes: not allowed.
- Database/schema changes: not allowed.
- Backward compatibility: required for existing order creation behavior.
- Framework or dependency constraints: keep current payment provider integration.
- Time/review size constraints: prefer small pull requests.

Assumptions:

- Existing tests cover at least basic successful order creation.
- Promotion engine support is upcoming but not yet fully specified.
- Payment authorization behavior must remain externally identical.

## Current Design Observations

`OrderService` is carrying too many responsibilities for one service boundary. The most important risk is that business rules are likely mixed with infrastructure coordination, making it hard to test rules without involving repositories, payment clients, and inventory dependencies.

The controller should remain thin and continue delegating to the service. The repository should remain a persistence boundary and should not become responsible for business decisions. Response mapping should be kept stable to preserve the API contract.

## Refactoring Opportunities

| Priority | Opportunity | Evidence | Impact | Risk |
| --- | --- | --- | --- | --- |
| High | Add characterization tests for order creation | Refactor touches validation, payment, inventory, and persistence | Reduces regression risk before moving logic | Low |
| High | Extract order validation | Validation is mixed into service orchestration | Makes rules explicit and easier to test | Medium |
| Medium | Extract pricing/discount calculation | Future promotion engine is expected | Creates a focused extension point | Medium |
| Medium | Consolidate response mapping | Service likely constructs API response directly | Separates API representation from business workflow | Low |
| Low | Improve method names around order creation steps | Current service has broad responsibilities | Improves readability during staged changes | Low |

## Recommended Plan

### Stage 1: Add Characterization Tests

- Goal: protect current order creation behavior.
- Changes: add tests for successful order creation, invalid order input, discount behavior, inventory failure, payment failure, and persistence failure handling.
- Why now: moving logic without tests would make behavior regressions difficult to detect.
- Risk level: Low.
- Validation: run `./mvnw test -Dtest=OrderServiceTest,OrderControllerTest`.
- Expected review size: small.

### Stage 2: Extract Order Validation

- Goal: make validation rules explicit and independently testable.
- Changes: move validation logic from `OrderService` into an `OrderValidator` or equivalent package-private collaborator.
- Why now: validation is usually behavior-preserving and can be protected with focused tests.
- Risk level: Medium.
- Validation: run order service tests and add direct validator tests.
- Expected review size: small to medium.

### Stage 3: Extract Pricing Calculation

- Goal: prepare for future promotion logic without implementing the promotion engine yet.
- Changes: move discount and price calculation into `OrderPricingService` or `OrderPriceCalculator`.
- Why now: pricing is a coherent responsibility and a likely future extension point.
- Risk level: Medium.
- Validation: add tests for pricing scenarios and run the full order test suite.
- Expected review size: medium.

### Stage 4: Separate Response Mapping

- Goal: keep API response construction separate from order orchestration.
- Changes: move response DTO creation into a mapper class or method matching existing project conventions.
- Why now: this reduces noise in `OrderService` after business rules are extracted.
- Risk level: Low.
- Validation: run controller tests to confirm serialized responses remain unchanged.
- Expected review size: small.

## Validation Plan

Before refactoring:

- Run `./mvnw test`.
- Add characterization tests for important order creation paths.
- Confirm existing API response shape using controller tests.

During refactoring:

- Run focused tests after each extraction.
- Keep each pull request behavior-preserving.
- Review constructor dependencies after each stage.

After refactoring:

- Run `./mvnw test`.
- Confirm order creation API behavior remains unchanged.
- Check that the extracted pricing component can support future promotion rules without changing controller behavior.

## Risks And Mitigations

| Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- |
| Pricing behavior changes during extraction | Medium | High | Add pricing characterization tests before moving calculation logic |
| API response shape changes | Low | High | Keep DTOs unchanged and run controller serialization tests |
| Transaction behavior changes | Medium | High | Preserve existing service-level transaction annotations initially |
| Over-building promotion abstractions | Medium | Medium | Extract pricing responsibility only; do not design the full promotion engine yet |

## Non-Goals

- Do not change REST endpoint paths or DTO fields.
- Do not change the database schema.
- Do not replace the payment provider integration.
- Do not implement the future promotion engine in this refactor.

## Follow-Up Questions

- Which order creation behaviors are considered contractually stable?
- Are discounts currently externally visible in API responses or only persisted internally?

