# Multi-Region Active/Active Architecture Overview

Explains how declarative active/active regional specs in `regions/*.yaml` are validated, evaluated for cross-region RTT, replication RPO, packet loss, quorum health, and split-brain absence, exported as JSON/CSV/JUnit/TXT reports, and chained into a SHA-256 ledger.

## Operational Reference

- Active/active region specifications live in `regions/*.yaml` and are checked against `schema/active_active_region.schema.json`.
- Default thresholds and allowlists live in `config/mesh_defaults.json`.
- Run `PYTHONPATH=src python3 -m activemeshctl.cli validate`, `PYTHONPATH=src python3 -m activemeshctl.cli compile`, and `python3 -m unittest discover -s tests -p "test_*.py" -v` to verify.
