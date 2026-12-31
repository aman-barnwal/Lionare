# Release process

The package version is declared in `pyproject.toml` and exposed by `lqie.__version__`. Do not confuse an internal engine identifier with the distribution release version.

Before a release:

1. Run the complete unit and integration test suite.
2. Run compilation and `pip check`.
3. Verify all optional detector integrations with installed dependencies.
4. Review installation from a fresh Python 3.12 environment.
5. Update README, CHANGELOG, package version, and model/architecture documentation together.
6. Confirm no credentials, local Data Lake files, virtual environments, or model checkpoints are staged.
7. Open a PR and review CI/results before merging to `main`.

The current reorganization remains under `Unreleased` in `CHANGELOG.md`; it does not declare a new package release.
