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
| 5 | Think-time ranges without a source | Prompt quality | Kept, marked assumption, with the MS p&p method |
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

| Scenario | Run (start – end, ISO) | Command | `.jtl` | HTML report | Screenshot (JMeter + htop) |
| --- | --- | --- | --- | --- | --- |
| Load | | | `results/load/` | `reports/load/` | `evidence/load/` |
| Stress | | | `results/stress/` | `reports/stress/` | `evidence/stress/` |
| Spike | | | `results/spike/` | `reports/spike/` | `evidence/spike/` |
| Soak | | | `results/soak/` | `reports/soak/` | `evidence/soak/` |

## 5. Results

<!-- Values computed from the raw .jtl logs, per endpoint (label) and in total. -->

| Scenario | Label | Samples | Error % | Avg (ms) | p90 (ms) | p95 (ms) | p99 (ms) | Max (ms) | Avg latency (ms) | Throughput (req/s) | Received (KB/s) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |

## 6. Endurance threshold

<!-- Endurance test ([SLIDE] p. 19: the expected load over a long period). Soak 10–15 min at sustained load (PLAN.md "Soak / endurance"): max stable RPS, memory ceiling, CPU, when errors / latency start to rise. -->

| Metric | Value | Source |
| --- | --- | --- |
| Max stable throughput (req/s) | | |
| p95 at that load (ms) | | |
| Memory ceiling of the backend process (MB) | | |
| CPU of the backend process (%) | | |

## 7. AI analysis and misinterpretation hunt (Task 2)

<!-- From analysis/ai_analysis.md and analysis/ai_analysis_review.md. -->

### 7.1 Thresholds suggested by the AI

### 7.2 Misinterpretations (correct value from the `.jtl`)

| # | AI statement | Correct value (from `.jtl`) | Why the AI was wrong |
| --- | --- | --- | --- |

### 7.3 Proposed optimizations: feasible or hallucinated

| # | Optimization proposed by the AI | Verdict | Reasoning (backend code / SQLite / Node.js) |
| --- | --- | --- | --- |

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

## 10. Demo videos and Agent Skills

| Video | Link | Length | Content |
| --- | --- | --- | --- |
| Task 1 demo (JMeter + resource monitor, own Vietnamese narration) | | | |
| Agent Skill demo | | | |

## 11. AI Critique

See [AI_Critique.md](AI_Critique.md).

## 12. Appendix – AI Audit Report

See [AI-02_AI_Audit_Report.md](AI-02_AI_Audit_Report.md), [AI-03_AI_Disclosure_Form.md](AI-03_AI_Disclosure_Form.md), [AI-05_AI_Privacy_Checklist.md](AI-05_AI_Privacy_Checklist.md) and [prompt_log.md](prompt_log.md).
