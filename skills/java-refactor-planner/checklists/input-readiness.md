# Input Readiness Checklist

Use this before producing a refactoring plan.

## Scope

- [ ] Repository or module is identified.
- [ ] Target files, classes, packages, or diff are identified.
- [ ] Requested outcome is clear.
- [ ] Known constraints are listed.
- [ ] Non-goals are known or can be inferred.

## Code Context

- [ ] Main class responsibilities are understood.
- [ ] Important collaborators are identified.
- [ ] External boundaries are identified: REST, messaging, database, files, third-party APIs.
- [ ] Transaction boundaries are identified where relevant.
- [ ] Validation and error handling paths are identified.

## Test Context

- [ ] Existing tests are identified.
- [ ] Build or test command is known.
- [ ] Missing critical tests are called out.
- [ ] Risky behavior has a characterization-test recommendation.

## Planning Context

- [ ] Plan stages can be reviewed independently.
- [ ] First stage is useful on its own.
- [ ] Behavior-preserving work is separated from behavior-changing work.
- [ ] Risks have concrete mitigations.

