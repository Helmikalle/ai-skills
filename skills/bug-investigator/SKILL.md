# Bug Investigator

## Purpose

Investigate a reported bug against local source code and produce a structured explanation of likely causes, affected code, and next steps.

## Use When

- A bug report needs technical triage.
- Logs or stack traces need to be connected to source code.
- A failing test needs root cause analysis.
- A production issue needs a local investigation plan.

## Inputs

- Bug report or observed behavior.
- Expected behavior.
- Error logs, stack traces, request payloads, or screenshots.
- Repository path.
- Affected files, if known.
- Reproduction steps.
- Environment details.

## Outputs

- Investigation summary.
- Reproduction assessment.
- Likely causes ranked by confidence.
- Relevant files and code paths.
- Suggested diagnostics.
- Recommended fix direction.
- Regression test recommendation.

## Required Files

- `SKILL.md`: main workflow and output contract.
- `inputs.md`: accepted inputs and context checklist.
- `outputs.md`: investigation report format.

## Workflow

1. Restate the bug in precise technical terms.
2. Separate observed facts from assumptions.
3. Trace likely execution paths.
4. Rank hypotheses by evidence.
5. Recommend diagnostics before invasive changes.
6. Propose regression tests once the likely cause is clear.

## Output Format

```markdown
# Bug Investigation

## Summary

## Facts

## Assumptions

## Likely Causes

## Relevant Code Paths

## Diagnostics

## Fix Direction

## Regression Tests
```

## Quality Bar

- Do not claim certainty without evidence.
- Prefer ranked hypotheses over one unsupported answer.
- Connect stack traces and logs to source paths when possible.
- End with concrete next actions.

