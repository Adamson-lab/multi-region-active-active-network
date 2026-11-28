output "cross_region_mesh_link_descriptor" {
  value = {
    mesh_name  = var.mesh_name
    max_rtt_ms = var.max_rtt_ms
    managed_by = "activemeshctl"
  }
}
