# Jira Ticket Generator

## Purpose

Turn technical context into clear Jira tickets that are specific enough for planning and implementation.

## Use When

- A bug investigation needs to become a fix ticket.
- A refactoring plan needs implementation tasks.
- A review finding needs follow-up work.
- A feature or improvement needs acceptance criteria.

## Inputs

- Problem statement.
- Repository or component affected.
- Relevant technical context.
- Desired issue type: bug, story, task, spike, or improvement.
- Priority or severity, if known.
- Constraints and dependencies.

## Outputs

- Jira-ready title.
- Description.
- Acceptance criteria.
- Technical notes.
- Scope and non-goals.
- Testing notes.
- Dependencies and risks.

## Required Files

- `SKILL.md`: main workflow and output contract.
- `inputs.md`: accepted inputs and context checklist.
- `outputs.md`: ticket format.

## Workflow

1. Classify the ticket type.
2. Convert vague context into a concrete outcome.
3. Keep implementation guidance separate from acceptance criteria.
4. Add testing expectations.
5. Call out dependencies and unknowns.

## Output Format

```markdown
# Jira Ticket

## Title

## Type

## Description

## Acceptance Criteria

## Technical Notes

## Testing Notes

## Dependencies

## Non-Goals
```

## Quality Bar

- The title should describe the outcome, not the activity.
- Acceptance criteria should be verifiable.
- Avoid stuffing multiple unrelated changes into one ticket.
- Include a spike recommendation when the implementation path is uncertain.

