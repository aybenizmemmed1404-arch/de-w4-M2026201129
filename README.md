# de-w4-M2026201129 — Həftə 4 ETL Pipeline

Tələbə ID: `M2026201129` (API seed: `2026201129`)

## Layihə strukturu
- `src/extract.py` — API-dən məlumatların çəkilməsi (retry, backoff, jitter, `Retry-After`)
- `src/transform.py` — Bronze JSON-dan Silver (`date=YYYY-MM-DD` Parquet) qatına çevirmə
- `src/load.py` — SQLite `gold_sensor_daily` cədvəlinə `UPSERT` (idempotent yükləmə)
- `dags/week4_M2026201129.py` — Airflow DAG
- `DECISIONS.md` — memarlıq və dizayn qərarları
- `AI_USAGE.md` — AI istifadə hesabatı
- `REPORT.md` — icra və nəticə hesabatı
- `logs/pipeline.log` — icra logları
- `screenshots/` — sübut ekran görüntüləri

## İşlətmə
1. `mock_api_w4.py` skriptini `2026201129` ID-si ilə işə salın.
2. Pipeline-ı `2026-11-01` – `2026-11-07` aralığı üçün çalışdırın.
3. Eyni günü təkrar yükləyib `SELECT COUNT(*) FROM gold_sensor_daily;` nəticəsinin dəyişmədiyini yoxlayın.
