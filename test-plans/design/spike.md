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
| Recovered | the first 5 s window after 90 s from which **3 consecutive windows** have 0 errors and p95 ≤ **2 × `p95_pre`** | 3 consecutive 5 s windows with 0 errors and p95 ≤ **max(2 × `p95_pre`, the highest p95 of the pre-burst windows 10–60 s)** (assumption) (decision 3, Review 2) | **Assumption** (the factor and the 3 windows). The second term (plan review, Review 2): the limit is never tighter than the level the base already showed before the burst, so a single slow window of the base is not read as "not recovered"; it is computed from the same run, before the recovery is read. Base-only control run (§4.1): per-window p95 4–5 ms, `p95_pre` 5 ms → expected limit 10 ms. × 1.2 was the earlier assumption in sources.md; at an expected `p95_pre` of ≈ 6 ms (Stress check run recorded in stress.md §5: 8 threads, p95 6 ms), 1.2 × gives 7.2 ms, inside the 1 ms rounding of the samples (the same problem as Stress decision R1). 2 × is the factor of the Load criterion. 3 windows (15 s) so that one quiet window is not taken for a recovery. Options in decision 3 |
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

### 4.1 Check runs (30/11/2026, agent, scratch copies of the plan, fresh backend before each run unless stated, not committed)

Each run used a scratch copy with absolute data paths (`sed "s#\.\./data/#$PWD/data/#g"`), except "Run command", which ran the plan file itself in a scratch work folder (`test-plans/`, `data/`, `results/`, `reports/`). Short settings are overrides on the command line; the plan defaults were not changed.

