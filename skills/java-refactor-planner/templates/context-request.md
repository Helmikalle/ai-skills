# Context Request

Use this template when asking a developer for the minimum context needed to produce a useful refactoring plan.

## Required

- What repository or module should be analyzed?
- What files, classes, packages, or pull request should be in scope?
- What is painful about the current code?
- What should be easier after the refactor?
- Are public API changes allowed?
- Are database schema changes allowed?
- What test command should validate the work?

## Helpful

- Which tests currently cover this code?
- Are there upcoming feature changes this refactor should support?
- Are there production incidents or known bugs related to this area?
- Are there team conventions that should guide package structure, naming, or layering?
- Is the desired output a high-level plan, pull-request breakdown, or implementation-ready checklist?

## Minimal Request Format

```markdown
Repository:
Target scope:
Problem:
Desired outcome:
Constraints:
Build/test command:
Relevant tests:
```

