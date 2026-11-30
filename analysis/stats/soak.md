# Statistics – Soak run (Task 2)

<!-- Step "Statistics" of skill analyzing-performance-results. Computed from the raw .jtl by the script; nothing here is typed by hand. Generated 2026-11-30 by the agent. Do not give this file to the AI of step "AI analysis" (it reads the raw .jtl files). -->

- Raw log: `results/soak/23120046_Soak_20261130.jtl`
- Resource log: `evidence/soak/resources.csv` (CPU % of one core, RSS of the backend `node` process, every 1 s); only its rows inside the kept samples' time span are used (`rows_outside_run` = rows left out).
- Periods (soak.md §2, §5): ramp-up 0–20 s, drop at 75 s, windows 2–15 = 60–900 s.
- Script: `skills/analyzing-performance-results/scripts/jtl_stats.py` (percentiles: Apache Commons Math default, every sample; throughput = samples / (last end − first start), as the JMeter dashboard).
- Label filter: `--exclude '^00 '` drops the setUp samples (1 fresh-database check + 100 registrations), the same labels as the report's `sample_filter="^0[1-7] .*"`. Section "Without the label filter" is only for the check "setUp rows counted" in the misreading hunt.
- Check against the HTML report: `reports/soak/statistics.json` and the filtered run below agree on every row (7 labels + Total) for samples, errors, avg, min, max, median, p90, p95, p99 and throughput (0 differences, checked by the agent on 2026-11-30).
- Percentile window: the report was generated with `-Jjmeter.reportgenerator.statistic_window=-1` (every sample), as the script; the script's warning about labels above 20 000 samples is therefore not a difference.
- Time axis of `--window`, `--from`, `--to`: seconds after the first measured sample start.
- Response time = `elapsed` (ms); KB/s = kilobytes per second.

### Measured labels (whole run) and resources

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/soak/23120046_Soak_20261130.jtl --exclude '^00 ' --resources evidence/soak/resources.csv
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

**Warning:** Labels with more than 20000 samples: Total. Their percentiles here use every sample; the dashboard gives the same values only if it was generated with -Jjmeter.reportgenerator.statistic_window=-1 (default: the last 20000 samples).

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 18378 | 0 | 0.0 | 164.35 | 2 | 415 | 209.0 | 284.0 | 303.0 | 340.0 | 20.42 | 6.98 | 4.97 | 20 |
| 02 Reset password | 18370 | 0 | 0.0 | 98.05 | 2 | 292 | 105.0 | 177.0 | 196.45 | 232.0 | 20.42 | 6.14 | 5.94 | 20 |
| 03 Login | 18366 | 0 | 0.0 | 63.57 | 0 | 317 | 46.0 | 161.0 | 187.0 | 226.0 | 20.41 | 12.9 | 5.26 | 20 |
| 04 Search products | 18363 | 0 | 0.0 | 30.84 | 0 | 278 | 1.0 | 123.0 | 155.0 | 196.0 | 20.41 | 9.22 | 4.08 | 20 |
| 05 Product detail | 18360 | 0 | 0.0 | 22.05 | 0 | 272 | 2.0 | 81.0 | 127.0 | 189.0 | 20.41 | 9.2 | 3.79 | 20 |
| 06 Add to cart | 18359 | 0 | 0.0 | 7.31 | 0 | 185 | 1.0 | 24.0 | 44.0 | 87.0 | 20.41 | 5.86 | 8.74 | 20 |
| 07 Checkout | 18358 | 0 | 0.0 | 94.88 | 2 | 314 | 84.0 | 203.0 | 223.0 | 255.0 | 20.42 | 6.29 | 9.53 | 20 |
| Total | 128554 | 0 | 0.0 | 68.74 | 0 | 415 | 23.0 | 202.0 | 243.0 | 295.0 | 142.83 | 56.56 | 42.28 | 20 |

Run: 2026-11-30T19:57:14 – 2026-11-30T20:12:14

#### Errors by label, response code and message

No failed samples.

#### Resources

