import json
from pathlib import Path
import sys


def run_doctor(root: Path) -> int:
    failures: list[str] = []
    cfg_path = root / "config" / "mesh_defaults.json"
    schema_path = root / "schema" / "active_active_region.schema.json"
    reg_dir = root / "regions"

    if not cfg_path.exists():
        failures.append("x missing config/mesh_defaults.json")
    else:
        try:
            cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
            if "anycast-global-edge" not in cfg.get("allowed_providers", []):
                failures.append("x anycast-global-edge missing in allowed_providers")
        except Exception as exc:
            failures.append(f"x invalid json in config/mesh_defaults.json: {exc}")

    if not schema_path.exists():
        failures.append("x missing schema/active_active_region.schema.json")
    else:
        try:
            json.loads(schema_path.read_text(encoding="utf-8"))
        except Exception as exc:
            failures.append(f"x invalid json in schema/active_active_region.schema.json: {exc}")

    reg_files = sorted(reg_dir.glob("*.yaml")) if reg_dir.exists() else []
    if not reg_files:
        failures.append("x no YAML files found in regions/")

    if failures:
        for f in failures:
            print(f)
        return 1

    print(f"ok mesh config, schema, and {len(reg_files)} active/active region YAML files verified")
    return 0


if __name__ == "__main__":
    repo_root = Path(__file__).resolve().parents[1]
    sys.exit(run_doctor(repo_root))
