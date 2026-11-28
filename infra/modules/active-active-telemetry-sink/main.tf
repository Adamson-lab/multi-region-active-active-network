output "active_active_telemetry_sink_descriptor" {
  value = {
    rpo_budget_ms = var.rpo_budget_ms
    streaming     = true
  }
}
