# Reddit Data Pipeline

## Overview

An end-to-end data engineering project that extracts raw Reddit submission data, loads it into Amazon Redshift Serverless, transforms it with dbt, visualizes the data in a PowerBI dashboard, and orchestrates the full workflow with Apache Airflow.

This project demonstrates a modern ELT pipeline using Dockerized orchestration, cloud storage, cloud warehousing, SQL-based transformations, and Terraform (Infrastructure As Code).

The workflow is orchestrated in Apache Airflow and deployed locally with Docker Compose. Infrastructure is provisioned with Terraform.

## High-level flow

1. Extract Reddit data from raw source file (RS_2019-04)
2. Transform and clean raw JSON into structured tabular data
3. Store intermediate data as CSV in AWS S3 bucket
4. Upload processed data to Amazon S3
5. Load raw records into Amazon Redshift Serverless
6. Transform raw tables into analytics-ready views with dbt
7. Orchestrate the full pipeline with Apache Airflow
8. Provision infrastructure with Terraform

## Architecture

Raw Reddit Dataset (RS_2019-04)

&#x20; |

&#x20; v

Python Extraction Script

(pandas)

&#x20; |

&#x20; v

Structured CSV

&#x20; |

&#x20; v

Amazon S3

(raw storage)

&#x20; |

&#x20; v

Amazon Redshift Serverless

(raw ingestion)

&#x20; |

&#x20; v

dbt

(SQL transformations)

&#x20; |

&#x20; v

Analytics-ready Views

&#x20; |

&#x20; v

Apache Airflow

(orchestration)

Tech Stack

Orchestration

Apache Airflow

Docker Compose

Data Processing

Python

pandas

Cloud

AWS S3

Amazon Redshift Serverless

Transformation

dbt (dbt-core + dbt-redshift)

Infrastructure as Code

Terraform

Containerization

Docker

reddit-api-pipeline/

├── docker/

│ ├── Dockerfile

│ ├── docker-compose.yml

│ ├── requirements.txt

│ └── airflow/

│ ├── dags/

│ │ └── reddit_pipeline.py

│ ├── data/

│ │ └── airflow.db

│ ├── dbt/

│ │ ├── dbt_project.yml

│ │ ├── profiles.yml

│ │ └── models/

│ │ └── staging_reddit.sql

│ ├── logs/

│ ├── plugins/

│ └── scripts/

│ ├── extract_reddit_data.py

│ ├── upload_to_s3.py

│ └── load_to_redshift.py

│

├── terraform/

│ ├── main.tf

│ ├── providers.tf

│ ├── variables.tf

│ ├── outputs.tf

│ └── terraform.tfvars

│

├── RS_2019-04

├── .gitignore

└── README.md

## What This Project Does

This project builds an ELT pipeline for Reddit submission data.

Extract

A Python script reads the Reddit JSON dataset line by line, parses relevant fields, and converts the data into a structured pandas DataFrame.

Load

The processed dataset is written to CSV, uploaded to Amazon S3, and ingested into Amazon Redshift Serverless as a raw table.

Transform

dbt transforms the raw Redshift table into clean analytical models and views for downstream querying.

Orchestrate

Apache Airflow schedules and orchestrates the complete pipeline using DAGs and task dependencies.

Provision

Terraform provisions the AWS infrastructure required for the pipeline:

S3 bucket

Redshift Serverless namespace

Redshift Serverless workgroup

Setup Instructions

1\. Clone the repository

git clone <your-repo-url>

cd reddit-api-pipeline

2\. Configure AWS credentials

Ensure AWS credentials are available locally.

aws configure

This project expects your credentials to be mounted into the Airflow container via:

\- \~/.aws:/home/airflow/.aws

3\. Provision AWS infrastructure with Terraform

Navigate to Terraform:

cd terraform

Initialize Terraform:

terraform init

Preview changes:

terraform plan

Create infrastructure:

terraform apply

This provisions:

S3 bucket

Redshift Serverless namespace

Redshift Serverless workgroup

4\. Configure Airflow environment

Navigate back to the Docker directory:

cd ../docker

Create a .env file:

AIRFLOW_UID=50000

AIRFLOW\_\_WEBSERVER\_\_SECRET_KEY=super-secret-key

AIRFLOW\_\_DATABASE\_\_SQL_ALCHEMY_CONN=sqlite:////opt/airflow/data/airflow.db

5\. Build and start Airflow

docker compose up --build

Airflow UI will be available at:

http://localhost:8080

Default login:

Username: admin

Password: admin

6\. Configure dbt

dbt project is located in:

docker/airflow/dbt/

profiles.yml

Configure your Redshift connection in:

docker/airflow/dbt/profiles.yml

dbt_project.yml

Configure model materialization and dbt project settings in:

docker/airflow/dbt/dbt_project.yml

Test dbt connection:

docker exec -it docker-airflow-webserver-1 bash

dbt debug --project-dir /opt/airflow/dbt --profiles-dir /opt/airflow/dbt

Run dbt manually:

dbt run --project-dir /opt/airflow/dbt --profiles-dir /opt/airflow/dbt

7\. Run the pipeline

In Airflow UI:

Enable the DAG

Trigger reddit_pipeline

The DAG will:

Extract Reddit data

Upload to S3

Load into Redshift

Run dbt transformations

Airflow DAG

The Airflow DAG orchestrates:

extract → parses Reddit raw data

upload_to_s3 → uploads processed CSV to S3

load_to_redshift → loads data into Redshift

dbt_run → transforms raw data into analytics views

Example dbt Model

Example transformation:

select \*

from raw.reddit_posts

This model can be extended with:

- sentiment analysis
- subreddit trends
- posting volume
- engagement metrics
- author activity

Potential Future Improvements

- Add data quality tests with dbt tests
- Add incremental dbt models
- Replace local Airflow SQLite metadata DB with PostgreSQL
- Add CI/CD pipeline with GitHub Actions
- Add monitoring and alerting
- Add partitioned S3 storage
- Add staging and production environments

## Key Skills Demonstrated

- Workflow orchestration with Apache Airflow
- ELT pipeline design
- Python-based data extraction
- Cloud storage with Amazon S3
- Cloud warehousing with Amazon Redshift Serverless
- SQL transformations with dbt
- Infrastructure as Code with Terraform
- Docker-based local development
- End-to-end analytics engineering
