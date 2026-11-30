# Stress test – design and review

<!-- Stress testing ([SLIDE] p. 20): extreme workloads, to find the breaking point. Test plan: test-plans/23120046_Stress_20261130.jmx (generated from the reviewed Load plan, 30/11/2026). Method: workflow.md (§4 design principles, §5 account lockout, §6 how the results are judged: saturation point, breaking point, maximum stable load). Every number here is justified with a short name from sources.md, with the SUT code, with a measurement, or is marked "assumption"; a design file is never the source of a number. -->

**How to read the tables.** *AI proposal* = the value proposed in the step "Stress parameters" (agent, 30/11/2026), before the plan is generated. *Final value* = the student's decision (30/11/2026: "tôi đồng ý với các đề xuất của bạn", after the parameter review; the decisions are listed in §6). A value without an external source is marked **(assumption)** and is listed in the report's limitations. The plan starts from the reviewed Load plan: the samplers, extractors, assertions and timers stay identical; only the thread groups, `think_scale`, the durations and the listener change (workflow.md §4 "One workflow, three load profiles").

## 1. Parameters

### 1.0 Capacity probe (measurement behind the load levels)

Purpose: the Load run used ≈ 14 req/s with CPU 1.3 % (load.md §5), so it says nothing about where the backend stops keeping up. The probe measures that ceiling, so that the stress steps are placed around a measured value instead of a guess.

Run by the agent on 30/11/2026, 08:54–08:56 (+07): a scratch copy of the reviewed Load plan (data paths made absolute), `-Jthreads=N -Jrampup=0 -Jthink_scale=0 -Jduration=20`, freshly started backend before each run, statistics by `skills/analyzing-performance-results/scripts/jtl_stats.py --exclude '^00 '`. Dry runs, not committed (scratchpad).

| Threads (no think-time) | Samples | Errors | Throughput (req/s) | Avg (ms) | p95 (ms) | p99 (ms) | Max (ms) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 10 456 | 0 | 523.0 | 1.6 | 3 | 4 | 38 |
| 4 | 16 935 | 0 | 846.5 | 4.4 | 9 | 12 | 55 |
| 16 | 17 200 | 0 | 859.0 | 18.2 | 36 | 45 | 92 |
| 64 | 13 349 | 0 | 646.9 | 97.6 | 243 | 618 | 951 |

Second probe with the resource monitor (parameter review, decision R4), 30/11/2026 09:48:31–09:48:56 (+07): 16 threads, same settings, freshly started backend, `scripts/monitor-backend.sh` on the backend and `pidstat -u` on the JMeter `java` process (12 cores):

| Threads | Samples | Errors | Throughput (req/s) | p95 (ms) | Throughput per 5 s window (req/s) | Backend CPU (%) | JMeter CPU (%) |
| ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| 16 | 16 290 | 0 | 813.5 | 34 | 669 · 811 · 857 · 921 | 87–104 in the first 10 s, then 76–83 (one core = 100 %) | 85–370 while JMeter warms up, then 22–32 |

Reading (proposed):

