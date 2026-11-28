variable "mesh_name" {
  type        = string
  description = "Cross-region active/active peering mesh identifier"
}

variable "max_rtt_ms" {
  type        = number
  description = "Inter-region RTT SLA ceiling in milliseconds"
  default     = 75.0
}
