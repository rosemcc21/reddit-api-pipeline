import psycopg2
import boto3

output_file = "/opt/airflow/data/cleaned.csv"
bucket_name = "reddit-data-pipeline-rosem"
s3_key = "reddit-data/cleaned.csv"

def load_to_redshift():
    conn = psycopg2.connect(
        host="reddit-data-pipeline-workgroup.979667333897.us-east-2.redshift-serverless.amazonaws.com",
        dbname="dev",
        user="admin",
        password="MozzarellA6!",
        port=5439
    )
    cursor = conn.cursor()

    cursor.execute("TRUNCATE TABLE reddit_posts;")

    cursor.execute("""
        COPY reddit_posts
        FROM 's3://reddit-data-pipeline-rosem/reddit-data/cleaned.csv'
        IAM_ROLE 'arn:aws:iam::979667333897:role/service-role/AmazonRedshift-CommandsAccessRole-20260407T163540'
        FORMAT AS CSV
        IGNOREHEADER 1;
    """)

    conn.commit()
    cursor.close()
    conn.close()

def upload_to_s3():
    s3 = boto3.client("s3")
    s3.upload_file(
        Filename=output_file,
        Bucket=bucket_name,
        Key=s3_key
        )


if __name__ == "__main__":
    try:
        print("Beginning upload to AWS...")
        load_to_redshift()
        print("Uploaded to Redshift")
        upload_to_s3()
        print(f"Uploaded to s3://{bucket_name}/{s3_key}")
    except Exception as e:
        print("Upload failed")
        print(e)
        raise e