| Check | Result |
| --- | --- |
| Smoke (18:23:49–18:23:57): `-Jbase_threads=1 -Jbase_rampup=0 -Jburst_threads=2 -Jpre_burst=3 -Jburst_hold=5 -Jrecovery=3 -Jthink_scale=0 -Jloops=2` | 101 setUp samples (fresh-database check + 100 registrations) and 42 measured samples (3 threads × 2 iterations × 7), **0 errors**; the base thread starts at 0.0 s, the 2 burst threads at 3.0 s (= `pre_burst`) |
| Burst timing, both thread groups in parallel | Shortened spike (18:24:08–18:24:53, `-Jpre_burst=15 -Jburst_hold=10 -Jrecovery=15`, plan defaults otherwise: 5 + 95 threads, `think_scale` 0.02, burst ramp-up 0): the 95 burst threads start between 15.01 and 15.08 s (ramp-up 0 works); the last burst sample starts at 25.07 s and ends at 25.13 s, so 83 burst samples (of 6 956) end after the burst's end, by at most 0.13 s; the base runs 0–40 s. Highest active-thread count (`na`) per 5 s window: 5 · 5 · 5 · 100 · 100 · 66 · 5 · 5 (the 66 = burst threads finishing their last request). `serialize_threadgroups` = false works. The burst ends mid-iteration, so its per-label counts fall from `01` to `07` (1 052 → 962): expected, not an error |
| Base only, full length (control, plan review Review 1; 18:31:42–18:36:16): `-Jburst_threads=0`, all other plan defaults (5 threads, 270 s), not recorded, with `pidstat -u -r -p <backend PID> 1` and `vmstat 1` | Purpose: show that the base alone stays at its level for the whole run, so that a slower system after the burst can be put down to the burst and not to the slowdown over time seen in Stress (stress.md §5). Result: 18 615 measured samples, **0 errors**, 0 refused logins, 68.8 req/s. `jtl_stats.py --exclude '^00 ' --from <s> --to <s>`, p95 Total: 10–60 s **5 ms** (= the expected `p95_pre`), 60–90 s 5 ms, 90–270 s 4 ms; `--window 5`: 67–71 req/s and p95 4–5 ms in every window from 5 s on (6 ms in 0–5 s, the ramp-up). Backend `node` CPU 11 % median, 23 % max (one core = 100 %); RSS 73 → 122 MB; iowait 0–1 %. **Reading:** no slowdown over 270 s at the base load, so the recovery criterion of §2 compares like with like. The `.jtl` is kept in `scratch/spike-control/control.jtl` (git-ignored) for the listener check below; an unchanged copy is committed as `results/checks/spike_base_only_control.jtl`, because the AI-analysis review uses it (analysis/ai_analysis_review.md §2 row 3) |
| One account per thread | Same run, XML output with `-Jjmeter.save.saveservice.output_format=xml -Jjmeter.save.saveservice.samplerData=true`: **100 threads of 2 thread groups → 100 different e-mails**, one e-mail per thread in every step; the base gets accounts 001–005 (it reads the file first), the burst 006–100; 9 264 measured samples, 0 errors |
| Think-time | Multiplier 0 (smoke): no pause. Multiplier 0.02 (shortened spike), gap between a sample's end and the next sample's start, per label (ms, min / median / max, ≈ 1 300 gaps each): 02 60 / 89 / 169 (range 60–120) · 03 20 / 39 / 61 (20–60) · 04 40 / 61 / 136 (40–80) · 05 60 / 89 / 121 (60–120) · 06 60 / 90 / 120 (60–120) · 07 80 / 120 / 162 (80–160). Timers are before their sampler; the minimum always equals the lower bound. The maximum is up to 56 ms above the upper bound (Stress: 29 ms), during the burst: the gap also holds JMeter's own work between two samples on the machine it shares with the backend (the limitation already decided for Stress, stress.md §6 Review 3) |
| Assertions fail on wrong answers | **Not re-run: covered** (student, 30/11/2026, Review 5; as decided for Stress, stress.md §6 Review 2). The two thread-group subtrees are byte-identical to the reviewed Load plan's (same assertions, extractors, timers; checked when the plan was generated); the Load check runs (load.md §4.1) showed each content assertion failing on its wrong answer |
| Lockout (18:25:24): fresh-database check disabled in the scratch copy; `w6.user001@perf.test` registered and locked with 2 wrong logins (`curl`) before the run; `-Jbase_threads=1 -Jbase_rampup=0 -Jburst_threads=1 -Jpre_burst=1 -Jburst_hold=2 -Jrecovery=1 -Jthink_scale=0 -Jloops=1` | `03 Login` of the base thread (account 001): **403, failure message `LOCKED (403): account locked by the FR-02 lockout`** in the CSV `.jtl`; the iteration ended there (no `04`–`07` for that thread); the burst thread (account 002) ran `01`–`07` with 200 |
| Stale state (18:23:57–18:24:01): smoke run again on the same backend | the test stopped after 1 sample: `00 setUp check fresh database` → `DATABASE NOT FRESH: the first test account already exists – restart the backend before the run`; no measured sample |
| Run command (18:25:40–18:25:57): the official command text taken from the plan comment, run as is twice in the work folder with `-Jbase_threads=2 -Jburst_threads=4 -Jpre_burst=3 -Jburst_hold=3 -Jrecovery=3` appended | Run 1: 371 measured samples, 0 errors, `.jtl` and HTML report written; the report's p90 / p95 / p99, max, samples and errors equal `jtl_stats.py --exclude '^00 '` (8 rows incl. Total, 0 differences; `statistic_window=-1` in `jmeter.log`). Run 2: `Cannot write to '…/reports/spike' as folder is not empty`, nothing run, the `.jtl` unchanged (473 lines), **exit code 0** (as Stress). As planned: the folders are checked empty before the official run (no `-f`) |
| Numbers | Every row of §1–§3 has a source of sources.md, the code, a measurement (the official Stress run) or **(assumption)** in the Final value; the Spike rows are in sources.md §3. The official command is written twice (plan comment, §1.3): identical text (compared character by character when the plan was generated) |
| Same workflow (new scenario only) | `diff` of the sorted element names against `23120046_Load_20261129.jmx`: only the test-plan name, the 2 thread groups (`Spike base`, `Spike burst` instead of `Load – W6 virtual users`) and the listener (`Response Time Graph (Spike report view)` instead of `Summary Report (Load report view)`) differ. `01`–`07` appear twice each (once per thread group), `00 setUp …` once. Byte comparison: both subtrees, the variables, HTTP Request Defaults, header manager and setUp group equal the Load plan's (with `think_scale` default 0.02) |
| Response Time Graph listener | Agent: not checked in the GUI (CLI only). Its property names (`RespTimeGraph.interval`, `…seriesselection`, `…seriesselectionmatchlabel`, `…seriesselectionregexp`) were taken from `ApacheJMeter_components.jar` of JMeter 5.6.3; the plan loads in CLI without a warning. **To check before the official run** (Review 3): the student opens the plan in the GUI, loads the `.jtl` of the base-only control run into the listener (*Browse…*, without saving the plan) and checks that the graph shows the 7 lines `01`–`07` and no `00 setUp` line. A wrong setting found then is fixed before the run, so the submitted plan is the plan that ran. **Done by the student, 30/11/2026 (reported 18:44):** `scratch/spike-control/control.jtl` loaded into the listener, the graph shows the **7 lines `01`–`07`**, and the plan was not saved, so it is unchanged |

### 4.2 What the AI got wrong or missed

