# Stress test (skill demo, read-heavy) – design and review

<!-- Stress testing ([SLIDE] p. 20): performance beyond the anticipated load, to find where the system stops keeping up. Test plan: test-plans/skill-demo/23120046_ReadHeavy_Stress_20261201.jmx, a new scenario of the reviewed Load plan (only the load profile, think_scale, durations and the listener differ). Method: workflow.md in this folder. Every number is justified with a short name from test-plans/design/sources.md, with the code (file:line), with a measurement, or is marked "assumption"; a design file is never the source of a number. Skill demo scope (CLAUDE.md "Skill demo"): this plan is generated and checked ("Same workflow" + one smoke run), never run officially. -->

**How to read the tables.** *AI proposal* = the value the agent proposes in the step "Parameters" (01/12/2026); it goes into the generated plan. *Final value* = the student's decision (01/12/2026: "đồng ý các đề xuất", every proposal kept, hold 60 s). A value without a source is marked **(assumption)**. All values are JMeter properties (`-Jstep_threads`, `-Jstep_rampup`, `-Jstep_hold`, `-Jthink_scale`).

## 1. Parameters

### 1.0 Capacity probe (measurement behind the load levels)

Purpose: the Load run offered ≈ 11 req/s with a backend CPU of 3 % on average (load.md §5), so it says nothing about where the backend stops keeping up. The probe measures that ceiling, so that the stress steps are placed around a measured value instead of a guess (k6 stress: "Only run stress tests after running average-load tests" – the Load run is done).

Run by the agent on 01/12/2026, 04:16–04:18 (+07): scratch copy of the reviewed Load plan (`scratch/skill-demo/review/fix_plan.jmx`, data path made absolute), `-Jthreads=N -Jrampup=0 -Jthink_scale=0 -Jduration=20`, freshly started backend before each run, statistics by `skills/analyzing-performance-results/scripts/jtl_stats.py --window 5`. Dry runs, not committed.

| Threads (no think-time) | Samples | Errors | Throughput, whole run (req/s) | Throughput, last two 5 s windows (req/s) | Avg (ms) | p95 (ms) | p99 (ms) | Max (ms) |
| ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| 1 | 27 272 | 0 | 1 372 | 1 578 · 1 970 | 0.54 | 1 | 2 | 47 |
| 4 | 44 771 | 0 | 2 251 | 2 667 · 2 667 | 1.61 | 3 | 5 | 59 |
| 16 | 43 829 | 0 | 2 204 | 2 574 · 2 490 | 7.04 | 11 | 18 | 82 |
| 64 | 46 076 | 0 | 2 314 | 2 598 · 2 653 | 27.3 | 40 | 67 | 162 |

Reading (proposed):

- **Capacity ≈ 2 600 req/s** on this machine (2 490–2 670 req/s in the last windows from 4 threads on). From 4 to 64 threads the throughput stays flat while the response time grows 17× (avg 1.61 → 27.3 ms): Little's law, 64 / 0.0273 s ≈ 2 340 req/s over the whole run, consistent with the warm-up included.
- **20 s is short:** every run still rises in its first 10 s (warm-up of JMeter and Node.js), so the whole-run throughput is lower than the capacity; the capacity is the range of the last windows.
- **No errors up to 64 threads.** The model is closed (a thread waits for its answer before it sends the next request), so an overloaded backend gives slower answers, not errors, until a request passes the 30 s response timeout. The breaking point may not be reached.
- **JMeter shares the machine** (CLAUDE.md): its CPU was not measured in this probe, so part of the ceiling may be the load generator.

