# Load test (skill demo, read-heavy) – design and review

<!-- Load testing ([SLIDE] p. 18): performance under the anticipated user load. Test plan: test-plans/skill-demo/23120046_ReadHeavy_Load_20261201.jmx (to be generated). Method: workflow.md in this folder (design principles, why accounts and lockout are N/A, how the results are judged); data: data.md in this folder. Every number is justified with a short name from test-plans/design/sources.md, with the code (file:line), with a measurement, or is marked "assumption"; a design file is never the source of a number. Not part of Task 1. -->

**How to read the tables.** *AI proposal* = the value the agent proposes in the step "Parameters" (01/12/2026); it goes into the generated plan. *Final value* = the student's decision (01/12/2026: "đồng ý các đề xuất", every proposal kept). A value without a source is marked **(assumption)** and is listed in the report's limitations. All values are JMeter properties (`-Jthreads`, `-Jrampup`, `-Jduration`, `-Jloops`, `-Jthink_scale`), so the plan file does not change between the baseline and the official run.

**Measurements used below** (not design decisions):

- *Processing time.* Task 1 baseline, `scratch/baseline_load.jtl` (30/11/2026, 1 thread, no think-time, fresh backend), the same two endpoints: `04 Search products` mean 1.06 ms (max 3 ms), `05 Product detail` mean 0.94 ms (max 2 ms), 100 samples each; p95 2 ms for both (Task 1 official Load at 50 threads: p95 2 ms for both, `results/load/23120046_Load_20261129.jtl`). JMeter records the elapsed time in whole milliseconds (every `elapsed` value in that `.jtl` is an integer).
- *Response size.* Same `.jtl`: 450–480 bytes for a search with one product and for a detail. The `Pro` search (3 products) is measured in the review's smoke run (data.md §3).

## 1. Parameters

### 1.1 Load profile

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Virtual users (threads) | 50 | **50 (assumption)** | **Assumption.** The number of users comes from usage data (ISTQB CT-PT §4.2.3; k6 load), and EShop has none. Why 50 and not another guess: it is the user count of the Task 1 Load run, where these two endpoints answered with p95 2 ms (measurement above), so the demo's result can be compared with the same endpoints inside W6 at the same user count. No account limit applies (no accounts, workflow.md §3). The load is also stated in req/s (row "Offered load") |
| Test accounts | N/A | N/A | No step logs in (workflow.md §2.1: no `authenticateToken` on `server.js:141`, `:159`); data.md §1 |
| Ramp-up | 50 s | 50 s | JMeter manual §3.1: "Start with Ramp-up = number of threads" → 50 threads → 50 s, one new user per second. k6 load: ramp-up "between 5% and 15% of the total test duration" → 50 / 350 = 14.3 % (inside) |
| Steady state | 300 s | 300 s | k6 load: "at least five times longer than the ramp-up" → ≥ 250 s. But 250 s would put the ramp-up at 50 / 300 = 16.7 %, above k6's 15 %; the 15 % bound needs a steady state ≥ 50 / 0.15 − 50 = 283 s → rounded up to 300 s. Expected samples (computed from the offered load): ≈ 11.4 req/s × 300 s ≈ 3 400, ≈ 1 700 per label, so p95 rests on ≈ 85 samples above it and p99 on ≈ 17 |
| Duration (`-Jduration`, includes the ramp-up) | 350 s | 350 s | Computed: the JMeter thread-group duration includes the ramp-up → 50 + 300 |
| Loops | infinite (`-1`), ended by the duration | infinite (`-1`), ended by the duration | Follows from a time-based steady state (k6 load). The baseline overrides it with `-Jloops` (§3) |
| Offered load (computed, not chosen) | ≈ 11.4 req/s | – | ISTQB CT-PT §4.2.5: "System throughput = [number of virtual users] / ([processing time] + [think time])"; Little's law. 50 users × 2 requests / (≈ 0.002 s + 8.75 s) = 11.4 req/s. Processing time ≈ 2 ms per iteration (measurement above); mean think-time 8.75 s (§1.2). Recomputed if the think-time or users change |

### 1.2 Think-time and pacing

The timer is a child of the sampler it precedes (JMeter manual §3.9: Timers run before the Sampler). Method: MS p&p ch. 13 – time the step, take the typical value t, use the range t / 2 – 2 t.

