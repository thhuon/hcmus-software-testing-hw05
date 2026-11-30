# Stress test – design and review

<!-- Stress testing ([SLIDE] p. 20): extreme workloads, to find the breaking point. Test plan: test-plans/23120046_Stress_<YYYYMMDD>.jmx (not generated yet). Method: workflow.md (§4 design principles, §5 account lockout, §6 how the results are judged: saturation point, breaking point, maximum stable load). Every number here is justified with a short name from sources.md, with the SUT code, with a measurement, or is marked "assumption"; a design file is never the source of a number. -->

**How to read the tables.** *AI proposal* = the value proposed in the step "Stress parameters" (agent, 30/11/2026), before the plan is generated. *Final value* = the student's decision; empty until then. A value without an external source is marked **(assumption)** and is listed in the report's limitations. The plan starts from the reviewed Load plan: the samplers, extractors, assertions and timers stay identical; only the thread groups, `think_scale`, the durations and the listener change (workflow.md §4 "One workflow, three load profiles").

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

Reading (proposed):

- **Capacity ≈ 850 req/s** on this machine: from 4 to 16 threads the throughput stays flat while the response time grows 4× (Little's law: 16 / 0.0182 s ≈ 880 req/s, consistent).
- **Above it the throughput falls** (647 req/s at 64 threads) and p99 reaches 618 ms. JMeter runs on the same machine, so part of the drop may be the load generator (limitation, CLAUDE.md).
- **No errors up to 64 threads.** With one fixed account per thread the model is closed: a thread waits for its answer before it sends the next request, so an overloaded backend gives slower answers, not errors, until a request passes the 30 s response timeout. The breaking point may therefore **not be reached** with 100 threads (see decision 2).

### 1.1 Load profile

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| How the load is raised | **5 steps of threads**, each step a core Thread Group that starts later and runs until the end of the test (a staircase) | | ISTQB CT-PT §4.2.4: "steps (add 100 virtual users every five minutes)" is a load profile; k6 stress: "Only run stress tests after running average-load tests" (Load is done). Lowering `think_scale` step by step inside one run is not possible: it is a Test Plan *User Defined Variable*, computed once at the start of the test. JMeter 5.6.3 has no stepping thread group without plugins (none installed, CLAUDE.md). Options in decision 1 |
| Threads per step | 20 | | **Assumption.** Chosen with `think_scale` so that the steps cross the measured capacity (§1.0): see "Offered load" |
| Number of steps | 5 | | **Assumption.** 5 steps give 2 below, 1 at and 2 above the capacity |
| Maximum threads | 100 | | **SUT code + data:** one account per thread (`server.js` l. 74 keeps one reset code per account), `data/users.csv` has 100 rows, and `__CSVRead` starts again at the first row after the last one, so a 101st thread would share account 1 |
| Test accounts | 100 (unchanged) | | Same as above; more threads need more rows in `users.csv` and in the setUp registration (decision 2) |
| `think_scale` (multiplier) | **0.02** (mean think-time 0.49 s per iteration instead of 24.5 s) | | **Computed** with ISTQB CT-PT §4.2.5 ("System throughput = [number of virtual users] / ([processing time] + [think time])") so that the steps bracket the measured capacity (§1.0). k6 stress: load "higher than what the system experiences on average", "there's no fixed percentage". The value itself is an **assumption**: 0.01 or 0.05 would shift the same steps |
| Ramp-up of each step | 20 s | | JMeter manual §3.1: "Start with Ramp-up = number of threads" → 20 threads, 20 s |
| Hold of each step | 60 s | | **Assumption.** At step 1, 60 s give ≈ 2 400 samples per label (279 req/s × 60 s / 7), enough for p95 and p99. The k6 load rule (steady state ≥ 5 × ramp-up) would give 100 s per step and a 600 s run (decision 3) |
| Step length | 80 s (20 s ramp-up + 60 s hold) | | Computed |
| Start delay of step i (i = 1 … 5) | (i − 1) × 80 s: 0, 80, 160, 240, 320 s | | Computed |
| Duration of step i (`ThreadGroup.duration`, includes its ramp-up) | 400 − (i − 1) × 80 s: 400, 320, 240, 160, 80 s | | Computed: every step ends at 400 s, the end of the test |
| Total duration | 400 s (6 min 40 s) | | Computed: 5 × 80 s |
| Ramp-down | none: all steps stop together at 400 s | | **Assumption.** k6 stress ends with a ramp-down; the return to normal after a burst is what the Spike scenario measures (workflow.md §6), so it is not repeated here |
| Loops | unlimited until the duration ends | | Follows from time-based steps |
| Offered load per step (computed, not chosen) | 279 · 559 · 838 · 1 118 · 1 397 req/s (= 33 · 66 · 99 · 132 · 164 % of the measured capacity) | – | ISTQB CT-PT §4.2.5; Little's law. Per thread: 7 requests / (0.49 s think + 0.011 s processing) ≈ 14.0 req/s; processing = 7 × 1.6 ms (probe, 1 thread). At the Load pace (0.29 req/s per user) step 5 equals ≈ 4 900 users |

### 1.2 Think-time and pacing

| Pause before | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| 02–07 (all steps) | the Load ranges (3–6, 1–3, 2–4, 3–6, 3–6, 4–8 s) × `think_scale` 0.02 → 60–120, 20–60, 40–80, 60–120, 60–120, 80–160 ms | | The Load ranges are an **assumption** (load.md §1.2); the plan keeps the same timers so that the workflow is identical |
| Sum per iteration | 0.32–0.66 s, mean 0.49 s | – | Computed |
| Distribution | uniform | | MS p&p ch. 13 (as Load) |
| Pause between iterations (pacing) | none | | As Load: each step has its own think-time |

### 1.3 Timeouts and other settings

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Connect timeout | 5 s | | **Assumption** (as Load) |
| Response timeout | 30 s | | **Assumption** (as Load). In this closed model a timeout is the only way an overloaded backend can produce an error, so it sets where the breaking point would appear. Not lowered to force errors; responses > 10 s (NN/g response times) are counted separately in the analysis |
| Action after a sampler error | Start Next Thread Loop | | Method: workflow.md §4, §5 (as Load) |
| Report view (listener) | Aggregate Report | | Brief §6 Task 1: a different report view per plan; Summary Report is used by Load. JMeter best practices §16.7: CLI run, listener loaded afterwards |
| Console summary, dashboard granularity, report folder | `-Jsummariser.interval=5`, `-Jjmeter.reportgenerator.overall_granularity=5000`; no `-f`, `results/stress/` and `reports/stress/` checked empty | | As Load (JMeter dashboard §14.2.2, §14.3). 5 s gives 16 points per step |
| Commands | Official: `jmeter -n -t test-plans/23120046_Stress_<YYYYMMDD>.jmx -l results/stress/23120046_Stress_<YYYYMMDD>.jtl -e -o reports/stress -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"` | | Same text in the plan comment |

## 2. How the Stress run is judged

Method: workflow.md §6 (Stress row). Each step is read on its **hold window** (the 60 s after its ramp-up), from the `.jtl` with `jtl_stats.py --window` (analyzing-performance-results). The values are set before the official run.

| Criterion | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Breaking point | the first step whose hold window has errors > 0 (failed assertion, 5xx, timeout); "not reached up to step 5" is a valid result | | Definition in workflow.md §6 ("the first errors"); no number to choose |
| Saturation point | the first step whose measured throughput is < 90 % of its offered load (§1.1) | | **Assumption** (the 90 %). The probe (§1.0) predicts it at step 3 or 4 |
| Maximum stable load | the highest step with 0 errors **and** p95 per label ≤ 2 × `p95_base` | | The Load criteria (load.md §2; the factor 2 is an **assumption**). This step becomes the soak load (PLAN.md Soak) |
| Refused logins (403) | counted after the run, reset documented only if > 0 | | workflow.md §5 point 2 |
| CPU / memory of the backend | recorded, not judged | | As Load (student, 30/11/2026); CPU read against one core (Node.js event loop) |

## 3. Baseline

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Baseline used | the Load baseline (30/11/2026 01:35:30 – 01:35:33, 1 thread, 100 iterations, 0 errors; `p95_base` per label in load.md §3) | | **Measurement:** same seven samplers and assertions (the Stress plan is a copy), same machine, same backend. A new baseline with the stair plan would need extra properties to switch off steps 2–5 (decision 5) |

## 4. Review of the AI-generated plan

### 4.1 Check runs

| Check | Result |
| --- | --- |

### 4.2 What the AI got wrong or missed

| # | What the AI got wrong or missed | Why (prompt quality / model limitation / endpoint characteristic) | Fix | Decided by |
| ---: | --- | --- | --- | --- |

## 5. Official run

| Item | Value |
| --- | --- |
| Start – end (ISO) | |
| Before the run | backend restarted at …; `results/stress/` and `reports/stress/` empty |
| Command | |
| `.jtl` | `results/stress/` |
| HTML report | `reports/stress/` |
| Screenshots | `evidence/stress/` |
| Refused logins (403) | count; reset documented only if > 0 |
