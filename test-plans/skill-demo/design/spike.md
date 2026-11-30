# Spike test (skill demo, read-heavy) – design and review

<!-- Spike testing ([SLIDE] p. 22): the response to a sudden burst of load and the return to the steady state afterwards. Test plan: test-plans/skill-demo/23120046_ReadHeavy_Spike_20261201.jmx, a new scenario of the reviewed Load plan (only the load profile, think_scale, durations and the listener differ). Method: workflow.md in this folder. Every number is justified with a short name from test-plans/design/sources.md, with the code (file:line), with a measurement, or is marked "assumption"; a design file is never the source of a number. Skill demo scope (CLAUDE.md "Skill demo"): this plan is generated and checked ("Same workflow" + one smoke run), never run officially. -->

**How to read the tables.** *AI proposal* = the value the agent proposes in the step "Parameters" (01/12/2026); it goes into the generated plan. *Final value* = the student's decision (01/12/2026: "đồng ý các đề xuất", every proposal kept). A value without a source is marked **(assumption)**. All values are JMeter properties (`-Jbase_threads`, `-Jbase_rampup`, `-Jburst_threads`, `-Jburst_rampup`, `-Jpre_burst`, `-Jburst_hold`, `-Jrecovery`, `-Jthink_scale`).

**Measurement used below:** the capacity probe of the Stress design, 01/12/2026 04:16–04:18 – ≈ 2 600 req/s (2 490–2 670 req/s in the last 5 s windows from 4 to 64 threads), 0 errors up to 64 threads; 4 threads without think-time: p95 3 ms (stress.md §1.0 records the runs).

## 1. Parameters

### 1.1 Load profile

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| How the load is raised | **Two copies of the reviewed main Thread Group running at the same time**: *Spike base* (low load for the whole test) and *Spike burst* (many threads, startup delay = pre-burst length, no ramp-up, short duration); Test Plan *Run Thread Groups consecutively* = false | **Two copies of the reviewed main Thread Group running at the same time**: *Spike base* (low load for the whole test) and *Spike burst* (many threads, startup delay = pre-burst length, no ramp-up, short duration); Test Plan *Run Thread Groups consecutively* = false | k6 spike: load "increases to extremely high loads in a very short or non-existent ramp-up time", with "no plateau period or is very brief"; ISTQB CT-PT §1.2: "sudden bursts of peak loads and return afterwards to a steady state". Built-in thread groups only (no plugins, CLAUDE.md) |
| `think_scale` (multiplier) | **0.005**, as Stress | **0.005**, as Stress **(assumption)** | **Assumption**, same reason as stress.md §1.1: it is one Test Plan variable for both thread groups, and at the Load pace (0.23 req/s per user) the burst could not come near the measured capacity with a laptop's thread count. Per thread: 2 / (0.04375 s + 0.002 s) = 43.7 req/s (ISTQB CT-PT §4.2.5) |
| Base threads | 5 | 5 **(assumption)** | **Assumption.** Offered 5 × 43.7 ≈ 219 req/s ≈ 8 % of the measured capacity, so the base alone stays far below saturation and its p95 is a clean pre-burst reference (probe: 4 threads at full speed, p95 3 ms) |
| Burst threads | 95 (peak 100 threads) | 95 (peak 100 threads) **(assumption)** | **Assumption** for the size; the peak equals the top step of the Stress plan (5 × 20 = 100 threads, stress.md §1.1), so the burst reaches the same highest load the project defines. No account limit (workflow.md §3) |
| Ramp-up of the base | 5 s | 5 s | JMeter manual §3.1: "Start with Ramp-up = number of threads" → 5 threads, 5 s |
| Ramp-up of the burst | 0 s (all 95 threads start together) | 0 s (all 95 threads start together) | k6 spike: "a very short or non-existent ramp-up time" |
| Pre-burst length (base only; = startup delay of the burst) | 60 s | 60 s **(assumption)** | **Assumption.** After the base ramp-up, 55 s = 11 windows of 5 s, ≈ 12 000 samples, give the reference p95 of §2 |
| Burst length (`ThreadGroup.duration` of the burst, ramp-up 0) | 30 s | 30 s **(assumption)** | k6 spike: "no plateau period or is very brief"; the value is an **assumption**: 6 windows of 5 s, enough to read the p95 and the errors during the burst |
| Recovery length (base only, after the burst) | 180 s | 180 s **(assumption)** | **Assumption.** 6 × the burst length, so that a slow return is still inside the run; a recovery not reached by then is reported as "not recovered within 180 s" |
| Duration of the base (`ThreadGroup.duration`, includes its ramp-up) | 270 s | – | Computed: 60 + 30 + 180 s; the base runs from the start to the end of the test |
| Total duration | 270 s (4 min 30 s) | – | Computed |
| Ramp-down of the burst | none: the burst threads stop at 90 s (end of their duration) | none: the burst threads stop at 90 s (end of their duration) | k6 spike / ISTQB CT-PT §1.2: a sudden end of the peak, then the return to the steady state (the base) |
| Loops | infinite (`-1`), ended by each thread group's duration | infinite (`-1`), ended by each thread group's duration | As Load and Stress |
| Offered load (computed, not chosen) | base ≈ 219 req/s; peak ≈ 4 372 req/s (100 threads) = 20 × the base, ≈ 1.7 × the measured capacity | – | ISTQB CT-PT §4.2.5; Little's law; capacity from the probe |
| Size of the results (estimate) | ≈ 59 000 base samples + ≈ 78 000 during the burst (capped at the capacity) ≈ 137 000 samples, ≈ 21 MB `.jtl` | – | Computed × 155 bytes per CSV row (Load `.jtl`, measured) |