| samples | rows_outside_run | duration_s | cpu_avg_pct | cpu_max_pct | rss_first_mb | rss_last_mb | rss_max_mb | rss_trend_mb_per_min |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 899 | 1321 | 899.0 | 13.8 | 38.0 | 63.8 | 108.0 | 108.6 | 0.689 |

### Per 60 s window

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/soak/23120046_Soak_20261130.jtl --exclude '^00 ' --window 60
```

| from_s | to_s | threads | req_per_s | errors | p95_ms | note |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 60.0 | 20 | 231.1 | 0 | 7.0 |  |
| 60 | 120.0 | 20 | 172.13 | 0 | 216.0 |  |
| 120 | 180.0 | 20 | 132.7 | 0 | 253.0 |  |
| 180 | 240.0 | 20 | 134.23 | 0 | 244.0 |  |
| 240 | 300.0 | 20 | 135.08 | 0 | 243.0 |  |
| 300 | 360.0 | 20 | 133.3 | 0 | 247.0 |  |
| 360 | 420.0 | 20 | 133.35 | 0 | 248.0 |  |
| 420 | 480.0 | 20 | 135.2 | 0 | 245.0 |  |
| 480 | 540.0 | 20 | 133.47 | 0 | 255.0 |  |
| 540 | 600.0 | 20 | 134.33 | 0 | 245.0 |  |
| 600 | 660.0 | 20 | 131.22 | 0 | 260.0 |  |
| 660 | 720.0 | 20 | 137.62 | 0 | 234.0 |  |
| 720 | 780.0 | 20 | 133.05 | 0 | 255.0 |  |
| 780 | 840.0 | 20 | 132.6 | 0 | 252.0 |  |
| 840 | 900.0 | 20 | 133.17 | 0 | 253.0 |  |
| 900 | 900.1 | 2 | 14.49 | 0 | 57.0 | partial window |

### Per 5 s window

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/soak/23120046_Soak_20261130.jtl --exclude '^00 ' --window 5
```

