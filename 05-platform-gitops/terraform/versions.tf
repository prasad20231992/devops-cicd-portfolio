terraform {
  required_version = ">= 1.6"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }

  # For teams: keep state in S3 with locking instead of on your laptop.
  # backend "s3" {
  #   bucket       = "my-tf-state-bucket"
  #   key          = "learn-eks/terraform.tfstate"
  #   region       = "us-east-1"
  #   use_lockfile = true
  # }
}

provider "aws" {
  region = var.region
  default_tags {
    tags = { Project = "learn-eks", ManagedBy = "terraform" }
  }
}
