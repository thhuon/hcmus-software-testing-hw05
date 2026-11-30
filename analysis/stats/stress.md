# Statistics – Stress run (Task 2)

<!-- Step "Statistics" of skill analyzing-performance-results. Computed from the raw .jtl by the script; nothing here is typed by hand. Generated 2026-11-30 by the agent. Do not give this file to the AI of step "AI analysis" (it reads the raw .jtl files). -->

- Raw log: `results/stress/23120046_Stress_20261130.jtl`
- Steps (stress.md §1.1, §2): step i runs (i − 1) × 80 – i × 80 s; its hold window is the last 60 s; errors are judged over the whole step.
- Script: `skills/analyzing-performance-results/scripts/jtl_stats.py` (percentiles: Apache Commons Math default, every sample; throughput = samples / (last end − first start), as the JMeter dashboard).
- Label filter: `--exclude '^00 '` drops the setUp samples (1 fresh-database check + 100 registrations), the same labels as the report's `sample_filter="^0[1-7] .*"`. Section "Without the label filter" is only for the check "setUp rows counted" in the misreading hunt.
- Check against the HTML report: `reports/stress/statistics.json` and the filtered run below agree on every row (7 labels + Total) for samples, errors, avg, min, max, median, p90, p95, p99 and throughput (0 differences, checked by the agent on 2026-11-30).
- Percentile window: the report was generated with `-Jjmeter.reportgenerator.statistic_window=-1` (every sample), as the script; the script's warning about labels above 20 000 samples is therefore not a difference.
- Time axis of `--window`, `--from`, `--to`: seconds after the first measured sample start.
- Response time = `elapsed` (ms); KB/s = kilobytes per second.

### Measured labels (whole run)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/stress/23120046_Stress_20261130.jtl --exclude '^00 '
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

**Warning:** Labels with more than 20000 samples: Total. Their percentiles here use every sample; the dashboard gives the same values only if it was generated with -Jjmeter.reportgenerator.statistic_window=-1 (default: the last 20000 samples).

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 9665 | 0 | 0.0 | 651.7 | 2 | 2420 | 631.0 | 1426.0 | 1497.0 | 1764.0 | 24.23 | 8.28 | 5.89 | 100 |
| 02 Reset password | 9665 | 0 | 0.0 | 533.5 | 2 | 2327 | 480.0 | 1245.0 | 1294.7 | 1492.0 | 24.17 | 7.27 | 7.03 | 100 |
| 03 Login | 9651 | 0 | 0.0 | 190.96 | 0 | 1685 | 54.0 | 589.8 | 741.0 | 1129.92 | 24.13 | 15.26 | 6.22 | 100 |
| 04 Search products | 9571 | 0 | 0.0 | 45.66 | 0 | 2155 | 1.0 | 67.0 | 264.8 | 945.28 | 23.94 | 10.82 | 4.78 | 100 |
| 05 Product detail | 9567 | 0 | 0.0 | 35.81 | 0 | 1962 | 2.0 | 41.0 | 119.0 | 801.32 | 23.94 | 10.79 | 4.44 | 100 |
| 06 Add to cart | 9566 | 0 | 0.0 | 14.96 | 0 | 1103 | 1.0 | 24.0 | 59.0 | 330.66 | 23.95 | 6.88 | 10.26 | 100 |
| 07 Checkout | 9565 | 0 | 0.0 | 433.85 | 2 | 1483 | 330.0 | 1086.0 | 1269.0 | 1397.0 | 24.11 | 7.42 | 11.26 | 100 |
| Total | 67250 | 0 | 0.0 | 273.17 | 0 | 2420 | 13.0 | 1004.0 | 1243.0 | 1487.0 | 168.07 | 66.57 | 49.75 | 100 |

Run: 2026-11-30T17:34:58 – 2026-11-30T17:41:38

#### Errors by label, response code and message

No failed samples.

