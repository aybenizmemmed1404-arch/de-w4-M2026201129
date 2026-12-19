import datetime as dt
import importlib.util
import sqlite3

path = "dags/week4_M2026201129.py"
spec = importlib.util.spec_from_file_location("dag_mod", path)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

start = dt.date(2026, 11, 1)
for i in range(7):
    ds = (start + dt.timedelta(days=i)).isoformat()
    m._extract(ds)
    m._transform(ds)
    m._load(ds)

conn = sqlite3.connect("gold.sqlite")
before = conn.execute("SELECT COUNT(*) FROM gold_sensor_daily").fetchone()[0]

ds = "2026-11-01"
m._extract(ds)
m._transform(ds)
m._load(ds)

after = conn.execute("SELECT COUNT(*) FROM gold_sensor_daily").fetchone()[0]
print("before:", before, "after:", after)