The `.jmx` itself has no defect: every check gave the expected result, so the plan is not changed. The findings below are in the way the run is judged (§2) and in the order of the checks; they were found in a second review of the plan and of this file (agent, 30/11/2026, after the commit of the first review). The think-time overshoot (up to 56 ms during the burst) is the limitation already recorded for Stress, not a plan defect.

| # | What the AI got wrong or missed | Why (prompt quality / model limitation / endpoint characteristic) | Fix | Decided by |
| ---: | --- | --- | --- | --- |
| 1 | The recovery criterion compares the latency after the burst with the latency before it, but nothing showed that the base alone keeps its level for 270 s. Stress slowed down by itself after 75 s at a constant load (stress.md §5), and the base writes about as many samples (≈ 19 000) as Stress step 1 had when it slowed down, so a "not recovered" could not be put down to the burst | Prompt quality: the skill's Spike reading ("back within the tolerance of its pre-burst level") does not ask to show that the pre-burst level holds without the burst; the Stress result that makes it necessary was in this file | Base-only control run with `-Jburst_threads=0`, before the official run (§4.1): flat, p95 4–5 ms per window, 0 errors. Skill: a "Spike: base alone" check in the review table | Student, 30/11/2026 (Review 1); cause: student, 01/12/2026 |
| 2 | The recovery limit 2 × `p95_pre` (≈ 10–12 ms) was not compared with the spread of the base's own 5 s windows: one slow window of the base would already break it, so the run could show "not recovered" while the system behaves as before the burst | Prompt quality: the skill asks for a tolerance set by the tester, not for a check that the tolerance holds on the pre-burst windows | §2 "Recovered": limit = max(2 × `p95_pre`, the highest pre-burst window p95), set before the run. Skills: the same rule in the Spike reading | Student, 30/11/2026 (Review 2); cause: student, 01/12/2026 |
| 3 | The Response Time Graph listener was left "to check when the student loads the official `.jtl`": a wrong setting found then would mean fixing the plan after its run, and the submitted plan would not be the plan that ran | Model limitation: the AI saw that the GUI check was missing but placed it after the run, without weighing that a plan is not changed after its run | §4.1 "Response Time Graph listener": checked by the student in the GUI on the control `.jtl` before the official run. Skill: a listener check in the review table | Student, 30/11/2026 (Review 3); cause: student, 01/12/2026 |
| 4 | The run steps given to the student for the report view (open the plan, *Browse…* the `.jtl`, *Display Graph*) left out *Apply interval* and *Apply filter*. The Settings tab showed the plan's values (1 000 ms, `^0[1-7] .*`), but the graph of the official `.jtl` was drawn with 10 s points and with the two `00 setUp` lines (screenshot `evidence/spike/response_time_graph.png`). Found after the official run | Model limitation: the AI had read JMeter component reference §18.3.13 ("Before display the graph, click on Apply interval button", the same for the filter) but did not carry it into the run steps | No plan change (the values in the plan are right). The student loads the `.jtl` again, clicks *Apply interval* and *Apply filter*, then *Display Graph*, and replaces the screenshot; the plan is opened as a scratch copy, so closing the GUI cannot save over it. Done 19:30 (`evidence/spike/response_time_graph.png`) | Student, 30/11/2026 (Run 3); cause: student, 01/12/2026 |

## 5. Official run

Run by the student, recorded for the demo video (brief §6 Task 1). The two screenshots of the run are frames of that recording (`/home/hg/2026-11-30 19-10-58.mp4`, local, not committed), taken by the agent with `ffmpeg` without changing them; the report screenshots were taken by the student (19:19, 19:30).