- **The limit is in the backend, not in the load generator:** the `node` process uses about one core (76–104 %), the JavaScript ceiling of a Node.js process ([NODE]), while JMeter falls to 22–32 % of one core of the 12 after its warm-up. Part of the waiting can also be the single SQLite connection, which runs the queries one after another (`database.js`); the probe does not separate the two.
- **20 s is short:** the throughput still rises from window to window (669 → 921 req/s, warm-up of both processes), so the capacity is a range, **≈ 810–920 req/s**, not one value.
- **Capacity ≈ 850 req/s** on this machine: from 4 to 16 threads the throughput stays flat while the response time grows 4× (Little's law: 16 / 0.0182 s ≈ 880 req/s, consistent).
- **Above it the throughput falls** (647 req/s at 64 threads) and p99 reaches 618 ms. JMeter runs on the same machine, so part of the drop may be the load generator (limitation, CLAUDE.md).
- **No errors up to 64 threads.** With one fixed account per thread the model is closed: a thread waits for its answer before it sends the next request, so an overloaded backend gives slower answers, not errors, until a request passes the 30 s response timeout. The breaking point may therefore **not be reached** with 100 threads (see decision 2).

### 1.1 Load profile

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| How the load is raised | **5 steps of threads**, each step a core Thread Group that starts later and runs until the end of the test (a staircase) | 5 staircase steps, core Thread Groups (decision 1) | ISTQB CT-PT §4.2.4: "steps (add 100 virtual users every five minutes)" is a load profile; k6 stress: "Only run stress tests after running average-load tests" (Load is done). Lowering `think_scale` step by step inside one run is not possible: it is a Test Plan *User Defined Variable*, computed once at the start of the test. JMeter 5.6.3 has no stepping thread group without plugins (none installed, CLAUDE.md). Options in decision 1 |
| Threads per step | 20 | 20 (assumption) | **Assumption.** Chosen with `think_scale` so that the steps cross the measured capacity (§1.0): see "Offered load" |
| Number of steps | 5 | 5 (assumption) | **Assumption.** 5 steps give 2 below, 1 at and 2 above the capacity |
| Maximum threads | 100 | 100 (decision 2) | **SUT code + data:** one account per thread (`server.js` l. 74 keeps one reset code per account), `data/users.csv` has 100 rows, and `__CSVRead` starts again at the first row after the last one, so a 101st thread would share account 1 |
| Test accounts | 100 (unchanged) | 100 | Same as above; more threads need more rows in `users.csv` and in the setUp registration (decision 2) |
| `think_scale` (multiplier) | **0.02** (mean think-time 0.49 s per iteration instead of 24.5 s) | **0.02 (assumption)** (decision R5) | **Computed** with ISTQB CT-PT §4.2.5 ("System throughput = [number of virtual users] / ([processing time] + [think time])") so that the steps bracket the measured capacity (§1.0). k6 stress: load "higher than what the system experiences on average", "there's no fixed percentage". The value itself is an **assumption**: 0.01 or 0.05 would shift the same steps. Pauses of 20–160 ms are not a real user's pace: with 100 accounts the load is raised by shorter pauses instead of more users; at the Load pace (0.29 req/s per user) step 5 equals ≈ 4 900 users. The report states this (decision R5) |
| Ramp-up of each step | 20 s | 20 s | JMeter manual §3.1: "Start with Ramp-up = number of threads" → 20 threads, 20 s |
| Hold of each step | 60 s | 60 s (assumption) (decision 3) | **Assumption.** At step 1, 60 s give ≈ 2 400 samples per label (279 req/s × 60 s / 7), enough for p95 and p99. The k6 load rule (steady state ≥ 5 × ramp-up) would give 100 s per step and a 600 s run (decision 3) |
| Step length | 80 s (20 s ramp-up + 60 s hold) | 80 s | Computed |
| Start delay of step i (i = 1 … 5) | (i − 1) × 80 s: 0, 80, 160, 240, 320 s | 0, 80, 160, 240, 320 s | Computed |
| Duration of step i (`ThreadGroup.duration`, includes its ramp-up) | 400 − (i − 1) × 80 s: 400, 320, 240, 160, 80 s | 400, 320, 240, 160, 80 s | Computed: every step ends at 400 s, the end of the test |
| Total duration | 400 s (6 min 40 s) | 400 s | Computed: 5 × 80 s |
| Ramp-down | none: all steps stop together at 400 s | none (assumption) | **Assumption.** k6 stress ends with a ramp-down; the return to normal after a burst is what the Spike scenario measures (workflow.md §6), so it is not repeated here |
| Loops | unlimited until the duration ends | unlimited | Follows from time-based steps |
| Offered load per step (computed, not chosen) | 279 · 559 · 838 · 1 118 · 1 397 req/s (= 33 · 66 · 99 · 132 · 164 % of the measured capacity) | – | ISTQB CT-PT §4.2.5; Little's law. Per thread: 7 requests / (0.49 s think + 0.011 s processing) ≈ 14.0 req/s; processing = 7 × 1.6 ms (probe, 1 thread). At the Load pace (0.29 req/s per user) step 5 equals ≈ 4 900 users |

### 1.2 Think-time and pacing

| Pause before | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| 02–07 (all steps) | the Load ranges (3–6, 1–3, 2–4, 3–6, 3–6, 4–8 s) × `think_scale` 0.02 → 60–120, 20–60, 40–80, 60–120, 60–120, 80–160 ms | as proposed (assumption) | The Load ranges are an **assumption** (load.md §1.2); the plan keeps the same timers so that the workflow is identical |
| Sum per iteration | 0.32–0.66 s, mean 0.49 s | – | Computed |
| Distribution | uniform | uniform | MS p&p ch. 13 (as Load) |
| Pause between iterations (pacing) | none | none | As Load: each step has its own think-time |

### 1.3 Timeouts and other settings

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Connect timeout | 5 s | 5 s (assumption) | **Assumption** (as Load) |
| Response timeout | 30 s | 30 s (assumption) | **Assumption** (as Load). In this closed model a timeout is the only way an overloaded backend can produce an error, so it sets where the breaking point would appear. Not lowered to force errors; responses > 10 s (NN/g response times) are counted separately in the analysis |
| Action after a sampler error | Start Next Thread Loop | Start Next Thread Loop | Method: workflow.md §4, §5 (as Load) |
| Report view (listener) | Aggregate Report | Aggregate Report | Brief §6 Task 1: a different report view per plan; Summary Report is used by Load. JMeter best practices §16.7: CLI run, listener loaded afterwards |
| Console summary, dashboard granularity, report folder | `-Jsummariser.interval=5`, `-Jjmeter.reportgenerator.overall_granularity=5000`; no `-f`, `results/stress/` and `reports/stress/` checked empty | `-Jsummariser.interval=5`, `-Jjmeter.reportgenerator.overall_granularity=5000`, `-Jjmeter.reportgenerator.statistic_window=-1`; no `-f`, `results/stress/` and `reports/stress/` checked empty (decision R2) | As Load (JMeter dashboard §14.2.2, §14.3). 5 s gives 16 points per step. `statistic_window=-1` (JMeter properties reference: default window of 20 000 samples; `-1` = all, Commons Math `DescriptiveStatistics`): ≈ 260 000 samples are expected (computed from §1.1, ≈ 37 000 per label), so with the default the report's percentiles would come from steps 4–5 only and differ from `jtl_stats.py` |
| Commands | Official: `jmeter -n -t test-plans/23120046_Stress_20261130.jmx -l results/stress/23120046_Stress_20261130.jtl -e -o reports/stress -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"` | Official: `jmeter -n -t test-plans/23120046_Stress_20261130.jmx -l results/stress/23120046_Stress_20261130.jtl -e -o reports/stress -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 -Jjmeter.reportgenerator.statistic_window=-1 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"` (decision R2) | Same text in the plan comment |

## 2. How the Stress run is judged

Method: workflow.md §6 (Stress row). Errors are counted over the **whole step** (its 80 s: ramp-up + hold), so that an error while the next step's threads start is not missed. Throughput and p95 per label are read on the step's **hold window** (the 60 s after its ramp-up) with `jtl_stats.py --from <s> --to <s>` (analyzing-performance-results; seconds after the first measured sample, as in the `--window` table): step i = `--from` (i − 1) × 80 + 20 `--to` i × 80. The values are set before the official run.

| Criterion | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Breaking point | the first step whose hold window has errors > 0 (failed assertion, 5xx, timeout); "not reached up to step 5" is a valid result | the first step with errors > 0 over its whole 80 s; "not reached up to step 5" is the expected result (decision R1) | Definition in workflow.md §6 ("the first errors"); no number to choose. **Computed** with Little's law (sources.md): at 100 threads and ≈ 850 req/s an iteration takes 700 / 850 ≈ 0.82 s, so each request waits ≈ (0.82 − 0.49) / 7 ≈ 47 ms; reaching the 30 s response timeout would need ≈ 850 × (0.49 + 7 × 30) / 7 ≈ 25 000 threads. In this closed model the backend slows down instead of failing |
| Saturation point | the first step whose measured throughput is < 90 % of its offered load (§1.1) | < 90 % of the offered load on the hold window (assumption) (decision 4) | **Assumption** (the 90 %). The probe (§1.0) predicts it at step 3 or 4 |
| Maximum stable load | the highest step with 0 errors **and** p95 per label ≤ 2 × `p95_base` | the highest step with 0 errors over the step **and** p95 per label on its hold window ≤ max(2 × `p95_base`, 100 ms) (decision R1) | The factor 2 is an **assumption** (the same factor as the Load criterion). The 100 ms floor: NN/g response times, 0.1 s = the limit for a response that feels instantaneous (sources.md). Without the floor the limit would be 4 ms for 5 of 7 labels (`p95_base` = 2 ms): the probe with 1 thread already gives p95 = 3 ms, so the criterion would measure the 1 ms rounding of the samples, not an overload. This step becomes the soak load (PLAN.md Soak) |
| Refused logins (403) | counted after the run, reset documented only if > 0 | counted; reset documented only if > 0 | workflow.md §5 point 2 |
| CPU / memory of the backend | recorded, not judged | recorded, not judged | As Load (student, 30/11/2026); CPU read against one core (Node.js event loop) |

## 3. Baseline

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Baseline used | the Load baseline (30/11/2026 01:35:30 – 01:35:33, 1 thread, 100 iterations, 0 errors; `p95_base` per label in load.md §3) | the Load baseline (decision 5) | **Measurement:** same seven samplers and assertions (the Stress plan is a copy), same machine, same backend. A new baseline with the stair plan would need extra properties to switch off steps 2–5 (decision 5) |

## 4. Review of the AI-generated plan

### 4.1 Check runs (30/11/2026, agent, scratch copies of the plan, fresh backend before each run unless stated, not committed)

Each run used a scratch copy with absolute data paths (`sed "s#\.\./data/#$PWD/data/#g"`), except "Run command", which ran the plan file itself in a scratch work folder (`test-plans/`, `data/`, `results/stress/`, `reports/`). Short step settings are overrides on the command line; the plan defaults were not changed.

| Check | Result |
| --- | --- |
| Smoke (10:02:11–10:02:35): `-Jstep_threads=1 -Jstep_rampup=0 -Jstep_hold=5 -Jthink_scale=0 -Jloops=2` | 101 setUp samples (fresh-database check + 100 registrations) and 70 measured samples (5 threads × 2 iterations × 7), **0 errors** |
| Steps overlap and the `__groovy` delays / durations are evaluated | Smoke: the first sample of steps 1–5 at 0.0 · 5.0 · 10.0 · 15.0 · 20.1 s (= (i − 1) × 5 s). Shortened staircase (10:02:49–10:03:39, `-Jstep_rampup=2 -Jstep_hold=6`, default `think_scale` 0.02): steps start at 0.0 · 8.0 · 16.1 · 24.1 · 32.1 s, all end at 40.6 s; active threads (`na`) in the hold windows 20 · 40 · 60 · 80 · 100. `serialize_threadgroups` = false works: the steps run at the same time |
| One account per thread | Same shortened staircase, XML output with `-Jjmeter.save.saveservice.output_format=xml -Jjmeter.save.saveservice.samplerData=true`: **100 threads of 5 thread groups → 100 different e-mails**, one e-mail per thread in every step; 22 751 measured samples, 0 errors |
| Think-time | Multiplier 0 (smoke): no pause. Multiplier 0.02 (shortened staircase), gap between a sample's end and the next sample's start, per label (ms, min / median / max, ≈ 3 200 gaps each): 02 60 / 90 / 149 (range 60–120) · 03 20 / 40 / 61 (20–60) · 04 40 / 60 / 105 (40–80) · 05 60 / 90 / 120 (60–120) · 06 60 / 90 / 125 (60–120) · 07 80 / 119 / 160 (80–160). Timers are before their sampler; the minimum always equals the lower bound. The maximum is up to 29 ms above the upper bound: the gap also holds JMeter's own work between two samples (extractors, assertions, thread scheduling at ≈ 570 req/s on the machine it shares with the backend). Stated as a limitation in the report (student, 30/11/2026, review decision 3) |
| Assertions fail on wrong answers | **Not re-run: covered (student, 30/11/2026, review decision 2).** The five step subtrees are byte-identical to the reviewed Load plan's (same assertions, extractors, timers); the Load check runs (load.md §4.1) showed each content assertion failing on its wrong answer: a keyword with `'` (SQL error 500), a keyword that returns another product, an unknown product id (`200 {}`), the 4-digit regex as a full match |
| Lockout (10:05:04): fresh-database check disabled in the scratch copy; `w6.user001@perf.test` registered and locked with 2 wrong logins (`curl`) before the run; `-Jstep_threads=1 -Jthink_scale=0 -Jloops=1` | `03 Login` of thread `Stress step 1 … 1-1` (account 1): **403, failure message `LOCKED (403): account locked by the FR-02 lockout`** in the CSV `.jtl`; the iteration ended there (no `04`–`07` for that thread); steps 2–5 logged in with 200 |
| Stale state (10:02:35–10:02:39): smoke run again on the same backend | the test stopped after 1 sample: `00 setUp check fresh database` → `DATABASE NOT FRESH: the first test account already exists – restart the backend before the run`; no measured sample |
| Run command (10:04:12–10:04:41): the official command text taken from the plan comment, run as is twice in the work folder with `-Jstep_threads=2 -Jstep_rampup=1 -Jstep_hold=3` appended | Run 1: 1 711 measured samples, 0 errors, `.jtl` and HTML report written; the report's p90 / p95 / p99 and sample counts equal `jtl_stats.py --exclude '^00 '` (8 labels, 0 differences; `statistic_window=-1` accepted). Run 2: `Cannot write to '…/reports/stress' as folder is not empty`, nothing run, the `.jtl` unchanged (1 712 lines) — **and JMeter still exits with code 0**, so only the message shows it. As planned: the folders are checked empty before the official run (no `-f`) |
| Numbers | Every row of §1–§3 has a source of sources.md, the code, a measurement (§1.0) or **(assumption)** in the Final value; the Stress rows are in sources.md §3. The official command is written twice (plan comment, §1.3): identical text (compared character by character) |
| Same workflow (new scenario only) | `diff` of the sorted element names against `23120046_Load_20261129.jmx`: only the test-plan name, the 5 step thread groups (instead of `Load – W6 virtual users`) and the listener (`Aggregate Report (Stress report view)` instead of `Summary Report (Load report view)`) differ. `01`–`07` appear 5 times each (once per step), `00 setUp …` once. Byte comparison: the 5 step subtrees, the variables, HTTP Request Defaults, header manager and setUp group equal the Load plan's (with `think_scale` default 0.02) |

### 4.2 What the AI got wrong or missed

| # | What the AI got wrong or missed | Why (prompt quality / model limitation / endpoint characteristic) | Fix | Decided by |
| ---: | --- | --- | --- | --- |
| 1 | The reviewed Load plan has *Run Thread Groups consecutively* on (`TestPlan.serialize_threadgroups` = true). Copied as is, the 5 steps would run one after another, so the load would never rise above 20 threads and the run would look like a stable system | Prompt quality: the skill's staircase rule did not mention the setting, and the copied plan carried it silently. Found by the agent while generating, before the plan was committed | Set to false in the generated plan (`140b452`); verified above ("Steps overlap"). Skill: rule in "Steps (a staircase)" and a rubric criterion (`8742f0d`) | Agent while generating; confirmed by the student, 30/11/2026 |

## 5. Official run

Run by the student, recorded for the demo video (brief §6 Task 1). One screenshot was taken by the student during the run; the two others are frames of the recording (17:36:55 and 17:41), taken by the agent with `ffmpeg` without changing them.

| Item | Value |
| --- | --- |
| Start – end (ISO) | 2026-11-30T17:34:58+07:00 – 2026-11-30T17:41:38+07:00 (first and last sample in the `.jtl`; `jmeter.log`: "Loading file: test-plans/23120046_Stress_20261130.jmx" at 17:34:56) |
| Before the run | Backend freshly started (`node server.js`, PID 2241203 in `htop`); `00 setUp check fresh database` answered 404 and passed; `results/stress/` and `reports/stress/` new (JMeter wrote the report, which it refuses in a non-empty folder) |
| Command | `jmeter -n -t test-plans/23120046_Stress_20261130.jmx -l results/stress/23120046_Stress_20261130.jtl -e -o reports/stress -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 -Jjmeter.reportgenerator.statistic_window=-1 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"` (§1.3; the properties are confirmed in `jmeter.log`) |
| `.jtl` | `results/stress/23120046_Stress_20261130.jtl`: 67 351 rows (1 setUp check + 100 registrations, all passed, + 67 250 measured), at most 100 active threads |
| HTML report | `reports/stress/` (measured labels `01`–`07`). Its p90 / p95 / p99, max, samples and errors equal `jtl_stats.py --exclude '^00 '` (8 rows incl. Total, 0 differences) |
| Screenshots | `evidence/stress/official_run_step1_jmeter_htop.png` (screenshot by the student, 17:36:08, step 1 at 20 threads: ≈ 275 req/s, `node` 18.9 % CPU, RES 103 MB) · `evidence/stress/official_run_step2_jmeter_htop.png` (17:36, step 2 ramping up: the console rate falls from ≈ 275 to ≈ 140 req/s) · `evidence/stress/official_run_step5_jmeter_htop.png` (17:41, 100 threads, ≈ 170 req/s overall, one `node` thread in state `D`, waiting for the disk) · `evidence/stress/aggregate_report.png` (student, 17:55: the `.jtl` loaded into the Aggregate Report listener, the Stress report view: TOTAL 67 351 samples incl. the 101 setUp rows, Error 0.00 %, 168.1/sec) · `evidence/stress/html_report_dashboard.png` (student, 17:55: HTML report, filter `^0[1-7] .*`, Statistics Total 67 250 samples, p95 1 243 ms). The GUI listener computes its percentiles in its own way and counts the setUp rows, so a few of its values differ slightly from the HTML report (e.g. `03 Login` p99 1 121 vs 1 129.92 ms, `04 Search products` p95 262 vs 264.8 ms); the numbers quoted in the analysis come from the HTML report / `jtl_stats.py` |
| Refused logins (403) | **0** (`grep -c ',03 Login,403,'` on the `.jtl`); no reset steps needed (workflow.md §5) |

**Result per step** (§2): errors over the whole step, throughput and p95 on the hold window. Commands: `python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/stress/23120046_Stress_20261130.jtl --exclude '^00 ' --from <s> --to <s>` (hold window `(i − 1) × 80 + 20` – `i × 80`; whole step `(i − 1) × 80` – `i × 80`) and `--window 5`.

| Step | Threads | Offered load (req/s, §1.1) | Measured (req/s) | Measured / offered | Errors (whole step) | p95 Total (ms) | Highest p95 per label (ms) | p95 ≤ 100 ms for every label |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 1 | 20 | 279 | 266.1 | 95 % | 0 / 18 890 | 9 | 01 Forgot password 14 | yes |
| 2 | 40 | 559 | 143.5 | 26 % | 0 / 12 336 | 581 | 01 Forgot password 677 | no |
| 3 | 60 | 838 | 146.5 | 17 % | 0 / 12 006 | 901 | 01 Forgot password 1 045 | no |
| 4 | 80 | 1 118 | 147.0 | 13 % | 0 / 12 060 | 1 195 | 01 Forgot password 1 354 | no |
| 5 | 100 | 1 397 | 145.1 | 10 % | 0 / 11 913 | 1 499 | 01 Forgot password 1 765 | no |

The limit max(2 × `p95_base`, 100 ms) is 100 ms for every label (`p95_base` 2–5.95 ms, load.md §3). Whole run: 67 250 samples, 0 errors, p95 1 243 ms, 168.07 req/s.

Reading (agent's proposal, accepted by the student on 30/11/2026, decision Run 2):

- **Breaking point: not reached.** 0 errors in every step, up to 100 threads (as expected in §2: the backend slows down instead of failing).
- **Saturation point: step 2 (40 threads).** The throughput stops at ≈ 146 req/s from step 2 on (26 % → 10 % of the offered load) while the response time grows with the threads: Total p95 581 → 901 → 1 195 → 1 499 ms. Closed model, Little's law: more threads only add waiting.
- **Maximum stable load: step 1 (20 threads, 266 req/s measured).** But the drop already starts at its end: the 5 s window 75–80 s has 21 threads, 175 req/s and p95 142 ms (per-window table). Step 1 passes only because that window is 5 s of its 60 s hold.
- **The capacity is far below the probe of §1.0** (≈ 810–920 req/s, 20 s runs). The slow labels are the ones that write to SQLite: `01 Forgot password` (UPDATE, `server.js:74`), `02 Reset password` (UPDATE, `server.js:90`), `07 Checkout` (INSERT, `server.js:302`), `03 Login` (UPDATE on success, `server.js:48`); `06 Add to cart` keeps the cart in memory (`server.js:293`). In step 5 their average is 1 438 / 1 238 / 988 / 389 ms, against 41–61 ms for the read labels `04`, `05` and 19 ms for `06` (the cart). The backend sends every query through one `sqlite3` connection (`eshop-sut/backend/database.js:5`) with the default rollback journal, so each write is a transaction that waits for the disk.
- **Recorded, not judged:** backend `node` in `htop` at 17:41: 3–4 % CPU per thread, RES 112 MB; machine RAM 7.56 / 14.5 GiB, swap 2.63 / 4 GiB in use.

**Check run after the official run (agent, 17:44–17:47, scratch copy, fresh backend, no screen recording, not committed).** The aim was to tell whether the drop comes from the backend or from the screen recording, which wrote a video file on the same disk partition (`/home`) as `database.sqlite` during the run. Command: the official plan with `-Jstep_threads=8 -Jstep_rampup=4 -Jstep_hold=26` (steps of 8 → 40 threads, 30 s each), with `pidstat -u -r -p <backend PID> 1` and `vmstat 1`.

| Step | Threads | Measured (req/s) | p95 Total (ms) | `node` CPU (% of one core) | iowait (%) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 8 | 109 | 6 | 12–21 | 0.3–1.9 |
| 2 | 16 | 222 | 6 | 26–32 | 0.7–1.0 |
| 3 | 24 | 331 | 6 | 35–42 | 1.0–1.1 |
| 4 | 32 | 437 | 9 | 46–53 | 1.2–2.0 |
| 5 | 40 | 184 | 389 | 38 → 20 | 3.6–6.1 |

Reading (agent's proposal, accepted by the student on 30/11/2026, decision Run 1): the same drop happens without the recording, so it belongs to the system on this machine, not to the recorder. During the drop the backend uses **less** CPU and the processes blocked on I/O rise, so the limit is the disk write path of SQLite, not the CPU. When it starts differs: 75 s and ≈ 270 req/s in the official run, 120 s and ≈ 440 req/s in the check. Other writes to the same disk (the video) may make it come sooner; this is a hypothesis, not measured. A 20 s probe (§1.0) is too short to see it, which is a limitation of §1.0.

## 6. Decisions

Student, 30/11/2026: "tôi đồng ý với các đề xuất của bạn" (all recommended options below). Decisions 1–5 were asked when the parameters were proposed; R1–R5 in the parameter review. Review decisions 1–3 were asked after the plan review (student, 30/11/2026: "đồng ý các đề xuất, chọn (a) cho quyết định 2"). Run decisions 1–4 were asked after the official run (student, 30/11/2026: "đồng ý các đề xuất").

| # | Decision | Options | Chosen |
| --- | --- | --- | --- |
| 1 | How the steps are built | (a) 5 core Thread Groups, each a copy of the reviewed workflow, started one after another; (b) one Thread Group ramping to 100 threads; (c) a stepping plugin | (a) |
| 2 | Maximum load | keep 100 threads (= 100 accounts) and report "no break up to ≈ 1 400 req/s offered", or add rows to `users.csv` | keep 100 |
| 3 | Hold of each step | 60 s (total 6 min 40 s) or 100 s (k6: steady state ≥ 5 × ramp-up, total 10 min) | 60 s |
| 4 | Saturation threshold, recorded-only metrics | < 90 % of the offered load; CPU and memory recorded, not judged | as proposed |
| 5 | Baseline | reuse the Load baseline or measure a new one | reuse |
| R1 | Maximum stable load criterion | (a) p95 ≤ 2 × `p95_base`; (b) p95 ≤ max(2 × `p95_base`, 100 ms); (c) the step-1 p95 as the reference | (b); errors counted over the whole step |
| R2 | Small fixes of this file | add `statistic_window=-1` to the commands (also `jmeter -g` in CLAUDE.md); add this decision list | both |
| R3 | p95 per label of one step | (a) add `--from` / `--to` to `jtl_stats.py`; (b) judge only the p95 of all labels per window | (a), commit `c090269` |
| R4 | Capacity probe with CPU | rerun 16 threads for 20 s with the resource monitor | done, §1.0 |
| R5 | `think_scale` 0.02 vs "realistic parameters" | (a) keep and explain in the report; (b) more accounts for longer pauses | (a) |
| Review 1 | "Why" of §4.2 row 1 (`serialize_threadgroups`) | prompt quality or model limitation | prompt quality |
| Review 2 | Assertions on wrong answers in the Stress plan | (a) covered by the Load check runs, the subtrees being byte-identical; (b) re-run the 4 bad-data cases | (a) |
| Review 3 | Think-time gaps up to 29 ms above the upper bound | a limitation in the report, or ignored | a limitation in the report |
| Run 1 | Keep the official run, although the throughput falls from step 2 | keep it (the check run without the screen recording shows the same drop, §5), or delete it and run again | keep it |
| Run 2 | Verdicts | breaking point not reached; saturation point step 2 (40 threads); maximum stable load step 1 (20 threads, 266 req/s), noting that the drop starts at the end of step 1 | as proposed |
| Run 3 | Soak load | (a) 20 threads (the maximum stable load) at the Stress `think_scale` 0.02, to see whether it holds for the whole soak; (b) 16 threads (held 30 s in the check run) | (a); the other soak values are set in the Soak parameters step |
| Run 4 | The SQLite write path as a performance issue | write it in the bug report and file an issue on the HW02 group repo (label `hw: HW05`) in the Bug step, after Spike; or only mention it in the report | in the Bug step |
