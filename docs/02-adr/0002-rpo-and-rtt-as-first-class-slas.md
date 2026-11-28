# ADR 0002: RPO and RTT as First-Class SLAs

Fails regional checks when replication RPO lag (`simulated_rpo_ms`) or RTT (`simulated_rtt_ms`) breaches SLA budgets.

## Operational Reference

- Active/active region specifications live in `regions/*.yaml` and are checked against `schema/active_active_region.schema.json`.
- Default thresholds and allowlists live in `config/mesh_defaults.json`.
- Run `PYTHONPATH=src python3 -m activemeshctl.cli validate`, `PYTHONPATH=src python3 -m activemeshctl.cli compile`, and `python3 -m unittest discover -s tests -p "test_*.py" -v` to verify.
