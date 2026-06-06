# Java Guidelines

## Version And Dependencies

- Confirm the actual local Java version before diagnosing build problems.
- Respect the project's declared Java target until an upgrade task is explicit.
- Treat old-tool warnings on modern Java as useful signals, not automatic blockers.
- Upgrade dependencies deliberately, with tests passing before and after.

## Code Style

- Prefer readable, boring Java over clever abstractions.
- Use constructor injection for new Spring components when practical.
- Keep comments for non-obvious decisions, not line-by-line narration.
- Avoid broad refactors while the project baseline is still being rediscovered.

## Testing

- Add tests around behavior before changing important behavior.
- Prefer focused integration tests for API/persistence flows in small Spring projects.
- Use unit tests for logic-heavy services once logic appears.
- Keep tests readable enough to act as living examples of the API.
