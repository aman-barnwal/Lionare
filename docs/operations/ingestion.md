# Ingestion and operational scripts

Operator scripts are grouped by responsibility:

- `scripts/ingestion/`: public-data acquisition and normalization jobs.
- `scripts/monitoring/`: operational/live-monitor workflows.
- `scripts/lqie/`: LQIE pattern execution and run-artifact management.
- `scripts/install.sh`: environment installation.

Run scripts from the repository root unless their help text explicitly states otherwise. Configure provider contact details/API credentials through environment variables; never commit secrets. Verify source terms and redistribution restrictions before storing or redistributing data.