| from_s | to_s | threads | req_per_s | errors | p95_ms | note |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 5.0 | 6 | 40.2 | 0 | 6.0 |  |
| 5 | 10.0 | 11 | 108.4 | 0 | 7.0 |  |
| 10 | 15.0 | 16 | 179.4 | 0 | 7.0 |  |
| 15 | 20.0 | 20 | 246.2 | 0 | 7.0 |  |
| 20 | 25.0 | 20 | 272.0 | 0 | 7.0 |  |
| 25 | 30.0 | 20 | 272.4 | 0 | 7.0 |  |
| 30 | 35.0 | 20 | 277.6 | 0 | 7.0 |  |
| 35 | 40.0 | 20 | 276.0 | 0 | 8.0 |  |
| 40 | 45.0 | 20 | 275.0 | 0 | 7.0 |  |
| 45 | 50.0 | 20 | 276.6 | 0 | 7.0 |  |
| 50 | 55.0 | 20 | 276.0 | 0 | 7.0 |  |
| 55 | 60.0 | 20 | 273.4 | 0 | 7.0 |  |
| 60 | 65.0 | 20 | 275.4 | 0 | 6.0 |  |
| 65 | 70.0 | 20 | 276.4 | 0 | 7.0 |  |
| 70 | 75.0 | 20 | 275.8 | 0 | 7.0 |  |
| 75 | 80.0 | 20 | 162.6 | 0 | 182.3 |  |
| 80 | 85.0 | 20 | 138.6 | 0 | 204.9 |  |
| 85 | 90.0 | 20 | 144.0 | 0 | 201.0 |  |
| 90 | 95.0 | 20 | 135.4 | 0 | 254.3 |  |
| 95 | 100.0 | 20 | 124.0 | 0 | 282.0 |  |
| 100 | 105.0 | 20 | 140.6 | 0 | 229.8 |  |
| 105 | 110.0 | 20 | 131.2 | 0 | 275.0 |  |
| 110 | 115.0 | 20 | 130.2 | 0 | 259.4 |  |
| 115 | 120.0 | 20 | 131.4 | 0 | 264.1 |  |
| 120 | 125.0 | 20 | 128.6 | 0 | 253.0 |  |
| 125 | 130.0 | 20 | 136.0 | 0 | 260.95 |  |
| 130 | 135.0 | 20 | 121.2 | 0 | 283.0 |  |
| 135 | 140.0 | 20 | 139.0 | 0 | 245.4 |  |
| 140 | 145.0 | 20 | 135.2 | 0 | 229.0 |  |
| 145 | 150.0 | 20 | 126.6 | 0 | 284.3 |  |
| 150 | 155.0 | 20 | 136.6 | 0 | 243.0 |  |
| 155 | 160.0 | 20 | 123.2 | 0 | 273.05 |  |
| 160 | 165.0 | 20 | 144.0 | 0 | 218.0 |  |
| 165 | 170.0 | 20 | 133.6 | 0 | 253.2 |  |
| 170 | 175.0 | 20 | 127.4 | 0 | 261.1 |  |
| 175 | 180.0 | 20 | 141.0 | 0 | 220.1 |  |
| 180 | 185.0 | 20 | 142.8 | 0 | 214.25 |  |
| 185 | 190.0 | 20 | 145.2 | 0 | 198.0 |  |
| 190 | 195.0 | 20 | 127.4 | 0 | 240.0 |  |
| 195 | 200.0 | 20 | 131.8 | 0 | 284.0 |  |
| 200 | 205.0 | 20 | 123.6 | 0 | 259.05 |  |
| 205 | 210.0 | 20 | 134.8 | 0 | 250.0 |  |
| 210 | 215.0 | 20 | 126.4 | 0 | 252.35 |  |
| 215 | 220.0 | 20 | 132.8 | 0 | 274.75 |  |
| 220 | 225.0 | 20 | 132.8 | 0 | 243.25 |  |
| 225 | 230.0 | 20 | 129.6 | 0 | 255.55 |  |
| 230 | 235.0 | 20 | 143.6 | 0 | 218.0 |  |
| 235 | 240.0 | 20 | 140.0 | 0 | 216.0 |  |
| 240 | 245.0 | 20 | 129.8 | 0 | 242.0 |  |
| 245 | 250.0 | 20 | 139.0 | 0 | 239.4 |  |
| 250 | 255.0 | 20 | 134.8 | 0 | 251.75 |  |
| 255 | 260.0 | 20 | 131.4 | 0 | 240.0 |  |
| 260 | 265.0 | 20 | 139.0 | 0 | 242.0 |  |
| 265 | 270.0 | 20 | 131.4 | 0 | 248.0 |  |
| 270 | 275.0 | 20 | 137.4 | 0 | 241.6 |  |
| 275 | 280.0 | 20 | 140.8 | 0 | 216.75 |  |
| 280 | 285.0 | 20 | 138.2 | 0 | 248.0 |  |
| 285 | 290.0 | 20 | 123.4 | 0 | 276.0 |  |
| 290 | 295.0 | 20 | 139.4 | 0 | 249.1 |  |
| 295 | 300.0 | 20 | 136.4 | 0 | 244.85 |  |
| 300 | 305.0 | 20 | 127.0 | 0 | 248.0 |  |
| 305 | 310.0 | 20 | 138.0 | 0 | 257.25 |  |
| 310 | 315.0 | 20 | 139.4 | 0 | 224.1 |  |
| 315 | 320.0 | 20 | 132.0 | 0 | 240.95 |  |
| 320 | 325.0 | 20 | 140.0 | 0 | 247.85 |  |
| 325 | 330.0 | 20 | 130.8 | 0 | 277.0 |  |
| 330 | 335.0 | 20 | 130.8 | 0 | 245.25 |  |
| 335 | 340.0 | 20 | 140.8 | 0 | 242.75 |  |
| 340 | 345.0 | 20 | 128.2 | 0 | 244.0 |  |
| 345 | 350.0 | 20 | 129.6 | 0 | 274.1 |  |
| 350 | 355.0 | 20 | 136.0 | 0 | 228.0 |  |
| 355 | 360.0 | 20 | 127.0 | 0 | 273.0 |  |
| 360 | 365.0 | 20 | 139.2 | 0 | 247.0 |  |
| 365 | 370.0 | 20 | 128.8 | 0 | 247.0 |  |
| 370 | 375.0 | 20 | 141.0 | 0 | 234.7 |  |
| 375 | 380.0 | 20 | 141.0 | 0 | 233.7 |  |
| 380 | 385.0 | 20 | 130.4 | 0 | 242.0 |  |
| 385 | 390.0 | 20 | 132.0 | 0 | 255.0 |  |
| 390 | 395.0 | 20 | 136.8 | 0 | 232.0 |  |
| 395 | 400.0 | 20 | 125.4 | 0 | 262.6 |  |
| 400 | 405.0 | 20 | 140.0 | 0 | 245.0 |  |
| 405 | 410.0 | 20 | 124.4 | 0 | 276.0 |  |
| 410 | 415.0 | 20 | 137.2 | 0 | 246.3 |  |
| 415 | 420.0 | 20 | 124.0 | 0 | 254.0 |  |
| 420 | 425.0 | 20 | 133.4 | 0 | 276.6 |  |
| 425 | 430.0 | 20 | 126.4 | 0 | 272.05 |  |
| 430 | 435.0 | 20 | 134.2 | 0 | 257.0 |  |
| 435 | 440.0 | 20 | 137.4 | 0 | 244.6 |  |
| 440 | 445.0 | 20 | 137.0 | 0 | 214.0 |  |
| 445 | 450.0 | 20 | 135.4 | 0 | 239.1 |  |
| 450 | 455.0 | 20 | 138.6 | 0 | 261.0 |  |
| 455 | 460.0 | 20 | 126.4 | 0 | 262.0 |  |
| 460 | 465.0 | 20 | 140.2 | 0 | 216.9 |  |
| 465 | 470.0 | 20 | 143.2 | 0 | 218.15 |  |
| 470 | 475.0 | 20 | 133.6 | 0 | 246.55 |  |
| 475 | 480.0 | 20 | 136.6 | 0 | 236.0 |  |
| 480 | 485.0 | 20 | 140.8 | 0 | 215.75 |  |
| 485 | 490.0 | 20 | 139.0 | 0 | 241.0 |  |
| 490 | 495.0 | 20 | 132.2 | 0 | 255.9 |  |
| 495 | 500.0 | 20 | 124.4 | 0 | 280.85 |  |
| 500 | 505.0 | 20 | 143.4 | 0 | 206.1 |  |
| 505 | 510.0 | 20 | 137.4 | 0 | 245.2 |  |
| 510 | 515.0 | 20 | 126.4 | 0 | 266.35 |  |
| 515 | 520.0 | 20 | 139.2 | 0 | 254.3 |  |
| 520 | 525.0 | 20 | 135.4 | 0 | 244.0 |  |
| 525 | 530.0 | 20 | 126.6 | 0 | 278.3 |  |
| 530 | 535.0 | 20 | 122.2 | 0 | 285.0 |  |
| 535 | 540.0 | 20 | 134.6 | 0 | 267.3 |  |
| 540 | 545.0 | 20 | 128.0 | 0 | 263.95 |  |
| 545 | 550.0 | 20 | 133.8 | 0 | 237.5 |  |
| 550 | 555.0 | 20 | 139.2 | 0 | 232.0 |  |
| 555 | 560.0 | 20 | 144.4 | 0 | 217.0 |  |
| 560 | 565.0 | 20 | 134.6 | 0 | 244.3 |  |
| 565 | 570.0 | 20 | 131.8 | 0 | 252.0 |  |
| 570 | 575.0 | 20 | 140.4 | 0 | 243.0 |  |
| 575 | 580.0 | 20 | 131.8 | 0 | 240.0 |  |
| 580 | 585.0 | 20 | 130.4 | 0 | 251.0 |  |
| 585 | 590.0 | 20 | 135.4 | 0 | 258.4 |  |
| 590 | 595.0 | 20 | 124.8 | 0 | 274.0 |  |
| 595 | 600.0 | 20 | 137.4 | 0 | 239.6 |  |
| 600 | 605.0 | 20 | 133.0 | 0 | 253.0 |  |
| 605 | 610.0 | 20 | 127.6 | 0 | 257.05 |  |
| 610 | 615.0 | 20 | 133.6 | 0 | 281.0 |  |
| 615 | 620.0 | 20 | 127.2 | 0 | 255.0 |  |
| 620 | 625.0 | 20 | 127.6 | 0 | 294.0 |  |
| 625 | 630.0 | 20 | 125.8 | 0 | 264.0 |  |
| 630 | 635.0 | 20 | 140.2 | 0 | 241.4 |  |
| 635 | 640.0 | 20 | 139.2 | 0 | 227.6 |  |
| 640 | 645.0 | 20 | 128.0 | 0 | 266.95 |  |
| 645 | 650.0 | 20 | 134.2 | 0 | 260.0 |  |
| 650 | 655.0 | 20 | 136.6 | 0 | 238.0 |  |
| 655 | 660.0 | 20 | 121.6 | 0 | 291.55 |  |
| 660 | 665.0 | 20 | 137.6 | 0 | 257.0 |  |
| 665 | 670.0 | 20 | 134.8 | 0 | 240.25 |  |
| 670 | 675.0 | 20 | 142.0 | 0 | 198.45 |  |
| 675 | 680.0 | 20 | 141.6 | 0 | 216.55 |  |
| 680 | 685.0 | 20 | 143.0 | 0 | 215.2 |  |
| 685 | 690.0 | 20 | 137.6 | 0 | 222.1 |  |
| 690 | 695.0 | 20 | 138.2 | 0 | 204.0 |  |
| 695 | 700.0 | 20 | 137.2 | 0 | 242.65 |  |
| 700 | 705.0 | 20 | 136.2 | 0 | 252.9 |  |
| 705 | 710.0 | 20 | 130.6 | 0 | 241.0 |  |
| 710 | 715.0 | 20 | 141.6 | 0 | 233.55 |  |
| 715 | 720.0 | 20 | 131.0 | 0 | 270.0 |  |
| 720 | 725.0 | 20 | 129.4 | 0 | 256.0 |  |
| 725 | 730.0 | 20 | 138.4 | 0 | 249.0 |  |
| 730 | 735.0 | 20 | 142.2 | 0 | 203.0 |  |
| 735 | 740.0 | 20 | 138.6 | 0 | 212.0 |  |
| 740 | 745.0 | 20 | 128.4 | 0 | 281.25 |  |
| 745 | 750.0 | 20 | 128.2 | 0 | 257.0 |  |
| 750 | 755.0 | 20 | 131.0 | 0 | 273.2 |  |
| 755 | 760.0 | 20 | 140.0 | 0 | 230.0 |  |
| 760 | 765.0 | 20 | 128.0 | 0 | 251.9 |  |
| 765 | 770.0 | 20 | 132.6 | 0 | 274.0 |  |
| 770 | 775.0 | 20 | 129.6 | 0 | 276.75 |  |
| 775 | 780.0 | 20 | 130.2 | 0 | 252.8 |  |
| 780 | 785.0 | 20 | 129.6 | 0 | 270.0 |  |
| 785 | 790.0 | 20 | 128.2 | 0 | 268.9 |  |
| 790 | 795.0 | 20 | 139.4 | 0 | 242.0 |  |
| 795 | 800.0 | 20 | 124.4 | 0 | 273.7 |  |
| 800 | 805.0 | 20 | 141.0 | 0 | 228.0 |  |
| 805 | 810.0 | 20 | 139.8 | 0 | 231.0 |  |
| 810 | 815.0 | 20 | 131.6 | 0 | 247.0 |  |
| 815 | 820.0 | 20 | 132.8 | 0 | 252.0 |  |
| 820 | 825.0 | 20 | 136.2 | 0 | 253.0 |  |
| 825 | 830.0 | 20 | 128.2 | 0 | 242.9 |  |
| 830 | 835.0 | 20 | 132.8 | 0 | 278.0 |  |
| 835 | 840.0 | 20 | 127.2 | 0 | 257.6 |  |
| 840 | 845.0 | 20 | 129.6 | 0 | 265.55 |  |
| 845 | 850.0 | 20 | 141.4 | 0 | 226.0 |  |
| 850 | 855.0 | 20 | 131.4 | 0 | 242.1 |  |
| 855 | 860.0 | 20 | 135.4 | 0 | 255.0 |  |
| 860 | 865.0 | 20 | 130.8 | 0 | 266.0 |  |
| 865 | 870.0 | 20 | 132.6 | 0 | 250.8 |  |
| 870 | 875.0 | 20 | 136.0 | 0 | 268.9 |  |
| 875 | 880.0 | 20 | 118.6 | 0 | 285.0 |  |
| 880 | 885.0 | 20 | 137.0 | 0 | 254.0 |  |
| 885 | 890.0 | 20 | 132.2 | 0 | 251.8 |  |
| 890 | 895.0 | 20 | 132.4 | 0 | 223.0 |  |
| 895 | 900.0 | 20 | 140.6 | 0 | 230.8 |  |
| 900 | 900.1 | 2 | 14.49 | 0 | 57.0 | partial window |

