# HW05-AI – Performance Testing on EShop

| Student name | Student ID | Class | Exercise |
| --- | --- | --- | --- |
| HỒ THÙY HƯƠNG | 23120046 | CQ2023/3 | HW05-AI |

**Method:** the 7-step performance-testing process of the lecture ([SLIDE] S11.2 p. 26–30): identify the test environment (§1) → determine the performance criteria (§2.2) → plan and design (§2–§3) → configure the test environment (§1, §4) → implement the test design (§3) → run the tests (§4–§6) → analyze and retest (§7–§8).

**AI declaration:** I use AI tools for the following tasks, as recorded in the AI Audit Report (§12, [AI-02_AI_Audit_Report.md](AI-02_AI_Audit_Report.md)) and [prompt_log.md](prompt_log.md).

## Table of Contents

1. [Environment and hardware](#1-environment-and-hardware)
2. [Workflow and performance criteria](#2-workflow-and-performance-criteria)
3. [Test plans and review of the AI-generated plans](#3-test-plans-and-review-of-the-ai-generated-plans)
4. [Execution and evidence](#4-execution-and-evidence)
5. [Results](#5-results)
6. [Endurance threshold](#6-endurance-threshold)
7. [AI analysis and misinterpretation hunt (Task 2)](#7-ai-analysis-and-misinterpretation-hunt-task-2)
8. [Continuous performance-testing proposal (Task 3)](#8-continuous-performance-testing-proposal-task-3)
9. [Bugs and performance issues](#9-bugs-and-performance-issues)
10. [Demo videos and Agent Skills](#10-demo-videos-and-agent-skills)
11. [AI Critique](#11-ai-critique)
12. [Appendix – AI Audit Report](#12-appendix--ai-audit-report)

## 1. Environment and hardware

<!-- PLAN.md Giai đoạn 0 (environment). Hardware screenshot: evidence/hardware/. Hostname must match the earlier homeworks (brief §11). -->

Raw command output: [evidence/hardware/hardware_spec.txt](evidence/hardware/hardware_spec.txt) (29/11/2026). Screenshot: [evidence/hardware/fastfetch.png](evidence/hardware/fastfetch.png) (`fastfetch`, taken by the student on 29/11/2026, prompt `hg@hg`). The load generator (JMeter) and the SUT run on the same laptop, so they share CPU and memory.

| Item | Value |
| --- | --- |
| Hostname / user | `hg` / `hg` |
| Machine | ASUSTeK Vivobook M6500QC (laptop) |
| OS / kernel | Ubuntu 26.04.1 LTS, Linux 7.0.0-44-generic |
| CPU (model, cores / threads) | AMD Ryzen 5 5600H with Radeon Graphics, 6 cores / 12 threads, 4.28 GHz boost (`fastfetch`; `lscpu` max 3301 MHz) |
| GPU | NVIDIA GeForce RTX 3050 Mobile + AMD Radeon Vega (integrated) – not used by the tests |
| RAM | 14.5 GiB usable (`MemTotal` 15 229 752 kB); swap 4 GiB. At the time of the screenshot other apps already used 7.57 GiB RAM (52 %) and 2.96 GiB swap (74 %): close them before the runs, since this background load lowers the threshold found in §6 |
| Disk | NVMe SSD 476.9 GB (HFM512GD3JX013N), `/` 89 GiB ext4, `/home` 251 GiB ext4 |
| Java | OpenJDK 25.0.5.1 |
| JMeter | Apache JMeter 5.6.3 (`~/opt/apache-jmeter-5.6.3`, SHA-512 checked) |
| SUT | EShop @ upstream commit `85af3ba`, backend `http://localhost:3000` (Node.js v22.22.1 + SQLite) |
| Resource monitor | `htop -p <backend pid>` (live, in the video frame, every run) + `scripts/monitor-backend.sh` (`pidstat` CPU / RSS of the backend every second → CSV, soak run) |

## 2. Workflow and performance criteria

<!-- Workflow and judging approach from test-plans/design/workflow.md (high level); parameter values per scenario from load.md / stress.md / spike.md / soak.md with sources from sources.md. -->

Workflow W6 "Quên mật khẩu rồi mua" (group allocation sheet; check against the brief: [workflow.md](test-plans/design/workflow.md) §3). The four plans run this workflow unchanged; only the load profile and the report view differ (brief §6 Task 1).

### 2.1 Endpoint groups and workflow

One iteration of one virtual user, each step using what the previous one returned (the reset code, then the token); a failed step ends the iteration ([workflow.md](test-plans/design/workflow.md) §1–§4).

| Step | Sampler label | Request (`eshop-sut/backend/server.js`) | Endpoint group (brief §5) | Test data |
| ---: | --- | --- | --- | --- |
| 1 | `01 Forgot password` | `POST /api/forgot-password` → reset code | Auth-heavy | `data/users.csv` (one account per thread) |
| 2 | `02 Reset password` | `POST /api/reset-password` with that code | Auth-heavy | `data/users.csv` |
| 3 | `03 Login` | `POST /api/login` with the new password → token (FR-02 lockout) | Auth-heavy | `data/users.csv` |
| 4 | `04 Search products` | `GET /api/products?search=…` | Read-heavy | `data/products.csv` (keyword → expected id) |
| 5 | `05 Product detail` | `GET /api/products/:id` | Read-heavy | `data/products.csv` |
| 6 | `06 Add to cart` | `POST /api/cart` (token) | Transactional | `data/products.csv` (id, name, price) + `data/orders.csv` (quantity) |
| 7 | `07 Checkout` | `POST /api/checkout` (token) | Transactional | `data/orders.csv` (address); total = price × quantity |
| – | `00 setUp …` | fresh-database check, then registration of the 100 test accounts (setUp thread group, not measured) | – | `data/users.csv` |

Every step checks the response content, not only the status code; a refused login is reported under its own name (`LOCKED (403)`).

### 2.2 Performance criteria

<!-- Metrics ([SLIDE] p. 9–10) and pass criteria per scenario, set before the runs ([SLIDE] p. 27). -->

Set before each official run in the scenario's design file; a value no source gives is marked **(assumption)** there. Sources: [sources.md](test-plans/design/sources.md). Latency is judged on percentiles (Google SRE ch. 4), computed as the JMeter dashboard does.

| Metric | Load ([load.md](test-plans/design/load.md) §2) | Stress ([stress.md](test-plans/design/stress.md) §2) | Spike ([spike.md](test-plans/design/spike.md) §2) | Soak ([soak.md](test-plans/design/soak.md) §2) |
| --- | --- | --- | --- | --- |
| p95 response time (ms) | per label ≤ 2 × `p95_base` (single-user baseline, 2–5.95 ms; factor 2 = assumption) | maximum stable load = highest step with 0 errors and p95 per label ≤ max(2 × `p95_base`, 100 ms) (100 ms: NN/g 0.1 s) | recovered = 3 consecutive 5 s windows with 0 errors and p95 ≤ max(2 × `p95_pre`, highest pre-burst window p95) (assumption) | stable 60 s window: p95 Total ≤ 100 ms (NN/g) |
| Error rate (%) | 0 (group README §7.4) | breaking point = first step with errors > 0 | 0 after the burst; during the burst recorded | 0 |
| Throughput (req/s) | recorded, not judged | saturation point = first step below 90 % of its offered load (assumption) | recorded | maximum stable request rate; if the run leaves the stable range: time to the drop, level before, sustained level after |
| CPU / memory of the backend `node` process | recorded, not judged | recorded, not judged | recorded, not judged | recorded with numbers: memory ceiling and trend, CPU against one core |

## 3. Test plans and review of the AI-generated plans

The Load plan was generated by the AI from the prompt and reviewed step by step; Stress, Spike and Soak were generated with the skill performance-testing as copies of the reviewed Load plan (only the thread groups, `think_scale`, the durations and the listener change; a `diff` of the element names and a byte comparison of the subtrees prove it in each review). Think-time: uniform pauses before `02`–`07` of 3–6, 1–3, 2–4, 3–6, 3–6, 4–8 s × `think_scale` (assumption, load.md §1.2). Timeouts: connect 5 s, response 30 s (assumption).

| Scenario | Test plan | Threads | Ramp-up | Duration / loops | Think-time | Report view |
| --- | --- | ---: | ---: | --- | --- | --- |
| Load | [`23120046_Load_20261129.jmx`](test-plans/23120046_Load_20261129.jmx) | 50 | 50 s | 350 s incl. ramp-up, loops unlimited | `think_scale` 1 | Summary Report |
| Stress | [`23120046_Stress_20261130.jmx`](test-plans/23120046_Stress_20261130.jmx) | 5 steps × 20 = 100 | 20 s per step | steps start every 80 s (20 s ramp-up + 60 s hold), 400 s in all | `think_scale` 0.02 | Aggregate Report |
| Spike | [`23120046_Spike_20261130.jmx`](test-plans/23120046_Spike_20261130.jmx) | 5 base + 95 burst | 5 s / 0 s | base 270 s; burst 60–90 s | `think_scale` 0.02 | Response Time Graph |
| Soak | [`23120046_Soak_20261130.jmx`](test-plans/23120046_Soak_20261130.jmx) | 20 | 20 s | 900 s (15 min) | `think_scale` 0.02 | Aggregate Graph |

`think_scale` 0.02 is an assumption (stress.md §6 R5): with 100 accounts, real pauses offer only ≈ 29 req/s, far below the capacity, so the load is raised by shorter pauses; at the Load pace, the last Stress step equals ≈ 4 900 users. Each design file holds the parameters with their sources (§1), the review check runs (§4.1) and the table "What the AI got wrong or missed" (§4.2, with the student's decision on every "why" and fix).

### 3.1 Load

Details: [load.md](test-plans/design/load.md) §1–§4. Eight findings in the AI-generated plan:

| # | What the AI got wrong or missed | Why | Fix |
| ---: | --- | --- | --- |
| 1 | A locked account fails in every iteration until the lock expires (180 s in the code), which inflates the error rate | Endpoint characteristic | Count the `03 Login` rows with 403 after every run and report the count |
| 2 | The `LOCKED` / `WRONG PASSWORD` names were hidden in the `.jtl` by the plan-wide "status 200" assertion | Model limitation | JSR223 status check on every step except `03 Login`, which checks 200 / 401 / 403 itself |
| 3 | Nothing detected a forgotten backend restart (duplicate registrations, old locks) | Prompt quality | setUp check "fresh database" (first test account must answer 404), otherwise Stop Test |
| 4 | Ramp-up 60 s, above the 5–15 % of k6 load | Prompt quality | 50 s (JMeter manual: ramp-up = threads), duration 350 s |
| 5 | Think-time ranges without a source | Prompt quality; model limitation | Kept, marked assumption, with the MS p&p method |
| 6 | The reason for 50 users contradicted the design | Model limitation | 50 users stated as an assumption (no usage data) |
| 7 | Run command without the dashboard granularity; `summariser.interval` taken for it | Model limitation | `-Jjmeter.reportgenerator.overall_granularity=5000`; no `-f` (it fails with the empty-file-name listener), folders checked empty instead |
| 8 | Baseline command written twice in two different versions | Model limitation | One command, the same text in the plan and in load.md |

### 3.2 Stress

Details: [stress.md](test-plans/design/stress.md). The parameter review found that the first criteria could not work on this system (2 × `p95_base` = 4 ms, inside the 1 ms rounding; the dashboard percentiles came from the last 20 000 samples only) and added the 100 ms floor, `statistic_window=-1`, a per-step time range in the statistics script and a capacity probe with CPU monitoring (stress.md §6 R1–R5). The plan review found one defect:

| # | What the AI got wrong or missed | Why | Fix |
| ---: | --- | --- | --- |
| 1 | The copied Load plan had *Run Thread Groups consecutively* on: the 5 steps would have run one after another and the load would never have risen above 20 threads | Prompt quality | Set to false (found by the agent while generating); skill rule and rubric criterion added |

### 3.3 Spike

Details: [spike.md](test-plans/design/spike.md). The `.jmx` had no defect; the findings are in how the run is judged:

| # | What the AI got wrong or missed | Why | Fix |
| ---: | --- | --- | --- |
| 1 | Nothing showed that the base alone keeps its level for 270 s, so a "not recovered" could not be put down to the burst | Prompt quality | Base-only control run before the official run: flat at p95 4–5 ms for 270 s |
| 2 | The recovery limit was not compared with the spread of the base's own windows | Prompt quality | Limit = max(2 × `p95_pre`, highest pre-burst window p95) |
| 3 | The Response Time Graph listener was to be checked only after the official run | Model limitation | Checked by the student in the GUI before the run |
| 4 | The steps given for the report view left out *Apply interval* and *Apply filter* | Model limitation | Screenshot retaken with both applied |

### 3.4 Soak

Details: [soak.md](test-plans/design/soak.md). The `.jmx` had no defect; a 5 min load-level probe found:

| # | What the AI got wrong or missed | Why | Fix |
| ---: | --- | --- | --- |
| 1 | The soak load (20 threads) came from the 60 s hold of Stress step 1, too short to show that the level holds only ≈ 100 s | Endpoint characteristic | Kept at 20 threads on purpose: the soak measures how long the level lasts and the level after it |
| 2 | "Maximum stable request rate" would have reported the rate before the drop, which holds only ≈ 100 s | Model limitation | Three results: time to the drop, level before it, sustained level after it |

### 3.5 Account-lockout handling

<!-- Backend restarted before every run; 403 count per run from the .jtl. Full reset steps + evidence/lockout/ only for a run that had 403 logins (workflow.md §5). -->

The code locks an account at the second wrong password for 180 s (the SRS says 3 wrong passwords, 30 s; group issues #90, #91), and a locked account is refused even with the right password ([workflow.md](test-plans/design/workflow.md) §5). W6 never sends a wrong password, so the lockout is prevented (a failed reset ends the iteration), made visible (`LOCKED (403)` as the first failure message in the `.jtl`, checked in every plan review by locking an account beforehand) and reset (the backend re-seeds its database at every start, and it was restarted before every run; the setUp check stops a run on a used database). **Refused logins in the official runs: 0 in Load, Stress, Spike and Soak** (`03 Login` rows with 403, each design file §5), so no reset steps were needed and `evidence/lockout/` stays empty.

## 4. Execution and evidence

Every official run: backend freshly started (re-seeded database), results and report folders checked empty (no `-f`), JMeter in CLI mode beside `htop -p <backend PID>`, the setUp check "fresh database" passed. Load, Stress and Spike were recorded for the Task 1 video; the soak was not recorded (PLAN.md). Command of every run (Load without `statistic_window`, because no label of the Load run exceeds 20 000 samples):

```bash
jmeter -n -t test-plans/<plan>.jmx -l results/<scenario>/<plan>.jtl -e -o reports/<scenario> \
  -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 \
  -Jjmeter.reportgenerator.statistic_window=-1 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"
```

| Scenario | Run (first – last sample, 30/11/2026, +07) | Rows in the `.jtl` | `.jtl` | HTML report | Screenshots (JMeter + `htop`, report view) |
| --- | --- | --- | --- | --- | --- |
| Load | 02:49:10 – 02:55:00 | 4 756 (101 setUp + 4 655 measured) | [results/load/](results/load/) | [reports/load/](reports/load/index.html) | [evidence/load/](evidence/load/): run at 30 threads, Summary Report, baseline report |
| Stress | 17:34:58 – 17:41:38 | 67 351 (101 + 67 250) | [results/stress/](results/stress/) | [reports/stress/](reports/stress/index.html) | [evidence/stress/](evidence/stress/): steps 1, 2, 5, Aggregate Report, dashboard |
| Spike | 19:12:03 – 19:16:33 | 33 137 (101 + 33 036) | [results/spike/](results/spike/) | [reports/spike/](reports/spike/index.html) | [evidence/spike/](evidence/spike/): burst, after the burst, Response Time Graph, dashboard |
| Soak | 19:57:14 – 20:12:14 | 128 655 (101 + 128 554) | [results/soak/](results/soak/) | [reports/soak/](reports/soak/index.html) | [evidence/soak/](evidence/soak/): at the drop, after it, Aggregate Graph, dashboard, `resources.csv` |

Baseline (Load §3): 1 thread, no think-time, 100 iterations, 30/11/2026 01:35:30 – 01:35:33, a dry run (not committed); `p95_base` 2–5.95 ms per label ([load.md](test-plans/design/load.md) §3). Check runs of the plan reviews and of Task 2 are not official runs; the ones the Task 2 review relies on are committed unchanged in [results/checks/](results/checks/). Each HTML report equals `jtl_stats.py --exclude '^00 '` on its `.jtl` (8 rows, 0 differences; each design file §5).

## 5. Results

<!-- Values computed from the raw .jtl logs, per endpoint (label) and in total. -->

Whole run per label, setUp rows excluded, from `python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/<scenario>/<plan>.jtl --exclude '^00 '` ([analysis/stats/](analysis/stats/), the same values as the HTML reports); *Avg latency* = mean of the `Latency` column (time to the first byte). Throughput spans the whole run, including the ramp-up.

| Scenario | Label | Samples | Error % | Avg (ms) | p90 (ms) | p95 (ms) | p99 (ms) | Max (ms) | Avg latency (ms) | Throughput (req/s) | Received (KB/s) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Load | 01 Forgot password | 689 | 0 | 3.4 | 4 | 5 | 7.1 | 16 | 3.39 | 1.97 | 0.67 |
|  | 02 Reset password | 679 | 0 | 3.82 | 5 | 5 | 10 | 15 | 3.81 | 1.96 | 0.59 |
|  | 03 Login | 672 | 0 | 1.47 | 2 | 2 | 3 | 7 | 1.46 | 1.95 | 1.23 |
|  | 04 Search products | 665 | 0 | 1.1 | 2 | 2 | 3 | 11 | 1.09 | 1.95 | 0.88 |
|  | 05 Product detail | 659 | 0 | 1.2 | 2 | 2 | 3 | 5 | 1.19 | 1.96 | 0.88 |
|  | 06 Add to cart | 652 | 0 | 1.3 | 2 | 2 | 3 | 11 | 1.29 | 1.96 | 0.56 |
|  | 07 Checkout | 639 | 0 | 4.49 | 5 | 6 | 9.6 | 34 | 4.47 | 1.95 | 0.6 |
|  | **Total** | 4 655 | 0 | 2.4 | 4 | 5 | 6 | 34 | 2.39 | 13.3 | 5.27 |
| Stress | 01 Forgot password | 9 665 | 0 | 651.7 | 1 426 | 1 497 | 1 764 | 2 420 | 651.70 | 24.23 | 8.28 |
|  | 02 Reset password | 9 665 | 0 | 533.5 | 1 245 | 1 294.7 | 1 492 | 2 327 | 533.50 | 24.17 | 7.27 |
|  | 03 Login | 9 651 | 0 | 190.96 | 589.8 | 741 | 1 129.92 | 1 685 | 190.96 | 24.13 | 15.26 |
|  | 04 Search products | 9 571 | 0 | 45.66 | 67 | 264.8 | 945.28 | 2 155 | 45.65 | 23.94 | 10.82 |
|  | 05 Product detail | 9 567 | 0 | 35.81 | 41 | 119 | 801.32 | 1 962 | 35.81 | 23.94 | 10.79 |
|  | 06 Add to cart | 9 566 | 0 | 14.96 | 24 | 59 | 330.66 | 1 103 | 14.96 | 23.95 | 6.88 |
|  | 07 Checkout | 9 565 | 0 | 433.85 | 1 086 | 1 269 | 1 397 | 1 483 | 433.85 | 24.11 | 7.42 |
|  | **Total** | 67 250 | 0 | 273.17 | 1 004 | 1 243 | 1 487 | 2 420 | 273.16 | 168.07 | 66.57 |
| Spike | 01 Forgot password | 4 792 | 0 | 137.03 | 214 | 249 | 1 611.07 | 2 129 | 137.02 | 17.75 | 6.07 |
|  | 02 Reset password | 4 731 | 0 | 74.3 | 118 | 138 | 1 172.76 | 1 435 | 74.29 | 17.54 | 5.28 |
|  | 03 Login | 4 708 | 0 | 46.13 | 104 | 132 | 370.91 | 1 333 | 46.12 | 17.45 | 11.02 |
|  | 04 Search products | 4 705 | 0 | 30.74 | 91 | 116 | 160.94 | 1 456 | 30.74 | 17.47 | 7.89 |
|  | 05 Product detail | 4 701 | 0 | 28.93 | 86 | 110 | 164.98 | 1 313 | 28.93 | 17.45 | 7.86 |
|  | 06 Add to cart | 4 701 | 0 | 13.54 | 34 | 49 | 118.96 | 825 | 13.54 | 17.45 | 5.01 |
|  | 07 Checkout | 4 698 | 0 | 81.9 | 139.1 | 167.05 | 1 141.06 | 1 422 | 81.89 | 17.45 | 5.36 |
|  | **Total** | 33 036 | 0 | 59.16 | 126 | 180 | 1 128.26 | 2 129 | 59.15 | 122.37 | 48.42 |
| Soak | 01 Forgot password | 18 378 | 0 | 164.35 | 284 | 303 | 340 | 415 | 164.35 | 20.42 | 6.98 |
|  | 02 Reset password | 18 370 | 0 | 98.05 | 177 | 196.45 | 232 | 292 | 98.05 | 20.42 | 6.14 |
|  | 03 Login | 18 366 | 0 | 63.57 | 161 | 187 | 226 | 317 | 63.56 | 20.41 | 12.9 |
|  | 04 Search products | 18 363 | 0 | 30.84 | 123 | 155 | 196 | 278 | 30.83 | 20.41 | 9.22 |
|  | 05 Product detail | 18 360 | 0 | 22.05 | 81 | 127 | 189 | 272 | 22.05 | 20.41 | 9.2 |
|  | 06 Add to cart | 18 359 | 0 | 7.31 | 24 | 44 | 87 | 185 | 7.31 | 20.41 | 5.86 |
|  | 07 Checkout | 18 358 | 0 | 94.88 | 203 | 223 | 255 | 314 | 94.88 | 20.42 | 6.29 |
|  | **Total** | 128 554 | 0 | 68.74 | 202 | 243 | 295 | 415 | 68.73 | 142.83 | 56.56 |

**No failed sample and no refused login in any run** (233 495 measured samples).

**Load** ([load.md](test-plans/design/load.md) §5): every p95 is within 2 × `p95_base` (`01` 5 ≤ 10.0, `07` 6 ≤ 11.9, `03`–`06` 2 ≤ 4.0 ms); 14.27 req/s in the steady state (50–350 s) for an offered 14.28 req/s. **Load passes** (student, 30/11/2026).

**Stress** ([stress.md](test-plans/design/stress.md) §5), per step (errors over the whole step, throughput and p95 on its 60 s hold window; `--from (i − 1) × 80 + 20 --to i × 80`):

| Step | Threads | Offered (req/s) | Measured (req/s) | Errors | p95 Total (ms) | Highest p95 per label (ms) |
| ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 20 | 279 | 266.1 | 0 | 9 | `01` 14 |
| 2 | 40 | 559 | 143.5 | 0 | 581 | `01` 677 |
| 3 | 60 | 838 | 146.5 | 0 | 901 | `01` 1 045 |
| 4 | 80 | 1 118 | 147.0 | 0 | 1 195 | `01` 1 354 |
| 5 | 100 | 1 397 | 145.1 | 0 | 1 499 | `01` 1 765 |

- **Breaking point: not reached** up to 100 threads (0 errors; max 2 420 ms, far below the 30 s timeout). In this closed model the backend slows down instead of failing.
- **Saturation point: step 2 (40 threads)**: the throughput stops at ≈ 146 req/s while p95 grows with the threads.
- **Maximum stable load: step 1 (20 threads, 266 req/s, p95 9 ms)**, but the drop already starts at 75 s, inside its hold window.
- The slow labels are the ones that write to SQLite (`01` UPDATE `server.js:74`, `02` UPDATE `:90`, `07` INSERT `:302`, `03` UPDATE `:48`); during the drop the backend uses less CPU and iowait rises, so the limit is the disk write path of SQLite on one `sqlite3` connection, not the CPU (check run without screen recording, stress.md §5).

**Spike** ([spike.md](test-plans/design/spike.md) §5): pre-burst p95 5.0 ms at 68.8 req/s; during the burst ≈ 740 req/s for 20 s, then the same drop as in Stress (145 req/s, p95 1.5 s); 0 errors during and after the burst. After the burst the base load stays at p95 ≈ 30 ms (6 × the pre-burst level) for the 180 s that remain, so the recovery limit of 10 ms is never met: **Spike fails on recovery, not recovered within 180 s** (student, 30/11/2026). The base-only control run stayed at 4–5 ms for 270 s, so the slower level comes from the burst; a restart clears it. It is still below the 100 ms of NN/g, so a user would not notice it.

**Soak**: see §6. **Soak fails** the stable-window criterion (student, 30/11/2026): 0 errors over 15 min, but no 60 s window after the ramp-up has p95 ≤ 100 ms.

## 6. Endurance threshold

<!-- Endurance test ([SLIDE] p. 19: the expected load over a long period). Soak 10–15 min at sustained load (PLAN.md "Soak / endurance"): max stable RPS, memory ceiling, CPU, when errors / latency start to rise. -->

Soak run, 20 threads, `think_scale` 0.02 (the maximum stable load of Stress), 15 min ([soak.md](test-plans/design/soak.md) §5). Because the run leaves the stable range, the threshold is given as three results (soak.md §2, Review 2). Commands: `jtl_stats.py results/soak/23120046_Soak_20261130.jtl --exclude '^00 '` plus the option in the last column.

| Metric | Value | Source |
| --- | --- | --- |
| Time to the drop | **75 s** after the first measured sample (19:58:29); every full 5 s window after it has p95 Total > 100 ms (182–294 ms) | `--window 5` |
| Max stable throughput (req/s) | **275.2 req/s** with p95 7 ms (per label 2–11 ms), 0 errors – held only **75 s** (20–75 s) | `--from 20 --to 75` |
| Sustained throughput after the drop | **134.0 req/s**, **0 errors** in 110 549 samples, flat to the end (60 s windows 131–138 req/s) | `--from 75 --to 900` |
| p95 at that load (ms) | **249 ms** Total (60 s windows 234–260 ms); per label `01` 306 · `02` 201 · `03` 191 · `04` 161 · `05` 134 · `06` 48 · `07` 227; max 415 ms | `--from 75 --to 900` |
| Memory ceiling of the backend process (MB) | **108.6 MB RSS**; trend **+0.55 MB/min** over windows 2–15 (the cart kept in memory, never cleared, `server.js:292–293`) | `--from 60 --to 900 --resources evidence/soak/resources.csv` |
| CPU of the backend process (%) | **13 %** of one core after the drop (12.6 average, max 22 %); 28 % before it; max 38 % over the run | `--resources evidence/soak/resources.csv` with `--from 75 --to 900` / `--from 20 --to 75` |

- **Endurance threshold on this hardware:** the maximum stable load found by Stress lasts 75 s; after that the backend sustains **≈ 134 req/s with 0 errors at p95 ≈ 0.25 s** for the remaining 13.75 min, close to the ≈ 146 req/s that Stress kept from 40 threads on. The drop comes at the same 75 s as in Stress step 1.
- **Cause, checked in Task 2:** the synchronous SQLite commit path. In a paired 180 s check, the same plan on a copy of the backend with WAL (`journal_mode=WAL`, `synchronous=NORMAL`) kept 258–266 req/s at p95 13–18 ms with no drop, while the unchanged copy dropped at 121 s ([ai_analysis_review.md](analysis/ai_analysis_review.md) §3, O1).
- **Limitations:** a stable level below 20 threads was not measured; the soak lasted 15 min (the brief's range), while soak tests typically last hours (k6 soak); RSS is a lower bound of the memory used, because the swap was almost full (3.94 / 4.00 GiB) and RSS fell to 64.6 MB for 16 s at 20:00:38; JMeter and the backend share the laptop.

## 7. AI analysis and misinterpretation hunt (Task 2)

<!-- From analysis/ai_analysis.md and analysis/ai_analysis_review.md. -->

**How the AI got the data.** A new Claude Code session (`claude-opus-5-5`) was started in a folder outside the repository (`~/hw05-ai-analysis`), so it loaded none of the project's instructions, skills or memory. It received the four raw `.jtl` files and the Soak resource log (byte-identical to the repository files), the four plans, the CSV data, the backend code, the hardware report and a context file with facts only; **not** the HTML reports, the statistics or the testers' readings. The prompt (Vietnamese) asked for per-label statistics with their method, a reading of each run, the bottlenecks, thresholds and optimisations (Prompt090, 21:03–21:18). Its output is saved verbatim in [analysis/ai_analysis.md](analysis/ai_analysis.md) §2, its scripts in [analysis/ai_session/](analysis/ai_session/). The review is in [analysis/ai_analysis_review.md](analysis/ai_analysis_review.md); every correct value there cites a `jtl_stats.py` command on the raw logs or [analysis/review_checks.py](analysis/review_checks.py). All verdicts below were decided by the student on 30/11/2026.

**Result in one line:** the AI computed the raw numbers correctly (samples, errors, mean and max equal the statistics in every row of the four runs; percentiles within 4.8 ms, except where noted), wrote its own Python to do it, but misread nine points, one of them its main causal claim.

### 7.1 Thresholds suggested by the AI

| # | AI threshold | Verdict | Reason (short; full text in the review §1) |
| --- | --- | --- | --- |
| T1 | p95 at the expected load: `01` ≤ 50, `02`/`07` ≤ 35, `03`–`05` ≤ 20, `06` ≤ 5 ms | Too loose; reason not supported | 4–10 × the measured Load p95 (2–6 ms); loosened because of the "~10k commits" claim that §7.2 row 3 disproves |
| T2 | Soak p95 per label ≈ 1.1 × the worst 60 s window | Only a regression baseline | Derived from the run it would judge; accepts p95 ≈ 0.25 s, while the stable window is ≤ 100 ms |
| T3 | 0 % errors in Load / Soak, < 0.1 % in Stress / Spike | Accept | 0 failed samples in all runs |
| T4 | ≥ 14 req/s at 50 users | Accept, says little | 14.27 of 14.28 req/s offered; far below capacity |
| T5 | ≥ 140 req/s at 40–100 threads; plan production ≤ 120 req/s | Accept for this code and machine | Stress steps 2–5: 143.5–147.0 req/s |
| T6 | p95 ≤ 2.0 s, max < 5 s at 100 threads | Only a "no break" guard | Step 5: p95 1 499 ms; 20 × the 100 ms limit |
| T7 | Spike: 0 errors, burst p95 ≤ 250 ms, back to the *post*-burst plateau within 10 s | Accept the error and burst limits; reject the recovery limit | The project compares with the *pre*-burst level; by that criterion the system did not recover (5 → 30 ms) |
| T8 | RSS ≤ 128 MB, retained growth ≤ 0.5 MB/min, CPU p95 ≤ 50 % | Accept RSS and CPU; growth not measurable | RSS max 108.6 MB, CPU max 38 %; RSS moves with swapping |

### 7.2 Misinterpretations (correct value from the `.jtl`)

| # | AI statement | Correct value (from `.jtl`) | Why the AI was wrong |
| --- | --- | --- | --- |
| 1 | Its nearest-rank percentiles "can differ by about 1 ms" from the HTML report; Stress step 5 `06` p99 "401 ms" | 473.24 ms with the dashboard method (`--from 340 --to 400`): 72 ms apart in a sparse tail | Model limitation |
| 2 | "Stress: saturation at the first step" | Step 2 (40 threads): 266.1 → 143.5 → 146.5 → 147.0 → 145.1 req/s; the drop inside step 1 is a change over time at constant threads | Model limitation |
| 3 | The slow state starts "after ≈ 10.4k write requests"; a longer Load run would switch "after ≈ 21 min" | Not a count threshold: the base-only control run made 10 582 write requests without changing state; the probe changed after 14 694 ([results/checks/](results/checks/)) | Data characteristic (count and time confounded in the runs the AI had) |
| 4 | The state change "halves capacity from ≥ 742 to ~150 req/s" | A fall of ≈ 80 % (÷ 4.9) | Model limitation |
| 5 | Soak "throughput falls 42 %" | 275.2 → 134.0 req/s = ≈ 51 %; the 42 % includes the ramp-up | Model limitation |
| 6 | "1,147 of 1,212 `04` samples started with no write in flight" | 807 with none; 1 147 is the AI script's bucket 0–9 | Model limitation |
| 7 | RSS "flat at 101–103 MB until ~20:06", "+3.4 MB retained … matches the carts" | RSS fell 102.6 → 64.6 MB at 20:00:38 for 16 s (swap almost full); retained growth cannot be read from RSS here | Model limitation |
| 8 | "Maximum stable request rate: 133.8 req/s" | Right rate, but at p95 249 ms; no stable window by the project's definition | Prompt quality (no definition of "stable" in the prompt) |
| 9 | Throughputs per window / per label (e.g. burst 598.3 req/s) | Not comparable with the report (576.2 req/s, own span); the method was stated | Prompt quality |

Kinds of misreading looked for (the skill's check table): average vs percentile, label vs total, setUp rows counted, units and fields, users vs samples – not found; time span (rows 5, 9), claimed trend (rows 2, 3, 7) and percentile method (row 1) – found.

### 7.3 Proposed optimizations: feasible or hallucinated

| # | Optimization proposed by the AI | Verdict | Reasoning (backend code / SQLite / Node.js) |
| --- | --- | --- | --- |
| O1 | WAL + `synchronous=NORMAL` + `busy_timeout` (`database.js:14`) | **Feasible, effect confirmed** | No `PRAGMA` in the code; the driver defaults are the rollback journal with `synchronous` FULL. Paired 180 s check on copies of the backend: unchanged copy dropped at 121 s (write labels p95 197–317 ms), WAL copy no drop, p95 14–19 ms, disk writes 7.0 → 1.1 MB/s ([results/checks/](results/checks/) `o1_*`) |
| O2 | Skip the no-op `UPDATE` on a successful login (`server.js:47–50`) | Feasible; gain not measured | The `UPDATE` runs on every login and takes a turn on the single connection; the condition keeps the behaviour |
| O3 | `forgot-password` as one `UPDATE … WHERE email` (`server.js:70–84`) | Feasible, with a behaviour change | Saves one turn on the connection; `email` is not unique, so all duplicate rows would get the code |
| O4 | A read-only connection for the reads, only with WAL; no pool, no clustering | Feasible with O1; one reason wrong | WAL readers do not wait for the writer; a pool adds no write capacity. Wrong detail: the driver sets `busy_timeout` 1 000 ms by default |
| O5 | Clear the cart after checkout (`server.js:306`) | Feasible; not a fix for a slow label | `userCarts` only grows (`server.js:14`, `:293`); `06` is the fastest label |
| O6 | Index `users(email)` | Not applicable to the measured problem | 102 rows; reads take 1–2 ms when not queued |
| O7 | Parameterize the search (`server.js:144`) | Not applicable as a performance change (a security fix) | SQL built by concatenation; 5 products, `04` p50 1 ms |
| R1–R3 | Rejected by the AI: larger thread pool, caching, Node clustering | Rejections correct | One connection runs one statement at a time; reads are slow only behind writes; clustering adds writers and would also split the in-memory carts |

No proposal is hallucinated: the AI itself judged the two classic traps of the brief (a connection pool for a single-file database, an index as the fix) correctly.

## 8. Continuous performance-testing proposal (Task 3)

<!-- Watch the SUT's commits → decide whether to run → run → compare p95 with the baseline → flag regressions. Flow chart (Mermaid) + trade-offs (cost, false alarms). -->

The model reuses what this homework built: the four reviewed plans (one workflow, different load profiles), the statistics script `jtl_stats.py` (same percentiles and throughput as the JMeter dashboard) and the two Agent Skills. Every number below that no measurement or source gives is marked **(assumption)**; the measurements quoted come from the design files (`test-plans/design/*.md` §5) and the Task 2 review (`analysis/ai_analysis_review.md`).

```mermaid
flowchart TD
    A(["SUT commit: pull request, merge to main, or nightly schedule"]) --> B{"Which paths changed?<br/>Label perf: full / perf: skip?"}
    B -->|"frontend, docs only, or perf: skip approved"| S(["Skip: check reported as not needed"])
    B -->|"backend code, backend package files,<br/>test plans or data, or perf: full"| C{"Trigger"}
    C -->|"pull request"| T1["PR tier: Load plan 350 s<br/>+ write-path probe: Soak plan 180 s"]
    C -->|"merge to main"| T2["Main tier: Load, Stress, Spike, Soak 15 min"]
    C -->|"nightly"| T3["A/A: PR tier twice on the same commit"]
    T1 --> P["Paired run on the dedicated runner:<br/>baseline commit, then candidate,<br/>fresh backend before each"]
    T2 --> P
    T3 --> N["Record run-to-run noise<br/>to set the tolerance"]
    P --> F{"Fresh-database check passed<br/>and plan finished?"}
    F -->|"no"| E(["Environment fault: rerun, not a regression"])
    F -->|"yes"| M["jtl_stats.py on both .jtl files:<br/>errors, p95 per label,<br/>time to the drop, sustained level"]
    M --> R{"Errors > 0, or p95 above<br/>max 1.5 × base, base + 5 ms,<br/>or earlier drop / lower sustained level?"}
    R -->|"no"| O(["Pass: post the comparison table on the PR"])
    R -->|"yes"| Q["Rerun the pair once"]
    Q --> R2{"Flag repeats?"}
    R2 -->|"no"| U(["Pass, marked not confirmed"])
    R2 -->|"yes"| X(["Fail: PR comment with tables, reports, .jtl;<br/>on main: issue kind: performance"])
    X --> AI["Optional: skill analyzing-performance-results<br/>drafts the explanation from the raw .jtl;<br/>a human reviews it"]
    M --> I{"Much faster than baseline?"}
    I -->|"yes"| H(["A human accepts or rejects the new baseline"])
```

### 8.1 What it watches and when it runs

The pipeline watches the SUT repository (upstream `ttbhanh/eshop-sut`): every pull request, every merge to the main branch, and a nightly schedule. A pull request is classified by the paths it changes:

| Change | Decision | Why |
| --- | --- | --- |
| `backend/server.js`, `backend/database.js` (handlers, SQL, schema, `PRAGMA`) | **Run the PR tier** | All seven requests of the workflow share one SQLite connection (`database.js:5`): a change in one handler can slow every label (reads wait behind writes: `ai_analysis_review.md` §2 row 6), so the whole workflow runs, not only the touched endpoint |
| `backend/package.json`, `backend/package-lock.json` | **Run the PR tier** | The driver sets SQLite defaults (`sqlite3` 6.0.1: rollback journal, `synchronous` FULL, `busy_timeout` 1 000 ms, `ai_analysis_review.md` §3), so a version bump can change the write path without touching the code |
| The test assets: `test-plans/**`, `data/**` | **Run the PR tier** on the old and the new plan | A changed plan must not hide a regression; the plan review checks of the skill performance-testing run first |
| `frontend-web/**`, `frontend-admin/**`, `frontend-mobile/**`, `*.md`, images | **Skip** | The load test calls the backend API only |
| Label `perf: full` / `perf: skip` on the PR | Force the full tier / skip (skip needs a reviewer's approval) | A human can override the path rules both ways |

### 8.2 Test tiers

| Tier | When | Runs | Time | Catches |
| --- | --- | --- | --- | --- |
| PR | a PR that changes the backend or the test assets | Load plan as reviewed (50 threads, `think_scale` 1, 350 s) + a **write-path probe**: the Soak plan for 180 s (20 threads, `think_scale` 0.02) | ≈ 10 min per commit, ×2 for the paired baseline (§8.3) | Slower requests at the expected load (Load p95 2–6 ms per label); a change on the commit path (the probe reproduced the slowdown at 121 s and showed the effect of WAL, `ai_analysis_review.md` §3) |
| Main | every merge to the main branch | the four plans (Load, Stress, Spike, Soak 15 min) | ≈ 33 min, ×2 | Saturation point, breaking point, recovery, endurance (time to the drop, sustained level, RSS trend +0.56 MB/min after the drop, `soak.md` §5) |
| Nightly | once a day on the main branch | the PR tier twice on the **same** commit (A/A) | ≈ 20 min | The run-to-run noise of the runner, which sets the tolerance of §8.3 |

The probe lasts 180 s because the slow state began 75–121 s after the start in every high-rate run (Stress 76 s, Soak 75–76 s, the Soak load-level probe 103 s, the unchanged copy of the WAL check 121 s); a 60 s run would not see it (the Stress step 1 hold window passed for that reason, `stress.md` §5).

### 8.3 Baseline and regression rule

- **Paired runs on one dedicated runner.** For each candidate commit the runner also runs the baseline commit (the PR's merge base) right before it, each on a freshly started backend (the backend re-seeds its database at start, so both start from the same data). Absolute values are not comparable across time on one machine: the same plan gave p95 7 ms at 19:57 and 39–52 ms at 22:08 on the same laptop before its drop (`ai_analysis_review.md` §3). JMeter and the backend should run on two machines; on one, the paired order cancels most of the shared-machine effect.
- **Numbers from the script, not from an AI.** `jtl_stats.py --exclude '^00 '` on each `.jtl`: per-label p95, errors, and for the probe the 5 s windows (time to the drop) and the sustained level after it (`--from` / `--to`).
- **Flag a regression** when, on the candidate:
  1. any sample fails (the AI's threshold T3, accepted in `ai_analysis_review.md` §1: 0 % errors at Load and Soak), or the fresh-database check stops the run (then it is an environment fault, not a regression);
  2. a label's p95 is above **max(1.5 × baseline p95, baseline p95 + 5 ms)** **(assumption)**; the absolute term is needed because the Load p95 is 2–6 ms and the samples have 1 ms resolution, so a pure ratio would flag 2 → 3 ms; the factor is replaced by the A/A noise of §8.2 once a month of nightly runs exists;
  3. in the probe, the drop appears on the candidate but not on the baseline, or starts more than 30 s earlier, or the sustained level is more than 10 % lower **(assumption)**;
  4. in the main tier, the Soak RSS trend is more than double the baseline's, or the Stress saturation step moves down **(assumption)**.
- **Confirm before failing.** A flagged label is rerun once (paired again); only a flag that repeats fails the check. A one-off result is reported as "not confirmed".
- **Improvements are flagged too.** A p95 far below the baseline (for example WAL: write labels 197–317 → 14–19 ms, `ai_analysis_review.md` §3) asks a human to accept the new baseline; the baseline never moves by itself.

### 8.4 Report and follow-up

- The check posts on the PR: the per-label table of baseline and candidate with the difference, the probe's time to the drop and sustained level, and the HTML reports and `.jtl` files as build artifacts.
- A confirmed regression on the main branch opens an issue in the project's tracker (here: the template and labels of the group README §7.4, `kind: performance`) with the plan, the commit pair and the `.jtl` rows.
- **AI in the loop, behind the numbers.** The skill analyzing-performance-results can draft the explanation of a flagged run from the raw `.jtl` and the diff, but the pass / fail decision comes from the script; the AI's text is a comment that a human reviews. Task 2 is the reason: the AI computed the raw statistics correctly but misread nine points, among them its main causal claim (`ai_analysis_review.md` §2).

### 8.5 Trade-offs

| Concern | In this model | Cost of the choice |
| --- | --- | --- |
| **Runner cost** | ≈ 20 min per backend PR (10 min × 2 for the pair), ≈ 66 min per merge, ≈ 20 min nightly **(computed from §8.2)**, on one dedicated machine | A queue when several PRs arrive at once; the path rules and the `perf: skip` label keep the frontend and docs PRs out of it |
| **False alarms** | Paired runs, an absolute floor of 5 ms, an A/A run to measure noise, one confirmation rerun | Each confirmation adds ≈ 20 min; a tolerance too wide misses small regressions; the tolerance is set from data only after a month of nightly runs |
| **Missed regressions** | The PR tier is short: memory growth (RSS +0.56 MB/min after the drop in the Soak) and the 15 min endurance show only in the main tier, after the merge | A slow leak reaches the main branch before it is seen; the main tier catches it one merge later |
| **Wrong trigger** | Path rules can miss a change that matters outside `backend/` (an OS or Node.js update on the runner) | The nightly A/A run on an unchanged commit shows such drift: if the same commit gets slower, the cause is the environment |
| **Closed-model blind spot** | All plans are closed models (fixed threads): when the backend slows, they send less, so a regression shows as higher latency and lower throughput, not as errors (no break point up to 100 threads, `stress.md` §5) | The rule compares p95 and the sustained rate, not only errors; an open-model probe (arrival rate) would be a later addition |
| **Security** | A self-hosted runner executes the PR's code | Only PRs from trusted branches run automatically; PRs from forks wait for a maintainer's label |

### 8.6 Assumptions and limitations of the proposal

Decided by the student on 30/11/2026 ("tôi đồng ý với các đề xuất của bạn"): the values below are kept as **assumptions** (no source gives them) and are listed here as limitations.

| Assumption | Value | Why this value | How it would be replaced |
| --- | --- | --- | --- |
| p95 regression limit per label | max(1.5 × baseline p95, baseline p95 + 5 ms) | The absolute term: the Load p95 is 2–6 ms and the samples have 1 ms resolution, so a ratio alone would flag 2 → 3 ms | The factor by the run-to-run noise measured by the nightly A/A runs (after about a month) |
| Probe: earlier drop / lower sustained level | > 30 s earlier, > 10 % lower | The drop time varied from 75 to 121 s between runs of the same load | The spread of the drop time in the A/A runs |
| Soak memory | RSS trend > 2 × the baseline's | RSS on this machine also moves with swapping (`ai_analysis_review.md` §2 row 7) | A heap measure from the process (e.g. `process.memoryUsage()`) instead of RSS |
| Confirmation | one paired rerun | Cost: each rerun adds ≈ 20 min | The false-alarm rate seen in practice |

Other limitations: the model is a proposal, not an implemented pipeline (no CI workflow file is part of this submission, student 30/11/2026); its tiers were sized from runs on one laptop where JMeter and the backend share the machine; the flow chart was not rendered locally (no Mermaid renderer on the machine) and is checked on GitHub.

## 9. Bugs and performance issues

<!-- Summary of bugs/BUG_REPORT.md. -->

Details: [bugs/BUG_REPORT.md](bugs/BUG_REPORT.md); tracker: the group repository (rules in CLAUDE.md "Bug reports", group README §7.4). Filed on 30/11/2026 (student's decision): the first row as a new performance issue **[#119](https://github.com/angquoc/software-testing-2026-HW02-group/issues/119)** (`severity: low`, `kind: performance`, `hw: HW05`, scenarios stress / spike / soak), the second as a [HW05 comment](https://github.com/angquoc/software-testing-2026-HW02-group/issues/14#issuecomment-7284794199) on the existing issue #14. Candidates found by the runs:

| Candidate | Evidence | Note |
| --- | --- | --- |
| The write path of SQLite slows the whole API after ≈ 75–121 s of sustained writes (throughput ≈ 275 → 134–146 req/s, p95 ≈ 7 ms → 0.25–1.5 s) | Stress, Spike and Soak runs (§5–§6); WAL check (§7.3 O1) | Performance issue (`kind: performance`); one connection, rollback journal, `synchronous` FULL |
| The cart kept in server memory is never cleared after checkout (RSS +0.55 MB/min in the Soak) | Soak resources (§6), `server.js:292–293` | Already reported in HW04 (BUG-13) / group issue #14: comment on the existing issue with the HW05 evidence (CLAUDE.md) |
| The search builds SQL by concatenation (a `'` returns 500) | `server.js:144`; Load plan review (load.md §4.1) | Functional / security, not performance: not reported in HW05 unless no group issue exists yet |

## 10. Demo videos and Agent Skills

| Video | Link | Length | Content |
| --- | --- | --- | --- |
| Task 1 demo (JMeter + resource monitor, own Vietnamese narration) | https://youtu.be/XS2KQJ63i1o | 27:36 | The three official runs (Load, Stress, Spike) in one video, a title card before each: JMeter CLI with the 5 s console summary beside `htop -p <backend PID>`, the workflow explained in the voice-over, Vietnamese subtitles for each step |
| Agent Skill demo (Vietnamese subtitles, no voice) | https://youtu.be/q6rgMV8Yvl0 | 20:34 | The skills used end to end on the read-heavy group of W6 (search + product detail): Load, Stress and Spike plans generated, the Load plan run and its `.jtl` analysed (PLAN.md "Video skill") |

**Agent Skill demo – limitations.** The demo's runs are not part of Task 1 and their numbers are not Task 1 results.

- **Mix of products (assumption).** The keyword file `data/skill-demo/search.csv` gives each of the 5 seeded products the same share of the searches (3 rows of 15), and the keyword `Pro` (3 products in the answer) is a fifth of them. EShop has no usage data that would give the real mix (ISTQB CT-PT §4.2.3), so the results hold for this equal mix only (`test-plans/skill-demo/design/data.md` §3; student, 01/12/2026).
- **No screenshot of the official demo Load run (student, 01/12/2026).** The skill asks for the tool and the resource monitor in one screenshot; instead, the backend's CPU and RSS were logged every second (`evidence/skill-demo/resources.csv`, 347 rows inside the run, `test-plans/skill-demo/design/load.md` §5).

**Task 1 demo – how it was edited.** Cut from the student's screen recordings of the three official runs (30/11/2026 02:48, 17:32, 19:10): switches to the editor, the file manager, the screenshot tool, idle terminal time and mistyped or repeated commands were removed; the runs play at normal speed; typing is slowed to 0.75×; the Wi-Fi name in the quick-settings panel is masked (Load, ≈ 6:06). Where the narration is longer than its scene, the last frame of that scene is held (title cards and identity checks mostly, 4:07 in total). Every number in the subtitles is read from the screen.

**Task 1 demo – timeline.**

| Time | Scene |
| --- | --- |
| 0:00 | **1. Load** – introduction |
| 0:24 | Identity check (`whoami`, `hostname` = hg, `date`), backend restarted (fresh database) |
| 1:12 | Backend PID → `htop` on the backend process; results and report folders empty |
| 2:02 | Official Load run, JMeter CLI (`23120046_Load_20261129.jmx`) |
| 2:15 | Ramp-up to 50 users; the W6 workflow, the three endpoint groups and the CSV data explained |
| 3:46 | Steady load: 13–14 req/s, 0 errors, backend CPU low in `htop` |
| 7:44 | End: 4 756 samples, 0 errors · 7:54 refused logins (403) = 0 |
| 8:14 | HTML report · 8:42 Summary Report (Load report view) |
| 9:35 | **2. Stress** – introduction |
| 10:12 | Identity check, backend restarted, PID, `htop`, empty folders |
| 12:09 | Official Stress run (`23120046_Stress_20261130.jmx`): 5 steps of 20 users |
| 12:45 | Step 1, 20 users · 13:32 step 2, 40 users (saturation) · 14:52 step 3 · 16:12 step 4 · 17:32 step 5, 100 users |
| 18:52 | End: 67 351 samples, 0 errors · 18:58 refused logins (403) = 0; Aggregate Report: screenshot in `evidence/stress/` |
| 19:38 | **3. Spike** – introduction |
| 20:10 | Identity check, backend restarted, PID, `htop`, empty folders |
| 21:07 | Official Spike run (`23120046_Spike_20261130.jmx`): 5 base users |
| 22:10 | Burst: 95 more users for 30 s · 22:46 after the burst: 5 users, slower than before |
| 25:39 | End: 33 137 samples, 0 errors · 25:45 refused logins (403) = 0 |
| 26:03 | Response Time Graph (Spike report view) · 26:42 HTML report and conclusion (to 27:36) |

**Agent Skill demo – how it was edited.** Cut from the student's two screen recordings of the skill session (01/12/2026 03:04 and 03:22, 1 h 38 min in all) to 20:34: waiting for the agent and the 350 s background run were removed (≈ 40 min of unchanged screen; the official run is replaced by the card "… 350 s sau …"); the stretches where the agent runs commands play 2–20× faster, while its answers, the result tables, every Gate and the student's decisions play at normal speed. Full screen, no zoom; one Vietnamese subtitle per step, numbers read from the screen; 12 cards name the skill steps. The Wi-Fi / Bluetooth menu and the recorder's menu were cut.

**Agent Skill demo – timeline.**

| Time | Scene |
| --- | --- |
| 0:00 | Introduction: identity check (`whoami`, `hostname` = hg, `date`), the `skills/` folder, the performance-testing `SKILL.md` (steps, the section for groups with no login and no writes), the answer format (result, self-review, Gate, student's decision), `CLAUDE.md` with the HW05 values |
| 1:13 | **1. Workflow** – prompt to use performance-testing on the read-heavy group; the agent reads the code (no token, SELECT only → the account sections are N/A) · 2:13 answer, self-review, Gate · 2:54 decisions for the student |
| 3:06 | **2. Test data** – `search.csv` built and each row checked on a fresh backend: 15 keywords → expected product id, 3 invalid inputs kept for the review · 4:35 equal product mix recorded as an assumption |
| 4:46 | **3. Parameters (Load)** – processing time and response size measured; every parameter with its source (JMeter, k6, ISTQB, MS p&p) or marked as an assumption · 6:41 Gate blocked until the p95 criterion is fixed |
| 6:52 | **4. Generate the plan** – `.jmx` filled with the approved values, XML checked, the plan committed as generated |
| 8:01 | **5. Review the plan** – smoke (30 samples, 0 errors), think-time, invalid data (assertions fail where expected), the exact official command · 10:18 check table · 10:45 the AI's 2 mistakes: the Product detail assertion, no step creating the report folder |
| 11:07 | **6. Plan fixes + baseline** – both fixes re-checked; baseline 1 thread × 100 loops: p95_base 3.00 / 2.95 ms → Load thresholds 8.00 / 7.95 ms · 11:52 the plan opened in the JMeter GUI, Summary Report with the baseline `.jtl` (2 labels, 0 % errors) |
| 12:22 | **7. Official Load run** – fresh backend, CPU / RAM logged every second, 350 s run (card "… 350 s sau …") · 12:57 3 669 samples, 10.5 req/s, 0 errors · 13:29 errors pass, p95 10 / 9 ms > 8.00 / 7.95 ms fails · 13:37 HTML report |
| 14:01 | **8. Stress and Spike** – backend capacity measured at 1–64 threads (≈ 2 600 req/s); Stress plan: 5 steps × 20 threads (34 %–168 % of capacity), same-workflow check and smoke (6 265 samples, 0 errors) · 16:03 Spike plan: 5 base + 95 burst threads for 30 s, smoke 2 659 samples, 0 errors |
| 17:00 | **9. Statistics** – analyzing-performance-results loaded; `jtl_stats.py` p90 / p95 / p99, errors, throughput per label; p95 above the thresholds |
| 17:45 | **10. AI analysis** – the AI works in a separate session on an input folder with only the `.jtl`, `resources.csv` and `CONTEXT.md`; output saved verbatim with its sha256 |
| 18:31 | **11. Misreading hunt** – every AI number recomputed from the raw files: 5 misreadings or over-reaches (e.g. the `bytes` column includes the headers; the proposed p95 ≤ 50 ms is ≈ 17 × p95_base, too loose) |
| 19:47 | **12. Wrap-up** – the student's decisions recorded; 49 commits, one per step (`git log`); the HTML report of the Load run (to 20:34) |

Agent Skills ([skills/README.md](skills/README.md)); they hold no HW05 values (those are in [CLAUDE.md](CLAUDE.md)), so they can be reused on other endpoints:

| Skill | Purpose |
| --- | --- |
| [performance-testing](skills/performance-testing/SKILL.md) | One workflow, CSV data, sourced parameters, a generated JMeter plan, the plan review by check runs, baseline, official CLI run; a new scenario from a reviewed plan |
| [analyzing-performance-results](skills/analyzing-performance-results/SKILL.md) | Statistics from the raw `.jtl` with the dashboard's method (`scripts/jtl_stats.py`), the AI analysis, the misreading hunt and the optimisation check |
| [recording-test-demo-videos](skills/recording-test-demo-videos/SKILL.md) | Shot list, recording setup and final check of the demo videos (reused) |
| [git-commit-conventions](skills/git-commit-conventions/SKILL.md) | One commit per step, message format (reused) |

## 11. AI Critique

See [AI_Critique.md](AI_Critique.md).

## 12. Appendix – AI Audit Report

See [AI-02_AI_Audit_Report.md](AI-02_AI_Audit_Report.md), [AI-03_AI_Disclosure_Form.md](AI-03_AI_Disclosure_Form.md), [AI-05_AI_Privacy_Checklist.md](AI-05_AI_Privacy_Checklist.md) and [prompt_log.md](prompt_log.md).

**Submission contents**

| Item | Content |
| --- | --- |
| [README.md](README.md) | Summary, self-assessment, links |
| [HW05_Report.md](HW05_Report.md) · [pdf/](pdf/) | This report and its PDF copy |
| [test-plans/](test-plans/) | The four plans `23120046_{Load,Stress,Spike,Soak}_<date>.jmx`; [design/](test-plans/design/): workflow, one design and review file per scenario, sources |
| [data/](data/) | CSV test data (invented accounts, products, orders) |
| [results/](results/) | Raw `.jtl` of every official run; [results/checks/](results/checks/): the check-run logs the Task 2 review uses |
| [reports/](reports/) | JMeter HTML dashboard of every official run |
| [evidence/](evidence/) | Hardware report, JMeter + `htop` screenshots and report views of every run, the Soak resource log |
| [analysis/](analysis/) | Task 2: statistics, the AI analysis (verbatim), its session files, the review and its check script |
| [bugs/](bugs/) | Bug report |
| [scripts/](scripts/) | `monitor-backend.sh` (resource log), `make-users-csv.py` (test accounts) |
| [skills/](skills/) | The Agent Skills (§10) |
| [AI-02](AI-02_AI_Audit_Report.md) · [AI-03](AI-03_AI_Disclosure_Form.md) · [AI-05](AI-05_AI_Privacy_Checklist.md) · [prompt_log.md](prompt_log.md) · [AI_Critique.md](AI_Critique.md) | AI-use forms, the prompt log and the AI critique |
| git log | `git log` of this repository (one commit per step) |
