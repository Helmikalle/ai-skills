# AI-Assisted Workflow Guidelines

## Project Memory

- Use a project context file for current state, backlog, decisions, open questions, and session logs.
- Use a project agent file for durable agent behavior rules.
- Keep reusable architectural guidance in this skill instead of duplicating it in every project.

## Backlog

- Turn vague next steps into small tickets with expected outcome and validation.
- Reprioritize when the user identifies a more useful learning or safety sequence.
- Pause before the last backlog ticket when the project has a review-checkpoint rule.

## Collaboration

- Start by recovering the baseline: build, test, run, and inspect contracts.
- Make small changes that can be verified.
- Keep the user informed when moving between discovery, implementation, and validation.
- Update project memory after meaningful work, not after every tiny command.

## Reviews

- Review current facts before proposing broad architectural changes.
- Separate "what works now" from "what should become true later."
- Prefer a short recommendation with tradeoffs and a validation step.