### Windows 2–15 (after the ramp-up) 60–900 s

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/soak/23120046_Soak_20261130.jtl --exclude '^00 ' --from 60 --to 900 --resources evidence/soak/resources.csv
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 60.0 s to 900.0 s after the first kept sample start.

**Warning:** Labels with more than 20000 samples: Total. Their percentiles here use every sample; the dashboard gives the same values only if it was generated with -Jjmeter.reportgenerator.statistic_window=-1 (default: the last 20000 samples).

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 16386 | 0 | 0.0 | 183.67 | 2 | 415 | 219.0 | 287.0 | 306.0 | 342.0 | 19.51 | 6.67 | 4.74 | 20 |
| 02 Reset password | 16385 | 0 | 0.0 | 109.42 | 2 | 292 | 114.0 | 181.0 | 199.0 | 235.0 | 19.51 | 5.87 | 5.68 | 20 |
| 03 Login | 16384 | 0 | 0.0 | 71.02 | 0 | 317 | 61.0 | 166.0 | 190.0 | 228.0 | 19.5 | 12.32 | 5.03 | 20 |
| 04 Search products | 16380 | 0 | 0.0 | 34.38 | 0 | 278 | 2.0 | 129.0 | 159.0 | 198.0 | 19.5 | 8.81 | 3.9 | 20 |
| 05 Product detail | 16382 | 0 | 0.0 | 24.51 | 0 | 272 | 3.0 | 90.0 | 133.0 | 192.0 | 19.5 | 8.79 | 3.62 | 20 |
| 06 Add to cart | 16385 | 0 | 0.0 | 8.08 | 0 | 185 | 1.0 | 27.0 | 47.0 | 91.0 | 19.51 | 5.6 | 8.35 | 20 |
| 07 Checkout | 16385 | 0 | 0.0 | 105.76 | 3 | 314 | 103.0 | 207.0 | 226.0 | 257.0 | 19.51 | 6.01 | 9.11 | 20 |
| Total | 114687 | 0 | 0.0 | 76.7 | 0 | 415 | 39.0 | 212.0 | 247.0 | 297.0 | 136.52 | 54.06 | 40.42 | 20 |

