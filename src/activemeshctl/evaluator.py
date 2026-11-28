from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ActiveRegionResult:
    region_id: str
    provider: str
    environment: str
    topology: str
    primary_region: str
    peer_region: str
    active_regions: int
    max_rtt_ms: float
    simulated_rtt_ms: float
    rtt_within_sla: bool
    max_rpo_ms: float
    simulated_rpo_ms: float
    rpo_within_sla: bool
    max_loss_pct: float
    simulated_loss_pct: float
    loss_within_sla: bool
    quorum_healthy: bool
    split_brain_detected: bool
    status: str
    failure_reasons: list[str]
    mesh_tags: list[str]
    owner_team: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "region_id": self.region_id,
            "provider": self.provider,
            "environment": self.environment,
            "topology": self.topology,
            "primary_region": self.primary_region,
            "peer_region": self.peer_region,
            "active_regions": self.active_regions,
            "max_rtt_ms": self.max_rtt_ms,
            "simulated_rtt_ms": self.simulated_rtt_ms,
            "rtt_within_sla": self.rtt_within_sla,
            "max_rpo_ms": self.max_rpo_ms,
            "simulated_rpo_ms": self.simulated_rpo_ms,
            "rpo_within_sla": self.rpo_within_sla,
            "max_loss_pct": self.max_loss_pct,
            "simulated_loss_pct": self.simulated_loss_pct,
            "loss_within_sla": self.loss_within_sla,
            "quorum_healthy": self.quorum_healthy,
            "split_brain_detected": self.split_brain_detected,
            "status": self.status,
            "failure_reasons": list(self.failure_reasons),
            "mesh_tags": list(self.mesh_tags),
            "owner_team": self.owner_team,
        }


def _derive_mesh_tags(spec: dict[str, Any], rtt_ok: bool, rpo_ok: bool, loss_ok: bool) -> list[str]:
    tags: list[str] = []
    if spec.get("environment") in ("prod", "global-edge"):
        tags.append("prod_active_mesh")
    else:
        tags.append("nonprod_active_mesh")
    if int(spec.get("active_regions", 2)) >= 4:
        tags.append("multi_region_quorum_4plus")
    else:
        tags.append("regional_pair_or_triad")
    if spec.get("quorum_healthy") is True and spec.get("split_brain_detected") is False:
        tags.append("split_brain_free")
    if rtt_ok and rpo_ok and loss_ok:
        tags.append("rtt_rpo_loss_sla_compliant")
    return tags


def evaluate_region_spec(spec: dict[str, Any]) -> ActiveRegionResult:
    """Evaluate cross-region RTT SLA, replication RPO SLA, packet loss SLA, quorum, and split-brain state."""
    max_rtt = float(spec["max_rtt_ms"])
    sim_rtt = float(spec["simulated_rtt_ms"])
    max_rpo = float(spec["max_rpo_ms"])
    sim_rpo = float(spec["simulated_rpo_ms"])
    max_loss = float(spec["max_loss_pct"])
    sim_loss = float(spec["simulated_loss_pct"])
    quorum_ok = bool(spec["quorum_healthy"])
    split_brain = bool(spec["split_brain_detected"])

    rtt_within_sla = sim_rtt <= max_rtt
    rpo_within_sla = sim_rpo <= max_rpo
    loss_within_sla = sim_loss <= max_loss

    reasons: list[str] = []
    if not quorum_ok:
        reasons.append(f"quorum unhealthy between {spec['primary_region']} and {spec['peer_region']}")
    if split_brain:
        reasons.append(f"split-brain detected on {spec['primary_region']}<->{spec['peer_region']}")
    if not rtt_within_sla:
        reasons.append(f"RTT SLA violated: simulated={sim_rtt}ms > max={max_rtt}ms")
    if not rpo_within_sla:
        reasons.append(f"RPO SLA violated: simulated={sim_rpo}ms > max={max_rpo}ms")
    if not loss_within_sla:
        reasons.append(f"packet loss SLA violated: simulated={sim_loss}% > max={max_loss}%")

    passed = len(reasons) == 0
    status = "PASS" if passed else "FAIL"
    mesh_tags = _derive_mesh_tags(spec, rtt_within_sla, rpo_within_sla, loss_within_sla)

    return ActiveRegionResult(
        region_id=str(spec["region_id"]),
        provider=str(spec["provider"]),
        environment=str(spec["environment"]),
        topology=str(spec["topology"]),
        primary_region=str(spec["primary_region"]),
        peer_region=str(spec["peer_region"]),
        active_regions=int(spec["active_regions"]),
        max_rtt_ms=max_rtt,
        simulated_rtt_ms=sim_rtt,
        rtt_within_sla=rtt_within_sla,
        max_rpo_ms=max_rpo,
        simulated_rpo_ms=sim_rpo,
        rpo_within_sla=rpo_within_sla,
        max_loss_pct=max_loss,
        simulated_loss_pct=sim_loss,
        loss_within_sla=loss_within_sla,
        quorum_healthy=quorum_ok,
        split_brain_detected=split_brain,
        status=status,
        failure_reasons=reasons,
        mesh_tags=mesh_tags,
        owner_team=str(spec["owner_team"]),
    )


def evaluate_all_regions(specs: list[dict[str, Any]]) -> list[ActiveRegionResult]:
    results = [evaluate_region_spec(s) for s in specs]
    results.sort(key=lambda r: r.region_id)
    return results
