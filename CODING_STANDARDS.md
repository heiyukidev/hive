# Coding standards

Follow the repository's conventions. When a project has no specific rule,
use these defaults.

- Represent meaningful states explicitly. Validate external input at the boundary.
- Keep changes local to the behavior under review. Preserve unrelated edits.
- Give errors enough context to act on without including sensitive payloads.
- Test the observable result. For a bug fix, include a case that fails before
  the fix and passes afterwards.
- Describe how to verify the change from a clean checkout. List any services
  or devices a local test could not cover.
