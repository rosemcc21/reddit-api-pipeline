from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    'owner': 'rose',
    'start_date': datetime(2024, 1, 1),
    'retries': 1,
}

with DAG(
    dag_id='reddit_pipeline',
    default_args=default_args,
    schedule_interval=None,
    catchup=False,
) as dag:

    extract = BashOperator(
        task_id='extract',
        bash_command="""
        python /opt/airflow/scripts/extract_reddit_data.py
        """
    )

    transform = BashOperator(
        task_id='transform',
        bash_command="""
        python /opt/airflow/scripts/transform_reddit_data.py
        """
    )

    load = BashOperator(
        task_id='load',
        bash_command="""
        python /opt/airflow/scripts/load_reddit_data.py
        """
    )

    dbt = BashOperator(
        task_id='dbt_run',
        bash_command="""
        dbt run --project-dir /opt/airflow/dbt --profiles-dir /opt/airflow/dbt
        """
    )

    extract >> transform >> load >> dbt
