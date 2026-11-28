# Contributing

1. Add or update active/active region YAML files under `regions/*.yaml`.
2. Validate against `schema/active_active_region.schema.json` and `config/mesh_defaults.json`.
3. Run `PYTHONPATH=src python3 -m activemeshctl.cli validate`, `PYTHONPATH=src python3 -m activemeshctl.cli compile`, and `python3 -m unittest discover -s tests -p "test_*.py" -v` before submitting a pull request.