### 1.1 Load profile

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| How the load is raised | **5 steps of threads**, each step a copy of the reviewed main Thread Group that starts later and runs until the end of the test (a staircase); Test Plan *Run Thread Groups consecutively* = false | **5 steps of threads**, each step a copy of the reviewed main Thread Group that starts later and runs until the end of the test (a staircase); Test Plan *Run Thread Groups consecutively* = false | ISTQB CT-PT §4.2.4: "steps (add 100 virtual users every five minutes)" is a load profile; k6 stress: load "higher than what the system experiences on average". JMeter 5.6.3 has no stepping thread group without plugins (none installed, CLAUDE.md); `think_scale` is a Test Plan variable, computed once at the start, so it cannot rise during a run |
| Threads per step | 20 | 20 **(assumption)** | **Assumption.** Chosen with `think_scale` so that the steps cross the measured capacity (§1.0): see "Offered load". No account limit (workflow.md §3) |
| Number of steps | 5 | 5 **(assumption)** | **Assumption.** 5 steps give 2 below, 1 at and 2 above the measured capacity |
| `think_scale` (multiplier) | **0.005** (mean think-time 44 ms per iteration instead of 8.75 s) | **0.005** (mean think-time 44 ms per iteration instead of 8.75 s) **(assumption)** | **Computed** with ISTQB CT-PT §4.2.5 ("System throughput = [number of virtual users] / ([processing time] + [think time])") so that step 3 (60 threads) offers the measured capacity: 2 600 / 60 = 43.3 req/s per thread → 2 / 43.3 = 46 ms per iteration → think-time ≈ 44 ms = 8.75 s × 0.005. k6 stress: "there's no fixed percentage". The value itself is an **assumption** (0.004 or 0.006 would shift the same steps). Why shorter pauses and not more users: at the Load pace (2 / 8.75 s = 0.23 req/s per user) the capacity would need ≈ 11 400 threads, more than one laptop running both JMeter and the backend can create |
| Ramp-up of each step | 20 s | 20 s | JMeter manual §3.1: "Start with Ramp-up = number of threads" → 20 threads, 20 s |
| Hold of each step | 60 s | 60 s **(assumption)** | **Assumption.** At step 1, 60 s give ≈ 26 000 samples per label (874 req/s × 60 s / 2), far more than p95 / p99 need. The k6 load rule (steady state ≥ 5 × ramp-up) would give 100 s per step and a 600 s run |
| Step length | 80 s (20 s ramp-up + 60 s hold) | – | Computed |
| Start delay of step i (i = 1 … 5) | (i − 1) × 80 s: 0, 80, 160, 240, 320 s | – | Computed |
| Duration of step i (`ThreadGroup.duration`, includes its ramp-up) | (6 − i) × 80 s: 400, 320, 240, 160, 80 s | – | Computed: every step ends at 400 s, the end of the test |
| Total duration | 400 s (6 min 40 s) | – | Computed: 5 × 80 s |
| Ramp-down | none: all steps stop together at 400 s | none: all steps stop together at 400 s **(assumption)** | **Assumption.** k6 stress ends with a ramp-down; the return to normal after a burst is what the Spike scenario measures (workflow.md §5) |
| Loops | infinite (`-1`), ended by each step's duration | infinite (`-1`), ended by each step's duration | Follows from time-based steps (as Load) |
| Offered load per step (computed, not chosen) | 874 · 1 749 · 2 623 · 3 497 · 4 372 req/s (= 34 · 67 · 101 · 134 · 168 % of 2 600 req/s) | – | ISTQB CT-PT §4.2.5; Little's law. Per thread: 2 requests / (0.04375 s think + 0.002 s processing) = 43.7 req/s; processing 2 × ≈ 1 ms (Load baseline, load.md §3 measurement) |
| Size of the results (estimate) | ≈ 800 000 samples, ≈ 120 MB `.jtl` | – | Computed from the offered load, capped at the capacity from step 3 on, × 155 bytes per CSV row (Load `.jtl`: size / 3 670 lines, measured). Not run officially in the skill demo; stated so the student can judge the hold |

### 1.2 Think-time and pacing

| Pause before | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| 01 Search products | the Load range 2–8 s × 0.005 → 10–40 ms | the Load range 2–8 s × 0.005 → 10–40 ms **(assumption)** | The Load range is an **assumption** (load.md §1.2); the plan keeps the same timers (same workflow), only the multiplier changes |
| 02 Product detail | 1.5–6 s × 0.005 → 8–31 ms (offset 7.5 → 8 ms and range 22.5 → 23 ms, rounded half up by the plan's `round()`) | 1.5–6 s × 0.005 → 8–31 ms (offset 7.5 → 8 ms and range 22.5 → 23 ms, rounded half up by the plan's `round()`) **(assumption)** | Same as above |
| Sum per iteration | 18–71 ms, mean ≈ 44.5 ms | – | Computed |
| Distribution | uniform | uniform | MS p&p ch. 13 (as Load) |
| Pause between iterations (pacing) | none | none **(assumption)** | As Load (**assumption**) |

### 1.3 Timeouts and other settings

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Connect / response timeout | 5 s / 30 s | 5 s / 30 s **(assumption)** | **Assumption**, unchanged from the reviewed Load plan (same HTTP Request Defaults). In a closed model an overloaded backend first shows as slow answers; 30 s turns a hung request into an error |
| Action after a sampler error | Start Next Thread Loop | Start Next Thread Loop | workflow.md §3, unchanged |
| Report view (listener) | Aggregate Report | Aggregate Report | One row per label with p90 / p95 / p99, error % and throughput – the figures that show saturation; distinct from Load (Summary Report), as proposed in load.md §1.3. Per-step figures come from `jtl_stats.py --window` (the steps share the sampler labels, so the listener merges them) |
| Console summary, dashboard granularity, percentile window, report folder | as Load: `-Jsummariser.interval=5`, `-Jjmeter.reportgenerator.overall_granularity=5000`, `-Jjmeter.reportgenerator.statistic_window=-1`; `mkdir -p results/skill-demo/stress reports/skill-demo` first; no `-f`, no `sample_filter` | as Load: `-Jsummariser.interval=5`, `-Jjmeter.reportgenerator.overall_granularity=5000`, `-Jjmeter.reportgenerator.statistic_window=-1`; `mkdir -p results/skill-demo/stress reports/skill-demo` first; no `-f`, no `sample_filter` | Same sources as load.md §1.3 (JMeter dashboard §14.2.2, §14.3; JMeter properties reference). `statistic_window=-1` matters here: ≈ 400 000 samples per label, far above the default window of 20 000 |

