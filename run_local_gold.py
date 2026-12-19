import glob
import os
import sqlite3
from src.transform import transform_day
from src.load import load_gold

days = sorted(os.path.basename(p) for p in glob.glob("data/bronze/*") if os.path.isdir(p))
print("Found bronze days:", days)

for ds in days:
    gold_df = transform_day(ds)
    load_gold(gold_df)

conn = sqlite3.connect("gold.sqlite")
tables = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
print("Tables:", tables)

if "gold_sensor_daily" in tables:
    before = conn.execute("SELECT COUNT(*) FROM gold_sensor_daily").fetchone()[0]
    if days:
        load_gold(transform_day(days[0]))
    after = conn.execute("SELECT COUNT(*) FROM gold_sensor_daily").fetchone()[0]
    print("before:", before, "after:", after)
