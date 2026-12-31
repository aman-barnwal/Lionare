# Release process

The Python distribution version is declared in `pyproject.toml` and exposed by `lqie.__version__`. The package version, README, changelog, model cards, and release notes must agree.

## Before merge

1. Preserve prior source/test snapshots with source commit identifiers and SHA-256 checksums. Do not rewrite archived releases to satisfy current formatting rules.
2. Run every preserved historical test suite and the complete current test suite.
3. Run compilation, Ruff critical checks, and `pip check`.
4. Build wheel and source distributions; validate metadata with Twine. Test the wheel in a clean environment with `PYTHONPATH` unset.
5. Review the maintained README files, changelog, model cards, limitations, and release notes together.
6. Confirm no credentials, local Data Lake files, virtual environments, or model checkpoints are staged.
7. Open a pull request and review CI and test results before merging to `main`.

## After merge

Create and push the annotated version tag, then publish the GitHub Release with the wheel, source distribution, checksums, and [LQIE 0.5.0 release notes](v0.5.0.md). Do not create the tag before the PR is merged.
