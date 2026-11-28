variable "steering_pool_id" {
  type        = string
  description = "Identifier for global anycast traffic steering pool"
}

variable "active_regions" {
  type        = number
  description = "Number of active regions participating in traffic steering"
  default     = 4
  validation {
    condition     = var.active_regions >= 2 && var.active_regions <= 16
    error_message = "active_regions must be between 2 and 16."
  }
}
