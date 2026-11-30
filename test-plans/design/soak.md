# Soak test – design and review

<!-- Endurance / soak testing ([SLIDE] p. 19): a sustained load over a long time, to find the endurance threshold of this hardware (brief §6: "around 10–15 minutes at sustained load", "reported with concrete numbers (e.g., maximum stable RPS, memory ceiling)"). Test plan: test-plans/23120046_Soak_20261130.jmx (generated from the reviewed Load plan, 30/11/2026). Method: workflow.md (§4 design principles, §5 account lockout, §6 how the results are judged: at the maximum stable load, no errors, and the endurance threshold in numbers). Every number here is justified with a short name from sources.md, with the SUT code, with a measurement, or is marked "assumption"; a design file is never the source of a number. -->

**How to read the tables.** *AI proposal* = the value proposed in the step "Soak parameters" (agent, 30/11/2026), before the plan is generated. *Final value* = the student's decision (30/11/2026: "đồng ý các đề xuất", all recommended options of §6). A value without an external source is marked **(assumption)** and is listed in the report's limitations. The plan starts from the reviewed Load plan, as Stress and Spike did: the samplers, extractors, assertions and timers stay identical; only the thread group, `think_scale`, the duration and the listener change (workflow.md §4 "One workflow, three load profiles").

**Measurements this design starts from** (`jtl_stats.py --exclude '^00 '` on the official `.jtl` files): Stress (`results/stress/23120046_Stress_20261130.jtl`) step 1, 20 threads at `think_scale` 0.02: 266.1 req/s, p95 9 ms, 0 errors on its hold window, but the 5 s window 75–80 s already had 175 req/s and p95 142 ms; from 40 threads the throughput stayed at ≈ 146 req/s. Spike (`results/spike/23120046_Spike_20261130.jtl`): after a burst, the base load stayed slower (p95 30 ms vs 5 ms) until the end. The slowdown is on the SQLite write path (stress.md §5). The soak load was chosen in the Stress review: 20 threads at `think_scale` 0.02, to see whether the maximum stable load of Stress holds for the whole soak (stress.md §6 Run 3).

## 1. Parameters

### 1.1 Load profile

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| How the load is applied | **one core Thread Group**, constant threads after the ramp-up | one core Thread Group | The skill's "One Thread Group with other threads / ramp-up / duration (e.g. Soak)"; k6 soak: the average load held for a long time (sources.md: "Soak duration"). `TestPlan.serialize_threadgroups` stays as in the Load plan (true), since there is one main thread group |
| Virtual users (threads) | 20 | 20 (kept after the plan review, Review 1) | **Measurement:** the maximum stable load of the official Stress run (step 1: 266.1 req/s, p95 9 ms, 0 errors); chosen in the Stress review (stress.md §6 Run 3). The load-level probe of the plan review (§4.1) showed that this level holds only ≈ 100 s (then ≈ 163 req/s, p95 ≈ 170 ms, 0 errors); it is kept so that the soak shows how long the maximum stable load of Stress lasts and the level the system keeps after it (Review 1) |
| Test accounts | 100 (20 used) | 100 (20 used) | `data/users.csv` has 100 rows, one per thread (`server.js` l. 74, `__CSVRead`); the setUp group registers all 100, as in the other plans, so the workflow stays identical |
| `think_scale` (multiplier) | **0.02**, as Stress and Spike | 0.02 (assumption) | **Assumption** (as Stress, decision R5): the level at which Stress step 1 was measured. At `think_scale` 1, 20 threads would offer ≈ 6 req/s, far from any threshold |
| Ramp-up | 20 s | 20 s | JMeter manual §3.1: "Start with Ramp-up = number of threads" → 20 s. k6 load: 5–15 % of the run; 20 / 900 = 2.2 %, below that range: the ramp-up is not what Soak measures, and 20 s is the same as Stress step 1, so the first minutes compare with it |
| Steady state | 880 s (14 min 40 s) | 880 s (decision 1) | Brief §6: "around 10–15 minutes at sustained load"; the upper end so that a slow memory growth (below) shows a trend. k6 soak: "typical values are 3, 4, 8, 12, 24, and 48 to 72 hours" → the 15 min of the brief is a **limitation** of this test |
| Duration (`ThreadGroup.duration`, includes the ramp-up) | 900 s (15 min) | 900 s (decision 1) | Computed: 20 + 880 s |
| Loops | unlimited until the duration ends | unlimited | Follows from a time-based thread group |
| Offered load (computed, not chosen) | 279 req/s (20 threads × 14.0 req/s) | – | ISTQB CT-PT §4.2.5; Little's law (as stress.md §1.1). Measured at this level in Stress: 266.1 req/s. ≈ 240 000 measured samples expected in 900 s, ≈ 34 000 per label |

