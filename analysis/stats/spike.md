# Statistics – Spike run (Task 2)

<!-- Step "Statistics" of skill analyzing-performance-results. Computed from the raw .jtl by the script; nothing here is typed by hand. Generated 2026-11-30 by the agent. Do not give this file to the AI of step "AI analysis" (it reads the raw .jtl files). -->

- Raw log: `results/spike/23120046_Spike_20261130.jtl`
- Periods (spike.md §2): pre-burst 10–60 s, burst 60–90 s, after the burst 90–270 s.
- Script: `skills/analyzing-performance-results/scripts/jtl_stats.py` (percentiles: Apache Commons Math default, every sample; throughput = samples / (last end − first start), as the JMeter dashboard).
- Label filter: `--exclude '^00 '` drops the setUp samples (1 fresh-database check + 100 registrations), the same labels as the report's `sample_filter="^0[1-7] .*"`. Section "Without the label filter" is only for the check "setUp rows counted" in the misreading hunt.
- Check against the HTML report: `reports/spike/statistics.json` and the filtered run below agree on every row (7 labels + Total) for samples, errors, avg, min, max, median, p90, p95, p99 and throughput (0 differences, checked by the agent on 2026-11-30).
- Percentile window: the report was generated with `-Jjmeter.reportgenerator.statistic_window=-1` (every sample), as the script; the script's warning about labels above 20 000 samples is therefore not a difference.
- Time axis of `--window`, `--from`, `--to`: seconds after the first measured sample start.
- Response time = `elapsed` (ms); KB/s = kilobytes per second.

### Measured labels (whole run)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/spike/23120046_Spike_20261130.jtl --exclude '^00 '
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

**Warning:** Labels with more than 20000 samples: Total. Their percentiles here use every sample; the dashboard gives the same values only if it was generated with -Jjmeter.reportgenerator.statistic_window=-1 (default: the last 20000 samples).

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 4792 | 0 | 0.0 | 137.03 | 2 | 2129 | 44.0 | 214.0 | 249.0 | 1611.07 | 17.75 | 6.07 | 4.32 | 100 |
| 02 Reset password | 4731 | 0 | 0.0 | 74.3 | 2 | 1435 | 27.0 | 118.0 | 138.0 | 1172.76 | 17.54 | 5.28 | 5.1 | 100 |
| 03 Login | 4708 | 0 | 0.0 | 46.13 | 0 | 1333 | 15.0 | 104.0 | 132.0 | 370.91 | 17.45 | 11.02 | 4.5 | 100 |
| 04 Search products | 4705 | 0 | 0.0 | 30.74 | 0 | 1456 | 7.0 | 91.0 | 116.0 | 160.94 | 17.47 | 7.89 | 3.49 | 100 |
| 05 Product detail | 4701 | 0 | 0.0 | 28.93 | 0 | 1313 | 5.0 | 86.0 | 110.0 | 164.98 | 17.45 | 7.86 | 3.24 | 100 |
| 06 Add to cart | 4701 | 0 | 0.0 | 13.54 | 0 | 825 | 2.0 | 34.0 | 49.0 | 118.96 | 17.45 | 5.01 | 7.47 | 100 |
| 07 Checkout | 4698 | 0 | 0.0 | 81.9 | 3 | 1422 | 26.0 | 139.1 | 167.05 | 1141.06 | 17.45 | 5.36 | 8.14 | 100 |
| Total | 33036 | 0 | 0.0 | 59.16 | 0 | 2129 | 16.0 | 126.0 | 180.0 | 1128.26 | 122.37 | 48.42 | 36.19 | 100 |

Run: 2026-11-30T19:12:03 – 2026-11-30T19:16:33

#### Errors by label, response code and message

No failed samples.