Run: 2026-11-30T19:58:14 – 2026-11-30T20:12:14

#### Errors by label, response code and message

No failed samples.

#### Resources

| samples | rows_outside_run | duration_s | cpu_avg_pct | cpu_max_pct | rss_first_mb | rss_last_mb | rss_max_mb | rss_trend_mb_per_min |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 839 | 1381 | 839.0 | 12.89 | 30.0 | 101.4 | 108.0 | 108.6 | 0.552 |

### Before the drop 20–75 s

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/soak/23120046_Soak_20261130.jtl --exclude '^00 ' --from 20 --to 75 --resources evidence/soak/resources.csv
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 20.0 s to 75.0 s after the first kept sample start.

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 2162 | 0 | 0.0 | 5.33 | 2 | 21 | 4.0 | 9.0 | 11.0 | 16.0 | 39.32 | 13.44 | 9.56 | 20 |
| 02 Reset password | 2162 | 0 | 0.0 | 4.06 | 2 | 17 | 4.0 | 6.0 | 7.0 | 10.0 | 39.36 | 11.84 | 11.46 | 20 |
| 03 Login | 2163 | 0 | 0.0 | 1.87 | 0 | 15 | 1.0 | 4.0 | 5.0 | 9.0 | 39.38 | 24.88 | 10.15 | 20 |
| 04 Search products | 2161 | 0 | 0.0 | 1.48 | 0 | 13 | 1.0 | 3.0 | 4.0 | 7.0 | 39.38 | 17.79 | 7.87 | 20 |
| 05 Product detail | 2161 | 0 | 0.0 | 1.56 | 0 | 15 | 1.0 | 4.0 | 5.0 | 8.0 | 39.32 | 17.72 | 7.3 | 20 |
| 06 Add to cart | 2163 | 0 | 0.0 | 0.82 | 0 | 10 | 1.0 | 1.0 | 2.0 | 3.0 | 39.36 | 11.3 | 16.85 | 20 |
| 07 Checkout | 2161 | 0 | 0.0 | 4.35 | 2 | 16 | 4.0 | 6.0 | 7.0 | 10.0 | 39.33 | 12.09 | 18.35 | 20 |
| Total | 15133 | 0 | 0.0 | 2.78 | 0 | 21 | 3.0 | 6.0 | 7.0 | 11.0 | 275.2 | 108.95 | 81.47 | 20 |