### Per 5 s window

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/stress/23120046_Stress_20261130.jtl --exclude '^00 ' --window 5
```

| from_s | to_s | threads | req_per_s | errors | p95_ms | note |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 5.0 | 6 | 40.0 | 0 | 6.0 |  |
| 5 | 10.0 | 11 | 110.8 | 0 | 6.0 |  |
| 10 | 15.0 | 16 | 180.0 | 0 | 7.0 |  |
| 15 | 20.0 | 20 | 248.6 | 0 | 7.0 |  |
| 20 | 25.0 | 20 | 273.4 | 0 | 7.0 |  |
| 25 | 30.0 | 20 | 277.8 | 0 | 7.0 |  |
| 30 | 35.0 | 20 | 274.0 | 0 | 8.0 |  |
| 35 | 40.0 | 20 | 274.6 | 0 | 6.0 |  |
| 40 | 45.0 | 20 | 277.0 | 0 | 7.0 |  |
| 45 | 50.0 | 20 | 274.6 | 0 | 7.0 |  |
| 50 | 55.0 | 20 | 273.4 | 0 | 6.0 |  |
| 55 | 60.0 | 20 | 273.6 | 0 | 7.0 |  |
| 60 | 65.0 | 20 | 275.8 | 0 | 8.0 |  |
| 65 | 70.0 | 20 | 274.2 | 0 | 7.0 |  |
| 70 | 75.0 | 20 | 275.2 | 0 | 6.0 |  |
| 75 | 80.0 | 21 | 175.0 | 0 | 142.0 |  |
| 80 | 85.0 | 25 | 147.4 | 0 | 286.3 |  |
| 85 | 90.0 | 31 | 306.0 | 0 | 165.0 |  |
| 90 | 95.0 | 36 | 161.6 | 0 | 350.1 |  |
| 95 | 100.0 | 40 | 134.0 | 0 | 565.25 |  |
| 100 | 105.0 | 40 | 156.2 | 0 | 583.7 |  |
| 105 | 110.0 | 40 | 129.2 | 0 | 582.0 |  |
| 110 | 115.0 | 40 | 154.8 | 0 | 616.25 |  |
| 115 | 120.0 | 40 | 132.6 | 0 | 570.8 |  |
| 120 | 125.0 | 40 | 157.8 | 0 | 571.5 |  |
| 125 | 130.0 | 40 | 125.2 | 0 | 566.0 |  |
| 130 | 135.0 | 40 | 160.6 | 0 | 592.0 |  |
| 135 | 140.0 | 40 | 128.0 | 0 | 571.95 |  |
| 140 | 145.0 | 40 | 157.0 | 0 | 594.0 |  |
| 145 | 150.0 | 40 | 143.8 | 0 | 537.0 |  |
| 150 | 155.0 | 40 | 141.2 | 0 | 610.0 |  |
| 155 | 160.0 | 40 | 131.8 | 0 | 574.0 |  |
| 160 | 165.0 | 46 | 161.2 | 0 | 604.0 |  |
| 165 | 170.0 | 51 | 143.4 | 0 | 735.0 |  |
| 170 | 175.0 | 56 | 151.2 | 0 | 752.0 |  |
| 175 | 180.0 | 60 | 155.8 | 0 | 790.0 |  |
| 180 | 185.0 | 60 | 160.2 | 0 | 914.0 |  |
| 185 | 190.0 | 60 | 124.0 | 0 | 903.0 |  |
| 190 | 195.0 | 60 | 159.2 | 0 | 889.45 |  |
| 195 | 200.0 | 60 | 164.0 | 0 | 838.0 |  |
| 200 | 205.0 | 60 | 159.4 | 0 | 860.0 |  |
| 205 | 210.0 | 60 | 110.6 | 0 | 901.0 |  |
| 210 | 215.0 | 60 | 157.8 | 0 | 892.0 |  |
| 215 | 220.0 | 60 | 156.4 | 0 | 868.85 |  |
| 220 | 225.0 | 60 | 154.0 | 0 | 946.0 |  |
| 225 | 230.0 | 60 | 124.6 | 0 | 918.0 |  |
| 230 | 235.0 | 60 | 158.8 | 0 | 923.25 |  |
| 235 | 240.0 | 62 | 160.6 | 0 | 842.0 |  |
| 240 | 245.0 | 65 | 123.2 | 0 | 870.15 |  |
| 245 | 250.0 | 71 | 163.8 | 0 | 1140.0 |  |
| 250 | 255.0 | 75 | 147.0 | 0 | 986.0 |  |
| 255 | 260.0 | 80 | 174.4 | 0 | 1117.0 |  |
| 260 | 265.0 | 80 | 132.2 | 0 | 1188.0 |  |
| 265 | 270.0 | 80 | 168.0 | 0 | 1098.0 |  |
| 270 | 275.0 | 80 | 147.8 | 0 | 1153.0 |  |
| 275 | 280.0 | 80 | 140.2 | 0 | 1130.7 |  |
| 280 | 285.0 | 80 | 168.8 | 0 | 1125.0 |  |
| 285 | 290.0 | 80 | 141.0 | 0 | 1195.7 |  |
| 290 | 295.0 | 80 | 140.4 | 0 | 1163.0 |  |
| 295 | 300.0 | 80 | 153.6 | 0 | 1193.0 |  |
| 300 | 305.0 | 80 | 156.6 | 0 | 1244.4 |  |
| 305 | 310.0 | 80 | 137.2 | 0 | 1262.65 |  |
| 310 | 315.0 | 80 | 133.4 | 0 | 1237.0 |  |
| 315 | 320.0 | 82 | 184.4 | 0 | 1159.8 |  |
| 320 | 325.0 | 87 | 141.2 | 0 | 1264.0 |  |
| 325 | 330.0 | 91 | 131.8 | 0 | 1338.0 |  |
| 330 | 335.0 | 95 | 156.8 | 0 | 1434.0 |  |
| 335 | 340.0 | 100 | 208.8 | 0 | 1386.75 |  |
| 340 | 345.0 | 100 | 149.8 | 0 | 1444.0 |  |
| 345 | 350.0 | 100 | 138.6 | 0 | 1441.0 |  |
| 350 | 355.0 | 100 | 144.0 | 0 | 1765.0 |  |
| 355 | 360.0 | 100 | 147.6 | 0 | 1505.0 |  |
| 360 | 365.0 | 100 | 150.8 | 0 | 1464.0 |  |
| 365 | 370.0 | 100 | 144.4 | 0 | 1439.7 |  |
| 370 | 375.0 | 100 | 139.4 | 0 | 1507.1 |  |
| 375 | 380.0 | 100 | 152.4 | 0 | 1456.7 |  |
| 380 | 385.0 | 100 | 147.0 | 0 | 1470.2 |  |
| 385 | 390.0 | 100 | 145.0 | 0 | 1457.3 |  |
| 390 | 395.0 | 100 | 146.4 | 0 | 1436.65 |  |
| 395 | 400.0 | 100 | 138.6 | 0 | 1493.0 |  |
| 400 | 400.1 | 49 | 351.56 | 0 | 106.2 | partial window |

### Step 1 (20 threads) – hold window 20–80 s (throughput, p95 per label)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/stress/23120046_Stress_20261130.jtl --exclude '^00 ' --from 20 --to 80
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 20.0 s to 80.0 s after the first kept sample start.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 2286 | 0 | 0.0 | 9.56 | 2 | 236 | 4.0 | 10.0 | 14.0 | 150.91 | 38.04 | 13.0 | 9.25 | 21 |
| 02 Reset password | 2287 | 0 | 0.0 | 6.56 | 2 | 188 | 4.0 | 6.0 | 9.0 | 97.0 | 38.1 | 11.46 | 11.09 | 21 |
| 03 Login | 2284 | 0 | 0.0 | 4.23 | 0 | 160 | 1.0 | 5.0 | 7.0 | 95.15 | 38.03 | 24.03 | 9.81 | 21 |
| 04 Search products | 2282 | 0 | 0.0 | 3.54 | 0 | 161 | 1.0 | 4.0 | 6.0 | 83.0 | 38.01 | 17.17 | 7.6 | 21 |
| 05 Product detail | 2282 | 0 | 0.0 | 3.77 | 0 | 142 | 1.0 | 4.0 | 7.0 | 83.34 | 38.11 | 17.17 | 7.07 | 20 |
| 06 Add to cart | 2286 | 0 | 0.0 | 1.63 | 0 | 110 | 1.0 | 1.0 | 2.0 | 33.13 | 38.09 | 10.94 | 16.31 | 21 |
| 07 Checkout | 2286 | 0 | 0.0 | 7.05 | 2 | 190 | 4.0 | 7.0 | 10.0 | 100.26 | 38.09 | 11.71 | 17.77 | 21 |
| Total | 15993 | 0 | 0.0 | 5.19 | 0 | 236 | 3.0 | 6.0 | 9.0 | 95.0 | 266.1 | 105.33 | 78.79 | 21 |

Run: 2026-11-30T17:35:18 – 2026-11-30T17:36:18

#### Errors by label, response code and message

No failed samples.

### Step 1 (20 threads) – whole step 0–80 s (errors)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/stress/23120046_Stress_20261130.jtl --exclude '^00 ' --from 0 --to 80
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 0 s to 80.0 s after the first kept sample start.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 2710 | 0 | 0.0 | 8.87 | 2 | 236 | 4.0 | 10.0 | 13.0 | 141.0 | 33.83 | 11.56 | 8.23 | 21 |
| 02 Reset password | 2704 | 0 | 0.0 | 6.23 | 2 | 188 | 4.0 | 6.0 | 8.0 | 92.75 | 33.85 | 10.18 | 9.85 | 21 |
| 03 Login | 2700 | 0 | 0.0 | 3.89 | 0 | 160 | 1.0 | 4.0 | 6.0 | 89.95 | 33.82 | 21.36 | 8.72 | 21 |
| 04 Search products | 2697 | 0 | 0.0 | 3.24 | 0 | 161 | 1.0 | 4.0 | 6.0 | 74.04 | 33.84 | 15.29 | 6.76 | 21 |
| 05 Product detail | 2694 | 0 | 0.0 | 3.42 | 0 | 142 | 1.0 | 4.0 | 6.0 | 78.0 | 33.89 | 15.27 | 6.29 | 20 |
| 06 Add to cart | 2694 | 0 | 0.0 | 1.56 | 0 | 110 | 1.0 | 2.0 | 2.0 | 29.15 | 33.88 | 9.73 | 14.51 | 21 |
| 07 Checkout | 2691 | 0 | 0.0 | 6.73 | 2 | 190 | 4.0 | 7.0 | 9.0 | 93.08 | 33.9 | 10.41 | 15.82 | 21 |
| Total | 18890 | 0 | 0.0 | 4.85 | 0 | 236 | 3.0 | 6.0 | 9.0 | 87.09 | 235.82 | 93.35 | 69.78 | 21 |

Run: 2026-11-30T17:34:58 – 2026-11-30T17:36:18

#### Errors by label, response code and message

No failed samples.

### Step 2 (40 threads) – hold window 100–160 s (throughput, p95 per label)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/stress/23120046_Stress_20261130.jtl --exclude '^00 ' --from 100 --to 160
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 100.0 s to 160.0 s after the first kept sample start.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 1220 | 0 | 0.0 | 512.45 | 15 | 942 | 555.0 | 637.0 | 676.95 | 775.0 | 20.62 | 7.05 | 5.01 | 40 |
| 02 Reset password | 1222 | 0 | 0.0 | 386.25 | 14 | 720 | 406.0 | 500.0 | 521.0 | 573.16 | 20.45 | 6.15 | 5.95 | 40 |
| 03 Login | 1251 | 0 | 0.0 | 161.34 | 0 | 590 | 124.0 | 405.8 | 446.4 | 540.48 | 20.9 | 13.21 | 5.39 | 40 |
| 04 Search products | 1238 | 0 | 0.0 | 47.7 | 0 | 726 | 1.0 | 234.2 | 406.15 | 498.66 | 20.69 | 9.35 | 4.13 | 40 |
| 05 Product detail | 1220 | 0 | 0.0 | 31.44 | 0 | 660 | 1.0 | 31.0 | 304.8 | 464.79 | 20.47 | 9.22 | 3.8 | 40 |
| 06 Add to cart | 1220 | 0 | 0.0 | 11.08 | 0 | 382 | 1.0 | 13.0 | 55.0 | 237.79 | 20.48 | 5.88 | 8.78 | 40 |
| 07 Checkout | 1220 | 0 | 0.0 | 313.68 | 14 | 601 | 352.5 | 515.0 | 536.95 | 565.79 | 20.78 | 6.39 | 9.7 | 40 |
| Total | 8591 | 0 | 0.0 | 208.66 | 0 | 942 | 75.0 | 539.0 | 581.0 | 657.08 | 143.48 | 56.95 | 42.44 | 40 |

Run: 2026-11-30T17:36:38 – 2026-11-30T17:37:38

#### Errors by label, response code and message

No failed samples.

### Step 2 (40 threads) – whole step 80–160 s (errors)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/stress/23120046_Stress_20261130.jtl --exclude '^00 ' --from 80 --to 160
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 80.0 s to 160.0 s after the first kept sample start.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 1770 | 0 | 0.0 | 417.33 | 2 | 942 | 533.0 | 619.9 | 653.45 | 763.35 | 22.27 | 7.61 | 5.42 | 40 |
| 02 Reset password | 1776 | 0 | 0.0 | 306.96 | 2 | 720 | 374.0 | 486.3 | 511.0 | 555.46 | 22.25 | 6.69 | 6.47 | 40 |
| 03 Login | 1780 | 0 | 0.0 | 138.3 | 0 | 590 | 76.0 | 364.8 | 432.0 | 520.19 | 22.28 | 14.09 | 5.74 | 40 |
| 04 Search products | 1765 | 0 | 0.0 | 48.68 | 0 | 726 | 1.0 | 190.4 | 364.7 | 487.02 | 22.09 | 9.98 | 4.41 | 40 |
| 05 Product detail | 1749 | 0 | 0.0 | 35.25 | 0 | 660 | 1.0 | 100.0 | 255.0 | 441.5 | 21.91 | 9.87 | 4.06 | 40 |
| 06 Add to cart | 1747 | 0 | 0.0 | 13.3 | 0 | 382 | 1.0 | 30.0 | 84.0 | 227.04 | 21.93 | 6.3 | 9.4 | 40 |
| 07 Checkout | 1749 | 0 | 0.0 | 255.81 | 3 | 601 | 257.0 | 500.0 | 527.0 | 561.0 | 22.18 | 6.82 | 10.36 | 40 |
| Total | 12336 | 0 | 0.0 | 174.14 | 0 | 942 | 43.0 | 515.0 | 564.0 | 639.0 | 154.24 | 61.14 | 45.62 | 40 |

Run: 2026-11-30T17:36:18 – 2026-11-30T17:37:38

#### Errors by label, response code and message

No failed samples.

### Step 3 (60 threads) – hold window 180–240 s (throughput, p95 per label)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/stress/23120046_Stress_20261130.jtl --exclude '^00 ' --from 180 --to 240
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 180.0 s to 240.0 s after the first kept sample start.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 1292 | 0 | 0.0 | 815.0 | 14 | 1387 | 852.0 | 958.0 | 1045.05 | 1239.33 | 21.15 | 7.23 | 5.14 | 62 |
| 02 Reset password | 1274 | 0 | 0.0 | 636.4 | 14 | 1105 | 678.5 | 780.5 | 828.5 | 894.25 | 21.23 | 6.38 | 6.18 | 61 |
| 03 Login | 1274 | 0 | 0.0 | 223.13 | 0 | 995 | 77.0 | 622.5 | 677.0 | 791.0 | 21.16 | 13.38 | 5.45 | 61 |
| 04 Search products | 1275 | 0 | 0.0 | 60.35 | 0 | 1009 | 1.0 | 121.8 | 578.2 | 793.24 | 21.55 | 9.74 | 4.31 | 60 |
| 05 Product detail | 1276 | 0 | 0.0 | 45.25 | 0 | 946 | 2.0 | 40.3 | 465.35 | 725.84 | 21.44 | 9.66 | 3.98 | 60 |
| 06 Add to cart | 1278 | 0 | 0.0 | 19.44 | 0 | 616 | 1.0 | 26.0 | 69.1 | 448.0 | 21.38 | 6.14 | 9.16 | 60 |
| 07 Checkout | 1279 | 0 | 0.0 | 539.78 | 14 | 894 | 673.0 | 807.0 | 835.0 | 875.2 | 21.3 | 6.55 | 9.95 | 61 |
| Total | 8948 | 0 | 0.0 | 335.04 | 0 | 1387 | 89.0 | 835.0 | 901.0 | 999.51 | 146.51 | 57.99 | 43.39 | 62 |

Run: 2026-11-30T17:37:58 – 2026-11-30T17:38:59

#### Errors by label, response code and message

No failed samples.

### Step 3 (60 threads) – whole step 160–240 s (errors)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/stress/23120046_Stress_20261130.jtl --exclude '^00 ' --from 160 --to 240
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 160.0 s to 240.0 s after the first kept sample start.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 1728 | 0 | 0.0 | 761.64 | 14 | 1387 | 824.0 | 951.0 | 1014.55 | 1218.71 | 21.32 | 7.29 | 5.18 | 62 |
| 02 Reset password | 1694 | 0 | 0.0 | 598.74 | 14 | 1105 | 655.0 | 772.5 | 817.25 | 884.15 | 21.15 | 6.36 | 6.15 | 61 |
| 03 Login | 1691 | 0 | 0.0 | 220.62 | 0 | 995 | 99.0 | 609.0 | 672.0 | 781.56 | 21.12 | 13.36 | 5.45 | 61 |
| 04 Search products | 1708 | 0 | 0.0 | 61.71 | 0 | 1009 | 2.0 | 128.0 | 565.55 | 785.0 | 21.55 | 9.74 | 4.31 | 60 |
| 05 Product detail | 1727 | 0 | 0.0 | 49.8 | 0 | 946 | 5.0 | 53.0 | 458.8 | 708.16 | 21.69 | 9.77 | 4.02 | 60 |
| 06 Add to cart | 1729 | 0 | 0.0 | 21.09 | 0 | 616 | 1.0 | 32.0 | 102.0 | 442.1 | 21.64 | 6.21 | 9.28 | 60 |
| 07 Checkout | 1729 | 0 | 0.0 | 505.17 | 14 | 894 | 599.0 | 798.0 | 819.5 | 873.4 | 21.54 | 6.62 | 10.06 | 61 |
| Total | 12006 | 0 | 0.0 | 316.9 | 0 | 1387 | 87.0 | 809.0 | 878.0 | 973.86 | 148.04 | 58.54 | 43.89 | 62 |

Run: 2026-11-30T17:37:38 – 2026-11-30T17:38:59

#### Errors by label, response code and message

No failed samples.

### Step 4 (80 threads) – hold window 260–320 s (throughput, p95 per label)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/stress/23120046_Stress_20261130.jtl --exclude '^00 ' --from 260 --to 320
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 260.0 s to 320.0 s after the first kept sample start.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 1256 | 0 | 0.0 | 1104.89 | 14 | 2161 | 1153.0 | 1263.0 | 1353.75 | 1674.31 | 20.47 | 7.0 | 4.98 | 82 |
| 02 Reset password | 1293 | 0 | 0.0 | 917.27 | 14 | 1621 | 958.0 | 1076.0 | 1147.3 | 1567.06 | 21.51 | 6.47 | 6.26 | 81 |
| 03 Login | 1292 | 0 | 0.0 | 336.45 | 0 | 1612 | 255.0 | 794.7 | 941.7 | 1078.42 | 21.53 | 13.62 | 5.55 | 81 |
| 04 Search products | 1293 | 0 | 0.0 | 55.31 | 0 | 1599 | 2.0 | 48.0 | 420.2 | 1033.26 | 21.97 | 9.92 | 4.39 | 80 |
| 05 Product detail | 1295 | 0 | 0.0 | 47.06 | 0 | 1150 | 7.0 | 34.0 | 67.4 | 1007.76 | 21.85 | 9.85 | 4.05 | 80 |
| 06 Add to cart | 1295 | 0 | 0.0 | 18.4 | 0 | 734 | 1.0 | 31.0 | 69.4 | 464.44 | 21.97 | 6.31 | 9.42 | 81 |
| 07 Checkout | 1294 | 0 | 0.0 | 758.0 | 14 | 1191 | 944.5 | 1104.0 | 1134.25 | 1175.05 | 21.95 | 6.75 | 10.26 | 81 |
| Total | 9018 | 0 | 0.0 | 459.7 | 0 | 2161 | 180.5 | 1128.0 | 1195.0 | 1409.81 | 146.95 | 58.22 | 43.56 | 82 |

Run: 2026-11-30T17:39:18 – 2026-11-30T17:40:19

#### Errors by label, response code and message

No failed samples.

### Step 4 (80 threads) – whole step 240–320 s (errors)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/stress/23120046_Stress_20261130.jtl --exclude '^00 ' --from 240 --to 320
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 240.0 s to 320.0 s after the first kept sample start.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 1711 | 0 | 0.0 | 1057.36 | 14 | 2161 | 1124.0 | 1247.0 | 1313.4 | 1637.68 | 21.05 | 7.2 | 5.12 | 82 |
| 02 Reset password | 1724 | 0 | 0.0 | 873.61 | 14 | 1621 | 936.0 | 1061.5 | 1121.25 | 1517.5 | 21.59 | 6.49 | 6.28 | 81 |
| 03 Login | 1725 | 0 | 0.0 | 324.28 | 0 | 1612 | 225.0 | 760.4 | 923.0 | 1055.0 | 21.56 | 13.64 | 5.56 | 81 |
| 04 Search products | 1725 | 0 | 0.0 | 65.69 | 0 | 1599 | 7.0 | 62.4 | 550.0 | 1025.48 | 21.94 | 9.91 | 4.38 | 80 |
| 05 Product detail | 1725 | 0 | 0.0 | 56.2 | 0 | 1150 | 13.0 | 46.0 | 348.9 | 1001.44 | 22.07 | 9.95 | 4.1 | 80 |
| 06 Add to cart | 1725 | 0 | 0.0 | 22.98 | 0 | 734 | 1.0 | 46.4 | 85.1 | 469.18 | 22.07 | 6.34 | 9.46 | 81 |
| 07 Checkout | 1725 | 0 | 0.0 | 715.27 | 14 | 1191 | 815.0 | 1094.0 | 1125.7 | 1173.22 | 21.49 | 6.61 | 10.04 | 81 |
| Total | 12060 | 0 | 0.0 | 444.31 | 0 | 2161 | 171.0 | 1113.0 | 1181.0 | 1329.0 | 148.3 | 58.74 | 43.93 | 82 |

Run: 2026-11-30T17:38:58 – 2026-11-30T17:40:19

#### Errors by label, response code and message

No failed samples.

### Step 5 (100 threads) – hold window 340–400 s (throughput, p95 per label)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/stress/23120046_Stress_20261130.jtl --exclude '^00 ' --from 340 --to 400
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 340.0 s to 400.0 s after the first kept sample start.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 1299 | 0 | 0.0 | 1437.28 | 15 | 2420 | 1459.0 | 1670.0 | 1765.0 | 2324.0 | 22.08 | 7.55 | 5.37 | 100 |
| 02 Reset password | 1305 | 0 | 0.0 | 1237.81 | 14 | 2327 | 1271.0 | 1418.4 | 1495.7 | 2094.76 | 22.21 | 6.68 | 6.46 | 100 |
| 03 Login | 1251 | 0 | 0.0 | 388.76 | 0 | 1684 | 270.0 | 1090.0 | 1207.8 | 1368.48 | 21.11 | 13.36 | 5.44 | 100 |
| 04 Search products | 1212 | 0 | 0.0 | 61.21 | 0 | 2155 | 2.0 | 86.0 | 159.35 | 1342.61 | 20.18 | 9.12 | 4.03 | 100 |
| 05 Product detail | 1210 | 0 | 0.0 | 40.72 | 0 | 1962 | 3.0 | 32.0 | 41.0 | 1227.01 | 21.01 | 9.47 | 3.9 | 100 |
| 06 Add to cart | 1213 | 0 | 0.0 | 18.54 | 0 | 1103 | 1.0 | 16.0 | 81.3 | 473.24 | 20.27 | 5.82 | 8.69 | 100 |
| 07 Checkout | 1230 | 0 | 0.0 | 988.41 | 15 | 1483 | 1145.0 | 1362.0 | 1417.0 | 1465.76 | 21.47 | 6.6 | 10.03 | 100 |
| Total | 8720 | 0 | 0.0 | 611.28 | 0 | 2420 | 277.5 | 1439.0 | 1499.0 | 1766.0 | 145.06 | 57.35 | 42.91 | 100 |

Run: 2026-11-30T17:40:38 – 2026-11-30T17:41:38

#### Errors by label, response code and message

No failed samples.

### Step 5 (100 threads) – whole step 320–400 s (errors)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/stress/23120046_Stress_20261130.jtl --exclude '^00 ' --from 320 --to 400
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 320.0 s to 400.0 s after the first kept sample start.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 1746 | 0 | 0.0 | 1380.71 | 15 | 2420 | 1433.0 | 1596.3 | 1765.0 | 2269.86 | 22.18 | 7.58 | 5.39 | 100 |
| 02 Reset password | 1767 | 0 | 0.0 | 1173.69 | 14 | 2327 | 1248.0 | 1379.0 | 1458.6 | 2050.24 | 22.14 | 6.66 | 6.44 | 100 |
| 03 Login | 1714 | 0 | 0.0 | 379.18 | 0 | 1685 | 260.0 | 1013.5 | 1171.5 | 1355.85 | 21.45 | 13.57 | 5.53 | 100 |
| 04 Search products | 1673 | 0 | 0.0 | 73.73 | 0 | 2155 | 5.0 | 91.0 | 348.0 | 1339.26 | 20.98 | 9.48 | 4.19 | 100 |
| 05 Product detail | 1671 | 0 | 0.0 | 53.11 | 0 | 1962 | 13.0 | 42.0 | 69.2 | 1196.12 | 21.66 | 9.76 | 4.02 | 100 |
| 06 Add to cart | 1671 | 0 | 0.0 | 23.69 | 0 | 1103 | 1.0 | 31.0 | 95.0 | 524.8 | 21.61 | 6.2 | 9.26 | 100 |
| 07 Checkout | 1671 | 0 | 0.0 | 943.73 | 15 | 1483 | 1035.0 | 1358.0 | 1404.8 | 1455.28 | 21.69 | 6.67 | 10.13 | 100 |
| Total | 11913 | 0 | 0.0 | 584.51 | 0 | 2420 | 253.0 | 1414.0 | 1488.0 | 1765.0 | 148.91 | 58.94 | 44.03 | 100 |

Run: 2026-11-30T17:40:18 – 2026-11-30T17:41:38

#### Errors by label, response code and message

No failed samples.

### Without the label filter (setUp rows included)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/stress/23120046_Stress_20261130.jtl
```

