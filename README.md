# AI Skills

Reusable AI skills and agents for local software development workflows.

This project starts with skill definitions before introducing agents. Each skill is intended to be independently usable, explicit about inputs and outputs, and practical for Java/Spring Boot repositories.

## Recommended Structure

```text
ai-skills/
  README.md
  ROADMAP.md
  skills/
    project-onboarding-mapper/
      SKILL.md
      templates/
      examples/
      checklists/
    java-refactor-planner/
      SKILL.md
      templates/
      examples/
      checklists/
    java-test-generator/
      SKILL.md
      inputs.md
      outputs.md
    spring-boot-reviewer/
      SKILL.md
      inputs.md
      outputs.md
    jira-ticket-generator/
      SKILL.md
      inputs.md
      outputs.md
    bug-investigator/
      SKILL.md
      inputs.md
      outputs.md
  agents/
    README.md
    python/
      README.md
  examples/
    README.md
```

## Initial Skills

| Skill | Purpose | Primary Output |
| --- | --- | --- |
| `project-onboarding-mapper` | Map an unfamiliar or forgotten repository and recommend where to resume development. | Project onboarding map with starting tasks. |
| `java-refactor-planner` | Analyze Java code and produce safe, staged refactoring plans. | Refactoring plan with risks and validation steps. |
| `java-test-generator` | Propose focused unit and integration tests for Java/Spring code. | Test plan and test case specifications. |
| `spring-boot-reviewer` | Review Spring Boot code for maintainability, correctness, and framework usage. | Review findings ordered by severity. |
| `jira-ticket-generator` | Convert technical context into practical Jira tickets. | Ready-to-copy Jira issue markdown. |
| `bug-investigator` | Investigate a bug report against local code and propose likely causes. | Investigation report with hypotheses and next actions. |

## Design Principles

- Start with markdown-only skills.
- Keep each skill usable without an agent.
- Prefer explicit inputs and outputs over hidden conventions.
- Add automation only after the manual workflow is useful.
- Optimize for local repository analysis first.
- Keep Java/Spring Boot as the main target.
- Use Python for the first agent implementation.
