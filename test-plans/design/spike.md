# Spike test – design and review

<!-- Spike testing ([SLIDE] p. 22): reaction to sudden large spikes in the user load. Test plan: test-plans/23120046_Spike_20261130.jmx (generated from the reviewed Load plan, 30/11/2026). Method: workflow.md (§4 design principles, §5 account lockout, §6 how the results are judged: errors during and after a sudden burst, and whether latency returns to its pre-burst level). Every number here is justified with a short name from sources.md, with the SUT code, with a measurement, or is marked "assumption"; a design file is never the source of a number. -->

**How to read the tables.** *AI proposal* = the value proposed in the step "Spike parameters" (agent, 30/11/2026), before the plan is generated. *Final value* = the student's decision (30/11/2026: "đồng ý các đề xuất", all recommended options of §6). A value without an external source is marked **(assumption)** and is listed in the report's limitations. The plan starts from the reviewed Load plan, as the Stress plan did: the samplers, extractors, assertions and timers stay identical; only the thread groups, `think_scale`, the durations and the listener change (workflow.md §4 "One workflow, three load profiles").

**Measurements this design starts from** (official Stress run, `results/stress/23120046_Stress_20261130.jtl`, `jtl_stats.py --exclude '^00 ' --from <s> --to <s>` and `--window 5`): at `think_scale` 0.02, 20 threads gave 266.1 req/s with p95 9 ms (maximum stable load); from 40 threads on, the throughput stayed at ≈ 146 req/s and p95 grew with the threads (581 ms at 40, 1 499 ms at 100); 0 errors up to 100 threads. The slowdown is on the SQLite write path (stress.md §5, check run).

## 1. Parameters

### 1.1 Load profile

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| How the load is raised | **Two core Thread Groups running at the same time**: *Spike base* (low load for the whole test) and *Spike burst* (many threads, startup delay = pre-burst length, no ramp-up, short duration). `TestPlan.serialize_threadgroups` = false | 2 core Thread Groups at the same time (decision 1) | k6 spike: "increases to extremely high loads in a very short or non-existent ramp-up time"; "no plateau period or is very brief". ISTQB CT-PT §1.2: "sudden bursts of peak loads and return afterwards to a steady state" → the base load runs before, during and after the burst. Core Thread Groups as in Stress (no plugins, CLAUDE.md). Options in decision 1 |
| Base threads | 5 | 5 (assumption) (decision 2) | **Assumption.** Offered ≈ 70 req/s (see "Offered load"), ≈ 26 % of the maximum stable load measured in Stress (266 req/s) and half of the saturated capacity (≈ 146 req/s), so that the base alone does not slow the backend and the recovery can be seen. Options in decision 2 |
| Burst threads | 95 | 95 | **SUT code + data:** 100 accounts in `data/users.csv`, one per thread (`server.js` l. 74 keeps one reset code per account; `__CSVRead` gives each thread of every thread group its own row) → 100 − 5 base threads. Peak = 100 threads, the most the data allows |
| Test accounts | 100 (unchanged) | 100 | Same as above: base + burst = 100 |
| `think_scale` (multiplier) | **0.02**, as Stress | 0.02 (assumption) | **Assumption** (same reason as Stress): at `think_scale` 1, 100 threads offer only ≈ 29 req/s (14.3 req/s for 50 users in load.md §1.1, i.e. 0.29 req/s per user), far below the measured capacity, so no burst is possible with 100 accounts. With 0.02 the base and the peak can be compared with the Stress steps |
| Ramp-up of the base | 5 s | 5 s | JMeter manual §3.1: "Start with Ramp-up = number of threads" → 5 threads, 5 s |
| Ramp-up of the burst | 0 s (all 95 threads start together) | 0 s | k6 spike: "a very short or non-existent ramp-up time" |
| Pre-burst length (base only; = startup delay of the burst) | 60 s | 60 s (assumption) (decision 4) | **Assumption.** After the base ramp-up, 50 s (10 windows of 5 s, ≈ 3 500 samples) give the reference p95 of §2 |
| Burst length (`ThreadGroup.duration` of the burst, ramp-up 0) | 30 s | 30 s (assumption) (decision 4) | k6 spike: "no plateau period or is very brief". The value is an **assumption**: 6 windows of 5 s, enough to read the p95 and the errors during the burst |
| Recovery length (base only, after the burst) | 180 s | 180 s (assumption) (decision 4) | **Assumption.** 6 × the burst length, so that a slow return (as the write-path slowdown of Stress) is still inside the run. A recovery not reached by then is reported as "not recovered within 180 s" |
| Duration of the base (`ThreadGroup.duration`, includes its ramp-up) | 270 s | 270 s | Computed: 60 + 30 + 180 s; the base runs from the start to the end of the test |
| Total duration | 270 s (4 min 30 s) | 270 s | Computed |
| Ramp-down of the burst | none: the burst threads stop at 90 s (end of their duration) | none | k6 spike / ISTQB CT-PT §1.2: a sudden end of the peak, then the return to the steady state (the base). A thread in the middle of a request finishes it, so a few burst samples end after 90 s |
| Loops | unlimited until the duration ends | unlimited | Follows from time-based thread groups (as Stress) |
| Offered load (computed, not chosen) | base 70 req/s; peak 1 400 req/s (5 + 95 threads) = 20 × the base, 5.3 × the maximum stable load, 9.6 × the saturated capacity of Stress | – | ISTQB CT-PT §4.2.5; Little's law. Per thread: 7 requests / (0.49 s think + 0.011 s processing) ≈ 14.0 req/s (as stress.md §1.1). In this closed model the measured peak will stay near the capacity (≈ 146–440 req/s in Stress) and the latency will rise instead |

