# src/load.py
import sqlite3
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "gold.sqlite"


def load_gold(gold_df: pd.DataFrame, db_path: Path = DB_PATH) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS gold_sensor_daily (
                sensor TEXT NOT NULL,
                day TEXT NOT NULL,
                city TEXT NOT NULL,
                avg_temp_c REAL NOT NULL,
                max_pm25 REAL NOT NULL,
                pm25_gt_35_hours INTEGER NOT NULL,
                PRIMARY KEY (sensor, day)
            )
            """
        )
        records = list(
            gold_df[["sensor", "day", "city", "avg_temp_c", "max_pm25", "pm25_gt_35_hours"]].itertuples(
                index=False, name=None
            )
        )
        conn.executemany(
            """
            INSERT INTO gold_sensor_daily (sensor, day, city, avg_temp_c, max_pm25, pm25_gt_35_hours)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(sensor, day) DO UPDATE SET
                city = excluded.city,
                avg_temp_c = excluded.avg_temp_c,
                max_pm25 = excluded.max_pm25,
                pm25_gt_35_hours = excluded.pm25_gt_35_hours
            """,
            records,
        )
        conn.commit()
    finally:
        conn.close()
