---
name: architecture-guidelines
description: Reusable architecture and decision-making guidance for software projects. Use when Codex is asked to plan architecture, compare implementation approaches, review design tradeoffs, choose Spring Boot/Java/React patterns, define backend/frontend boundaries, update durable architecture knowledge, or guide AI-assisted development workflow before coding.
---

# Architecture Guidelines

## Purpose

Use this skill to make architecture decisions deliberately while still moving in small, verifiable steps. Prefer practical project-fit guidance over abstract purity.

## Core Workflow

1. Identify the decision being made.
2. Read only the relevant reference files listed below.
3. Separate current facts from assumptions.
4. Prefer the smallest design that preserves future options.
5. Name tradeoffs plainly.
6. Recommend a concrete next step and validation path.
7. Update `references/decision-log.md` when a durable architecture decision is made or revised.

## Reference Selection

- For Spring Boot controllers, services, repositories, profiles, persistence, DTOs, validation, and tests, read `references/spring-boot.md`.
- For Java version, dependency, code style, and testing choices, read `references/java.md`.
- For React UI structure, frontend state, API consumption, forms, and UX design direction, read `references/react-ui.md`.
- For AI-assisted workflow, backlog, context files, review checkpoints, and agent collaboration habits, read `references/ai-assisted-workflow.md`.
- For project-independent architecture decisions and lessons learned, read `references/decision-log.md`.

## Operating Principles

- Preserve working baselines before broad changes.
- Build around explicit contracts between layers and applications.
- Prefer boring, understandable architecture for practice projects unless the learning goal requires something else.
- Add abstractions only when they remove real complexity or protect a real boundary.
- Let tests and run commands anchor architectural confidence.
- Keep reusable decisions in this skill; keep project-specific facts in that project's context file or agent file.

## Output Style

When planning or reviewing architecture, include:

- Recommendation.
- Why it fits the current project.
- Tradeoffs.
- Files or layers likely involved.
- Validation.
- Follow-up decision, if any.

Keep recommendations scoped. Avoid turning every design question into a full rewrite plan.
