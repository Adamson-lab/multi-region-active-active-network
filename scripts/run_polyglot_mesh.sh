#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
export PYTHONPATH="$PWD/src"

python3 -m activemeshctl.cli validate
python3 -m activemeshctl.cli compile
python3 scripts/doctor.py
python3 -m unittest discover -s tests -p "test_*.py" -v

if command -v go >/dev/null 2>&1; then
  go run src/go_anycast_probe/anycast_probe.go || true
fi
if command -v rustc >/dev/null 2>&1; then
  rustc src/rust_rtt_matrix/rtt_matrix.rs -o /tmp/rtt_matrix && /tmp/rtt_matrix && rm -f /tmp/rtt_matrix
fi
if command -v node >/dev/null 2>&1; then
  node --experimental-strip-types src/ts_quorum_sim/quorum_sim.ts || true
fi
