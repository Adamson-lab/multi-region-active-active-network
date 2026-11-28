terraform {
  required_version = ">= 1.6.0"
}

module "anycast_controller" {
  source           = "../../modules/anycast-steering-controller"
  steering_pool_id = "global-anycast-prod"
  active_regions   = 4
}

module "mesh_link" {
  source     = "../../modules/cross-region-mesh-link"
  mesh_name  = "amer-emea-apac-mesh"
  max_rtt_ms = 75.0
}

module "quorum_witness" {
  source        = "../../modules/quorum-witness-node"
  witness_group = "multi-region-arbiter"
}

module "telemetry_sink" {
  source        = "../../modules/active-active-telemetry-sink"
  rpo_budget_ms = 300.0
}

module "evidence_vault" {
  source         = "../../modules/mesh-evidence-vault"
  retention_days = 365
}

output "multi_region_active_active_topology" {
  value = {
    anycast   = module.anycast_controller.anycast_steering_controller_descriptor
    mesh      = module.mesh_link.cross_region_mesh_link_descriptor
    quorum    = module.quorum_witness.quorum_witness_node_descriptor
    telemetry = module.telemetry_sink.active_active_telemetry_sink_descriptor
    vault     = module.evidence_vault.mesh_evidence_vault_descriptor
  }
}
