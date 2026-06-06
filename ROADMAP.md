# Development Roadmap

## Phase 1: Skill Definitions Only

Goal: make each skill useful as a standalone prompt/workflow.

Deliverables:

- Create `SKILL.md` for each initial skill.
- Define inputs, outputs, scope, workflow, and quality bar.
- Add example input/output files only after the first real usage.
- Keep everything markdown-based.

Exit criteria:

- A developer can manually use each skill against a local Java/Spring Boot repository.
- Every skill has clear required context and a predictable output format.
- No agent orchestration is required.

## Phase 2: Single Repository Analysis Agent

Goal: build one Python agent that can inspect a local repository and invoke one skill at a time.

Deliverables:

- Python CLI entry point.
- Repository scanner for Java, Maven, Gradle, Spring Boot config, tests, and docs.
- Skill runner that loads a selected `SKILL.md`.
- Context pack builder that selects relevant files conservatively.
- Markdown report output.

Recommended first command shape:

```bash
python -m agents.repo_analyzer --repo /path/to/repo --skill spring-boot-reviewer
```

Exit criteria:

- The agent can summarize a repository and produce one skill report.
- It does not modify source files.
- It handles medium-sized repositories without dumping the entire codebase into context.

## Phase 3: Code Modification Capabilities

Goal: let the assistant propose and optionally apply scoped code changes.

Deliverables:

- Patch planning format.
- Dry-run mode.
- Git diff preview.
- Test command detection for Maven and Gradle.
- Guardrails for avoiding unrelated edits.

Recommended order:

1. Generate patch plans only.
2. Generate patches into separate files.
3. Apply patches with explicit approval.
4. Run tests and summarize failures.

Exit criteria:

- Changes are small, reviewable, and tied to one skill objective.
- The agent can explain every modified file.
- The system never rewrites broad areas of code without an explicit plan.

## Phase 4: Multi-Agent Workflows

Goal: coordinate multiple focused agents without making the system hard to understand.

Useful agents:

- Repository analyst.
- Refactor planner.
- Test planner.
- Reviewer.
- Documentation writer.
- Jira ticket writer.

Recommended workflow:

```text
repository analyst -> skill-specific agent -> reviewer -> final report
```

Avoid at this phase:

- Open-ended autonomous loops.
- Agents editing the same files concurrently.
- Complex memory systems.
- Long-running background tasks without clear checkpoints.

Exit criteria:

- Multi-agent runs produce better reports than a single skill alone.
- Each agent has a narrow responsibility.
- Outputs remain inspectable markdown.

## Phase 5: Advanced Tooling Integration

Goal: connect the system to real development tools once the local workflow is reliable.

Possible integrations:

- GitHub pull request review.
- Jira issue creation.
- CI status ingestion.
- Static analysis tools such as Checkstyle, SpotBugs, PMD, Sonar, and Error Prone.
- Test coverage reports.
- Dependency vulnerability reports.
- Architecture diagrams from code structure.

Exit criteria:

- Integrations improve existing workflows instead of replacing developer judgment.
- Authentication and secrets are handled outside skill files.
- Every external action has a dry-run or preview mode.

