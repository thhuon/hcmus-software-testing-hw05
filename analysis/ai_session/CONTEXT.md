# Context – performance test results of the EShop backend API

This folder holds the raw results of four performance-test runs and the material needed to read them. It contains facts about how the tests were run, not conclusions: the analysis is yours.

## What is being asked (homework brief, Task 2, verbatim)

> - **Analyse with AI.** After collecting the raw results, prompt an AI tool to analyse the `.jtl` logs and suggest performance thresholds.
> - **Judge the AI's recommendations.** Have the AI propose optimizations (e.g., adding a database index, a connection pool, or enabling SQLite WAL) and classify each as feasible or hallucinated, with reasoning.

(The second point is judged by the student afterwards; you only propose the optimizations.)

## Files

| Path | What it is |
| --- | --- |
| `results/load/23120046_Load_20261129.jtl` | Load run, JMeter CSV results (one row per sample) |
| `results/stress/23120046_Stress_20261130.jtl` | Stress run |
| `results/spike/23120046_Spike_20261130.jtl` | Spike run |
| `results/soak/23120046_Soak_20261130.jtl` | Soak (endurance) run |
| `resources/soak_resources.csv` | CPU and memory of the backend process, once per second, recorded **during the soak run only** (it starts before and ends after the run). Columns: `timestamp` (ISO, UTC+7), `pid`, `cpu_percent` (% of one core), `rss_kb`, `vsz_kb`, `mem_percent` |
| `test-plans/*.jmx` | The four JMeter test plans that produced the results (thread groups, timers, assertions, timeouts) |
| `data/*.csv` | Test data read by the plans (invented accounts, search keywords, products, orders) |
| `backend/server.js`, `backend/database.js`, `backend/package.json` | Source code of the system under test |
| `hardware_spec.txt` | The machine the tests ran on |
| `output/` | Empty: write your analysis here |

Not included on purpose: the JMeter HTML reports, any statistics already computed, and the testers' notes.

## System under test

- EShop backend: one Node.js process (Node v22), Express 5, `sqlite3` driver, one SQLite database file (`backend/database.js`), listening on `http://localhost:3000`.
- The backend drops and re-seeds its database at every start. It was restarted before every run, so every run starts from the same data.
- **The load generator (JMeter 5.6.3, Java 25) and the backend ran on the same machine** (`hardware_spec.txt`: AMD Ryzen 5 5600H, 12 logical CPUs, Ubuntu 26.04).

## Workflow and sampler labels

Every virtual user (JMeter thread) repeats one workflow, always with the same test account (one account per thread):

| Label | Request |
| --- | --- |
| `01 Forgot password` | `POST /api/forgot-password` (returns a reset code) |
| `02 Reset password` | `POST /api/reset-password` (uses that code) |
| `03 Login` | `POST /api/login` (returns a token) |
| `04 Search products` | `GET /api/products?search=…` |
| `05 Product detail` | `GET /api/products/{id}` |
| `06 Add to cart` | `POST /api/cart` (with the token) |
| `07 Checkout` | `POST /api/checkout` (with the token) |
| `00 setUp check fresh database`, `00 setUp register` | A separate setUp thread group that runs once **before** the measured threads: one check that the database is fresh, then the registration of the 100 test accounts |

- A pause (uniform random timer) comes **before** each of `02`–`07`. At think-time multiplier `think_scale` = 1 the ranges are 3–6, 1–3, 2–4, 3–6, 3–6 and 4–8 s; at 0.02 they are 60–120, 20–60, 40–80, 60–120, 60–120 and 80–160 ms. No pause between iterations.
- When a request fails (its assertion fails), the thread starts its next iteration from `01`.
- Timeouts: connect 5 s, response 30 s.

## The four runs (start and end = first and last sample in the `.jtl`, local time UTC+7, 30/11/2026)

| Run | Start – end | Load profile |
| --- | --- | --- |
| Load | 02:49:10 – 02:55:00 | 1 thread group, 50 threads, ramp-up 50 s, duration 350 s (incl. the ramp-up), `think_scale` 1 |
| Stress | 17:34:58 – 17:41:38 | 5 thread groups of 20 threads each (a staircase), started 0, 80, 160, 240 and 320 s after the first, each with a 20 s ramp-up and running until 400 s; so 20, 40, 60, 80, 100 threads; `think_scale` 0.02 |
| Spike | 19:12:03 – 19:16:33 | base: 5 threads, ramp-up 5 s, for 270 s; burst: 95 threads started together 60 s after the base, running 30 s; `think_scale` 0.02 |
| Soak | 19:57:14 – 20:12:14 | 1 thread group, 20 threads, ramp-up 20 s, duration 900 s (incl. the ramp-up), `think_scale` 0.02 |

Each run's command:

```bash
jmeter -n -t test-plans/<plan>.jmx -l results/<scenario>/<plan>.jtl -e -o reports/<scenario> \
  -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 \
  -Jjmeter.reportgenerator.statistic_window=-1 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"
```

(The Load run used the same command without `statistic_window=-1`.)
