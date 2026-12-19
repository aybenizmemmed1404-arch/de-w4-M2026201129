from datetime import datetime, timedelta
from pathlib import Path
import sys
from airflow import DAG
from airflow.operators.python import PythonOperator

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.extract import extract_day
from src.transform import transform_day
from src.load import load_gold

default_args = {
    "owner": "student",
    "retries": 2,
    "retry_delay": timedelta(seconds=10),
}


def _extract(ds: str, **kwargs):
    extract_day(ds)


def _transform(ds: str, **kwargs):
    gold_df = transform_day(ds)
    out = REPO_ROOT / "data" / "gold_staging" / f"{ds}.parquet"
    out.parent.mkdir(parents=True, exist_ok=True)
    gold_df.to_parquet(out, index=False)


def _load(ds: str, **kwargs):
    import pandas as pd

    src = REPO_ROOT / "data" / "gold_staging" / f"{ds}.parquet"
    load_gold(pd.read_parquet(src))


with DAG(
    dag_id="week4_M2026201129",
    start_date=datetime(2026, 11, 1),
    schedule="@daily",
    catchup=False,
    default_args=default_args,
    tags=["week4", "idempotent"],
) as dag:
    t_extract = PythonOperator(task_id="extract", python_callable=_extract)
    t_transform = PythonOperator(task_id="transform", python_callable=_transform)
    t_load = PythonOperator(task_id="load", python_callable=_load)

    t_extract >> t_transform >> t_load
