import sys
from airflow import DAG
from datetime import datetime, timedelta
from airflow.operators.python import PythonOperator
from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount

sys.path.append('/opt/airflow/api_request')
from insert_records import main

default_args = {
    'Description': "DAG to orchestrate the weather API data fetching and insertion into the database",
    'start_date': datetime(2026, 5, 1),
    'catchup': False
}

dag = DAG(
    dag_id = "weather-api-dbt-orchestrator",
    default_args = default_args,
    schedule = timedelta(minutes=10) #frequency/how often dag is ran
)

with dag:
    task1 = PythonOperator(
        task_id='ingest_weather_data_task',
        python_callable=main
    )

    task2 = DockerOperator(
        task_id='transform_data_task',
        image='ghcr.io/dbt-labs/dbt-postgres:1.9.latest',
        command='run',
        working_dir='/usr/app',
        mounts=[
            #project_folder_path
            Mount(
                source='/home/ecmanalese/repos/weatherstack-project/dbt/my_project', 
                target='/usr/app', 
                type='bind'
                ),
            #dbt_folder_path
            Mount(
                source='/home/ecmanalese/repos/weatherstack-project/dbt/profiles.yml', 
                target='/root/.dbt/profiles.yml', 
                type='bind'
                )
        ],
        network_mode='weatherstack-project_my_network',
        docker_url='unix://var/run/docker.sock',
        auto_remove='success'
    )

    task1 >> task2