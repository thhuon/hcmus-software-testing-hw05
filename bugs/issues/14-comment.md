**HW05 – Soak (endurance) run** (performance testing, workflow W6)

- **Plan:** `23120046_Soak_20261130.jmx`, 20 threads, ramp-up 20 s, 900 s, `think_scale` 0.02; backend at commit `85af3ba`, freshly started; run 30/11/2026 19:57:14–20:12:14 (+07)
- **Data:** `results/soak/23120046_Soak_20261130.jtl` (128 554 measured samples, 18 359 of them `06 Add to cart`, 0 errors); `evidence/soak/resources.csv` (CPU / RSS of the backend every second)
- **Still present in HW05:** every `POST /api/cart` pushes a line into the in-memory cart (`backend/server.js:292–293`) and `POST /api/checkout` never clears it (`server.js:297–309`), so each test account's cart grows by one line per iteration.
- **Effect under load:** backend RSS 101–103 MB until ≈ 9 min, then 108 MB, maximum **108.6 MB**; trend **+0.55 MB/min** over minutes 2–15 (`jtl_stats.py results/soak/23120046_Soak_20261130.jtl --exclude '^00 ' --from 60 --to 900 --resources evidence/soak/resources.csv`). No latency effect (`06 Add to cart` is the fastest label, p95 44 ms). RSS is only a lower bound here: the swap was almost full and RSS fell to 64.6 MB for 16 s at 20:00:38.
- **Screenshot:** <!-- drag evidence/soak/official_run_after_drop_jmeter_htop.png (htop RES of the backend) -->
- Details: [soak.md §5](https://github.com/thhuon/hcmus-software-testing-hw05/blob/master/test-plans/design/soak.md), [HW05_Report.md §6](https://github.com/thhuon/hcmus-software-testing-hw05/blob/master/HW05_Report.md)
