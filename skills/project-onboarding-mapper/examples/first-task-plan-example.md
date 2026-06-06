# First Development Tasks

## Recommended Sequence

### Task 1: Establish The Baseline

- Goal: confirm whether the project builds, tests, and starts locally.
- Why first: it reveals whether development can resume normally or whether the first work is environment repair.
- Files likely involved: `pom.xml`, `build.gradle`, `src/main/resources/application.yml`, `README.md`.
- Command to run: detected Maven or Gradle test command.
- Success criteria: build/test result is known and startup requirements are documented.
- Risk level: Low.

### Task 2: Update README With Verified Commands

- Goal: make the project easier to re-enter next time.
- Why next: it captures the baseline while the details are fresh.
- Files likely involved: `README.md`.
- Command to run: same verified build/test/run commands.
- Success criteria: README includes accurate local setup instructions.
- Risk level: Low.

### Task 3: Map The Core Feature Flow

- Goal: understand how the main project goal is implemented.
- Why next: it creates enough context to choose useful feature work or refactoring.
- Files likely involved: controller, service, repository, model/entity, tests for the core feature.
- Command to run: focused tests if available.
- Success criteria: one main user/system flow is documented from entry point to persistence.
- Risk level: Low.

## Avoid For Now

- Rewriting package structure.
- Adding authentication before the current app baseline is known.
- Refactoring services before tests and flows are understood.
- Adding a large new feature before the app runs locally.

## When To Reassess

Reassess the plan after:

- Build and test results are known.
- Startup either works or the blocker is documented.
- The main feature flow is mapped.
- The first small improvement is identified.