Run: 2026-11-30T19:57:34 – 2026-11-30T19:58:29

#### Errors by label, response code and message

No failed samples.

#### Resources

| samples | rows_outside_run | duration_s | cpu_avg_pct | cpu_max_pct | rss_first_mb | rss_last_mb | rss_max_mb | rss_trend_mb_per_min |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 55 | 2165 | 54.0 | 28.4 | 37.0 | 98.1 | 100.9 | 101.5 | 2.113 |

### After the drop (sustained level) 75–900 s

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/soak/23120046_Soak_20261130.jtl --exclude '^00 ' --from 75 --to 900 --resources evidence/soak/resources.csv
```

Label filter: include `None`, exclude `^00 `. Percentiles and throughput as in the JMeter dashboard.

Time range: samples starting 75.0 s to 900.0 s after the first kept sample start.

**Warning:** Labels with more than 20000 samples: Total. Their percentiles here use every sample; the dashboard gives the same values only if it was generated with -Jjmeter.reportgenerator.statistic_window=-1 (default: the last 20000 samples).

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 Forgot password | 15798 | 0 | 0.0 | 190.31 | 3 | 415 | 225.0 | 288.0 | 306.0 | 342.01 | 19.15 | 6.54 | 4.66 | 20 |
| 02 Reset password | 15793 | 0 | 0.0 | 113.37 | 3 | 292 | 116.0 | 182.0 | 201.0 | 236.0 | 19.14 | 5.76 | 5.57 | 20 |
| 03 Login | 15790 | 0 | 0.0 | 73.63 | 0 | 317 | 65.0 | 168.0 | 191.0 | 228.0 | 19.14 | 12.09 | 4.93 | 20 |
| 04 Search products | 15789 | 0 | 0.0 | 35.62 | 0 | 278 | 2.0 | 131.0 | 161.0 | 199.0 | 19.14 | 8.65 | 3.82 | 20 |
| 05 Product detail | 15788 | 0 | 0.0 | 25.38 | 0 | 272 | 4.0 | 92.0 | 134.0 | 193.0 | 19.14 | 8.62 | 3.55 | 20 |
| 06 Add to cart | 15793 | 0 | 0.0 | 8.36 | 0 | 185 | 1.0 | 28.0 | 48.0 | 92.0 | 19.14 | 5.5 | 8.2 | 20 |
| 07 Checkout | 15798 | 0 | 0.0 | 109.53 | 3 | 314 | 108.0 | 208.0 | 227.0 | 258.0 | 19.15 | 5.9 | 8.94 | 20 |
| Total | 110549 | 0 | 0.0 | 79.47 | 0 | 415 | 45.0 | 214.0 | 249.0 | 298.0 | 133.99 | 53.06 | 39.67 | 20 |

Run: 2026-11-30T19:58:29 – 2026-11-30T20:12:14

#### Errors by label, response code and message

No failed samples.

#### Resources

| samples | rows_outside_run | duration_s | cpu_avg_pct | cpu_max_pct | rss_first_mb | rss_last_mb | rss_max_mb | rss_trend_mb_per_min |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 824 | 1396 | 824.0 | 12.63 | 22.0 | 100.9 | 108.0 | 108.6 | 0.562 |

### Without the label filter (setUp rows included)

```bash
python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/soak/23120046_Soak_20261130.jtl
```

Label filter: include `None`, exclude `None`. Percentiles and throughput as in the JMeter dashboard.

**Warning:** Labels with more than 20000 samples: Total. Their percentiles here use every sample; the dashboard gives the same values only if it was generated with -Jjmeter.reportgenerator.statistic_window=-1 (default: the last 20000 samples).

| label | samples | errors | error_pct | avg_ms | min_ms | max_ms | median_ms | p90_ms | p95_ms | p99_ms | throughput_per_s | received_kb_per_s | sent_kb_per_s | max_threads |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 00 setUp check fresh database | 1 | 0 | 0.0 | 52.0 | 52 | 52 | 52.0 | 52.0 | 52.0 | 52.0 | 19.23 | 5.63 | 4.68 | 1 |
| 00 setUp register | 100 | 0 | 0.0 | 5.07 | 4 | 9 | 5.0 | 6.0 | 7.0 | 8.99 | 159.24 | 49.29 | 45.41 | 1 |
| 01 Forgot password | 18378 | 0 | 0.0 | 164.35 | 2 | 415 | 209.0 | 284.0 | 303.0 | 340.0 | 20.42 | 6.98 | 4.97 | 20 |
| 02 Reset password | 18370 | 0 | 0.0 | 98.05 | 2 | 292 | 105.0 | 177.0 | 196.45 | 232.0 | 20.42 | 6.14 | 5.94 | 20 |
| 03 Login | 18366 | 0 | 0.0 | 63.57 | 0 | 317 | 46.0 | 161.0 | 187.0 | 226.0 | 20.41 | 12.9 | 5.26 | 20 |
| 04 Search products | 18363 | 0 | 0.0 | 30.84 | 0 | 278 | 1.0 | 123.0 | 155.0 | 196.0 | 20.41 | 9.22 | 4.08 | 20 |
| 05 Product detail | 18360 | 0 | 0.0 | 22.05 | 0 | 272 | 2.0 | 81.0 | 127.0 | 189.0 | 20.41 | 9.2 | 3.79 | 20 |
| 06 Add to cart | 18359 | 0 | 0.0 | 7.31 | 0 | 185 | 1.0 | 24.0 | 44.0 | 87.0 | 20.41 | 5.86 | 8.74 | 20 |
| 07 Checkout | 18358 | 0 | 0.0 | 94.88 | 2 | 314 | 84.0 | 203.0 | 223.0 | 255.0 | 20.42 | 6.29 | 9.53 | 20 |
| Total | 128655 | 0 | 0.0 | 68.69 | 0 | 415 | 23.0 | 202.0 | 243.0 | 295.0 | 142.82 | 56.54 | 42.28 | 20 |

Run: 2026-11-30T19:57:13 – 2026-11-30T20:12:14

#### Errors by label, response code and message

No failed samples.
