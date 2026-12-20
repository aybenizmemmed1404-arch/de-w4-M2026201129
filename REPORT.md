# Həftə 4 Hesabat (ID: 2026201129, şəhər: Qəbələ, 4 sensor)

Rəqəmlər logs/pipeline.log faylından götürülüb (bir tam run: 7 gün + 2026-11-01 təkrar yükləmə).

- Cəmi sorğu: 57
- 429 sayı: 6
- 503 sayı: 11
- Təkrar cəhd sayı: 17 (6 + 11)
- Ən uzun gözləmə: 2.23 san
- Uğurlu sorğu: 40 (8 extract x 5 səhifə)

## İdempotentlik
2026-11-01 təkrar yüklənəndə gold_sensor_daily sətir sayı 28 -> 28 qaldı (4 sensor x 7 gün).

## PM2.5
PM2.5 > 35 olan ən çox saat: S42-3, 2026-11-04, 9 saat (maksimum PM2.5 = 49.6).