### 1.2 Think-time and pacing

| Pause before | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| 02–07 | the Load ranges (3–6, 1–3, 2–4, 3–6, 3–6, 4–8 s) × `think_scale` 0.02 → 60–120, 20–60, 40–80, 60–120, 60–120, 80–160 ms | as proposed (assumption) | The Load ranges are an **assumption** (load.md §1.2); the plan keeps the same timers so that the workflow is identical |
| Sum per iteration | 0.32–0.66 s, mean 0.49 s | – | Computed |
| Distribution | uniform | uniform | MS p&p ch. 13 (as Load) |
| Pause between iterations (pacing) | none | none | As Load, Stress and Spike |

### 1.3 Timeouts and other settings

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Connect timeout | 5 s | 5 s (assumption) | **Assumption** (as the other plans) |
| Response timeout | 30 s | 30 s (assumption) | **Assumption** (as the other plans). Responses > 10 s (NN/g response times) are counted separately in the analysis |
| Action after a sampler error | Start Next Thread Loop | Start Next Thread Loop | Method: workflow.md §4, §5 (as the other plans) |
| Report view (listener) | **Aggregate Graph** (core listener: the per-label table plus a bar chart of the chosen columns); in the GUI, *Column label selection* `^0[1-7] .*`, then *Apply filter*, before *Display Graph* | Aggregate Graph, filter set in the GUI (decision 3) | JMeter component reference §18.3.12: "All this parameters aren't saved in JMeter JMX script", so the filter is set in the GUI each time the `.jtl` is loaded (on a scratch copy of the plan, as for Spike). A fourth view, different from Load (Summary Report), Stress (Aggregate Report) and Spike (Response Time Graph); brief §6 asks for "multiple report views". The trend over the 15 min (the point of a soak) is read from the HTML dashboard's over-time charts and from `jtl_stats.py --window 60`, not from this view. Option in decision 3 |
| Resource log | `scripts/monitor-backend.sh evidence/soak/resources.csv` (pidstat, 1 s: CPU %, RSS, VSZ of the backend `node` process), started after the backend and before JMeter, stopped after the run | as proposed | CLAUDE.md (resource CSV only for the soak); brief §6 (memory ceiling with numbers). Analysed with `jtl_stats.py --window 60 --resources` (CPU average / max, RSS first / last / max, RSS trend in MB per minute) |
| Console summary, dashboard granularity, report folder | `-Jsummariser.interval=5`, `-Jjmeter.reportgenerator.overall_granularity=5000`, `-Jjmeter.reportgenerator.statistic_window=-1`; no `-f`, `results/soak/` and `reports/soak/` checked empty | as proposed | As the other plans (JMeter dashboard §14.2.2, §14.3; JMeter properties reference). 5 s gives 180 points over 15 min. `statistic_window=-1`: ≈ 34 000 samples per label and ≈ 240 000 in Total, above the default window of 20 000 |
| Commands | Official: `jmeter -n -t test-plans/23120046_Soak_20261130.jmx -l results/soak/23120046_Soak_20261130.jtl -e -o reports/soak -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 -Jjmeter.reportgenerator.statistic_window=-1 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"`; resource log in a second terminal: `scripts/monitor-backend.sh evidence/soak/resources.csv` | as proposed | Same text in the plan comment |

