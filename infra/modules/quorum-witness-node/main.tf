output "quorum_witness_node_descriptor" {
  value = {
    witness_group         = var.witness_group
    split_brain_fencing   = true
  }
}
