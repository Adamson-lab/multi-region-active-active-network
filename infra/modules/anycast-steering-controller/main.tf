output "anycast_steering_controller_descriptor" {
  value = {
    steering_pool_id = var.steering_pool_id
    active_regions   = var.active_regions
    managed_by       = "activemeshctl"
  }
}
