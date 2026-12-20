import logging, sqlite3, datetime as dt
from src.extract import extract_day
from src.transform import transform_day
from src.load import load_gold

def run(ds):
    extract_day(ds)
    load_gold(transform_day(ds))

def count():
    c = sqlite3.connect("data/gold.sqlite")
    return c.execute("select count(*) from gold_sensor_daily").fetchone()[0]

start = dt.date(2026, 11, 1)
for i in range(7):
    run((start + dt.timedelta(days=i)).isoformat())
before = count()
run("2026-11-01")
after = count()
print("before:", before, "after:", after)
