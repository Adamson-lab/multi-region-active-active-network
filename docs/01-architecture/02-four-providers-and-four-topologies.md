# Four Providers and Four Topologies

Covers `anycast-global-edge`, `cross-region-peering`, `active-active-data-mesh`, and `quorum-witness-control` across `ACTIVE_ACTIVE_MESH`, `ANYCAST_RING`, `WITNESS_QUORUM`, and `CROSS_REGION_HUB`.

## Operational Reference

- Active/active region specifications live in `regions/*.yaml` and are checked against `schema/active_active_region.schema.json`.
- Default thresholds and allowlists live in `config/mesh_defaults.json`.
- Run `PYTHONPATH=src python3 -m activemeshctl.cli validate`, `PYTHONPATH=src python3 -m activemeshctl.cli compile`, and `python3 -m unittest discover -s tests -p "test_*.py" -v` to verify.
