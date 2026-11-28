package mesh.active_active

import rego.v1

default allow_region_spec := false

allow_region_spec if {
	input.provider in {
		"anycast-global-edge",
		"cross-region-peering",
		"active-active-data-mesh",
		"quorum-witness-control"
	}
	input.topology in {
		"ACTIVE_ACTIVE_MESH",
		"ANYCAST_RING",
		"WITNESS_QUORUM",
		"CROSS_REGION_HUB"
	}
	input.active_regions >= 2
	input.active_regions <= 16
	input.max_rtt_ms > 0
	input.max_rpo_ms >= 0
	input.max_loss_pct >= 0
	input.max_loss_pct <= 100
	is_boolean(input.quorum_healthy)
	is_boolean(input.split_brain_detected)
}
