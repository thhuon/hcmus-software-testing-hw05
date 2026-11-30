# Soak test – design and review

<!-- Endurance / soak testing ([SLIDE] p. 19): a sustained load over a long time, to find the endurance threshold of this hardware (brief §6: "around 10–15 minutes at sustained load", "reported with concrete numbers (e.g., maximum stable RPS, memory ceiling)"). Test plan: test-plans/23120046_Soak_20261130.jmx (generated from the reviewed Load plan, 30/11/2026). Method: workflow.md (§4 design principles, §5 account lockout, §6 how the results are judged: at the maximum stable load, no errors, and the endurance threshold in numbers). Every number here is justified with a short name from sources.md, with the SUT code, with a measurement, or is marked "assumption"; a design file is never the source of a number. -->

**How to read the tables.** *AI proposal* = the value proposed in the step "Soak parameters" (agent, 30/11/2026), before the plan is generated. *Final value* = the student's decision (30/11/2026: "đồng ý các đề xuất", all recommended options of §6). A value without an external source is marked **(assumption)** and is listed in the report's limitations. The plan starts from the reviewed Load plan, as Stress and Spike did: the samplers, extractors, assertions and timers stay identical; only the thread group, `think_scale`, the duration and the listener change (workflow.md §4 "One workflow, three load profiles").

**Measurements this design starts from** (`jtl_stats.py --exclude '^00 '` on the official `.jtl` files): Stress (`results/stress/23120046_Stress_20261130.jtl`) step 1, 20 threads at `think_scale` 0.02: 266.1 req/s, p95 9 ms, 0 errors on its hold window, but the 5 s window 75–80 s already had 175 req/s and p95 142 ms; from 40 threads the throughput stayed at ≈ 146 req/s. Spike (`results/spike/23120046_Spike_20261130.jtl`): after a burst, the base load stayed slower (p95 30 ms vs 5 ms) until the end. The slowdown is on the SQLite write path (stress.md §5). The soak load was chosen in the Stress review: 20 threads at `think_scale` 0.02, to see whether the maximum stable load of Stress holds for the whole soak (stress.md §6 Run 3).

## 1. Parameters

### 1.1 Load profile

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| How the load is applied | **one core Thread Group**, constant threads after the ramp-up | one core Thread Group | The skill's "One Thread Group with other threads / ramp-up / duration (e.g. Soak)"; k6 soak: the average load held for a long time (sources.md: "Soak duration"). `TestPlan.serialize_threadgroups` stays as in the Load plan (true), since there is one main thread group |
| Virtual users (threads) | 20 | 20 | **Measurement:** the maximum stable load of the official Stress run (step 1: 266.1 req/s, p95 9 ms, 0 errors); chosen in the Stress review (stress.md §6 Run 3) |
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
| Maximum stable request rate | the mean req/s of the run's windows 2–15 if every one is stable; otherwise the run shows where it stops being stable (the first unstable window and its time) and the rate before it, and the level below 20 threads is a limitation (not measured) | as proposed | Brief §6 ("maximum stable RPS"); workflow.md §6 |
| Memory ceiling and trend | RSS maximum (MB) and RSS trend (MB per minute, least squares over windows 2–15) of the backend, recorded with numbers, not judged | recorded with numbers, not judged | Brief §6 ("memory ceiling"). The cart is kept in server memory and not cleared after checkout (CLAUDE.md, HW04 BUG-13; `server.js:292–293`), so RSS is expected to grow with the iterations (≈ 38 checkouts per s × 880 s ≈ 33 000 cart entries); a growth is reported with its rate |
| CPU | average and maximum % of the backend process, against one core, recorded, not judged | recorded, not judged | Node.js event loop (sources.md): about one core is the ceiling of the JavaScript work; as the other plans (CPU recorded, not judged) |
| Soak passes | **every window 2–15 stable** (0 errors, p95 ≤ 100 ms) | every window 2–15 stable | workflow.md §6 ("At the maximum stable load: no errors"); the 100 ms as above |
| Refused logins (403) | counted after the run, reset documented only if > 0 | counted; reset documented only if > 0 | workflow.md §5 point 2 |

## 3. Baseline

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Baseline used | the Load baseline (`p95_base` per label in load.md §3), only for the limit of §2 | the Load baseline, for the 100 ms limit only | **Measurement:** same seven samplers and assertions (the Soak plan is a copy), same machine, same backend. With every 2 × `p95_base` below 100 ms, the limit is 100 ms whatever a new baseline would give |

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
| Report view | |

### 4.2 What the AI got wrong or missed

| # | What the AI got wrong or missed | Why (prompt quality / model limitation / endpoint characteristic) | Fix | Decided by |
| ---: | --- | --- | --- | --- |

## 5. Official run

| Item | Value |
| --- | --- |
| Start – end (ISO) | |
| Before the run | backend restarted at …; `results/soak/` and `reports/soak/` empty; `scripts/monitor-backend.sh` started |
| Command | |
| `.jtl` | `results/soak/` |
| HTML report | `reports/soak/` |
| Resource log | `evidence/soak/resources.csv` |
| Screenshots | `evidence/soak/` |
| Refused logins (403) | count; reset documented only if > 0 |

## 6. Decisions

| # | Decision | Options | Chosen |
| --- | --- | --- | --- |
| 1 | Duration | 15 min (900 s; the upper end of the brief, more time for a memory trend) or 10 min (600 s) | 15 min (900 s) |
| 2 | Stable window and pass criterion | (a) per 60 s window: 0 errors and p95 Total ≤ 100 ms (the Stress limit); (b) the same with p95 ≤ 2 × the p95 of window 2 (a drift from the soak's own start; at ≈ 9 ms that is ≈ 18 ms, so the slowdown seen at 75 s in Stress would already fail) | (a) |
| 3 | Report view | (a) Aggregate Graph (a fourth distinct view; its filter is set in the GUI, not in the plan); (b) Response Time Graph with a 10 s interval (the trend over time, the same type as Spike; its settings are saved in the plan) | (a) |
