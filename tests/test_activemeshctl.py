from pathlib import Path
import sys
import tempfile
import time
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from activemeshctl.cli import (
    compile_mesh_artifacts,
    parse_flat_yaml,
    run_validate,
    validate_region_spec,
)
from activemeshctl.evaluator import evaluate_all_regions, evaluate_region_spec
from ledger.mesh_chain import MeshAuditLedger
from scripts.doctor import run_doctor


class TestMultiRegionActiveActiveNetwork(unittest.TestCase):
    def test_validation_positive_and_negative_cases(self) -> None:
        valid = {
            "region_id": "mesh-test-001",
            "provider": "anycast-global-edge",
            "environment": "global-edge",
            "topology": "ANYCAST_RING",
            "primary_region": "us-east-1",
            "peer_region": "eu-west-1",
            "active_regions": 4,
            "max_rtt_ms": 80.0,
            "simulated_rtt_ms": 68.4,
            "max_rpo_ms": 500.0,
            "simulated_rpo_ms": 140.0,
            "max_loss_pct": 0.2,
            "simulated_loss_pct": 0.02,
            "quorum_healthy": True,
            "split_brain_detected": False,
            "owner_team": "global-edge",
        }
        ok, errs = validate_region_spec(valid)
        self.assertTrue(ok, errs)

        invalid = {
            "region_id": "x",
            "provider": "unknown-provider",
            "environment": "lab",
            "topology": "STAR_RING",
            "primary_region": "a",
            "peer_region": "b",
            "active_regions": 1,
            "max_rtt_ms": -5.0,
            "simulated_rtt_ms": -1.0,
            "max_rpo_ms": -10.0,
            "simulated_rpo_ms": -2.0,
            "max_loss_pct": 150.0,
            "simulated_loss_pct": -1.0,
            "quorum_healthy": "yes",
            "split_brain_detected": 1,
            "owner_team": "a",
        }
        bad_ok, bad_errs = validate_region_spec(invalid)
        self.assertFalse(bad_ok)
        self.assertGreaterEqual(len(bad_errs), 10)

    def test_rtt_rpo_quorum_and_split_brain_evaluation(self) -> None:
        healthy_spec = {
            "region_id": "mesh-ok-001",
            "provider": "quorum-witness-control",
            "environment": "prod",
            "topology": "WITNESS_QUORUM",
            "primary_region": "us-east-1",
            "peer_region": "eu-west-1",
            "active_regions": 5,
            "max_rtt_ms": 85.0,
            "simulated_rtt_ms": 66.5,
            "max_rpo_ms": 250.0,
            "simulated_rpo_ms": 85.0,
            "max_loss_pct": 0.1,
            "simulated_loss_pct": 0.01,
            "quorum_healthy": True,
            "split_brain_detected": False,
            "owner_team": "consensus-ops",
        }
        res_ok = evaluate_region_spec(healthy_spec)
        self.assertEqual(res_ok.status, "PASS")

        broken_spec = {
            "region_id": "mesh-fail-001",
            "provider": "active-active-data-mesh",
            "environment": "prod",
            "topology": "ACTIVE_ACTIVE_MESH",
            "primary_region": "us-east-1",
            "peer_region": "eu-central-1",
            "active_regions": 3,
            "max_rtt_ms": 50.0,
            "simulated_rtt_ms": 120.0,
            "max_rpo_ms": 200.0,
            "simulated_rpo_ms": 650.0,
            "max_loss_pct": 0.1,
            "simulated_loss_pct": 1.5,
            "quorum_healthy": False,
            "split_brain_detected": True,
            "owner_team": "data-mesh",
        }
        res_bad = evaluate_region_spec(broken_spec)
        self.assertEqual(res_bad.status, "FAIL")
        self.assertFalse(res_bad.rtt_within_sla)
        self.assertFalse(res_bad.rpo_within_sla)
        self.assertFalse(res_bad.loss_within_sla)
        self.assertTrue(res_bad.split_brain_detected)

    def test_compile_and_ledger_tamper(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "regions").mkdir()
            (root / "regions" / "r1.yaml").write_text(
                "region_id: mesh-tmp-001\n"
                "provider: cross-region-peering\n"
                "environment: prod\n"
                "topology: ACTIVE_ACTIVE_MESH\n"
                "primary_region: us-east-1\n"
                "peer_region: us-west-2\n"
                "active_regions: 3\n"
                "max_rtt_ms: 70.0\n"
                "simulated_rtt_ms: 58.2\n"
                "max_rpo_ms: 400.0\n"
                "simulated_rpo_ms: 120.0\n"
                "max_loss_pct: 0.1\n"
                "simulated_loss_pct: 0.01\n"
                "quorum_healthy: true\n"
                "split_brain_detected: false\n"
                "owner_team: core-backbone\n",
                encoding="utf-8",
            )
            summary = compile_mesh_artifacts(root)
            self.assertEqual(summary["total_regions"], 1)
            self.assertEqual(summary["passed_count"], 1)
            self.assertTrue(summary["chain_valid"])
            self.assertTrue((root / summary["matrix_csv"]).exists())
            self.assertTrue((root / summary["junit_xml"]).exists())
            self.assertTrue((root / summary["summary_txt"]).exists())
            junit_text = (root / summary["junit_xml"]).read_text(encoding="utf-8")
            self.assertIn('tests="1" failures="0"', junit_text)

        ledger = MeshAuditLedger()
        ledger.append("evaluated_active_region", "mesh-tmp-001", {"status": "PASS"})
        self.assertTrue(ledger.verify()[0])

        ledger._entries[0] = ledger._entries[0].__class__(
            seq=1,
            prev_hash="0" * 64,
            operation="evaluated_active_region",
            region_id="mesh-tmp-001",
            payload_json='{"status":"FAIL"}',
            entry_hash=ledger._entries[0].entry_hash,
        )
        ok, _ = ledger.verify()
        self.assertFalse(ok)

    def test_doctor_validate_and_bench(self) -> None:
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(run_doctor(root), 0)
        self.assertEqual(run_validate(root), 0)
        parsed = parse_flat_yaml("quorum_healthy: true\nactive_regions: 4\nmax_rtt_ms: 80.0\n")
        self.assertEqual(parsed, {"quorum_healthy": True, "active_regions": 4, "max_rtt_ms": 80.0})

        sample = {
            "region_id": "mesh-bench-001",
            "provider": "anycast-global-edge",
            "environment": "global-edge",
            "topology": "ANYCAST_RING",
            "primary_region": "us-east-1",
            "peer_region": "eu-west-1",
            "active_regions": 4,
            "max_rtt_ms": 80.0,
            "simulated_rtt_ms": 68.4,
            "max_rpo_ms": 500.0,
            "simulated_rpo_ms": 140.0,
            "max_loss_pct": 0.2,
            "simulated_loss_pct": 0.02,
            "quorum_healthy": True,
            "split_brain_detected": False,
            "owner_team": "global-edge",
        }
        iters = 1000
        t0 = time.perf_counter()
        for _ in range(iters):
            out = evaluate_all_regions([sample])
            self.assertEqual(out[0].status, "PASS")
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        print(f"BENCH evaluate_all_regions ({iters} ops): {elapsed_ms:.2f} ms ({(elapsed_ms / iters) * 1000:.2f} us/op)")


if __name__ == "__main__":
    unittest.main()
