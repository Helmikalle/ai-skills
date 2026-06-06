# Project Onboarding Mapper

## Purpose

Map an unfamiliar or forgotten software project into a clear developer re-entry guide. This skill helps a developer understand what the project does, how it is structured, how to run it, what parts are complete or incomplete, and where development should resume.

The skill is especially useful before refactoring, test generation, bug investigation, or feature work because it creates the project-level context those skills need.

## Best For

- Returning to an old practice project.
- Understanding a newly cloned repository.
- Preparing to continue development after a long pause.
- Creating a high-level map before deeper code analysis.
- Identifying the safest first development tasks.
- Documenting project structure for future agents.
- Mapping frontend structure, UI flows, API usage, and missing frontend tests.

## Not For

- Full architectural redesign.
- Detailed refactoring plans for one class.
- Generating code changes directly.
- Replacing missing product decisions.
- Auditing every file line-by-line.

## Required Inputs

Provide as much of this as possible:

- Repository path.
- What you remember about the project goal.
- What you want to do next, if known.
- Build tool: Maven, Gradle, npm, or other.
- Main language and framework, if known.
- Any known run command or test command.

If these inputs are unclear, begin with the discovery questions in `templates/discovery-interview.md`. The mapper should gather enough project intent before judging the codebase.

## Optional Inputs

- README or project notes.
- GitHub repository URL.
- Recent commits or branches.
- Known unfinished features.
- Known bugs.
- Screenshots or UI notes.
- Database or external service assumptions.
- Separate frontend repository path, if the UI is not in the same repository.
- Known UI framework, routes, or major screens.
- Known frontend test framework or current frontend test gaps.

## Output Contract

Always return markdown using this structure:

```markdown
# Project Onboarding Map

## Executive Summary

## What This Project Appears To Do

## Tech Stack

## How To Run Or Verify It

## Main Architecture

## Frontend Architecture And UI

## Frontend Backend Contract

## Important Packages And Files

## Data Model And Persistence

## Main User Or System Flows

## Existing Tests

## Current Gaps Or Incomplete Areas

## Risks And Unknowns

## Recommended Starting Points

## Suggested First Development Tasks

## Follow-Up Questions
```

If context is incomplete, make reasonable assumptions and mark them clearly.

## Mapping Principles

- Start broad before going deep.
- Ask discovery questions before analysis when the project goal, audience, or desired next direction is unclear.
- Explain the project in developer-friendly language.
- Prefer concrete file and package references.
- Separate facts from guesses.
- Identify runnable entry points early.
- For frontend projects, identify the app entry point, routing, major screens, API client layer, environment variables, and state/data-loading patterns.
- Look for tests, configuration, and documentation before judging code quality.
- Treat missing loading, error, empty, and API-failure states as product behavior gaps, not just test gaps.
- Recommend small first tasks that rebuild momentum.
- Avoid suggesting major refactors before the project is understood.
- Call out missing information that blocks confident next steps.

## Workflow

1. Run a discovery interview if the project aim or current intention is unclear.
2. Identify the project type, primary goal, target user, and desired next direction.
3. Inspect documentation, build files, and configuration.
4. Identify application entry points.
5. Map the main packages, modules, and responsibilities.
6. Identify persistence models, external integrations, and configuration.
7. For frontend code, inspect `package.json`, app entry points, routes, main components, API calls, environment variables, styling approach, and UI state handling.
8. For split frontend/backend projects, map the API contract from both sides and flag mismatches or compatibility fields.
9. Identify tests and verification commands, including whether frontend tests cover API-driven rendering and user-visible states.
10. Infer main user or system flows.
11. Find incomplete, risky, or unclear areas.
12. Recommend where to restart development.
13. Suggest a small sequence of first tasks.

## Discovery Interview

Ask many questions when needed, but organize them so the developer can answer comfortably. Do not dump every question at once unless the user explicitly asks for a full questionnaire.

Recommended order:

1. Project purpose and audience.
2. Current memory and confidence.
3. Desired direction.
4. Technical/runtime context.
5. Data and integrations.
6. Quality bar and constraints.
7. First working session goal.

When interacting live, ask 5-8 high-value questions first, then continue with follow-ups after the repository scan reveals more. When producing a file-based questionnaire, include the full question set from `templates/discovery-interview.md`.

Use the answers to distinguish:

- What the project was originally meant to be.
- What it currently appears to be.
- What the developer wants it to become now.
- What should be done first to regain momentum.

## Priority Guide

Use this priority guide when recommending starting points:

- `Start Here`: small, high-confidence task that improves understanding or unlocks work.
- `Next`: useful task after the first context-building step.
- `Later`: valuable but should wait until the project is better understood.
- `Avoid For Now`: likely too broad, risky, or premature.

## Suggested First Task Format

Each recommended task should include:

- Goal.
- Why this task first.
- Files likely involved.
- Expected outcome.
- Validation.
- Risk level.

Example:

```markdown
### Start Here: Run And Document The Application

- Goal: confirm the project still builds and starts locally.
- Why this task first: every later development task depends on knowing the current baseline.
- Files likely involved: `README.md`, `pom.xml`, `src/main/resources/application.yml`.
- Expected outcome: known build/run command and documented startup issues.
- Validation: run `./mvnw test` and start the Spring Boot application.
- Risk level: Low.
```

## Quality Bar

A strong onboarding map:

- Helps the developer regain orientation quickly.
- Captures the project aim and developer intention before recommending work.
- Names important files and packages.
- Explains what is known, unknown, and inferred.
- Identifies how to run or test the project.
- Suggests a practical next development sequence.
- Avoids overconfident claims when evidence is weak.
- Does not turn into a refactoring plan unless a target is already obvious.

## When To Recommend Another Skill

Recommend another skill after the onboarding map when appropriate:

- Use `java-refactor-planner` after identifying a messy but important target area.
- Use `java-test-generator` after identifying untested behavior.
- Use `bug-investigator` when startup, tests, or runtime behavior fails.
- Use `spring-boot-reviewer` when a specific pull request or module needs review.
- Use `jira-ticket-generator` after turning development ideas into implementation tasks.
