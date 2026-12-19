import sqlite3, importlib.util, traceback
c = sqlite3.connect('gold.sqlite')
print('tables:', c.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall())
spec = importlib.util.spec_from_file_location('dag', 'dags/week4_M2026201129.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
try:
    m._extract('2026-11-01')
    print('extract ok')
except Exception:
    traceback.print_exc()
