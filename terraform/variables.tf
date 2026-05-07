variable "aws_region" {
  type    = string
  default = "us-east-2"
}

variable "project_name" {
  type    = string
  default = "reddit-data-pipeline"
}

variable "bucket_name" {
  type    = string
  default = "reddit-data-pipeline-bucket"
}

variable "redshift_db_name" {
  type    = string
  default = "dev"
}

variable "redshift_admin_user" {
  type    = string
  default = "admin"
}

variable "redshift_admin_password" {
  type      = string
  sensitive = true
}
