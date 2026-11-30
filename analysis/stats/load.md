# Statistics – Load run (Task 2)

<!-- Step "Statistics" of skill analyzing-performance-results. Computed from the raw .jtl by the script; nothing here is typed by hand. Generated 2026-11-30 by the agent. Do not give this file to the AI of step "AI analysis" (it reads the raw .jtl files). -->

- Raw log: `results/load/23120046_Load_20261129.jtl`
- Script: `skills/analyzing-performance-results/scripts/jtl_stats.py` (percentiles: Apache Commons Math default, every sample; throughput = samples / (last end − first start), as the JMeter dashboard).
- Label filter: `--exclude '^00 '` drops the setUp samples (1 fresh-database check + 100 registrations), the same labels as the report's `sample_filter="^0[1-7] .*"`. Section "Without the label filter" is only for the check "setUp rows counted" in the misreading hunt.
- Check against the HTML report: `reports/load/statistics.json` and the filtered run below agree on every row (7 labels + Total) for samples, errors, avg, min, max, median, p90, p95, p99 and throughput (0 differences, checked by the agent on 2026-11-30).
- Percentile window: every label has fewer than 20 000 samples, so the report's default `statistic_window` (20 000) uses every sample, as the script does.
- Time axis of `--window`, `--from`, `--to`: seconds after the first measured sample start.
- Response time = `elapsed` (ms); KB/s = kilobytes per second.

### Measured labels (whole run)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/load/23120046_Load_20261129.jtl --exclude '^00 '
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 689 | 0 | 0.0 | 3.4 | 2 | 16 | 3.0 | 4.0 | 5.0 | 7.1 | 1.97 | 0.67 | 0.48 | 50 |
| 02 Reset password | 679 | 0 | 0.0 | 3.82 | 2 | 15 | 4.0 | 5.0 | 5.0 | 10.0 | 1.96 | 0.59 | 0.57 | 50 |
| 03 Login | 672 | 0 | 0.0 | 1.47 | 0 | 7 | 1.0 | 2.0 | 2.0 | 3.0 | 1.95 | 1.23 | 0.5 | 50 |
| 04 Search products | 665 | 0 | 0.0 | 1.1 | 0 | 11 | 1.0 | 2.0 | 2.0 | 3.0 | 1.95 | 0.88 | 0.39 | 50 |
| 05 Product detail | 659 | 0 | 0.0 | 1.2 | 0 | 5 | 1.0 | 2.0 | 2.0 | 3.0 | 1.96 | 0.88 | 0.36 | 50 |
| 06 Add to cart | 652 | 0 | 0.0 | 1.3 | 0 | 11 | 1.0 | 2.0 | 2.0 | 3.0 | 1.96 | 0.56 | 0.84 | 50 |
| 07 Checkout | 639 | 0 | 0.0 | 4.49 | 3 | 34 | 4.0 | 5.0 | 6.0 | 9.6 | 1.95 | 0.6 | 0.91 | 50 |
| Total | 4655 | 0 | 0.0 | 2.4 | 0 | 34 | 2.0 | 4.0 | 5.0 | 6.0 | 13.3 | 5.27 | 3.92 | 50 |

Run: 2026-11-30T02:49:11 – 2026-11-30T02:55:00

#### Errors by label, response code and message

No failed samples.

### Per 60 s window

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/load/23120046_Load_20261129.jtl --exclude '^00 ' --window 60
```

| from_s | to_s | threads | req_per_s | errors | p95_ms | note |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 60.0 | 50 | 8.6 | 0 | 5.0 |  |
| 60 | 120.0 | 50 | 14.5 | 0 | 5.0 |  |
| 120 | 180.0 | 50 | 14.08 | 0 | 5.0 |  |
| 180 | 240.0 | 50 | 14.3 | 0 | 5.0 |  |
| 240 | 300.0 | 50 | 14.2 | 0 | 5.0 |  |
| 300 | 350.0 | 50 | 14.29 | 0 | 5.0 | partial window |

### Without the label filter (setUp rows included)

Only the Total row is relevant: it is what a reader gets when the setUp rows are not dropped.

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/load/23120046_Load_20261129.jtl
```

Label filter: include `None`, exclude `None`. Percentiles and throughput as in the JMeter dashboard.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 00 setUp check fresh database | 1 | 0 | 0.0 | 44.0 | 44 | 44 | 44.0 | 44.0 | 44.0 | 44.0 | 22.73 | 6.66 | 5.53 | 1 |
| 00 setUp register | 100 | 0 | 0.0 | 3.65 | 2 | 17 | 3.0 | 4.0 | 5.0 | 16.89 | 219.3 | 67.88 | 62.53 | 1 |
| 01 Forgot password | 689 | 0 | 0.0 | 3.4 | 2 | 16 | 3.0 | 4.0 | 5.0 | 7.1 | 1.97 | 0.67 | 0.48 | 50 |
| 02 Reset password | 679 | 0 | 0.0 | 3.82 | 2 | 15 | 4.0 | 5.0 | 5.0 | 10.0 | 1.96 | 0.59 | 0.57 | 50 |
| 03 Login | 672 | 0 | 0.0 | 1.47 | 0 | 7 | 1.0 | 2.0 | 2.0 | 3.0 | 1.95 | 1.23 | 0.5 | 50 |
| 04 Search products | 665 | 0 | 0.0 | 1.1 | 0 | 11 | 1.0 | 2.0 | 2.0 | 3.0 | 1.95 | 0.88 | 0.39 | 50 |
| 05 Product detail | 659 | 0 | 0.0 | 1.2 | 0 | 5 | 1.0 | 2.0 | 2.0 | 3.0 | 1.96 | 0.88 | 0.36 | 50 |
| 06 Add to cart | 652 | 0 | 0.0 | 1.3 | 0 | 11 | 1.0 | 2.0 | 2.0 | 3.0 | 1.96 | 0.56 | 0.84 | 50 |
| 07 Checkout | 639 | 0 | 0.0 | 4.49 | 3 | 34 | 4.0 | 5.0 | 6.0 | 9.6 | 1.95 | 0.6 | 0.91 | 50 |
| Total | 4756 | 0 | 0.0 | 2.43 | 0 | 44 | 2.0 | 4.0 | 5.0 | 6.0 | 13.57 | 5.35 | 3.99 | 50 |

Run: 2026-11-30T02:49:10 – 2026-11-30T02:55:00

#### Errors by label, response code and message

No failed samples.