| Pause before | AI proposal (Uniform Random Timer) | Final value | Justification |
| --- | --- | --- | --- |
| 01 Search products (the user reads the previous product page, then types a keyword) | 2–8 s (t = 4 s) | **2–8 s (t = 4 s) (assumption)** | Range: MS p&p ch. 13, "Half of the value that you determined was “typical.”" to "Double …" → 4 / 2 – 2 × 4. **t = 4 s is an assumption** (agent's estimate). To turn it into a measurement: the student times this step on the web UI (`http://localhost:5173`) 2–3 times (MS p&p: "Time yourself using the site") and t becomes the typical time |
| 02 Product detail (the user scans the result list, then clicks a product) | 1.5–6 s (t = 3 s) | **1.5–6 s (t = 3 s) (assumption)** | Same method; **t = 3 s is an assumption** until timed |
| Sum per iteration | 3.5–14 s, mean 8.75 s | – | Computed: (2 + 8) / 2 + (1.5 + 6) / 2 |
| Distribution | uniform | uniform | MS p&p ch. 13: uniform is an accepted model ("evenly distributed between the upper and lower bounds"); normal is "generally considered to be the most accurate" (JMeter has a Gaussian Random Timer) but needs a deviation that no measurement gives yet |
| Think-time multiplier (`think_scale`) | 1 | 1 | Load is the average-load test (k6 load): users pause as real users do (ISTQB CT-PT §4.2.2, think time reflects "the timing of a real user"). Stress and Spike lower it; the baseline sets 0 |
| Pause between iterations (pacing) | none | **none (assumption)** | The pause before step 01 already plays the role of the time between two searches (the user reads the previous product first). A pacing timer would add a third pause that no step of the user explains. **Assumption** (no source requires or forbids it) |

### 1.3 Timeouts and other settings

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Connect timeout | 5 s | **5 s (assumption)** | **Assumption.** The backend is on the same machine; a connection takes milliseconds, so 5 s only catches a backend that is down. Same value as Task 1, so both workflows use one cut-off |
| Response timeout | 30 s | **30 s (assumption)** | **Assumption** (no source gives a timeout). A technical cut-off so a hung request does not block a thread: ≈ 30 000 × the measured processing time. Responses above 10 s, the limit of the user's attention (NN/g response times), are counted separately in the analysis, so the cut-off does not hide slow answers |
| Action after a sampler error | Start Next Thread Loop | Start Next Thread Loop | workflow.md §3 "A failed step ends the iteration": a detail request with an id that search did not return would only add a follow-up error |
| Report view (listener) | Summary Report | Summary Report | One table per label (samples, average, min, max, deviation, error %, throughput, KB/s) – the figures of a Load run. Loaded afterwards from the CSV `.jtl`, not used during the run (JMeter best practices §16.7). Proposal for the other demo plans: Aggregate Report (Stress), Response Time Graph (Spike), so the three demo plans have distinct views, as the Task 1 plans do (brief §6 Task 1 rule; the demo plans are not Task 1, so this is a choice) |
| Console summary, dashboard granularity, percentile window, report folder | `-Jsummariser.interval=5`, `-Jjmeter.reportgenerator.overall_granularity=5000`, `-Jjmeter.reportgenerator.statistic_window=-1`; no `-f`, no `sample_filter` | `-Jsummariser.interval=5`, `-Jjmeter.reportgenerator.overall_granularity=5000`, `-Jjmeter.reportgenerator.statistic_window=-1`; no `-f`, no `sample_filter` | Granularity: JMeter dashboard §14.2.2, default 60 000 ms = only ≈ 6 points over 350 s, and it "must be higher than 1 second"; 5 s gives 70 points and matches the console summary (the value 5 s is an **assumption**). Percentile window: JMeter properties reference, default = the last 20 000 samples per label; `-1` = all (Commons Math `DescriptiveStatistics`), so the report and `jtl_stats.py` agree. Report folder: JMeter dashboard §14.3, it "must be empty" → `results/skill-demo/load/` and `reports/skill-demo/load/` are checked empty; `-f` is not used because it stops the run with an empty-file-name listener. `sample_filter`: not needed, the plan has no setUp samplers (workflow.md §4) |

## 2. Pass criteria

Method: workflow.md §5 (Load row: no errors, latency close to a single-user baseline). Set before the official run.

| Criterion | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Errors (failed assertions, timeouts, non-200) on `01`, `02` | 0 | 0 | Course rule: group README §7.4 rates any error at the expected load `severity: high`. A content error here means a wrong answer (data.md §2), not a slow one |
| p95 per label | ≤ max(2 × `p95_base`, `p95_base` + 5 ms) | **≤ max(2 × `p95_base`, `p95_base` + 5 ms) (assumption)** | p95 as the figure: Google SRE ch. 4 (percentiles, not the mean); ≈ 1 700 samples per label (§1.1) make p95 stable. **Both the factor 2 and the 5 ms are assumptions** (no source). Why the "+ 5 ms" floor: JMeter records whole milliseconds and the expected `p95_base` is ≈ 2 ms (measurement above), so "× 2" alone allows only 2 ms, two clock ticks, and one busy moment of the laptop (JMeter and the backend share it) could fail the run without any real slowdown. Compared later with the thresholds the AI proposes (analyzing-performance-results) |

Recorded, not judged (student, 01/12/2026): the throughput reached against the offered load (§1.1), avg / p90 / p99 / max per label, the count of responses > 10 s (NN/g response times), the backend CPU (read against one core, Node.js event loop) and memory from `htop`.

## 3. Baseline

Method: workflow.md §5 (single-user baseline on this machine, just before the official run, on a restarted backend). Not an official run, not committed.

| Parameter | AI proposal | Final value | Justification |
| --- | --- | --- | --- |
| Threads | 1 | 1 | Definition of a single-user baseline (workflow.md §5) |
| Think-time | none (`-Jthink_scale=0`) | none (`-Jthink_scale=0`) | Measures the server time only |
| Iterations | 100 | **100 (assumption)** | **Assumption.** 100 samples per label: p95 rests on the 5 slowest values; with 20 iterations it would rest on 1–2. Duration: the Task 1 baseline did 700 requests in 3 s (`scratch/baseline_load.jtl`), so 200 requests take about a second |
| Command | `jmeter -n -t test-plans/skill-demo/23120046_ReadHeavy_Load_20261201.jmx -l scratch/skill-demo/load-baseline.jtl -e -o scratch/skill-demo/load-baseline-report -Jthreads=1 -Jrampup=0 -Jthink_scale=0 -Jloops=100 -Jjmeter.reportgenerator.statistic_window=-1` | `jmeter -n -t test-plans/skill-demo/23120046_ReadHeavy_Load_20261201.jmx -l scratch/skill-demo/load-baseline.jtl -e -o scratch/skill-demo/load-baseline-report -Jthreads=1 -Jrampup=0 -Jthink_scale=0 -Jloops=100 -Jjmeter.reportgenerator.statistic_window=-1` | Same text in the plan comment. Before it: `mkdir -p scratch/skill-demo` (`-o` creates only the last folder, §4.2 row 2), and `scratch/skill-demo/load-baseline.jtl` and `…/load-baseline-report/` must not exist (JMeter dashboard §14.3). `scratch/` is git-ignored. `p95_base` from `python3 -I skills/analyzing-performance-results/scripts/jtl_stats.py scratch/skill-demo/load-baseline.jtl` (no label filter: no setUp samplers), checked against the report's *Statistics*, *95th pct* |

**Result** – baseline run on **01/12/2026, 03:59:35.569 – 03:59:36.289 (+07)** (first sample start, last sample end in the `.jtl`), on a backend started at 03:59:33 (PID checked by its working folder, stopped afterwards), 1 thread, 100 iterations, 200 samples, **0 errors**. Plan = the reviewed plan (commit 15c35a1, 3e44399). Before the run `mkdir -p scratch/skill-demo` (the folder already existed from the review) and neither output existed. Values from `python3 -I skills/analyzing-performance-results/scripts/jtl_stats.py scratch/skill-demo/load-baseline.jtl` (no filter), identical to the HTML report `scratch/skill-demo/load-baseline-report/statistics.json` (*95th pct*: 3.00, 2.95, Total 3.00; samples, errors and max equal too). Dry run, local only (`scratch/` is git-ignored):

| Label | Samples | p95_base (ms) | Max (ms) | p95 limit of the official run = max(2 × p95_base, p95_base + 5 ms) |
| --- | ---: | ---: | ---: | ---: |
| 01 Search products | 100 | 3.00 | 44 | 8.00 ms |
| 02 Product detail | 100 | 2.95 | 4 | 7.95 ms |
| Total | 200 | 3.00 | 44 | – (judged per label, §2) |

The 44 ms maximum of `01` is the first sample of the run (cold start, as in the review's smoke run); it moves p99 of `01` to 43.59 ms but not p95, which rests on the 5 slowest of 100 values. The baseline changes nothing on the backend (no writes, workflow.md §2.1); the backend is still restarted before the official run so both runs start from the same conditions (workflow.md §3).

### Official run command (the same text is in the plan comment)

Before it: `mkdir -p results/skill-demo/load reports/skill-demo`; then `results/skill-demo/load/` must be empty and `reports/skill-demo/load/` must not exist (§4.2 row 2; JMeter dashboard §14.3). No `-f`.

```bash
jmeter -n -t test-plans/skill-demo/23120046_ReadHeavy_Load_20261201.jmx \
  -l results/skill-demo/load/23120046_ReadHeavy_Load_20261201.jtl \
  -e -o reports/skill-demo/load \
  -Jsummariser.interval=5 -Jjmeter.reportgenerator.overall_granularity=5000 \
  -Jjmeter.reportgenerator.statistic_window=-1
```

## 4. Review of the AI-generated plan

Review of the plan as generated (commit fa91d3e), 01/12/2026. Every check ran on a scratch copy in `scratch/skill-demo/review/` (git-ignored; data paths made absolute with `sed "s#\.\./\.\./data/#$PWD/data/#g"`), each on a freshly started backend (PID checked by its working folder, stopped after the check). None is an official run; nothing here is committed except this table.

### 4.1 Check runs

| Check | Result |
| --- | --- |
| Smoke (+ response size of `Pro` against one-product keywords, data.md §3) | `jmeter -n -t plan.jmx -l smoke.jtl -Jthreads=3 -Jrampup=0 -Jthink_scale=0 -Jloops=5` (03:39:02): 30 samples, **0 errors**. 5 iterations instead of 2 so that the 3 threads read each of the 15 CSV rows once. Keywords reach the server encoded: `iphone+15`, `B%C3%A0n+ph%C3%ADm`; each detail URL is the id that search returned. **Response size:** `Pro` 827 bytes, one-product searches 450–480 bytes. **Response time** (extra run, 1 thread, `-Jloops=300`, 600 samples, 0 errors, first cold sample dropped): `Pro` n = 60, mean 1.42 ms, median 1 ms, p95 2 ms, max 3 ms; one-product keywords n = 239, mean 1.56 ms, median 1 ms, p95 3 ms, max 11 ms → `Pro` is not slower |
| One account per thread | N/A – no accounts (workflow.md §3) |
| Think-time | Gap = start of a sample − end of the previous sample of the same thread. `think_scale=0` (smoke): 1–3 ms before `01`; 1–2 ms before `02`, except 119–121 ms in the first iteration of each thread (the first JSON extractor / assertion run of the thread, a cold start; later iterations 1–2 ms). `think_scale=1` (`-Jthreads=3 -Jloops=3`, 03:39:36, 18 samples, 0 errors): before `01` 2 547–6 218 ms (range 2–8 s), before `02` 2 311–5 652 ms (range 1.5–6 s) → each timer runs before its sampler, within its range |
| Assertions fail on wrong answers | Run A, plan unchanged, CSV `bad.csv` (03:40:36): `zzzz` → `01` failed `Value in json path '$[*].id' expected to be '1', but found '[]'`; `iPhone` expecting id 2 → `01` failed `… expected to be '2', but found '[1]'`; `iPhone'` → `01` failed `STATUS 500 (expected 200)`; `Pro` expecting id 3 with the name of id 1 → `02` failed **with an empty failure message** (row 1 of §4.2). Run C, that row alone with XML output (03:40:58): the name assertion failed with `Value in json path '$.name' expected to be 'iPhone 15 Pro Max', but found 'MacBook Pro M3'`, and the id assertion before it passed with an empty `failureMessage`. Run B, search assertion disabled, `zzzz` (03:40:41): the extractor gave `NOT_FOUND`, `GET /api/products/NOT_FOUND` answered `200 {}` (the same "no row" branch as id 9999, `server.js:161`) → `02` failed `No results for path: $['id']` |
| Lockout | N/A – no login (workflow.md §4) |
| Stale state | N/A – no setUp, the workflow writes nothing (workflow.md §4) |
| Run command | Exactly as written in §3, from `week05/`, fresh backend. First run (03:41:41): **failed at start**, `An error occurred: Cannot write to '…/reports/skill-demo/load' as folder does not exist and parent folder is not writable` – `-o` creates only the last folder and `reports/skill-demo/` did not exist (row 2 of §4.2). Then, with `results/skill-demo/load/` and `reports/skill-demo/` created: run 1 (03:42:26 – 03:48:09) **worked**: 3 656 samples, 0 errors, 10.65 req/s, p95 2 ms on both labels (`jtl_stats.py`), HTML report generated; the relative CSV path `../../data/skill-demo/search.csv` was found from the plan's own folder. Same command again without deleting (03:48:26): stopped at start, `Cannot write to '…/reports/skill-demo/load' as folder is not empty`, the old `.jtl` unchanged (3 657 lines). After deleting the `.jtl` and the report folder, run 2 (03:48:40 – 03:54:26) **worked**: 3 729 samples, 0 errors, 10.79 req/s, p95 2 ms on both labels. No `-f` needed. Both check outputs deleted afterwards; `results/skill-demo/load/` and `reports/skill-demo/` are left empty for the official run |
| Numbers | Plan defaults (`git show fa91d3e`): `threads` 50, `rampup` 50, `duration` 350, `loops` -1, `think_scale` 1, `connect_timeout` 5000, `response_timeout` 30000, `host` localhost, `port` 3000 (`server.js:8`) = the final values of §1; timers 2000 + 6000 ms (2–8 s) and 1500 + 4500 ms (1.5–6 s) = §1.2. Each value in §1–§3 has a source short name, a measurement or **(assumption)**. Both commands of the plan comment are character-for-character the commands of §3 (checked with a script) |
| Same workflow (new scenario only) | N/A – first plan of this workflow |
| Report view | Student, 01/12/2026, in the JMeter GUI (`jmeter -t test-plans/skill-demo/23120046_ReadHeavy_Load_20261201.jmx`), plan not saved: "Summary Report (Load report view)" → *Browse…* → `scratch/skill-demo/review/fix_smoke.jtl` showed exactly the two measured labels, `01 Search products` and `02 Product detail`. No screenshot (student) |
| Other | The working file got a space before `<?xml` after the plan was committed (not by the agent). JMeter 5.6.3 still loads it ("Created the tree successfully", 03:41:21); the student decides whether to drop it |

### 4.2 What the AI got wrong or missed

| # | What the AI got wrong or missed | Why (prompt quality / model limitation / endpoint characteristic) | Fix | Decided by |
| ---: | --- | --- | --- | --- |
| 1 | `02 Product detail` has two JSON assertions (`$.id`, then `$.name`). A passed JSON assertion leaves an empty failure message, and the CSV `.jtl` keeps that one, so a wrong product fails with **no reason** in the results file (§4.1, runs A and C). The skill asks for one content assertion per sampler | Model limitation: the AI added a check per field without applying the skill's "one per sampler" rule or knowing how the CSV `.jtl` keeps a single message | Kept one assertion on `02`, `$.name` = `expected_name` (renamed "Assert detail is the expected product (name = expected_name; not 200 {})"); `$.id` dropped. The seeded names are unique (`database.js:98–102`) and the URL id is the one search returned. Re-checked (03:58:40–03:58:55, scratch copies of the fixed plan, fresh backend): smoke 30 samples, 0 errors; wrong name → `02` failed with `Value in json path '$.name' expected to be 'iPhone 15 Pro Max', but found 'MacBook Pro M3'` in the CSV `.jtl`; `NOT_FOUND` (`200 {}`) → `No results for path: $['name']` | Student, 01/12/2026 ("đồng ý các đề xuất") |
| 2 | The official-run steps say "check that the folders are empty" but not that they must exist: on a fresh clone `reports/skill-demo/` is missing and the official command stops at start (§4.1, run command) | Model limitation: the AI copied the Task 1 steps, where `reports/` already existed, without checking the new nested path | Before the baseline and the official run: `mkdir -p results/skill-demo/load reports/skill-demo scratch/skill-demo`, then check that `results/skill-demo/load/` is empty and `reports/skill-demo/load/` does not exist (§3, §5); commands unchanged. Re-checked by the baseline run (§3) | Student, 01/12/2026 ("đồng ý các đề xuất") |

## 5. Official run

| Item | Value |
| --- | --- |
| Start – end (ISO) | 2026-12-01T04:05:58 – 2026-12-01T04:11:46 (+07), first sample start – last sample end (`jtl_stats.py`) |
| Before the run | `mkdir -p results/skill-demo/load reports/skill-demo evidence/skill-demo`; `results/skill-demo/load/` empty, `reports/skill-demo/load/` absent (checked 04:05); backend started 04:05:41, PID 3394733 (`node server.js`, working folder `eshop-sut/backend`, port 3000 held by that PID), one `curl` search to check it answered (read-only); `scripts/monitor-backend.sh evidence/skill-demo/resources.csv 1` on PID 3394733 from 04:05:54 |
| Command | The command of §3, unchanged (exit 0, "end of run" 04:11:46). Backend stopped by its PID at 04:12:05 after the monitor |
| `.jtl` | `results/skill-demo/load/23120046_ReadHeavy_Load_20261201.jtl` – 3 669 samples + header, as JMeter wrote it |
| HTML report | `reports/skill-demo/load/index.html` (`statistics.json` equal to `jtl_stats.py` for samples, errors, p90, p95, p99, max, throughput of both labels and Total) |
| Screenshots | None (student, 01/12/2026; stated as a limitation in `HW05_Report.md` §10). Resource evidence: `evidence/skill-demo/resources.csv` (CPU % and RSS of PID 3394733 every second, 347 rows inside the run) |
| Refused logins (403) | N/A – no login (workflow.md §4); the `.jtl` holds only response code 200 |

### 5.1 Results against the pass criteria (§2)

`python3 -I skills/analyzing-performance-results/scripts/jtl_stats.py results/skill-demo/load/23120046_ReadHeavy_Load_20261201.jtl --resources evidence/skill-demo/resources.csv` (no label filter: no setUp samplers):

| Label | Samples | Errors | Median (ms) | p90 (ms) | p95 (ms) | p99 (ms) | Max (ms) | Throughput (req/s) | p95 limit (§3) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 01 Search products | 1 844 | 0 | 2 | 7 | **10** | 15 | 67 | 5.30 | 8.00 |
| 02 Product detail | 1 825 | 0 | 2 | 7 | **9** | 13 | 70 | 5.28 | 7.95 |
| Total | 3 669 | 0 | 2 | 7 | 9 | 14 | 70 | 10.55 | – |

| Criterion | Result | Verdict |
| --- | --- | --- |
| Errors on `01`, `02` = 0 | 0 of 3 669 | **Met** (student, 01/12/2026) |
| p95 per label ≤ limit | `01` 10 ms > 8.00 ms; `02` 9 ms > 7.95 ms | **Not met** (student, 01/12/2026: the run is kept as it is; it completed normally and no recorded reason makes it invalid, so it is not re-run; the cause of the p95 bursts is left to the analysis) |

Recorded, not judged: throughput 10.55 req/s against the offered load 11.4 req/s (§1.1; the 50 s ramp-up is inside the run); responses > 10 s: 0; backend CPU average 3.07 %, maximum 29 % of one core; RSS 69.3 → 84.5 MB, maximum 84.5 MB, trend +1.69 MB/min over 347 s.

**p95 per 30 s window** (`--window 30`): 3, 3, 4, **13, 12**, 7.45, 3, 2, 2, 2, **10, 15.4** ms (last window partial), with 50 threads and 10.9–12.0 req/s from 30 s to the end. In the same windows the backend's CPU average rose to 3.8–4.2 % and 6.3–10.1 % (2.3–2.9 % and 1.8–2.0 % elsewhere). The two review runs of the same command (03:42 and 03:48, §4.1; plan as generated, one more JSON assertion on `02`) gave p95 2 ms on both labels. Other processes on the laptop at 04:12: another Node.js application (53 % CPU), OBS (10.7 %), Docker, Firefox, VS Code. These are facts only; the cause is not established here (step "analyzing-performance-results").
