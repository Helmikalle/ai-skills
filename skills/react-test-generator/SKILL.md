---
name: react-test-generator
description: Generate or improve React frontend tests for components, pages, hooks, API-driven UI flows, and user-visible states. Use when adding Jest, React Testing Library, Vitest, Cypress, or Playwright tests; when a React app has missing tests; when API calls need mocking; or when frontend behavior such as loading, error, empty, and success states needs coverage.
---

# React Test Generator

## Purpose

Create focused React tests that verify user-visible behavior and protect API-driven UI flows without coupling tests to component internals.

## Best For

- Adding first tests to an under-tested React app.
- Testing components that fetch or display backend data.
- Covering loading, error, empty, and success states.
- Replacing brittle implementation-detail tests with behavior tests.
- Creating smoke tests for important pages or routes.
- Adding regression tests before frontend refactors.

## Not For

- Snapshot-heavy testing as the primary strategy.
- Testing private component state directly.
- Replacing manual accessibility or visual review.
- End-to-end test suites before the app has basic component coverage.

## Discovery Checklist

Before writing tests, inspect:

- Test runner and scripts in `package.json`.
- Existing setup files such as `setupTests.js`, `vitest.setup.*`, or test utilities.
- Main component or page entry points.
- API client modules and environment variables.
- Current data-fetching pattern: direct `fetch`/`axios`, custom client, hook, or state library.
- Router, context providers, and app-level wrappers needed for rendering.
- UI states already implemented: loading, error, empty, success, disabled, validation.

If no tests exist, start with one narrow smoke test and one API-driven component test before proposing broad test infrastructure changes.

## Testing Principles

- Test what the user can observe: text, roles, labels, images, navigation, disabled states, and error messages.
- Prefer React Testing Library queries by role, label, text, or alt text.
- Mock at the boundary closest to the app design: usually the API client module, not every internal function.
- Cover async UI with `findBy*`, `waitFor`, or user-event interactions instead of arbitrary timers.
- Keep tests deterministic: no real network, no real backend dependency, no hidden shared state.
- Add accessibility-friendly markup when good tests are hard to write because elements have no roles, labels, or alt text.
- Avoid testing implementation details such as hook state variables, CSS class names, or component method calls unless no user-visible behavior exists.

## Recommended Test Order

1. Confirm the test command runs.
2. Add or fix test setup only if the existing command cannot render React components.
3. Add a smoke test for the app shell or an important page.
4. Add API-driven component tests for success, loading, error, and empty states.
5. Add interaction tests for user actions such as filtering, navigation, forms, or carousel controls.
6. Add regression tests around bugs before changing the implementation.
7. Consider browser-level tests only after component tests cover core behavior.

## API-Driven Component Pattern

Use this shape when a component fetches backend data:

```javascript
import { render, screen } from '@testing-library/react';
import apiClient from '../api/client';
import ComponentUnderTest from './ComponentUnderTest';

jest.mock('../api/client');

test('renders content from the API', async () => {
  apiClient.get.mockResolvedValueOnce({
    data: [{ id: 1, title: 'Old saw complex' }]
  });

  render(<ComponentUnderTest />);

  expect(await screen.findByText(/old saw complex/i)).toBeInTheDocument();
});
```

Adapt the mock style to the project runner:

- Jest: `jest.mock(...)`.
- Vitest: `vi.mock(...)`.
- MSW: use when many tests need realistic request/response behavior across components.

## Coverage Targets

For each important API-driven component, aim for:

- Success: expected content renders from representative backend data.
- Loading: user gets a clear temporary state while data is pending.
- Error: failed request produces a visible recovery or fallback state.
- Empty: empty response does not render broken UI.
- Compatibility: temporary backend fields or fallbacks behave as expected during API migrations.

## Output Style

When generating tests:

- Name the behavior being protected.
- Show the files changed.
- Explain why each test matters.
- Mention any UI changes required to make behavior testable.
- Include the exact test command used or recommended.

Keep teaching notes short and practical: explain the testing habit, not just the syntax.