### 1.2 Think-time and pacing

| Pause before | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| 01 Search products | 2–8 s × 0.005 → 10–40 ms | 2–8 s × 0.005 → 10–40 ms **(assumption)** | The Load ranges are an **assumption** (load.md §1.2); same timers as the reviewed Load plan, only the multiplier changes |
| 02 Product detail | 1.5–6 s × 0.005 → 8–31 ms (rounded half up by the plan) | 1.5–6 s × 0.005 → 8–31 ms (rounded half up by the plan) **(assumption)** | Same as above (**assumption**) |
| Distribution | uniform | uniform | MS p&p ch. 13 (as Load) |
| Pause between iterations (pacing) | none | none **(assumption)** | As Load (**assumption**) |

### 1.3 Timeouts and other settings

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Connect / response timeout | 5 s / 30 s | 5 s / 30 s **(assumption)** | **Assumption**, unchanged from the reviewed Load plan |
| Action after a sampler error | Start Next Thread Loop | Start Next Thread Loop | workflow.md §3, unchanged |
| Report view (listener) | Response Time Graph, interval 1 000 ms, labels `^0[12] .*` | Response Time Graph, interval 1 000 ms, labels `^0[12] .*` **(assumption)** | JMeter component reference §18.3.13 (Response Time Graph): a line chart of the response time over the test, per label, with a label filter by regular expression – it shows the burst and the return in time, which Summary Report (Load) and Aggregate Report (Stress) cannot. Distinct from both. Interval 1 s: **assumption** (one point per second, 270 points) |
| Console summary, dashboard granularity, percentile window, report folder | as Load: `-Jsummariser.interval=5`, `-Jjmeter.reportgenerator.overall_granularity=5000`, `-Jjmeter.reportgenerator.statistic_window=-1`; `mkdir -p results/skill-demo/spike reports/skill-demo` first; no `-f`, no `sample_filter` | as Load: `-Jsummariser.interval=5`, `-Jjmeter.reportgenerator.overall_granularity=5000`, `-Jjmeter.reportgenerator.statistic_window=-1`; `mkdir -p results/skill-demo/spike reports/skill-demo` first; no `-f`, no `sample_filter` | Same sources as load.md §1.3 |

## 2. How the run would be judged

Method: workflow.md §5 (Spike row). Windows of 5 s (`jtl_stats.py --window 5`), time 0 = first sample.

