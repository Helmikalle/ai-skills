# React UI Guidelines

## Structure

- Treat the frontend/backend API contract as a first-class boundary.
- Keep API client code discoverable and separate from presentation components when the app grows.
- Prefer small components around real user flows instead of premature component libraries.
- Keep data loading, loading states, empty states, and error states visible in design decisions.

## UX Direction

- Build the actual usable experience first, not a marketing shell.
- Let the domain shape the UI. A historical showcase can be visual and content-rich, but navigation should stay calm and clear.
- Images should help users inspect the real place or object, not act as vague decoration.
- Text should fit its containers across mobile and desktop.

## API Contract

- Before backend model changes, scan what the React app currently expects.
- Record endpoint paths, fields, and response shapes.
- Prefer additive API changes when keeping an old frontend running.
- Rename fields only with a migration plan or coordinated frontend change.
