import datetime as dt
import sqlite3
from src.extract import extract_day
from src.transform import transform_day
from src.load import load_gold

days = [(dt.date(2026, 11, 1) + dt.timedelta(days=i)).isoformat() for i in range(7)]

for ds in days:
    extract_day(ds)
    gold_df = transform_day(ds)
    load_gold(gold_df)

conn = sqlite3.connect("gold.sqlite")
before = conn.execute("SELECT COUNT(*) FROM gold_sensor_daily").fetchone()[0]

ds = "2026-11-01"
extract_day(ds)
gold_df = transform_day(ds)
load_gold(gold_df)

after = conn.execute("SELECT COUNT(*) FROM gold_sensor_daily").fetchone()[0]
print("7-day load done. before:", before, "after:", after)
