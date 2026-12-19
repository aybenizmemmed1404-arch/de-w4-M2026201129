# DECISIONS.md — Memarlıq və dizayn qərarları

## 1. Retry sayı və gecikmə strategiyası
- **Qərar:** `max_retries=6`, `base_delay=0.5s`, eksponensial backoff + jitter və `429` cavablarında `Retry-After` başlığına əməl etmək.
- **Rədd edilən alternativlər:**
  - Sabit gecikmə (məs. hər dəfə 2 saniyə): minlərlə klient eyni anda sorğu göndərəndə serverdə yenidən sıxlıq yaradır.
  - Retry-sız birbaşa xəta: `429` və `503` xətalarında bütöv günün məlumatı itir.
- **Səbəb:** Etibarsız API-də müvəqqəti xətaları təhlükəsiz qarşılamaq və gözləmə müddətini paylamaq.

## 2. İdempotentlik üsulu
- **Qərar:** SQLite-də `gold_sensor_daily` cədvəlində `(sensor, day)` birləşik açarı ilə `ON CONFLICT(sensor, day) DO UPDATE` (upsert).
- **Rədd edilən alternativlər:**
  - Adi `INSERT`: təkrar icrada dublikat sətirlər və ya `UNIQUE` xətası yaradır.
  - Bütün cədvəli `DELETE` / `DROP` edib yenidən yükləmək: paralel icrada risklidir və digər günlərin datasına toxunur.
- **Səbəb:** Eyni gün bir neçə dəfə işlədildikdə `COUNT(*)` dəyişməz qalır, yenilənmiş məlumatlar isə üzərinə yazılır.

## 3. Partisiyalama və saxlama formatı
- **Qərar:** Bronze qatında `data/bronze/<tarix>/page_<n>.json`, Silver qatında `data/silver/date=YYYY-MM-DD/readings.parquet`, Gold qatında `gold_sensor_daily`.
- **Rədd edilən alternativlər:**
  - Bütün günləri tək JSON və ya tək CSV faylında saxlamaq: oxumaq və yenidən emal etmək yavaşdır, tiplər qorunmur.
- **Səbəb:** Tarix üzrə partisiyalama backfill və təkrar emalı asanlaşdırır, Parquet isə sütun tiplərini saxlayır.
