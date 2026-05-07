# -----------------------------
# S3 BUCKET
# -----------------------------
resource "aws_s3_bucket" "reddit_pipeline" {
  bucket        = var.bucket_name
  force_destroy = true

  tags = {
    Name        = var.bucket_name
    Project     = var.project_name
    Environment = "dev"
  }
}

resource "aws_s3_bucket_versioning" "reddit_pipeline" {
  bucket = aws_s3_bucket.reddit_pipeline.id

  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "reddit_pipeline" {
  bucket = aws_s3_bucket.reddit_pipeline.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

# -----------------------------
# REDSHIFT SERVERLESS NAMESPACE
# -----------------------------
resource "aws_redshiftserverless_namespace" "reddit" {
  namespace_name      = "${var.project_name}-namespace"
  db_name             = var.redshift_db_name
  admin_username      = var.redshift_admin_user
  admin_user_password = var.redshift_admin_password

  tags = {
    Name        = "${var.project_name}-namespace"
    Project     = var.project_name
    Environment = "dev"
  }
}

# -----------------------------
# REDSHIFT SERVERLESS WORKGROUP
# -----------------------------
resource "aws_redshiftserverless_workgroup" "reddit" {
  workgroup_name      = "${var.project_name}-workgroup"
  namespace_name      = aws_redshiftserverless_namespace.reddit.namespace_name
  base_capacity       = 8
  publicly_accessible = true

  tags = {
    Name        = "${var.project_name}-workgroup"
    Project     = var.project_name
    Environment = "dev"
  }
}
