# Data Lake operations

The default local Data Lake root is `~/lionare-data` (overridable through `LIONARE_DATA_LAKE`). Data Lake code lives under `src/lqie/data/lake/`; provider adapters live under `src/lqie/data/providers/`.

The implementation uses local structured files including Parquet and metadata/manifest facilities. Keep raw and derived financial datasets, credentials, and generated run artefacts outside the Git repository. Record source identifiers, retrieval methods/timestamps, units, and licensing/redistribution constraints.
