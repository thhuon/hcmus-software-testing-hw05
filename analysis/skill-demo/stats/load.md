# Statistics – Load run (skill demo, read-heavy)

<!-- Step "Statistics" of skill analyzing-performance-results. Computed from the raw .jtl by the script; nothing here is typed by hand. Generated 2026-12-01 by the agent. Not Task 1. Do not give this file to the AI of step "AI analysis" (it reads the raw .jtl file). -->

- Raw log: `results/skill-demo/load/23120046_ReadHeavy_Load_20261201.jtl` (official run 2026-12-01 04:05:58 – 04:11:46, `test-plans/skill-demo/design/load.md` §5).
- Script: `skills/analyzing-performance-results/scripts/jtl_stats.py` (percentiles: Apache Commons Math default, every sample; throughput = samples / (last end − first start), as the JMeter dashboard).
- Label filter: **none** – the plan has no setUp samplers (`test-plans/skill-demo/design/workflow.md` §4), so every row is a measured sample (`01 Search products`, `02 Product detail`); the report was generated without `sample_filter` either, so both keep the same labels.
- Check against the HTML report: `reports/skill-demo/load/statistics.json` and the table below agree on every row (2 labels + Total) for samples, errors, avg, min, max, median, p90, p95, p99 and throughput (30 values, 0 differences above 0.01, checked by the agent on 2026-12-01 with `--json`).
- Percentile window: every label has fewer than 20 000 samples (the script prints no warning), and the report was generated with `-Jjmeter.reportgenerator.statistic_window=-1` anyway.
- Time axis of `--window`: seconds after the first sample start. Response time = `elapsed` (ms); KB/s = kilobytes per second; RSS in MB; CPU in % of one core.

### Whole run

```bash
python3 -I skills/analyzing-performance-results/scripts/jtl_stats.py results/skill-demo/load/23120046_ReadHeavy_Load_20261201.jtl
```

Label filter: include `None`, exclude `None`. Percentiles and throughput as in the JMeter dashboard.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Search products | 1844 | 0 | 0.0 | 2.99 | 0 | 67 | 2.0 | 7.0 | 10.0 | 15.0 | 5.3 | 2.78 | 0.89 | 50 |
| 02 Product detail | 1825 | 0 | 0.0 | 2.72 | 0 | 70 | 2.0 | 7.0 | 9.0 | 13.0 | 5.28 | 2.38 | 0.81 | 50 |
| Total | 3669 | 0 | 0.0 | 2.85 | 0 | 70 | 2.0 | 7.0 | 9.0 | 14.0 | 10.55 | 5.14 | 1.7 | 50 |

Run: 2026-12-01T04:05:58 – 2026-12-01T04:11:46

#### Errors by label, response code and message

No failed samples.

### Per 30 s window, with the backend resources

```bash
python3 -I skills/analyzing-performance-results/scripts/jtl_stats.py results/skill-demo/load/23120046_ReadHeavy_Load_20261201.jtl --window 30 --resources evidence/skill-demo/resources.csv
```

Only the two sections this option adds are kept below; its per-label table is the same as "Whole run".

#### Per 30 s window

| from_s | to_s | threads | req_per_s | errors | p95_ms | note |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 30.0 | 33 | 3.47 | 0 | 3.0 |  |
| 30 | 60.0 | 50 | 9.97 | 0 | 3.0 |  |
| 60 | 90.0 | 50 | 11.3 | 0 | 4.0 |  |
| 90 | 120.0 | 50 | 11.17 | 0 | 13.0 |  |
| 120 | 150.0 | 50 | 11.6 | 0 | 12.0 |  |
| 150 | 180.0 | 50 | 11.67 | 0 | 7.45 |  |
| 180 | 210.0 | 50 | 10.9 | 0 | 3.0 |  |
| 210 | 240.0 | 50 | 11.07 | 0 | 2.0 |  |
| 240 | 270.0 | 50 | 11.8 | 0 | 2.0 |  |
| 270 | 300.0 | 50 | 11.13 | 0 | 2.0 |  |
| 300 | 330.0 | 50 | 11.07 | 0 | 10.0 |  |
| 330 | 347.9 | 50 | 12.03 | 0 | 15.4 | partial window |

#### Resources

| samples | rows_outside_run | duration_s | cpu_avg_pct | cpu_max_pct | rss_first_mb | rss_last_mb | rss_max_mb | rss_trend_mb_per_min |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 347 | 18 | 347.0 | 3.07 | 29.0 | 69.3 | 84.5 | 84.5 | 1.69 |

### Reading for the Load scenario

| Item | Value (from the tables above) | Against the pass criterion (`test-plans/skill-demo/design/load.md` §2) |
| --- | --- | --- |
| Errors | 0 of 3 669 samples (0.0 %) on both labels | 0 errors required → met |
| p95 `01 Search products` | 10.0 ms | limit max(2 × 3.00 ms, 3.00 + 5 ms) = 8.00 ms → over by 2.0 ms |
| p95 `02 Product detail` | 9.0 ms | limit max(2 × 2.95 ms, 2.95 + 5 ms) = 7.95 ms → over by 1.05 ms |
| Verdict | errors met, p95 not met | **decided by the student** on 2026-12-01 (`load.md` §5.1); not re-decided here |
| Throughput | 10.55 req/s over the whole run (first start → last end, ramp-up included); 9.97–12.03 req/s per 30 s window after the ramp-up | recorded, not judged (offered load 11.4 req/s, `load.md` §1.1) |
| p95 over time | 2–4 ms in 7 windows; 7.45–15.4 ms in 5 windows (90–180 s and 300 s – end), with 50 threads and 10.9–12.0 req/s throughout | recorded; the cause is not shown by these tables (next steps) |
| Backend resources | CPU average 3.07 %, maximum 29.0 % of one core; RSS 69.3 → 84.5 MB, maximum 84.5 MB, trend +1.69 MB/min over 347 s | recorded, not judged (`load.md` §2) |

Windows: no window is `no sample started` (the backend answered in every 30 s window). The first window (0–30 s) is the ramp-up (33 threads at most, 3.47 req/s), not a drop. The last window (330–347.9 s) is a `partial window`: its 12.03 req/s is divided by its real length (17.9 s) and is not a drop either.