## 2. How the Soak run is judged

Method: workflow.md §6 (Soak row): at the maximum stable load, no errors, and the endurance threshold in numbers (maximum stable request rate, memory ceiling and trend, CPU). Time axis: 60 s windows after the first measured sample (`jtl_stats.py --window 60 --resources evidence/soak/resources.csv`); the first window holds the ramp-up and is not judged. The values are set before the official run.

| Criterion | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Stable window | a 60 s window with **0 errors** and **p95 Total ≤ 100 ms** | 0 errors and p95 Total ≤ 100 ms per 60 s window (window length: assumption) (decision 2) | The Stress criterion for "maximum stable load", max(2 × `p95_base`, 100 ms) (stress.md §2, decision R1), applied per window: 2 × `p95_base` is 4–12 ms for every label (load.md §3), so the limit is the 100 ms floor (NN/g response times, 0.1 s). Total, not per label, because the script's per-window table gives the Total p95; per-label values are read for the whole run and for any window that fails. The window length 60 s is an **assumption** (15 windows, ≈ 16 000 samples each) |
| Maximum stable request rate | the mean req/s of the run's windows 2–15 if every one is stable; otherwise the run shows where it stops being stable (the first unstable window and its time) and the rate before it, and the level below 20 threads is a limitation (not measured) | If every window 2–15 is stable: their mean req/s. Otherwise three results (Review 2): **(1) time to the drop**, the start of the first 5 s window (`--window 5`) from which the p95 Total stays above 100 ms; **(2) the level before the drop**, req/s and p95 from the end of the ramp-up (20 s) to that time (`--from 20 --to <drop>`); **(3) the sustained level**, req/s, p95 Total and per label, errors from the drop to the end (`--from <drop> --to 900`), reported as the rate the system sustains on this hardware, with its p95. The level below 20 threads stays a limitation (not measured) | Brief §6 ("maximum stable RPS"); workflow.md §6. Plan review (§4.2 row 2): the rate before the drop alone holds ≈ 100 s and is not an endurance threshold; a 60 s window places the drop only to the minute |
| Memory ceiling and trend | RSS maximum (MB) and RSS trend (MB per minute, least squares over windows 2–15) of the backend, recorded with numbers, not judged | recorded with numbers, not judged | Brief §6 ("memory ceiling"). The cart is kept in server memory and not cleared after checkout (CLAUDE.md, HW04 BUG-13; `server.js:292–293`), so RSS is expected to grow with the iterations (≈ 38 checkouts per s × 880 s ≈ 33 000 cart entries); a growth is reported with its rate |
| CPU | average and maximum % of the backend process, against one core, recorded, not judged | recorded, not judged | Node.js event loop (sources.md): about one core is the ceiling of the JavaScript work; as the other plans (CPU recorded, not judged) |
| Soak passes | **every window 2–15 stable** (0 errors, p95 ≤ 100 ms) | every window 2–15 stable | workflow.md §6 ("At the maximum stable load: no errors"); the 100 ms as above |
| Refused logins (403) | counted after the run, reset documented only if > 0 | counted; reset documented only if > 0 | workflow.md §5 point 2 |

## 3. Baseline

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Baseline used | the Load baseline (`p95_base` per label in load.md §3), only for the limit of §2 | the Load baseline, for the 100 ms limit only | **Measurement:** same seven samplers and assertions (the Soak plan is a copy), same machine, same backend. With every 2 × `p95_base` below 100 ms, the limit is 100 ms whatever a new baseline would give |

## 4. Review of the AI-generated plan

### 4.1 Check runs (30/11/2026, agent, scratch copies of the plan, fresh backend before each run unless stated, not committed)