| Item | Value |
| --- | --- |
| Start – end (ISO) | 2026-11-30T19:12:03+07:00 – 2026-11-30T19:16:33+07:00 (first and last sample in the `.jtl`; console "Starting standalone test @ 2026 Nov 30 19:12:02") |
| Before the run | Backend freshly started (`node server.js`, PID 2422044 in `htop`); `00 setUp check fresh database` answered 404 and passed; `ls -A results/spike reports/spike` → "No such file or directory" for both (recording, 19:17 frame) |
| Command | `jmeter -n -t test-plans/23120046_Spike_20261130.jmx -l results/spike/23120046_Spike_20261130.jtl -e -o reports/spike -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 -Jjmeter.reportgenerator.statistic_window=-1 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"` (§1.3) |
| `.jtl` | `results/spike/23120046_Spike_20261130.jtl`: 33 137 rows (1 setUp check + 100 registrations, all passed, + 33 036 measured), at most 100 active threads |
| HTML report | `reports/spike/` (measured labels `01`–`07`). Its p90 / p95 / p99, max, samples and errors equal `jtl_stats.py --exclude '^00 '` (8 rows incl. Total, 0 differences) |
| Screenshots | `evidence/spike/official_run_burst_jmeter_htop.png` (19:13, `Active: 100`, ≈ 750 req/s per 6 s on the console, `node` 38 % CPU) · `evidence/spike/official_run_after_burst_jmeter_htop.png` (19:14, `Active: 5 Started: 100 Finished: 95`, ≈ 61 req/s, `node` 5 % CPU) · `evidence/spike/response_time_graph.png` (student, 19:30:45: the `.jtl` in the Spike report view, opened from a scratch copy of the plan, after *Apply interval* and *Apply filter*: 1 s points, the 7 lines `01`–`07`, peak ≈ 1.6 s at 19:13:27–19:13:33, then a flat line a little above the pre-burst level; it replaces the 19:19:29 screenshot drawn with 10 s points and the two `00 setUp` lines, §4.2 row 4) · `evidence/spike/html_report_dashboard.png` (student, 19:19:44: HTML report, filter `^0[1-7] .*`, Statistics Total 33 036 samples, 0 errors, p95 180 ms) |
| Refused logins (403) | **0** (`grep -c ',03 Login,403,'` on the `.jtl`); no reset steps needed (workflow.md §5) |
| Plan after the run | JMeter GUI saved the plan when it was closed (listener file name set to the official `.jtl`, GUI attribute changes); the agent restored the committed plan with `git checkout` (the saved copy is kept in the local scratch folder). The submitted plan is the plan that ran |

**Result per period** (§2). Commands: `python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/spike/23120046_Spike_20261130.jtl --exclude '^00 ' --from <s> --to <s>` and `--window 5`.

| Period | Threads | Measured (req/s) | Errors | p95 Total (ms) | Max (ms) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pre-burst 10–60 s | 5 | 68.8 | 0 / 3 438 | **5.0** (= `p95_pre`); windows 5–6 | 12 |
| Burst 60–90 s | 100 | 576.2 | 0 / 17 948 | 218 | 2 129 |
| — of which 60–80 s (`--window 5`) | 100 | 725–753 per window | 0 | 140–205 | – |
| — of which 80–90 s | 100 | 485 → 145 | 0 | 1 133 → 1 532 | – |
| After the burst 90–270 s | 5 | 61.7 | 0 / 11 100 | **30** | 1 139 |
| — of which 180–270 s | 5 | 62.1 | 0 / 5 587 | 29 | 72 |

p95 per label, pre-burst → after the burst (ms): `01 Forgot password` 6.4 → 48.7 · `02 Reset password` 6.0 → 30.7 · `03 Login` 3 → 18 · `04 Search products` 3 → 15 · `05 Product detail` 2 → 15 · `06 Add to cart` 2 → 1 · `07 Checkout` 6 → 31. The labels that write to SQLite (`01`, `02`, `07`; stress.md §5) are 5–8 × slower, the reads `04`, `05` (which wait on the same `sqlite3` connection) 5–7 ×; `06 Add to cart`, which keeps the cart in memory (`server.js:293`), is unchanged.

**Recovery** (§2): limit = max(2 × `p95_pre`, the highest pre-burst window p95) = max(2 × 5.0, 6.0) = **10 ms**. After 90 s no 5 s window comes under it: the per-window p95 stays between 25.6 and 45.3 ms (and 34.5 ms in 90–95 s) up to the end, with no downward trend (90–180 s: 30 ms; 180–270 s: 29 ms). Recovery time: **not recovered within 180 s**.