### Per 5 s window

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/spike/23120046_Spike_20261130.jtl --exclude '^00 ' --window 5
```

| from_s | to_s | threads | req_per_s | errors | p95_ms | note |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 5.0 | 5 | 41.0 | 0 | 6.0 |  |
| 5 | 10.0 | 5 | 69.0 | 0 | 6.0 |  |
| 10 | 15.0 | 5 | 67.6 | 0 | 6.0 |  |
| 15 | 20.0 | 5 | 69.2 | 0 | 5.0 |  |
| 20 | 25.0 | 5 | 68.8 | 0 | 5.0 |  |
| 25 | 30.0 | 5 | 69.0 | 0 | 5.0 |  |
| 30 | 35.0 | 5 | 67.6 | 0 | 5.0 |  |
| 35 | 40.0 | 5 | 68.4 | 0 | 5.0 |  |
| 40 | 45.0 | 5 | 67.6 | 0 | 5.0 |  |
| 45 | 50.0 | 5 | 69.6 | 0 | 5.0 |  |
| 50 | 55.0 | 5 | 69.8 | 0 | 5.0 |  |
| 55 | 60.0 | 5 | 70.0 | 0 | 5.0 |  |
| 60 | 65.0 | 100 | 725.2 | 0 | 139.65 |  |
| 65 | 70.0 | 100 | 751.6 | 0 | 166.0 |  |
| 70 | 75.0 | 100 | 753.2 | 0 | 195.0 |  |
| 75 | 80.0 | 100 | 729.0 | 0 | 205.0 |  |
| 80 | 85.0 | 100 | 485.4 | 0 | 1132.6 |  |
| 85 | 90.0 | 100 | 145.2 | 0 | 1532.3 |  |
| 90 | 95.0 | 11 | 48.8 | 0 | 34.5 |  |
| 95 | 100.0 | 5 | 63.8 | 0 | 26.0 |  |
| 100 | 105.0 | 5 | 61.6 | 0 | 31.0 |  |
| 105 | 110.0 | 5 | 61.2 | 0 | 32.95 |  |
| 110 | 115.0 | 5 | 59.4 | 0 | 44.2 |  |
| 115 | 120.0 | 5 | 62.0 | 0 | 29.0 |  |
| 120 | 125.0 | 5 | 61.2 | 0 | 45.3 |  |
| 125 | 130.0 | 5 | 62.4 | 0 | 28.0 |  |
| 130 | 135.0 | 5 | 61.8 | 0 | 29.0 |  |
| 135 | 140.0 | 5 | 62.6 | 0 | 29.0 |  |
| 140 | 145.0 | 5 | 62.2 | 0 | 30.0 |  |
| 145 | 150.0 | 5 | 62.4 | 0 | 32.35 |  |
| 150 | 155.0 | 5 | 63.4 | 0 | 28.0 |  |
| 155 | 160.0 | 5 | 62.8 | 0 | 29.0 |  |
| 160 | 165.0 | 5 | 63.8 | 0 | 26.0 |  |
| 165 | 170.0 | 5 | 61.0 | 0 | 39.2 |  |
| 170 | 175.0 | 5 | 61.8 | 0 | 30.0 |  |
| 175 | 180.0 | 5 | 60.4 | 0 | 35.85 |  |
| 180 | 185.0 | 5 | 62.6 | 0 | 28.3 |  |
| 185 | 190.0 | 5 | 60.8 | 0 | 32.0 |  |
| 190 | 195.0 | 5 | 61.6 | 0 | 25.55 |  |
| 195 | 200.0 | 5 | 61.6 | 0 | 30.0 |  |
| 200 | 205.0 | 5 | 64.0 | 0 | 30.0 |  |
| 205 | 210.0 | 5 | 61.6 | 0 | 34.0 |  |
| 210 | 215.0 | 5 | 61.0 | 0 | 29.0 |  |
| 215 | 220.0 | 5 | 62.4 | 0 | 30.35 |  |
| 220 | 225.0 | 5 | 60.0 | 0 | 39.9 |  |
| 225 | 230.0 | 5 | 63.8 | 0 | 29.0 |  |
| 230 | 235.0 | 5 | 60.6 | 0 | 41.0 |  |
| 235 | 240.0 | 5 | 62.6 | 0 | 30.0 |  |
| 240 | 245.0 | 5 | 62.8 | 0 | 31.0 |  |
| 245 | 250.0 | 5 | 62.0 | 0 | 28.0 |  |
| 250 | 255.0 | 5 | 61.6 | 0 | 30.0 |  |
| 255 | 260.0 | 5 | 64.6 | 0 | 28.0 |  |
| 260 | 265.0 | 5 | 61.8 | 0 | 31.0 |  |
| 265 | 270.0 | 5 | 62.39 | 0 | 26.45 | partial window |

### Pre-burst (base only, after its ramp-up) 10–60 s

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/spike/23120046_Spike_20261130.jtl --exclude '^00 ' --from 10 --to 60
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 10.0 s to 60.0 s after the first kept sample start.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 491 | 0 | 0.0 | 4.12 | 2 | 11 | 4.0 | 6.0 | 6.4 | 9.08 | 9.83 | 3.36 | 2.39 | 5 |
| 02 Reset password | 492 | 0 | 0.0 | 4.07 | 2 | 12 | 4.0 | 5.0 | 6.0 | 8.07 | 9.85 | 2.96 | 2.87 | 5 |
| 03 Login | 491 | 0 | 0.0 | 1.66 | 0 | 6 | 2.0 | 2.0 | 3.0 | 5.0 | 9.88 | 6.22 | 2.55 | 5 |
| 04 Search products | 491 | 0 | 0.0 | 1.27 | 0 | 7 | 1.0 | 2.0 | 3.0 | 4.0 | 9.88 | 4.46 | 1.97 | 5 |
| 05 Product detail | 492 | 0 | 0.0 | 1.17 | 0 | 6 | 1.0 | 2.0 | 2.0 | 4.0 | 9.87 | 4.45 | 1.83 | 5 |
| 06 Add to cart | 490 | 0 | 0.0 | 1.14 | 0 | 3 | 1.0 | 2.0 | 2.0 | 2.0 | 9.84 | 2.82 | 4.2 | 5 |
| 07 Checkout | 491 | 0 | 0.0 | 4.39 | 3 | 10 | 4.0 | 5.0 | 6.0 | 8.08 | 9.83 | 3.01 | 4.58 | 5 |
| Total | 3438 | 0 | 0.0 | 2.55 | 0 | 12 | 2.0 | 5.0 | 5.0 | 7.0 | 68.82 | 27.22 | 20.34 | 5 |

Run: 2026-11-30T19:12:13 – 2026-11-30T19:13:03

#### Errors by label, response code and message

No failed samples.

### Burst 60–90 s

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/spike/23120046_Spike_20261130.jtl --exclude '^00 ' --from 60 --to 90
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 60.0 s to 90.0 s after the first kept sample start.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 2635 | 0 | 0.0 | 233.95 | 3 | 2129 | 163.0 | 243.0 | 1400.8 | 1621.0 | 84.59 | 28.91 | 20.57 | 100 |
| 02 Reset password | 2574 | 0 | 0.0 | 123.52 | 2 | 1435 | 84.5 | 134.5 | 180.25 | 1300.0 | 82.82 | 24.91 | 24.1 | 100 |
| 03 Login | 2552 | 0 | 0.0 | 81.83 | 0 | 1333 | 63.0 | 128.0 | 155.35 | 847.63 | 83.07 | 52.56 | 21.42 | 100 |
| 04 Search products | 2550 | 0 | 0.0 | 54.1 | 0 | 1456 | 33.5 | 113.9 | 129.45 | 256.43 | 82.15 | 37.11 | 16.41 | 100 |
| 05 Product detail | 2545 | 0 | 0.0 | 50.73 | 0 | 1313 | 27.0 | 107.0 | 127.0 | 258.7 | 82.8 | 37.31 | 15.36 | 100 |
| 06 Add to cart | 2546 | 0 | 0.0 | 24.08 | 0 | 825 | 12.0 | 48.0 | 62.0 | 318.3 | 84.23 | 24.18 | 36.12 | 100 |
| 07 Checkout | 2546 | 0 | 0.0 | 138.25 | 3 | 1422 | 82.0 | 163.3 | 797.65 | 1295.48 | 81.9 | 25.18 | 38.27 | 100 |
| Total | 17948 | 0 | 0.0 | 101.6 | 0 | 2129 | 57.0 | 172.0 | 218.0 | 1328.0 | 576.2 | 228.0 | 170.5 | 100 |

Run: 2026-11-30T19:13:03 – 2026-11-30T19:13:35

#### Errors by label, response code and message

No failed samples.

### After the burst 90–270 s

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/spike/23120046_Spike_20261130.jtl --exclude '^00 ' --from 90 --to 270
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 90.0 s to 270.0 s after the first kept sample start.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 1585 | 0 | 0.0 | 23.8 | 14 | 97 | 16.0 | 43.0 | 48.7 | 64.14 | 8.87 | 3.03 | 2.16 | 5 |
| 02 Reset password | 1586 | 0 | 0.0 | 19.67 | 14 | 1139 | 16.0 | 27.0 | 30.65 | 43.0 | 8.82 | 2.65 | 2.57 | 11 |
| 03 Login | 1586 | 0 | 0.0 | 4.63 | 0 | 39 | 1.0 | 14.0 | 18.0 | 27.13 | 8.87 | 5.59 | 2.29 | 5 |
| 04 Search products | 1585 | 0 | 0.0 | 3.72 | 0 | 34 | 1.0 | 13.0 | 15.0 | 24.0 | 8.88 | 4.01 | 1.77 | 5 |
| 05 Product detail | 1586 | 0 | 0.0 | 3.9 | 0 | 134 | 1.0 | 13.0 | 15.0 | 26.13 | 8.87 | 4.0 | 1.65 | 5 |
| 06 Add to cart | 1587 | 0 | 0.0 | 1.05 | 0 | 117 | 1.0 | 1.0 | 1.0 | 9.0 | 8.87 | 2.55 | 3.79 | 6 |
| 07 Checkout | 1585 | 0 | 0.0 | 19.04 | 12 | 66 | 16.0 | 27.4 | 31.0 | 44.0 | 8.87 | 2.73 | 4.13 | 5 |
| Total | 11100 | 0 | 0.0 | 10.83 | 0 | 1139 | 10.0 | 26.0 | 30.0 | 47.0 | 61.68 | 24.4 | 18.24 | 11 |

Run: 2026-11-30T19:13:33 – 2026-11-30T19:16:33

#### Errors by label, response code and message

No failed samples.

### After the burst, second half 180–270 s

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/spike/23120046_Spike_20261130.jtl --exclude '^00 ' --from 180 --to 270
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 180.0 s to 270.0 s after the first kept sample start.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 797 | 0 | 0.0 | 23.22 | 14 | 72 | 16.0 | 43.0 | 48.0 | 65.0 | 8.89 | 3.04 | 2.16 | 5 |
| 02 Reset password | 798 | 0 | 0.0 | 18.55 | 14 | 63 | 16.0 | 27.0 | 30.0 | 41.01 | 8.88 | 2.67 | 2.58 | 5 |
| 03 Login | 798 | 0 | 0.0 | 4.52 | 0 | 39 | 1.0 | 13.1 | 17.0 | 26.02 | 8.88 | 5.59 | 2.29 | 5 |
| 04 Search products | 799 | 0 | 0.0 | 3.88 | 0 | 34 | 1.0 | 13.0 | 16.0 | 26.0 | 8.91 | 4.02 | 1.78 | 5 |
| 05 Product detail | 799 | 0 | 0.0 | 4.17 | 0 | 55 | 1.0 | 13.0 | 16.0 | 27.0 | 8.9 | 4.01 | 1.65 | 5 |
| 06 Add to cart | 799 | 0 | 0.0 | 1.0 | 0 | 23 | 1.0 | 1.0 | 1.0 | 9.0 | 8.9 | 2.56 | 3.8 | 5 |
| 07 Checkout | 797 | 0 | 0.0 | 18.79 | 12 | 56 | 16.0 | 27.0 | 29.1 | 48.0 | 8.89 | 2.73 | 4.14 | 5 |
| Total | 5587 | 0 | 0.0 | 10.58 | 0 | 72 | 10.0 | 25.2 | 29.0 | 47.0 | 62.11 | 24.57 | 18.36 | 5 |

Run: 2026-11-30T19:15:03 – 2026-11-30T19:16:33

#### Errors by label, response code and message

No failed samples.

### Without the label filter (setUp rows included)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/spike/23120046_Spike_20261130.jtl
```

