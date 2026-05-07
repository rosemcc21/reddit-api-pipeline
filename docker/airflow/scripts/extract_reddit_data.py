import json
import pandas as pd
import logging

input_file = "/opt/airflow/data/RS_2019-04"
logging.basicConfig(level=logging.INFO)

rows = []
total_rows_processed = 0
total_rows_extracted = 0

logging.info("Starting extraction...")
with open(input_file, 'r', encoding='utf-8') as f:
    for line in f:
        try:
            data = json.loads(line)
            total_rows_processed += 1

            if total_rows_processed % 10000 == 0:
                logging.info(f"Processed {total_rows_processed} rows")

            if data.get("subreddit", "").lower() == "goodnews":
                total_rows_extracted += 1
                rows.append({
                    "id": data.get("id"),
                    "title": data.get("title"),
                    "author": data.get("author"),
                    "score": data.get("score"),
                    "num_comments": data.get("num_comments"),
                    "created_at": data.get("created_utc")
                })

        except:
            continue

df = pd.DataFrame(rows)
df.to_csv("/opt/airflow/data/extract_raw.csv", index=False)

logging.info(f"Extraction complete.\nTotal rows processed: {total_rows_processed}\nTotal rows extracted: {total_rows_extracted}")