| Criterion | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Pre-burst reference | p95 of the base from 5 s to 60 s | p95 of the base from 5 s to 60 s | After the base ramp-up, before the burst (§1.1) |
| Errors during and after the burst | count per window, reported | count per window, reported | workflow.md §5 ("errors during and after a sudden burst") |
| Recovery | the first time after 90 s from which 3 consecutive windows have 0 errors and p95 ≤ max(2 × the pre-burst p95, pre-burst p95 + 5 ms) | the first time after 90 s from which 3 consecutive windows have 0 errors and p95 ≤ max(2 × the pre-burst p95, pre-burst p95 + 5 ms) **(assumption)** | workflow.md §5 ("whether latency returns to its pre-burst level"); ISTQB CT-PT §1.2 ("return afterwards to a steady state"). The factor 2, the + 5 ms floor and the 3 windows are **assumptions**; the + 5 ms floor for the same reason as load.md §2 (JMeter records whole milliseconds and the reference p95 is a few ms) |

## 3. Baseline

N/A – the reference of this scenario is its own pre-burst window (§2); the single-user baseline of the same requests is in load.md §3.

### Official run command (documented only; not run in the skill demo)

Before it: `mkdir -p results/skill-demo/spike reports/skill-demo`; then `results/skill-demo/spike/` must be empty and `reports/skill-demo/spike/` must not exist. No `-f`.

```bash
jmeter -n -t test-plans/skill-demo/23120046_ReadHeavy_Spike_20261201.jmx \
  -l results/skill-demo/spike/23120046_ReadHeavy_Spike_20261201.jtl \
  -e -o reports/skill-demo/spike \
  -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 \
  -Jjmeter.reportgenerator.statistic_window=-1
```

## 4. Review of the AI-generated plan

Skill demo scope: the "Same workflow" check and one smoke run only (CLAUDE.md "Skill demo"). Filled in the step "Review the plan".

### 4.1 Check runs

| Check | Result |
| --- | --- |
| Same workflow (element names and samplers against the reviewed Load plan) | 01/12/2026, plan as generated (commit 5be5c7f). `diff` of the sorted `testname` lists: the names differ only in the Test Plan name, the main thread groups (`Load – read-heavy virtual users` → `Spike base – …`, `Spike burst – …`) and the listener (`Summary Report (Load report view)` → `Response Time Graph (Spike report view)`). `uniq -c` of the HTTP samplers: `01 Search products` 2, `02 Product detail` 2 = once per main thread group (no setUp). Content check (Python, agent): the base and the burst subtrees are character-for-character the subtree of the reviewed Load thread group; the plan-level elements are identical apart from the name, the comment and the `think_scale` default (0.005) |
| Smoke | Scratch copy (data path absolute), scaled down with properties only: `-Jbase_threads=2 -Jbase_rampup=1 -Jburst_threads=5 -Jpre_burst=5 -Jburst_hold=5 -Jrecovery=10` (total 20 s), `think_scale` default 0.005, fresh backend (04:29:14–04:29:38): 2 659 samples, **0 errors**, p95 3 ms on both labels. Base threads ran 0.0–19.8 s, burst threads 4.9–9.9 s (startup delay and duration as set); throughput per 5 s window 81 · 288 · 83 · 82 req/s (≈ 41 req/s per thread, computed 43.7) – the burst rises and the load returns to the base |
| Base alone (skill check for a burst over a base load) | N/A – not run (student, 01/12/2026): outside the skill demo scope (CLAUDE.md "Skill demo": Same workflow + one smoke run), and the plan is never run officially, so the check would change no conclusion |

### 4.2 What the AI got wrong or missed

| # | What the AI got wrong or missed | Why (prompt quality / model limitation / endpoint characteristic) | Fix | Decided by |
| ---: | --- | --- | --- | --- |
| – | Nothing found by the two checks of the skill demo scope (Same workflow, smoke). Not checked here (scope, CLAUDE.md "Skill demo"): a full-length run, Base alone, the report view in the GUI, the run command run twice | – | – | Student, 01/12/2026 (scope) |

## 5. Official run

N/A – not run in the skill demo (CLAUDE.md "Skill demo": Stress and Spike are generated and checked only).