Label filter: include `None`, exclude `None`. Percentiles and throughput as in the JMeter dashboard.

**Warning:** Labels with more than 20000 samples: Total. Their percentiles here use every sample; the dashboard gives the same values only if it was generated with -Jjmeter.reportgenerator.statistic_window=-1 (default: the last 20000 samples).

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 00 setUp check fresh database | 1 | 0 | 0.0 | 44.0 | 44 | 44 | 44.0 | 44.0 | 44.0 | 44.0 | 22.73 | 6.66 | 5.53 | 1 |
| 00 setUp register | 100 | 0 | 0.0 | 4.16 | 3 | 13 | 4.0 | 5.0 | 5.95 | 12.94 | 197.63 | 61.17 | 56.35 | 1 |
| 01 Forgot password | 4792 | 0 | 0.0 | 137.03 | 2 | 2129 | 44.0 | 214.0 | 249.0 | 1611.07 | 17.75 | 6.07 | 4.32 | 100 |
| 02 Reset password | 4731 | 0 | 0.0 | 74.3 | 2 | 1435 | 27.0 | 118.0 | 138.0 | 1172.76 | 17.54 | 5.28 | 5.1 | 100 |
| 03 Login | 4708 | 0 | 0.0 | 46.13 | 0 | 1333 | 15.0 | 104.0 | 132.0 | 370.91 | 17.45 | 11.02 | 4.5 | 100 |
| 04 Search products | 4705 | 0 | 0.0 | 30.74 | 0 | 1456 | 7.0 | 91.0 | 116.0 | 160.94 | 17.47 | 7.89 | 3.49 | 100 |
| 05 Product detail | 4701 | 0 | 0.0 | 28.93 | 0 | 1313 | 5.0 | 86.0 | 110.0 | 164.98 | 17.45 | 7.86 | 3.24 | 100 |
| 06 Add to cart | 4701 | 0 | 0.0 | 13.54 | 0 | 825 | 2.0 | 34.0 | 49.0 | 118.96 | 17.45 | 5.01 | 7.47 | 100 |
| 07 Checkout | 4698 | 0 | 0.0 | 81.9 | 3 | 1422 | 26.0 | 139.1 | 167.05 | 1141.06 | 17.45 | 5.36 | 8.14 | 100 |
| Total | 33137 | 0 | 0.0 | 58.99 | 0 | 2129 | 16.0 | 126.0 | 179.1 | 1126.62 | 122.47 | 48.42 | 36.22 | 100 |

Run: 2026-11-30T19:12:03 – 2026-11-30T19:16:33

#### Errors by label, response code and message

No failed samples.