Each run used a scratch copy with absolute data paths (`sed "s#\.\./data/#$PWD/data/#g"`), except "Run command", which ran the plan file itself in a scratch work folder with the repository layout (`test-plans/`, `data/`, `results/`, `reports/`). Short settings are overrides on the command line; the plan defaults were not changed.

| Check | Result |
| --- | --- |
| Smoke (19:36:29–19:36:33): `-Jthreads=3 -Jrampup=0 -Jthink_scale=0 -Jloops=2` | 101 setUp samples (fresh-database check + 100 registrations) and 42 measured samples (3 threads × 2 iterations × 7), **0 errors** |
| One account per thread (19:36:47–19:37:22): plan defaults (20 threads, ramp-up 20 s, `think_scale` 0.02) with `-Jduration=30`, XML output with `-Jjmeter.save.saveservice.output_format=xml -Jjmeter.save.saveservice.samplerData=true` | 5 582 measured samples, 0 errors; **20 threads → 20 different e-mails** (`w6.user001`–`w6.user020`), one e-mail per thread in every step |
| Think-time | Multiplier 0 (smoke): no pause. Multiplier 0.02 (the load-level probe below, ≈ 8 280 gaps per label), gap between a sample's end and the next sample's start (ms, min / median / max): 02 59 / 90 / 213 (range 60–120) · 03 20 / 40 / 60 (20–60) · 04 40 / 60 / 108 (40–80) · 05 60 / 90 / 121 (60–120) · 06 59 / 90 / 125 (60–120) · 07 80 / 120 / 166 (80–160). Timers are before their sampler; the medians are the middle of each range; 59 = the 1 ms rounding of the timestamps; only 9 of ≈ 49 700 gaps are above the upper bound (JMeter's own work on the machine it shares with the backend, the limitation decided for Stress, stress.md §6 Review 3) |
| Assertions fail on wrong answers | **Not re-run: covered** (student, 30/11/2026, Review 3; as decided for Stress and Spike). The main thread-group subtree is byte-identical to the reviewed Load plan's (`diff` of the two files: only the test-plan name and comment, the `think_scale` default 1 → 0.02, the thread group's name and its threads / ramp-up / duration defaults, and the listener differ); the Load check runs (load.md §4.1) showed each content assertion failing on its wrong answer |
| Lockout (19:37:29): fresh-database check disabled in the scratch copy; `w6.user001@perf.test` registered and locked with 2 wrong logins (`curl`: 401, 401) before the run; `-Jthreads=2 -Jrampup=0 -Jthink_scale=0 -Jloops=1` | `03 Login` of thread 1-1 (account 001): **403, failure message `LOCKED (403): account locked by the FR-02 lockout`** in the CSV `.jtl`; the iteration ended there (no `04`–`07`); thread 1-2 (account 002) ran `01`–`07` with 200 |
| Stale state (19:36:34–19:36:38): smoke run again on the same backend | the test stopped after 1 sample: `00 setUp check fresh database` → `DATABASE NOT FRESH: the first test account already exists – restart the backend before the run`; no measured sample |
| Run command (19:37:57–19:38:14): the official command text taken from the plan comment, run as is twice in the work folder with `-Jthreads=2 -Jrampup=1 -Jduration=10` appended | Run 1: 362 rows, 0 errors, `.jtl` and HTML report written (JMeter created `results/soak/` and `reports/soak/`); the report's `statistics.json` (samples, errors, max, p90 / p95 / p99) equals `jtl_stats.py --exclude '^00 '` (8 rows incl. Total, 0 differences); `jmeter.reportgenerator.statistic_window=-1` in `jmeter.log`. Run 2: `Cannot write to '…/reports/soak' as folder is not empty`, nothing run, the `.jtl` unchanged (363 lines), exit code 1. As planned: the folders are checked empty before the official run (no `-f`). A first attempt in a work folder without `reports/` failed with "folder does not exist and parent folder is not writable"; the repository has `reports/`, so the official run is not affected |
| Numbers | Every row of §1–§3 has a source of sources.md, the code, a measurement or **(assumption)** in the Final value. The official command is written twice (plan comment, §1.3): identical text (compared as strings); the resource-log command is the same in both places |
| Same workflow (new scenario only) | `diff` of the sorted element names against `23120046_Load_20261129.jmx`: only the test-plan name, the thread group (`Soak – W6 virtual users` instead of `Load – W6 virtual users`) and the listener (`Aggregate Graph (Soak report view)` instead of `Summary Report (Load report view)`) differ; each of the 9 HTTP samplers appears once |
| Report view | **To check by the student before the official run**: open the plan in the GUI, load `scratch/soak-review/probe.jtl` (git-ignored) into *Aggregate Graph (Soak report view)* (*Browse…*), type `^0[1-7] .*` in *Column label selection*, *Apply filter*, *Display Graph*; the table and the chart show `01`–`07` only. Do not save the plan (the filter is not stored in the `.jmx` anyway, JMeter component reference §18.3.12) **Done by the student, 30/11/2026 19:52** (screenshot in the chat, not kept as evidence): a scratch copy `/tmp/soak_view.jmx` opened in the GUI, `probe.jtl` loaded, filter `^0[1-7] .*` applied: the table shows `01`–`07` and TOTAL only (57 984 samples, 0.00 %, p90 / p95 / p99 108 / 146 / 198 ms, the same as `jtl_stats.py --exclude '^00 '`), the chart 7 bars (Average) `01`–`07`, no `00 setUp`; the plan file was not opened, so it is unchanged |
| Load level and resource log (soak only; 19:38:35–19:43:40): plan defaults with `-Jduration=300` (5 min), no screen recording, `scripts/monitor-backend.sh` (as in §1.3) and `vmstat 1` | 58 085 rows (101 setUp + 57 984 measured samples), **0 errors**, 0 refused logins. `jtl_stats.py --exclude '^00 ' --window 60 --resources <csv>`: req/s · p95 Total per 60 s window = 230 · 6 ms (ramp-up), 246 · 79 ms, 162 · 176 ms, 164 · 169 ms, 164 · 170 ms. `--window 5`: 270–278 req/s with p95 5–7 ms from 20 s to 100 s, then **from 100–105 s 150–174 req/s with p95 135–209 ms until the end**. Resources (306 rows of the CSV, read by the script without error): backend CPU 35–39 % before the drop, 20–24 % after; RSS 76 → 120 MB, flat at 117–120 MB from 30 s; `vmstat`: disk writes ≈ 9.5 → ≈ 6 MB/s and iowait 1 → 5 % at the drop. `database.sqlite` is 1 MB at the end. **Reading:** the same drop as the official Stress run (75 s) and its check run (120 s), here without screen recording: the backend waits for the disk (less CPU, more iowait, fewer bytes written), not for data growth. The probe's `.jtl` is committed unchanged as `results/checks/soak_load_level_probe.jtl`, because the AI-analysis review uses it (analysis/ai_analysis_review.md §2 row 3). At 20 threads the soak would leave the stable range of §2 after ≈ 100 s and stay at ≈ 163 req/s, p95 ≈ 170 ms, for the rest of the run |

