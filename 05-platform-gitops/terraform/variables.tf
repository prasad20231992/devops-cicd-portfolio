variable "region" {
  type    = string
  default = "us-east-1"
}

variable "cluster_name" {
  type    = string
  default = "learn-eks"
}

variable "kubernetes_version" {
  type    = string
  default = "1.31"
}

variable "node_instance_type" {
  description = "Small instance keeps the bill low while learning"
  type        = string
  default     = "t3.medium"
}
