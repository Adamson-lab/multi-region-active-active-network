# Multi-Format Mesh Reporting

Covers per-provider JSON files, `active-active-matrix.csv`, `active-active-junit.xml`, `active-active-summary.txt`, and `active-active-audit-ledger.json`.

## Operational Reference

- Active/active region specifications live in `regions/*.yaml` and are checked against `schema/active_active_region.schema.json`.
- Default thresholds and allowlists live in `config/mesh_defaults.json`.
- Run `PYTHONPATH=src python3 -m activemeshctl.cli validate`, `PYTHONPATH=src python3 -m activemeshctl.cli compile`, and `python3 -m unittest discover -s tests -p "test_*.py" -v` to verify.
