output "s3_bucket_name" {
  value = aws_s3_bucket.reddit_pipeline.bucket
}

output "redshift_namespace" {
  value = aws_redshiftserverless_namespace.reddit.namespace_name
}

output "redshift_workgroup" {
  value = aws_redshiftserverless_workgroup.reddit.workgroup_name
}

output "redshift_endpoint" {
  value = aws_redshiftserverless_workgroup.reddit.endpoint[0].address
}

output "redshift_database" {
  value = aws_redshiftserverless_namespace.reddit.db_name
}
