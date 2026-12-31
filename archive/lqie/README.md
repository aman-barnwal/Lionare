# LQIE historical source archive

This directory preserves the historical LQIE source and tests as they existed before 0.5.0.
These snapshots are archival references, not importable subpackages of the active `src/lqie` package.
Do not edit archived snapshots to make them resemble current code; fix active code under `src/lqie` instead.

| Snapshot | Source reference | Contents |
|---|---|---|
| 0.1.0 | `dev/lqie-0.3` at `9fd5ab1d7e2fbecd43540e3233609275c0786e41` | Original finance engine, README, project metadata, benchmarks and tests |
| 0.2.0 | `dev/lqie-0.3` at `9fd5ab1d7e2fbecd43540e3233609275c0786e41` | Finance plus quantitative mathematics, benchmarks and tests |
| 0.3.0 | `dev/lqie-0.3` at `9fd5ab1d7e2fbecd43540e3233609275c0786e41` | Full LQIE source, tests, benchmarks and project metadata |
| 0.4.0 | `main` at `f5df377bccf57f3b154c9cde402fc0ad1e96f299` | Pre-0.5.0 active source, tests, benchmarks and model documentation |

The original model filenames are separately preserved under `model-history/` from the
`dev/lqie-0.3` and `dev/lqie-0.4` refs. Their original Git branches are not deleted.
The 0.4 development ref historically reports 0.4.0 in `pyproject.toml` while its
`src/lqie/__init__.py` says 0.3.0; the archived files remain unchanged so the discrepancy
is visible rather than silently rewritten.

No trained `.pt`, `.pth`, `.ckpt`, or `.safetensors` weights are included in this source archive.
Model weights are binary artifacts and must be preserved outside Git with checksums.


## Current release boundary

This directory preserves the source, tests, model-layout history, provenance, and checksums for LQIE 0.1.0 through 0.4.0. These snapshots are historical records and must not be rewritten to match current formatting or APIs. The active 0.5.0 release candidate lives in the repository's `src/lqie/` package and is documented in the root README, changelog, model cards, and `docs/releases/v0.5.0.md`. No trained production checkpoints or private datasets are included in this archive.
