# Refactoring Risk Register

| Risk | Signal | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| Behavior changes during extraction | Tests fail or production behavior differs | Medium | High | Add characterization tests before extraction | Developer |
| Public API compatibility break | Controller contract or DTO changes | Low | High | Keep API models unchanged in early stages | Developer |
| Transaction boundary changes | Lazy loading errors or partial writes | Medium | High | Preserve service-level transaction annotations initially | Developer |
| Over-abstraction | New interfaces with one implementation | Medium | Medium | Introduce interfaces only for real boundaries | Reviewer |
| Review becomes too large | PR touches many unrelated files | Medium | Medium | Split mechanical changes from design changes | Developer |

