import pandas as pd
import os

input_file = "/opt/airflow/data/extract_raw.csv"
output_file = "/opt/airflow/data/cleaned.csv"

bucket_name = "reddit-data-pipeline-rosem"
s3_key = "reddit-data/cleaned.csv"

def transform_data():
    df = pd.read_csv(input_file)

    print(f"Original rows: {len(df)}")


    df = df.dropna(subset=["title", "author"])
    df = df[df["score"] > 10]
    df = df[df["num_comments"] > 0]

    columns_to_keep = ["title", "author", "score", "num_comments", "created_at", "subreddit"]
    df = df[[col for col in columns_to_keep if col in df.columns]]
    df = df.rename(columns={'created_at': 'created_utc'})
    df['created_utc'] = pd.to_datetime(df['created_utc'], unit='s')
    df['created_utc'] = df['created_utc'].dt.normalize()

    print(f"Cleaned rows: {len(df)}")
    df.to_csv(output_file, index=False)

if __name__ == "__main__":
    try:
        transform_data()
        print("Transform successful!")
    except Exception as e:
        print("Transform failed")
        print(e)
        raise e
