# REPORT.md — Həftə 4 ETL Hesabatı

## 1. İcra aralığı və mühit
- **Tələbə ID:** `M2026201129` (API seed: `2026201129`)
- **Tarix aralığı:** `2026-11-01` – `2026-11-07`
- **Arxitektura:** Bronze (JSON) → Silver (`date=YYYY-MM-DD` Parquet) → Gold (`gold_sensor_daily`, SQLite)

## 2. Etibarsız API və retry müşahidələri
- `mock_api_w4.py` mənbəyində `429` / `503` kimi müvəqqəti xətalar eksponensial backoff + jitter və `Retry-After` nəzərə alınmaqla emal olunur.
- Bütün səhifələr toplandıqdan sonra gün üzrə aqreqasiya aparılır.

## 3. İdempotentlik və nəticələr
- Eyni gün təkrar yükləndikdə `(sensor, day)` birləşik açarı üzrə `ON CONFLICT DO UPDATE` işləyir.
- `SELECT COUNT(*) FROM gold_sensor_daily;` təkrar icradan sonra dəyişməz qalır.
- Ətraflı icra qeydləri `logs/pipeline.log` faylında saxlanılır.
