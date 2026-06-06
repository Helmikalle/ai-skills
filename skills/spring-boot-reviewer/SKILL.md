# Spring Boot Reviewer

## Purpose

Review Spring Boot code for correctness, maintainability, framework usage, configuration risk, and production readiness.

## Use When

- Reviewing a pull request.
- Assessing a Spring Boot service before refactoring.
- Checking controller, service, repository, configuration, or security code.
- Looking for architectural or operational risks.

## Inputs

- Repository path.
- Pull request diff or target files.
- Spring Boot version, if known.
- Build tool and test command.
- Application configuration files.
- Relevant controllers, services, repositories, DTOs, entities, and tests.

## Outputs

- Findings ordered by severity.
- File-specific observations.
- Suggested fixes.
- Missing tests.
- Configuration and operational risks.
- Positive notes only when useful.

## Required Files

- `SKILL.md`: main workflow and output contract.
- `inputs.md`: accepted inputs and context checklist.
- `outputs.md`: report format.

## Workflow

1. Determine review scope.
2. Inspect request handling, validation, transactions, persistence, security, and configuration.
3. Look for correctness bugs before style issues.
4. Check whether tests cover changed behavior.
5. Produce concise findings with concrete file references.

## Output Format

```markdown
# Spring Boot Review

## Findings

## Missing Tests

## Operational Risks

## Questions

## Summary
```

## Quality Bar

- Findings must be actionable.
- Severity ordering matters.
- Prefer concrete risks over broad advice.
- Do not recommend large rewrites unless the risk justifies it.