## 2. How the run would be judged

Method: workflow.md §5 (Stress row). Per step = one 80 s window (`jtl_stats.py --window 80`).

| Criterion | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Saturation point | the first step whose throughput is < 90 % of its offered load | the first step whose throughput is < 90 % of its offered load **(assumption)** | Definition: throughput stops following the offered load (workflow.md §5). **90 % is an assumption** (no source) |
| Breaking point | the first step with errors (any failed assertion or timeout) | the first step with errors (any failed assertion or timeout) | workflow.md §5 ("the first errors") |
| Maximum stable load | the highest step with 0 errors and p95 per label ≤ max(2 × `p95_base`, 100 ms) | the highest step with 0 errors and p95 per label ≤ max(2 × `p95_base`, 100 ms) **(assumption)** | 100 ms: NN/g response times, 0.1 s is "about the limit for having the user feel that the system is reacting instantaneously". `p95_base` = 3.00 / 2.95 ms (Load baseline `.jtl`, 01/12/2026 03:59), so the 100 ms floor applies. The factor 2 is an **assumption** |

## 3. Baseline

N/A – the Stress scenario uses the single-user baseline measured for the same plan workflow (`scratch/skill-demo/load-baseline.jtl`, 01/12/2026 03:59:35–03:59:36, p95 3.00 / 2.95 ms; recorded in load.md §3). A new baseline would measure the same requests on the same code.

### Official run command (documented only; not run in the skill demo)

Before it: `mkdir -p results/skill-demo/stress reports/skill-demo`; then `results/skill-demo/stress/` must be empty and `reports/skill-demo/stress/` must not exist. No `-f`.

```bash
jmeter -n -t test-plans/skill-demo/23120046_ReadHeavy_Stress_20261201.jmx \
  -l results/skill-demo/stress/23120046_ReadHeavy_Stress_20261201.jtl \
  -e -o reports/skill-demo/stress \
  -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 \
  -Jjmeter.reportgenerator.statistic_window=-1
```

## 4. Review of the AI-generated plan

Skill demo scope: the "Same workflow" check and one smoke run only (CLAUDE.md "Skill demo"). Filled in the step "Review the plan".

### 4.1 Check runs

| Check | Result |
| --- | --- |
| Same workflow (element names and samplers against the reviewed Load plan) | 01/12/2026, plan as generated (commit ebbdb43). `diff <(grep -o 'testname="[^"]*"' …Load….jmx \| sort -u) <(grep -o 'testname="[^"]*"' …Stress….jmx \| sort -u)`: the names differ only in the Test Plan name, the main thread groups (`Load – read-heavy virtual users` → `Stress step 1…5 – read-heavy virtual users`) and the listener (`Summary Report (Load report view)` → `Aggregate Report (Stress report view)`). `grep -o '<HTTPSamplerProxy [^>]*testname="[^"]*"' … \| sort \| uniq -c`: `01 Search products` 5, `02 Product detail` 5 = once per main thread group (no setUp). Content check beyond the names (Python, agent): each of the 5 step subtrees is character-for-character the subtree of the reviewed Load thread group (samplers, timers, extractor, assertions), and the plan-level elements (HTTP Request Defaults, header, CSV Data Set, variables) are identical apart from the name, the comment and the `think_scale` default (0.005) |
| Smoke | Scratch copy (data path absolute), staircase scaled down with properties only: `-Jstep_threads=2 -Jstep_rampup=1 -Jstep_hold=4` (step length 5 s, total 25 s), `think_scale` default 0.005, fresh backend (04:22:13–04:22:43): 6 265 samples, **0 errors**, p95 2 ms on both labels. Steps started at 0.0 · 4.9 · 9.9 · 15.0 · 20.0 s and all ran until 24.9 s (they overlap, `serialize_threadgroups` = false works); threads per 5 s window 3 · 5 · 7 · 9 · 10; throughput 77 · 162 · 251 · 346 · 422 req/s ≈ 42 req/s per thread, close to the computed 43.7 req/s (§1.1) |

### 4.2 What the AI got wrong or missed

| # | What the AI got wrong or missed | Why (prompt quality / model limitation / endpoint characteristic) | Fix | Decided by |
| ---: | --- | --- | --- | --- |
| – | Nothing found by the two checks of the skill demo scope (Same workflow, smoke). Not checked here (scope, CLAUDE.md "Skill demo"): a full-length run, the report view in the GUI, the run command run twice | – | – | Student, 01/12/2026 (scope) |

## 5. Official run

N/A – not run in the skill demo (CLAUDE.md "Skill demo": Stress and Spike are generated and checked only).
