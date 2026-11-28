export interface RegionSlaInput {
  regionId: string;
  maxRttMs: number;
  simulatedRttMs: number;
  maxRpoMs: number;
  simulatedRpoMs: number;
}

export function evaluateMeshHeadroom(items: RegionSlaInput[]) {
  return items.map((item) => ({
    regionId: item.regionId,
    rttHeadroomMs: Number((item.maxRttMs - item.simulatedRttMs).toFixed(2)),
    rpoHeadroomMs: Number((item.maxRpoMs - item.simulatedRpoMs).toFixed(2)),
    compliant: item.simulatedRttMs <= item.maxRttMs && item.simulatedRpoMs <= item.maxRpoMs,
  }));
}

const sample: RegionSlaInput[] = [
  {
    regionId: "mesh-anycast-use1-euw1-001",
    maxRttMs: 80.0,
    simulatedRttMs: 68.4,
    maxRpoMs: 500.0,
    simulatedRpoMs: 140.0,
  },
  {
    regionId: "mesh-quorum-five-010",
    maxRttMs: 85.0,
    simulatedRttMs: 66.5,
    maxRpoMs: 250.0,
    simulatedRpoMs: 85.0,
  },
];

for (const row of evaluateMeshHeadroom(sample)) {
  console.log(
    `ts_quorum_sim id=${row.regionId} compliant=${row.compliant} rtt_headroom=${row.rttHeadroomMs}ms rpo_headroom=${row.rpoHeadroomMs}ms`
  );
}
