# Java Test Generator

## Purpose

Generate practical test plans and test case specifications for Java and Spring Boot code.

## Use When

- A class or endpoint lacks meaningful tests.
- A refactor needs safety coverage before implementation.
- A bug needs a regression test.
- A pull request needs test coverage recommendations.

## Inputs

- Target repository path.
- Classes, methods, controllers, services, repositories, or bug scenario to test.
- Existing test framework: JUnit 5, Mockito, AssertJ, Spring Boot Test, Testcontainers, or other.
- Existing related tests.
- Build tool and test command.
- Boundaries: unit, slice, integration, contract, or regression tests.

## Outputs

- Test strategy.
- Test cases grouped by behavior.
- Recommended fixtures and mocks.
- Edge cases.
- Suggested test file names.
- Optional code snippets when requested.

## Required Files

- `SKILL.md`: main workflow and output contract.
- `inputs.md`: accepted inputs and context checklist.
- `outputs.md`: report format.

## Workflow

1. Identify observable behavior.
2. Classify test level: unit, slice, integration, or regression.
3. Inspect existing test conventions.
4. Recommend the minimum useful test set.
5. Include edge cases and failure paths.
6. Explain what should not be mocked.

## Output Format

```markdown
# Java Test Plan

## Scope

## Existing Test Conventions

## Recommended Tests

## Fixtures And Test Data

## Edge Cases

## Suggested Files
```

## Quality Bar

- Prefer behavior-focused tests over implementation-detail tests.
- Match existing project conventions.
- Keep mocks narrow and purposeful.
- Include regression tests for known bugs.

