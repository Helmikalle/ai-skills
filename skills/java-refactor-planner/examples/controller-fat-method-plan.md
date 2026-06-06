# Java Refactoring Plan

## Executive Summary

The main refactoring goal is to move invoice creation business logic out of `InvoiceController#createInvoice` and into a service layer while preserving the existing HTTP contract. Start by strengthening controller tests around request validation and response shape. Then introduce an `InvoiceService` that owns invoice creation orchestration. Keep persistence and API DTOs stable during the first pass.

## Scope

Target:

- Repository: `billing-service`
- Module/package: `com.example.billing.invoice`
- Files/classes: `InvoiceController`, `InvoiceRepository`
- Requested outcome: move business logic out of the controller.

Constraints:

- Public API changes: not allowed.
- Database/schema changes: not allowed.
- Backward compatibility: required.
- Framework or dependency constraints: keep existing Spring MVC behavior.
- Time/review size constraints: first pull request should be small.

Assumptions:

- `InvoiceControllerTest` currently covers at least the happy path.
- There is no existing `InvoiceService`.
- Customer status lookup is either in the controller directly or through an injected dependency.

## Current Design Observations

`InvoiceController#createInvoice` appears to mix HTTP handling with business orchestration. This makes controller tests carry too much responsibility and makes invoice rules harder to test without web-layer setup. The repository should remain focused on persistence, while invoice creation rules should move into a service.

## Refactoring Opportunities

| Priority | Opportunity | Evidence | Impact | Risk |
| --- | --- | --- | --- | --- |
| High | Add or strengthen controller contract tests | Endpoint behavior must stay unchanged | Prevents accidental request/response changes | Low |
| High | Extract invoice creation service | Controller performs validation, customer checks, due date calculation, persistence, and response creation | Separates web and business responsibilities | Medium |
| Medium | Extract due date calculation | Due date rules are business logic | Makes future invoice rules easier to test | Low |
| Medium | Separate response mapping | Controller builds response after persistence | Keeps HTTP representation stable and explicit | Low |

## Recommended Plan

### Stage 1: Protect HTTP Contract

- Goal: preserve current endpoint behavior.
- Changes: ensure tests cover successful creation, invalid request, inactive customer, due date result, and response body fields.
- Why now: moving logic out of the controller risks changing validation or serialization behavior.
- Risk level: Low.
- Validation: run `./gradlew test --tests '*InvoiceControllerTest'`.
- Expected review size: small.

### Stage 2: Introduce InvoiceService

- Goal: move business orchestration out of the controller.
- Changes: create `InvoiceService#createInvoice` and move customer status check, due date calculation, persistence orchestration, and business decisions into it.
- Why now: service extraction directly addresses the highest-value design issue.
- Risk level: Medium.
- Validation: add service-level tests and keep controller tests passing.
- Expected review size: medium.

### Stage 3: Extract Due Date Calculation

- Goal: isolate invoice date rules.
- Changes: move due date calculation into a small calculator or policy class if the logic has multiple branches.
- Why now: date rules are likely to evolve and are easy to test independently.
- Risk level: Low.
- Validation: add focused tests for date scenarios.
- Expected review size: small.

## Validation Plan

Before refactoring:

- Run `./gradlew test`.
- Confirm controller tests assert response status, response fields, and validation behavior.

During refactoring:

- Keep the controller signature and request/response DTOs unchanged.
- Run controller tests after service introduction.
- Add service tests for business rules that no longer need web-layer setup.

After refactoring:

- Run `./gradlew test`.
- Confirm no endpoint contract changes.

## Risks And Mitigations

| Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- |
| Validation behavior changes | Medium | High | Keep validation annotations and controller tests intact |
| Response body changes | Low | High | Assert response JSON fields in controller tests |
| Service extraction changes transaction behavior | Low | Medium | Add transaction annotations only if existing persistence behavior requires them |

## Non-Goals

- Do not rename endpoints.
- Do not change request or response DTO fields.
- Do not change invoice persistence schema.
- Do not introduce an invoice domain model unless the current logic justifies it.

## Follow-Up Questions

- Is customer status lookup already provided by a separate service?
- Are due date rules shared with any other endpoint?