### 1.2 Think-time and pacing

| Pause before | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| 02–07 (both thread groups) | the Load ranges (3–6, 1–3, 2–4, 3–6, 3–6, 4–8 s) × `think_scale` 0.02 → 60–120, 20–60, 40–80, 60–120, 60–120, 80–160 ms | as proposed (assumption) | The Load ranges are an **assumption** (load.md §1.2); the plan keeps the same timers so that the workflow is identical |
| Sum per iteration | 0.32–0.66 s, mean 0.49 s | – | Computed |
| Distribution | uniform | uniform | MS p&p ch. 13 (as Load) |
| Pause between iterations (pacing) | none | none | As Load and Stress |

### 1.3 Timeouts and other settings

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Connect timeout | 5 s | 5 s (assumption) | **Assumption** (as Load and Stress) |
| Response timeout | 30 s | 30 s (assumption) | **Assumption** (as Load and Stress). In this closed model a timeout is the only way the burst can produce an error; at 100 threads Stress gave max 2 420 ms, so errors are not expected. Responses > 10 s (NN/g response times) are counted separately in the analysis |
| Action after a sampler error | Start Next Thread Loop | Start Next Thread Loop | Method: workflow.md §4, §5 (as Load and Stress) |
| Report view (listener) | **Response Time Graph** (core listener), label filter `^0[1-7] .*`, interval 1 000 ms | Response Time Graph, filter `^0[1-7] .*`, interval 1 000 ms (assumption) | Brief §6 Task 1: a different report view per plan (Load: Summary Report, Stress: Aggregate Report). JMeter component reference §18.3.13: "a line chart showing the evolution of response time during the test, for each labelled request", with a label filter (regular expression) and an interval. It shows the burst and the return to the base level, which is what Spike judges. It plots the **mean** per interval, so it is only the picture: the verdict uses the p95 of §2 from `jtl_stats.py`. Interval 1 000 ms: **assumption** (30 points during the burst). JMeter best practices §16.7: CLI run, listener loaded afterwards (empty file name) |
| Console summary, dashboard granularity, report folder | `-Jsummariser.interval=5`, `-Jjmeter.reportgenerator.overall_granularity=5000`, `-Jjmeter.reportgenerator.statistic_window=-1`; no `-f`, `results/spike/` and `reports/spike/` checked empty | as proposed | As Stress (JMeter dashboard §14.2.2, §14.3; JMeter properties reference). 5 s = the window of the recovery criterion (§2); the burst gives 6 points. `statistic_window=-1`: ≈ 23 000–32 000 measured samples expected (base ≈ 70 req/s × 270 s + burst ≈ 146–440 req/s × 30 s), so the Total row is above the default window of 20 000 |
| Commands | Official: `jmeter -n -t test-plans/23120046_Spike_20261130.jmx -l results/spike/23120046_Spike_20261130.jtl -e -o reports/spike -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 -Jjmeter.reportgenerator.statistic_window=-1 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"` | as proposed | Same text in the plan comment |

## 2. How the Spike run is judged

Method: workflow.md §6 (Spike row): errors during and after the burst, and whether latency returns to its pre-burst level. Time axis: seconds after the first measured sample, as in the `jtl_stats.py --window 5` table (analyzing-performance-results). Periods: pre-burst 10–60 s (after the base ramp-up), burst 60–90 s, after the burst 90–270 s. The values are set before the official run.

