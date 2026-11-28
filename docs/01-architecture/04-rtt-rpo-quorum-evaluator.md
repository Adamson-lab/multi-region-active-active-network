# RTT, RPO, Quorum and Split-Brain Evaluator

Details how `src/activemeshctl/evaluator.py` evaluates `max_rtt_ms`, `max_rpo_ms`, `max_loss_pct`, `quorum_healthy`, and `split_brain_detected`.

## Operational Reference

- Active/active region specifications live in `regions/*.yaml` and are checked against `schema/active_active_region.schema.json`.
- Default thresholds and allowlists live in `config/mesh_defaults.json`.
- Run `PYTHONPATH=src python3 -m activemeshctl.cli validate`, `PYTHONPATH=src python3 -m activemeshctl.cli compile`, and `python3 -m unittest discover -s tests -p "test_*.py" -v` to verify.
