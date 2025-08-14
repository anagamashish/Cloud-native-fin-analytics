terraform {
  required_version = ">= 1.6.0"
  required_providers { aws = { source = "hashicorp/aws", version = "~> 5.0" } }
}
provider "aws" { region = var.region, profile = var.profile }
# Example module (uncomment and set vars)
# module "eks" {
#   source          = "terraform-aws-modules/eks/aws"
#   version         = "~> 20.0"
#   cluster_name    = var.cluster_name
#   cluster_version = "1.30"
#   subnet_ids      = var.subnet_ids
#   vpc_id          = var.vpc_id
#   eks_managed_node_groups = { default = { desired_size = 2, max_size = 4, min_size = 2, instance_types = ["t3.medium"] } }
# }
