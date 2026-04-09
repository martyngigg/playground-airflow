from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG

import elt_warehouse_name.ingest.domain_a.source_a as source_a

from pathlib import Path

INGEST_JOB_PATH = Path(source_a.__file__).parent

with DAG("hello") as dag:
    ingest_task = BashOperator(
        task_id="ingest", bash_command=f"echo elt run {INGEST_JOB_PATH}"
    )