Label filter: include `None`, exclude `None`. Percentiles and throughput as in the JMeter dashboard.

**Warning:** Labels with more than 20000 samples: Total. Their percentiles here use every sample; the dashboard gives the same values only if it was generated with -Jjmeter.reportgenerator.statistic_window=-1 (default: the last 20000 samples).

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 00 setUp check fresh database | 1 | 0 | 0.0 | 50.0 | 50 | 50 | 50.0 | 50.0 | 50.0 | 50.0 | 20.0 | 5.86 | 4.86 | 1 |
| 00 setUp register | 100 | 0 | 0.0 | 4.15 | 3 | 7 | 4.0 | 5.0 | 5.0 | 6.99 | 195.69 | 60.57 | 55.8 | 1 |
| 01 Forgot password | 9665 | 0 | 0.0 | 651.7 | 2 | 2420 | 631.0 | 1426.0 | 1497.0 | 1764.0 | 24.23 | 8.28 | 5.89 | 100 |
| 02 Reset password | 9665 | 0 | 0.0 | 533.5 | 2 | 2327 | 480.0 | 1245.0 | 1294.7 | 1492.0 | 24.17 | 7.27 | 7.03 | 100 |
| 03 Login | 9651 | 0 | 0.0 | 190.96 | 0 | 1685 | 54.0 | 589.8 | 741.0 | 1129.92 | 24.13 | 15.26 | 6.22 | 100 |
| 04 Search products | 9571 | 0 | 0.0 | 45.66 | 0 | 2155 | 1.0 | 67.0 | 264.8 | 945.28 | 23.94 | 10.82 | 4.78 | 100 |
| 05 Product detail | 9567 | 0 | 0.0 | 35.81 | 0 | 1962 | 2.0 | 41.0 | 119.0 | 801.32 | 23.94 | 10.79 | 4.44 | 100 |
| 06 Add to cart | 9566 | 0 | 0.0 | 14.96 | 0 | 1103 | 1.0 | 24.0 | 59.0 | 330.66 | 23.95 | 6.88 | 10.26 | 100 |
| 07 Checkout | 9565 | 0 | 0.0 | 433.85 | 2 | 1483 | 330.0 | 1086.0 | 1269.0 | 1397.0 | 24.11 | 7.42 | 11.26 | 100 |
| Total | 67351 | 0 | 0.0 | 272.76 | 0 | 2420 | 13.0 | 1004.0 | 1243.0 | 1487.0 | 168.06 | 66.54 | 49.74 | 100 |

Run: 2026-11-30T17:34:57 – 2026-11-30T17:41:38

#### Errors by label, response code and message

No failed samples.
