# Mesh Classification Tags

Explains `prod_active_mesh`, `nonprod_active_mesh`, `multi_region_quorum_4plus`, `regional_pair_or_triad`, `split_brain_free`, and `rtt_rpo_loss_sla_compliant`.

## Operational Reference

- Active/active region specifications live in `regions/*.yaml` and are checked against `schema/active_active_region.schema.json`.
- Default thresholds and allowlists live in `config/mesh_defaults.json`.
- Run `PYTHONPATH=src python3 -m activemeshctl.cli validate`, `PYTHONPATH=src python3 -m activemeshctl.cli compile`, and `python3 -m unittest discover -s tests -p "test_*.py" -v` to verify.
