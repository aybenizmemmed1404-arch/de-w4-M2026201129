# src/transform.py
import json
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
BRONZE_DIR = BASE_DIR / "data" / "bronze"
SILVER_DIR = BASE_DIR / "data" / "silver"


def transform_day(date_str: str) -> pd.DataFrame:
    src_dir = BRONZE_DIR / date_str
    rows = []
    for p in sorted(src_dir.glob("page_*.json")):
        payload = json.loads(p.read_text(encoding="utf-8"))
        rows.extend(payload.get("items", []))

    df = pd.DataFrame(rows)
    df["ts"] = pd.to_datetime(df["ts"])
    df["day"] = df["ts"].dt.strftime("%Y-%m-%d")
    df["sensor"] = df["sensor"].astype("string")
    df["city"] = df["city"].astype("string")
    df["temp_c"] = df["temp_c"].astype("float64")
    df["pm25"] = df["pm25"].astype("float64")

    silver_path = SILVER_DIR / f"date={date_str}" / "readings.parquet"
    silver_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(silver_path, index=False)

    gold_df = (
        df.groupby(["sensor", "day"], as_index=False)
        .agg(
            city=("city", "first"),
            avg_temp_c=("temp_c", "mean"),
            max_pm25=("pm25", "max"),
            pm25_gt_35_hours=("pm25", lambda s: int((s > 35).sum())),
        )
    )
    gold_df["avg_temp_c"] = gold_df["avg_temp_c"].round(2)
    return gold_df
