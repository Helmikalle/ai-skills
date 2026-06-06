# Java Refactor Planner

## Purpose

Create safe, staged refactoring plans for Java and Spring Boot codebases. This skill analyzes a focused area of source code, identifies maintainability issues, separates behavior-preserving changes from behavior-changing ideas, and produces a practical plan a developer can review before editing code.

The skill does not modify source code. Its job is to produce a clear plan with scope, rationale, risks, sequencing, and validation steps.

## Best For

- Large service classes with mixed responsibilities.
- Controllers that contain business logic.
- Duplicate validation, mapping, or persistence code.
- Confusing package structure.
- Refactoring before adding a feature.
- Creating a safe plan before asking an agent to edit code.
- Breaking a broad cleanup idea into reviewable pull requests.

## Not For

- Generating implementation patches directly.
- Redesigning the whole system from scratch.
- Changing external API behavior without explicit approval.
- Replacing a missing product requirement or architecture decision.
- Optimizing performance without measurements.

## Required Inputs

Provide as much of this as possible:

- Repository path.
- Target scope: files, classes, packages, module, or pull request diff.
- Current problem: what feels painful, risky, duplicated, slow to change, or hard to test.
- Desired outcome: what should be easier after the refactor.
- Constraints: public APIs, database schema, backward compatibility, deadlines, framework restrictions.
- Build tool: Maven or Gradle.
- Test command, if known.
- Relevant tests or note that tests are missing.

## Optional Inputs

- Recent review comments.
- Architecture notes.
- Error logs.
- Dependency constraints.
- Code ownership boundaries.
- Style guide or team conventions.
- Known production risks.

## Output Contract

Always return markdown using this structure:

```markdown
# Java Refactoring Plan

## Executive Summary

## Scope

## Current Design Observations

## Refactoring Opportunities

## Recommended Plan

## Validation Plan

## Risks And Mitigations

## Non-Goals

## Follow-Up Questions
```

If the input is incomplete, still produce the best possible plan and clearly mark assumptions.

## Planning Principles

- Prefer behavior-preserving changes first.
- Keep each stage small enough for one understandable pull request.
- Preserve public contracts unless the user explicitly asks to change them.
- Avoid introducing abstractions before the duplicated or unstable behavior is clear.
- Improve testability before deep structural changes.
- Separate mechanical cleanup from design changes.
- Avoid broad package reshuffles unless there is a concrete maintainability benefit.
- Recommend tests before risky refactors.
- Call out when refactoring should wait because requirements are unclear.

## Refactoring Categories

Use these categories when describing opportunities:

- `Extract Method`: split complex logic into named private methods.
- `Extract Class`: move a coherent responsibility into a new class.
- `Move Method`: place behavior closer to the data or dependency it uses.
- `Introduce Interface`: define a boundary only when multiple implementations, testing seams, or external adapters justify it.
- `Replace Conditional`: simplify branching with polymorphism, lookup tables, strategies, or clearer guard clauses.
- `Consolidate Mapping`: centralize repeated DTO/entity conversion.
- `Consolidate Validation`: centralize repeated validation rules.
- `Clarify Transaction Boundary`: move transaction ownership to the service layer.
- `Separate Web And Domain Logic`: keep controllers thin and services focused.
- `Improve Naming`: rename classes, methods, or variables to match actual responsibility.
- `Reduce Coupling`: remove unnecessary direct dependencies between modules or layers.

## Workflow

1. Confirm the target scope.
2. Identify the current responsibilities of the target code.
3. Map important dependencies and data flow.
4. Identify tests that already protect behavior.
5. Detect maintainability issues and classify them by impact.
6. Build a staged plan from lowest risk to highest risk.
7. Add validation steps for each stage.
8. Identify risks, assumptions, and non-goals.
9. Recommend whether the next action should be testing, refactoring, investigation, or clarification.

## Severity Guide

Use severity to prioritize refactoring opportunities:

- `High`: likely to cause bugs, makes upcoming changes risky, hides business rules, or has weak/no test protection.
- `Medium`: slows development, creates duplication, or increases review complexity.
- `Low`: readability or naming issue with limited behavioral risk.

## Plan Stage Format

Each recommended stage should include:

- Goal.
- Changes.
- Why now.
- Risk level.
- Validation.
- Expected review size.

Example:

```markdown
### Stage 1: Add Characterization Tests

- Goal: protect current pricing behavior before changing structure.
- Changes: add service-level tests for discount, tax, and invalid input scenarios.
- Why now: existing code mixes pricing and persistence, so tests reduce regression risk.
- Risk level: Low.
- Validation: run `./mvnw test -Dtest=PricingServiceTest`.
- Expected review size: small.
```

## Quality Bar

A strong refactoring plan:

- Names the concrete code smell or design issue.
- Explains why the issue matters.
- Keeps sequencing practical.
- Includes test strategy.
- Respects existing framework conventions.
- Distinguishes facts from assumptions.
- Avoids vague advice such as "clean up the class" without specific steps.

## When To Stop

Stop at a planning recommendation if:

- The requested scope is too broad.
- There are no tests around risky behavior.
- The behavior is not understood.
- The refactor depends on a product decision.
- The code appears to require a bug fix before structural cleanup.

In those cases, recommend the smallest next useful action.

