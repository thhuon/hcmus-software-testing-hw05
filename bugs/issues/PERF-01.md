### MSSV người báo

23120046

### Feature (mã FR)

FR-03 – Quên & đặt lại mật khẩu (`POST /api/forgot-password`, `POST /api/reset-password`: the slowest endpoints). The same slowdown hits every endpoint of workflow W6, also FR-08 `POST /api/checkout` and FR-02 `POST /api/login`, because all requests share one SQLite connection.

### Nền tảng

API (backend)

### Test case phát hiện lỗi

HW05 Stress plan `23120046_Stress_20261130.jmx` (5-step staircase, 20 → 100 threads), labels `01 Forgot password`, `02 Reset password`, `07 Checkout`, `03 Login`; confirmed by the Spike plan `23120046_Spike_20261130.jmx` and the Soak plan `23120046_Soak_20261130.jmx` ([plans](https://github.com/thhuon/hcmus-software-testing-hw05/tree/master/test-plans))

### Mức độ (Severity)

Low

### Điều kiện tiên quyết

- Backend at commit `85af3ba`, freshly started (`cd backend && node server.js`: the database is re-seeded), nothing else on port 3000.
- The plan's setUp group registers the 100 test accounts of `data/users.csv` before the measured threads start.

### Các bước tái hiện

1. `cd backend && node server.js`
2. Run the Soak plan for 3 min (20 threads, ramp-up 20 s, `think_scale` 0.02, workflow W6: forgot password → reset password → login → search → product detail → add to cart → checkout):
   `jmeter -n -t test-plans/23120046_Soak_20261130.jmx -l soak.jtl -Jduration=180`
3. Throughput and p95 per 5 s: `python3 skills/analyzing-performance-results/scripts/jtl_stats.py soak.jtl --exclude '^00 ' --window 5`
4. About 75–120 s after the start, the throughput falls by half and the p95 rises from a few ms to ≈ 250 ms; it stays there until the end of the run. A backend restart clears it.

### Dữ liệu test

`data/users.csv` (100 invented accounts), `data/products.csv`, `data/orders.csv` ([data](https://github.com/thhuon/hcmus-software-testing-hw05/tree/master/data))

### Kết quả mong đợi (theo đặc tả)

The SRS (`README.md`) gives no performance requirement. Threshold set in the test design before the runs: at the maximum stable load found by Stress (20 threads), every 60 s window keeps 0 errors and p95 ≤ 100 ms (NN/g response-time limit of 0.1 s), and the throughput keeps rising with the threads until the server saturates ([soak.md §2](https://github.com/thhuon/hcmus-software-testing-hw05/blob/master/test-plans/design/soak.md), [stress.md §2](https://github.com/thhuon/hcmus-software-testing-hw05/blob/master/test-plans/design/stress.md)).

### Kết quả thực tế

No error response in any run (0 failed samples, 0 refused logins), but the backend switches to a slow state after ≈ 75–120 s of sustained writes and does not leave it:

- **Stress** (30/11/2026 17:34:58–17:41:38, `results/stress/23120046_Stress_20261130.jtl`): step 1 (20 threads) 272–277 req/s, p95 5–9 ms until 75 s; from 76 s (≈ line 18 118 on) 138–177 req/s per second, the first `01 Forgot password` above 100 ms at line 18 470. Steps 2–5 (40–100 threads): 143.5 / 146.5 / 147.0 / 145.1 req/s, p95 581 / 901 / 1 195 / 1 499 ms; `01` p95 1 765 ms at 100 threads.
- **Spike** (19:12:03–19:16:33): after the 30 s burst the 5 base threads stay at p95 ≈ 30 ms (5 ms before the burst) for the remaining 180 s.
- **Soak** (19:57:14–20:12:14, `results/soak/23120046_Soak_20261130.jtl`): 275.2 req/s with p95 7 ms until 75 s, then 134.0 req/s with p95 249 ms (`01` 306, `07` 227, `02` 201 ms) for 13.75 min (from ≈ line 18 107 on); backend CPU falls from 28 % to 13 % of one core at the drop, iowait rises.
- **Cause (check run, not an official run)**: the same plan for 180 s on two copies of the backend: unchanged, it drops at 121 s (write labels p95 197–317 ms); with `PRAGMA journal_mode = WAL` + `synchronous = NORMAL` added in `database.js`, no drop, p95 14–19 ms, disk writes 7.0 → 1.1 MB/s ([logs](https://github.com/thhuon/hcmus-software-testing-hw05/tree/master/results/checks)). In the code, every request uses one connection (`backend/database.js:5`) and no `PRAGMA` is set, so SQLite runs with the rollback journal and `synchronous` FULL: each write commit waits for the disk.

### Ảnh chụp

<!-- drag: evidence/soak/official_run_drop_jmeter_htop.png, evidence/stress/official_run_step5_jmeter_htop.png, evidence/stress/html_report_dashboard.png -->

### Môi trường

Laptop Ubuntu 26.04.1, AMD Ryzen 5 5600H (12 threads), 14.5 GiB RAM, NVMe SSD; Node.js v22.22.1, `sqlite3` 6.0.1 (SQLite 3.46.1); JMeter 5.6.3 on the same machine

### Ghi chú

- HW05, kind: performance. Full analysis: [HW05_Report.md §5–§7](https://github.com/thhuon/hcmus-software-testing-hw05/blob/master/HW05_Report.md).
- JMeter and the backend share the laptop; the drop also appeared in runs without screen recording and in the paired check above, so it is not the recorder. A re-run on another machine would confirm it.
- Possible fix (not part of the test): enable WAL with `synchronous = NORMAL`, or open the connection with a busy timeout and fewer commits per request (e.g. no `UPDATE` on a successful login when nothing changes, `server.js:47–50`).
