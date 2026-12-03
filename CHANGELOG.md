# Changelog

## v0.2.0 — 2026-12-03

### Added

- Test suite covering output, budget enforcement and `.git` exclusion.
- `--json` flag emits a machine-readable manifest of files and token counts.
- `CHANGELOG.md`.
- CI runs `pytest` on every push and pull request.

### Fixed

- Budget accounting now skips files that would overflow the token allowance
  instead of truncating them mid-file.

## v0.1.0 — 2026-12-03

### Added

- Initial `ctxpack` CLI: walks a repository, ranks files, writes a single
  context file within a token budget.
- MIT license, contributing guide and GitHub Actions workflow.