### 4.2 What the AI got wrong or missed

The `.jmx` itself has no defect: every plan check gave the expected result. The findings are in the parameters (§1.1) and in the reading of the result (§2); the "Why" of each row was decided by the student on 01/12/2026.

| # | What the AI got wrong or missed | Why (prompt quality / model limitation / endpoint characteristic) | Fix | Decided by |
| ---: | --- | --- | --- | --- |
| 1 | The soak load (20 threads, `think_scale` 0.02) was taken from the hold window of Stress step 1, which ended at 80 s; the design quoted that its last 5 s window had already dropped (175 req/s, p95 142 ms) but did not test the level for longer. The probe shows the drop at ≈ 100 s without recording, so a 15 min soak at this level is known in advance to leave the stable range after ≈ 100 s | Endpoint characteristic: the SQLite write path on this disk slows after ≈ 100 s of sustained writes, which a 60 s hold cannot show | Kept at 20 threads, knowing the probe result: the soak measures how long the level lasts and the level after it (§1.1); the reading of §2 changed (row 2) | Student, 30/11/2026 (Review 1); cause: student, 01/12/2026 |
| 2 | §2 "Maximum stable request rate" gives, for a run that stops being stable, "the rate before the first unstable window": here ≈ 276 req/s, a rate that holds ≈ 100 s, not an endurance threshold. The level the system keeps after the drop (≈ 163 req/s, p95 ≈ 170 ms, 0 errors) is not asked for, and a 60 s window places the drop only to the minute (window 60–120 s still passes with p95 79 ms) | Model limitation: the AI wrote the "otherwise" branch without working out what it would report for the drop it had already seen in Stress | §2 "Maximum stable request rate": time to the drop (5 s windows), the level before it and the sustained level after it, each with its command | Student, 30/11/2026 (Review 2); cause: student, 01/12/2026 |