Reading (agent's proposal, accepted by the student on 30/11/2026, decisions Run 1–2):

- **Errors: 0** during the burst and after it, 0 refused logins. The burst did not break the system (as expected in a closed model with a 30 s timeout).
- **During the burst** the backend first served ≈ 740 req/s for 20 s (p95 140–205 ms), then, from ≈ 80 s, the same drop as in Stress: 145 req/s, p95 1.5 s (stress.md §5).
- **After the burst the latency does not return to the pre-burst level** within 180 s: p95 ≈ 30 ms against 5 ms before (6 ×), at the same base load; the throughput of the base falls from 68.8 to 61.7 req/s (−10 %), because each iteration takes longer at the same think-time. The base-only control run (§4.1) stayed at 4–5 ms for 270 s, so the slower level comes from the burst, not from the time.
- **Spike verdict: fails** on the recovery criterion (0 errors after the burst is met; the recovery is not). The slower level is still below the 100 ms of NN/g response times, so a user would not notice it; the report states both.

**Check run after the official run (agent, 19:19:49–19:20:33, scratch copy, fresh backend, not committed).** Purpose: does a restart bring the latency back? Command: the plan with `-Jburst_threads=0 -Jpre_burst=40 -Jburst_hold=0 -Jrecovery=0` (base only, 40 s). Result (`--from 10 --to 40`): p95 Total **5.0 ms**, 68.4 req/s, 0 errors; per label 2–6 ms. **Reading (proposed):** a restart (new `node` process and a re-seeded database) clears the slower level; whether the 3 minutes between the runs alone would have done it is not measured. Database state after the official run, read only (`PRAGMA` on `database.sqlite` before the restart): 1 MB (256 pages, 124 free), `journal_mode` = delete, `synchronous` = 2 (FULL: every write transaction is synced to the disk), 4 698 orders, 102 users. The cause (the process, the database file or the disk after the burst) is a **hypothesis** for the Task 2 analysis, not a measured fact.

## 6. Decisions

| # | Decision | Options | Chosen |
| --- | --- | --- | --- |
| 1 | How the burst is built | (a) two core Thread Groups at the same time: base for the whole test, burst with a startup delay and ramp-up 0; (b) Open Model Thread Group with an arrival-rate schedule (`rate(70/sec) random_arrivals(60 sec) rate(1400/sec) random_arrivals(30 sec) rate(70/sec) random_arrivals(180 sec)`): an open model keeps sending requests while the backend is slow, but it is *experimental* and its threads must first pass the "one account per thread" check with 100 accounts | (a) |
| 2 | Base load | 5 threads (≈ 70 req/s, ≈ 26 % of the maximum stable load); 10 threads (≈ 140 req/s, close to the saturated capacity of ≈ 146 req/s, so the backend may not have room to recover); 20 threads (the maximum stable load, where Stress already began to slow after 75 s) | 5 threads |
| 3 | Recovery tolerance | p95 per 5 s window ≤ 1.2 × `p95_pre` (sources.md, inside the rounding at ≈ 6 ms); ≤ 2 × `p95_pre`; ≤ max(2 × `p95_pre`, 100 ms) (as the Stress criterion; then "recovered" means "feels instantaneous", not "back to the pre-burst level") — each with 3 consecutive windows | ≤ 2 × `p95_pre`, 3 consecutive windows |
| 4 | Lengths | pre-burst 60 s, burst 30 s, recovery 180 s (total 4 min 30 s); or a longer recovery (300 s, total 6 min 30 s) if the student wants more room for a slow return | 60 / 30 / 180 s |

Plan review (second review, student 30/11/2026: "tôi đồng ý với các đề xuất của bạn", all recommended options):

| # | Decision | Options | Chosen |
| --- | --- | --- | --- |
| Review 1 | Base-only control run | (a) before the official run (≈ 5 min); (b) only if the official run does not recover; (c) none | (a), done (§4.1) |
| Review 2 | Recovery limit | (a) 2 × `p95_pre`; (b) max(2 × `p95_pre`, the highest pre-burst window p95) | (b) (§2) |
| Review 3 | Response Time Graph listener | check it in the GUI on the control `.jtl` before the official run, or after the run | before the run (student) |
| Review 4 | The screen recording writes to the same disk (`/dev/nvme0n1p4`, the only disk) as `database.sqlite`, and the slowdown of Stress is on the SQLite write path | (a) a limitation in the report; (b) record to `/tmp` (tmpfs, RAM) — but the machine already used ≈ 2.6 GiB of swap during Stress, so a video in RAM may cause swap writes to the same disk | (a) |
| Review 5 | Assertion failure check | (a) covered by the Load check runs (the subtrees are byte-identical); (b) re-run the wrong-data cases | (a) |

Official run (student 30/11/2026, after the run: "tôi đồng ý với các quyết định trên"):

| # | Decision | Options | Chosen |
| --- | --- | --- | --- |
| Run 1 | Keep the official run | keep it; or delete it and run again | keep it |
| Run 2 | Verdict | 0 errors; not recovered within 180 s (p95 ≈ 30 ms vs 5 ms) → Spike fails on recovery | as proposed |
| Run 3 | Report-view screenshot | (a) take it again after *Apply interval* / *Apply filter* (1 s points, 7 lines); (b) keep the current one (10 s points, 9 lines) and note it | (a), done 19:30 |
| Run 4 | The slower level after the burst | add it to the SQLite write-path issue of the Bug step (stress.md §6 Run 4); or a separate issue; or only in the report | add it to the SQLite write-path issue |