| Criterion | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Reference latency (`p95_pre`) | p95 of all measured labels on the pre-burst window 10–60 s (`--from 10 --to 60`) | as proposed | Measurement in the same run, same base load: the "steady state" the system must return to (ISTQB CT-PT §1.2). Total, not per label: at 5 threads a 5 s window holds ≈ 50 samples per label, so a per-label p95 would rest on 2–3 values |
| Recovered | the first 5 s window after 90 s from which **3 consecutive windows** have 0 errors and p95 ≤ **2 × `p95_pre`** | 3 consecutive 5 s windows with 0 errors and p95 ≤ 2 × `p95_pre` (assumption) (decision 3) | **Assumption** (the factor and the 3 windows). × 1.2 was the earlier assumption in sources.md; at an expected `p95_pre` of ≈ 6 ms (Stress check run recorded in stress.md §5: 8 threads, p95 6 ms), 1.2 × gives 7.2 ms, inside the 1 ms rounding of the samples (the same problem as Stress decision R1). 2 × is the factor of the Load criterion. 3 windows (15 s) so that one quiet window is not taken for a recovery. Options in decision 3 |
| Recovery time | start of that first window − 90 s; "not recovered within 180 s" if no such window | as proposed | Definition (analyzing-performance-results, Spike row) |
| Errors during the burst (60–90 s, and burst samples that end later) | recorded, not judged | recorded, not judged | A burst at 5 × the maximum stable load may slow the system; the report gives the count, the codes and the p95 / max during the burst |
| Spike passes | **0 errors after the burst** (90–270 s) **and** recovered within 180 s | 0 errors after the burst and recovered within 180 s | workflow.md §6 (method, no number); ISTQB CT-PT §1.2 "return afterwards to a steady state". The 180 s limit = the recovery length (§1.1, assumption) |
| Refused logins (403) | counted after the run, reset documented only if > 0 | counted; reset documented only if > 0 | workflow.md §5 point 2 |
| CPU / memory of the backend | recorded, not judged | recorded, not judged | As Load and Stress; CPU read against one core (Node.js event loop) |

## 3. Baseline

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Baseline used | **no separate baseline run**: the reference is the pre-burst window of the same run (`p95_pre`, §2) | no separate baseline run; `p95_pre` of the same run | **Measurement** in the same run: the Spike criterion compares the latency after the burst with the latency before it, not with a single user. The Load baseline (load.md §3) is quoted only for comparison |

## 4. Review of the AI-generated plan

### 4.1 Check runs

| Check | Result |
| --- | --- |
| Smoke | |
| One account per thread | |
| Think-time | |
| Assertions fail on wrong answers | |
| Lockout | |
| Stale state | |
| Run command | |
| Numbers | |
| Same workflow (new scenario only) | |

### 4.2 What the AI got wrong or missed

| # | What the AI got wrong or missed | Why (prompt quality / model limitation / endpoint characteristic) | Fix | Decided by |
| ---: | --- | --- | --- | --- |

## 5. Official run

| Item | Value |
| --- | --- |
| Start – end (ISO) | |
| Before the run | backend restarted at …; `results/spike/` and `reports/spike/` empty |
| Command | |
| `.jtl` | `results/spike/` |
| HTML report | `reports/spike/` |
| Screenshots | `evidence/spike/` |
| Refused logins (403) | count; reset documented only if > 0 |

## 6. Decisions

| # | Decision | Options | Chosen |
| --- | --- | --- | --- |
| 1 | How the burst is built | (a) two core Thread Groups at the same time: base for the whole test, burst with a startup delay and ramp-up 0; (b) Open Model Thread Group with an arrival-rate schedule (`rate(70/sec) random_arrivals(60 sec) rate(1400/sec) random_arrivals(30 sec) rate(70/sec) random_arrivals(180 sec)`): an open model keeps sending requests while the backend is slow, but it is *experimental* and its threads must first pass the "one account per thread" check with 100 accounts | (a) |
| 2 | Base load | 5 threads (≈ 70 req/s, ≈ 26 % of the maximum stable load); 10 threads (≈ 140 req/s, close to the saturated capacity of ≈ 146 req/s, so the backend may not have room to recover); 20 threads (the maximum stable load, where Stress already began to slow after 75 s) | 5 threads |
| 3 | Recovery tolerance | p95 per 5 s window ≤ 1.2 × `p95_pre` (sources.md, inside the rounding at ≈ 6 ms); ≤ 2 × `p95_pre`; ≤ max(2 × `p95_pre`, 100 ms) (as the Stress criterion; then "recovered" means "feels instantaneous", not "back to the pre-burst level") — each with 3 consecutive windows | ≤ 2 × `p95_pre`, 3 consecutive windows |
| 4 | Lengths | pre-burst 60 s, burst 30 s, recovery 180 s (total 4 min 30 s); or a longer recovery (300 s, total 6 min 30 s) if the student wants more room for a slow return | 60 / 30 / 180 s |
