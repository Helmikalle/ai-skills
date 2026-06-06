# Plan Quality Checklist

Use this before finalizing the refactoring plan.

## Practicality

- [ ] The plan starts with the lowest-risk useful step.
- [ ] Each stage has a clear goal.
- [ ] Each stage has validation steps.
- [ ] Each stage is reviewable as a pull request.
- [ ] The plan does not require a full rewrite.

## Correctness

- [ ] Behavior-preserving changes are separated from behavior-changing ideas.
- [ ] Public API, persistence, and transaction risks are called out.
- [ ] Missing tests are not ignored.
- [ ] Assumptions are explicit.
- [ ] Risks include mitigations.

## Communication

- [ ] Recommendations use concrete class, method, or package names when available.
- [ ] The plan explains why each step matters.
- [ ] Non-goals are listed.
- [ ] Follow-up questions are limited to decisions that materially affect the plan.
- [ ] The summary is understandable without reading every detail.