## 5. Official run

Run by the student (not recorded, PLAN.md). The backend and `scripts/monitor-backend.sh` were still running after the run; the agent stopped both by PID at 20:33 (the backend's working folder checked first), so `resources.csv` also holds ≈ 21 min after the run.

| Item | Value |
| --- | --- |
| Start – end (ISO) | 2026-11-30T19:57:14+07:00 – 2026-11-30T20:12:14+07:00 (first and last sample in the `.jtl`; console "Starting standalone test @ 2026 Nov 30 19:57:12") |
| Before the run | Backend freshly started 19:54:59 (`node server.js`, PID 2508778 in `htop`); `ls -A results/soak reports/soak` → "No such file or directory" for both (screenshot 19:59:04); `00 setUp check fresh database` answered 404 and passed; `monitor-backend.sh` started 19:56:28 |
| Command | `jmeter -n -t test-plans/23120046_Soak_20261130.jmx -l results/soak/23120046_Soak_20261130.jtl -e -o reports/soak -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 -Jjmeter.reportgenerator.statistic_window=-1 -Jjmeter.reportgenerator.sample_filter="^0[1-7] .*"` (§1.3; the screenshot shows the same text) |
| `.jtl` | `results/soak/23120046_Soak_20261130.jtl`: 128 655 rows (1 setUp check + 100 registrations, all passed, + 128 554 measured), 20 active threads; no response above 10 s (max 415 ms) |
| HTML report | `reports/soak/` (measured labels `01`–`07`). Its p90 / p95 / p99, max, samples and errors equal `jtl_stats.py --exclude '^00 '` (8 rows incl. Total, 0 differences) |
| Resource log | `evidence/soak/resources.csv`: 2 220 rows, 19:56:30–20:33:30 (1 s; 899 rows inside the run) |
| Screenshots | `evidence/soak/official_run_drop_jmeter_htop.png` (student, 19:59:04: the console from the start to 1:47, ≈ 276 req/s per 6 s until 1:11, then 142 → 132 req/s from 1:17; `node` 6.9 % CPU, RES 103 MB; swap 3.94 / 4.00 GiB) · `evidence/soak/official_run_after_drop_jmeter_htop.png` (student, 20:00:30: minute 3, 126–145 req/s, 0 errors) · `evidence/soak/aggregate_graph.png` (student, 20:46:08: the official `.jtl` in the Soak report view, opened from a scratch copy of the plan, filter `^0[1-7] .*` applied: `01`–`07` and TOTAL 128 554 samples, 0.00 %, p95 243 ms, 7 bars of the average; the GUI's percentiles differ by ≤ 1 ms from the report for a few labels, e.g. `03 Login` p99 225 vs 226 ms) · `evidence/soak/html_report_dashboard.png` (student, 20:44:42: HTML report, filter `^0[1-7] .*`, Statistics Total 128 554 samples, 0 errors, p95 243 ms) |
| Refused logins (403) | **0** (`grep -c ',03 Login,403,'` on the `.jtl`); no reset steps needed (workflow.md §5) |

**Stable windows** (§2; `python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/soak/23120046_Soak_20261130.jtl --exclude '^00 ' --window 60`): req/s · p95 Total per 60 s window = 231.1 · 7 ms (window 1, ramp-up, not judged), 172.1 · 216, 132.7 · 253, 134.2 · 244, 135.1 · 243, 133.3 · 247, 133.4 · 248, 135.2 · 245, 133.5 · 255, 134.3 · 245, 131.2 · 260, 137.6 · 234, 133.1 · 255, 132.6 · 252, 133.2 · 253 ms; 0 errors in every window. **No window 2–15 is stable** (p95 216–260 ms > 100 ms).

**Maximum stable request rate** (§2, three results, Review 2):

| Result | Value | Command (`jtl_stats.py … --exclude '^00 '` plus) |
| --- | --- | --- |
| (1) Time to the drop | **75 s** after the first measured sample (19:58:29): from the 5 s window 75–80 s on, all 165 full windows have p95 Total > 100 ms (182–294 ms); before it, 20–75 s: 272–278 req/s, p95 7–8 ms per window | `--window 5` |
| (2) Level before the drop (20–75 s) | **275.2 req/s**, p95 Total **7 ms** (per label 2–11 ms), 0 errors | `--from 20 --to 75` |
| (3) Sustained level (75–900 s) | **134.0 req/s**, p95 Total **249 ms**, max 415 ms, **0 errors** / 110 549 samples; flat to the end (60 s windows 131–138 req/s, p95 234–260 ms). Per label p95: `01` 306 · `02` 201 · `03` 191 · `04` 161 · `05` 134 · `06` 48 · `07` 227 ms | `--from 75 --to 900` |

**Memory and CPU** (§2, recorded, not judged). `python3 skills/analyzing-performance-results/scripts/jtl_stats.py results/soak/23120046_Soak_20261130.jtl --exclude '^00 ' [--from <s> --to <s>] --resources evidence/soak/resources.csv`. The script uses only the CSV rows inside the kept samples' time span (commit `da47663`, decision Run 2); before that fix it summarised all 2 220 rows, ≈ 21 min of them after the run (CPU average 5.61 %, RSS trend −1.254 MB/min: not the run's).

| Period (`--from` / `--to`) | Rows used (left out) | CPU average / max (% of one core) | RSS first → last, max (MB) | RSS trend (MB / min) |
| --- | --- | --- | --- | --- |
| Whole run (none) | 899 (1 321) | 13.8 / 38.0 | 63.8 → 108.0, **max 108.6** | +0.689 |
| Windows 2–15 (`--from 60 --to 900`) | 839 (1 381) | 12.89 / 30.0 | 101.4 → 108.0, max 108.6 | **+0.552** |
| Before the drop (`--from 20 --to 75`) | 55 (2 165) | 28.4 / 37.0 | 98.1 → 100.9, max 101.5 | (55 s, not read) |
| After the drop (`--from 75 --to 900`) | 824 (1 396) | 12.63 / 22.0 | 100.9 → 108.0, max 108.6 | +0.562 |

Per 60 s window (read from the CSV rows of each window; the script gives no per-window RSS) the RSS stays at 101–103 MB until ≈ 9 min, then rises to 108 MB (+5 MB in 6 min), the order of the cart kept in memory (`server.js:292–293`, ≈ 18 400 cart entries over the run, one per `06 Add to cart`); at 20:00:37 it fell to 64.6 MB and came back within seconds while the swap was nearly full (3.94 / 4.00 GiB in the screenshots), so the kernel may have paged part of the process out (**hypothesis**: RSS counts resident pages only, so it is a lower bound of the memory used). The CPU halves at the drop (28 → 13 %): the backend waits instead of computing, as in Stress and Spike.

Reading (agent's proposal, accepted by the student on 30/11/2026, decision Run 1):

- **Soak fails** (§2): 0 errors and 0 refused logins over 15 min, but no 60 s window after the ramp-up is stable (p95 ≤ 100 ms).
- **Endurance threshold on this hardware:** the maximum stable load of Stress (20 threads, 275 req/s, p95 7 ms) lasts **75 s**; after that the backend **sustains 134 req/s with 0 errors for the remaining 13.75 min**, at p95 249 ms. Memory ceiling **108.6 MB** RSS, growing **+0.55 MB/min**; CPU **13 % of one core** after the drop (max 38 % in the whole run). The drop comes at the same 75 s as in Stress step 1 (stress.md §5) and the sustained level is close to the ≈ 146 req/s that Stress kept from 40 threads on.
- A stable level below 20 threads is not measured (limitation, §2).

## 6. Decisions

| # | Decision | Options | Chosen |
| --- | --- | --- | --- |
| 1 | Duration | 15 min (900 s; the upper end of the brief, more time for a memory trend) or 10 min (600 s) | 15 min (900 s) |
| 2 | Stable window and pass criterion | (a) per 60 s window: 0 errors and p95 Total ≤ 100 ms (the Stress limit); (b) the same with p95 ≤ 2 × the p95 of window 2 (a drift from the soak's own start; at ≈ 9 ms that is ≈ 18 ms, so the slowdown seen at 75 s in Stress would already fail) | (a) |
| 3 | Report view | (a) Aggregate Graph (a fourth distinct view; its filter is set in the GUI, not in the plan); (b) Response Time Graph with a 10 s interval (the trend over time, the same type as Spike; its settings are saved in the plan) | (a) |

Plan review (student 30/11/2026: "tôi đồng ý với các đề xuất của bạn", all recommended options):

| # | Decision | Options | Chosen |
| --- | --- | --- | --- |
| Review 1 | Soak load after the load-level probe (20 threads hold ≈ 100 s, then ≈ 163 req/s, p95 ≈ 170 ms) | (a) keep 20 threads: the soak shows how long the maximum stable load of Stress lasts and the level after it; (b) ≈ 10 threads (≈ 140 req/s offered, below the ≈ 163 req/s kept after the drop; not measured, agent judgement); (c) both (+ 15 min) | (a) |
| Review 2 | Reading of the maximum stable request rate when the run leaves the stable range | (a) time to the drop, level before it, sustained level after it; (b) as written (the rate before the first unstable window) | (a) (§2) |
| Review 3 | Assertion failure check | (a) covered by the Load check runs (the subtree is byte-identical); (b) re-run the wrong-data cases | (a) |
| Review 4 | Report view (Aggregate Graph) | checked by the student in the GUI on `scratch/soak-review/probe.jtl` before the official run | done 19:52 (§4.1) |

Official run (student 30/11/2026, after the run: "đồng ý với đề xuất của bạn"):

| # | Decision | Options | Chosen |
| --- | --- | --- | --- |
| Run 1 | Verdict and endurance threshold | Soak fails (no stable window); threshold = 275 req/s for 75 s, then 134 req/s sustained with 0 errors (p95 249 ms), RSS max 108.6 MB, +0.55 MB/min, CPU 13 % | as proposed |
| Run 2 | Resource figures of the script | (a) add `--from` / `--to` clipping of the resource CSV to `jtl_stats.py` (skill change, then recompute with the script); (b) keep the run-only figures above, computed with the script's method outside the script | (a), done (`da47663`) |
| Run 3 | Report-view screenshots | the student loads the official `.jtl` into Aggregate Graph (scratch copy, filter `^0[1-7] .*`) and takes the HTML report screenshot | done 20:44–20:46 (`evidence/soak/`) |
